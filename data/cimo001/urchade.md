# cimo001/urchade

## Resumen

`cimo001/urchade` es un paquete de exportación a ONNX de un modelo de reconocimiento de entidades nombradas (NER) basado en GLiNER, concretamente la variante `gliner_multi-v2.1`. El autor del repositorio es el usuario de Hugging Face `cimo001`, que publica los pesos convertidos a formato ONNX (FP32) junto con scripts de inferencia autónomos en Python. El modelo resuelve extracción de entidades de tipo abierto (zero-shot NER): los tipos de entidad se pasan como texto libre en la entrada, sin necesidad de reentrenar para nuevas categorías.

La relevancia práctica del repositorio está en su enfoque de despliegue: elimina la dependencia de `transformers` y `tokenizers`, usando directamente `onnxruntime` con un tokenizador SentencePiece cargado vía protobuf. Esto permite ejecutar NER multilingüe en entornos con restricciones de dependencias o en GPU mediante `onnxruntime-gpu`, con un pipeline completo (segmentación de palabras, tokenización, enumeración de spans, inferencia y selección greedy sin solapamiento) incluido en el propio repositorio.

El modelo base es `gliner_multi-v2.1` (GLiNER, Generalist and Lightweight Model for Named Entity Recognition), un modelo de arquitectura transformer bidireccional con capacidad de extracción zero-shot y soporte multilingüe. El repositorio ocupa 3,0 GB, coherente con pesos FP32 de un modelo de varios cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo GLiNER (encoder + proyección de spans), exportado a ONNX |
| Parametros totales | No disponible (el repositorio declara 3,0 GB en FP32; no se especifica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los spans se enumeran hasta anchura 12 palabras; no se especifica el límite de tokens de entrada) |
| Tipos de cuantizacion | FP32 exclusivamente (archivos `model.onnx` + `model.onnx_data`) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; los ejemplos incluyen ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` estructura + `model.onnx_data` pesos) y `spm.model` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `gliner_multi-v2.1`, un modelo GLiNER. GLiNER combina un encoder transformer bidireccional con un mecanismo de emparejamiento entre representaciones de palabras y representaciones de etiquetas de entidad, lo que permite reconocer tipos de entidad definidos en tiempo de inferencia como texto libre. La entrada sigue el formato `[cls] [ent] tipo... [ent] tipo... [sep] palabra... [eos]`, con tokens especiales `[ent]` = 250103 y `[sep]` = 250104.

El pipeline de inferencia del repositorio enumera todos los spans de hasta 12 palabras, calcula una puntuación por span mediante sigmoide sobre el logit y aplica selección greedy sin solapamiento. Los dígitos se tokenizan uno a uno (`\d|\D+`) y los caracteres CJK se separan palabra a palabra, lo que favorece la alineación multilingüe. Se recomienda normalizar la entrada con NFKC para obtener puntuaciones consistentes entre idiomas. La máscara `words_mask` marca el primer subword de cada palabra con su número de palabra (base 1) y 0 en el resto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documenta en el repositorio ninguna innovación adicional más allá de la conversión a ONNX y el pipeline autónomo de inferencia.

## Capacidades

- Reconocimiento de entidades nombradas de tipo abierto (zero-shot NER): los tipos de entidad se especifican como texto libre en la entrada, sin reentrenamiento.
- Extracción multilingüe: los ejemplos de la model card muestran entidades en inglés, japonés y chino (personas, organizaciones y lugares).
- Puntuación por entidad: cada span detectado incluye una puntuación de confianza (sigmoide del logit), como se observa en los ejemplos (`0.970778 | person | Linus Torvalds`).
- Selección sin solapamiento: el pipeline aplica selección greedy para evitar entidades solapadas.
- Ejecución con `onnxruntime` en CPU o GPU (`onnxruntime-gpu`), sin dependencia de `transformers` ni `tokenizers`.
- Tokenización SentencePiece cargada vía protobuf con `normalizer_spec.add_dummy_prefix = False` para alineación a nivel de palabra.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente de clasificación de tokens (token-classification).

## Casos de uso

- Extracción de entidades en documentos multilingües: el modelo puede procesar texto en varios idiomas (inglés, japonés, chino, entre otros) y extraer personas, organizaciones y lugares sin reentrenar, gracias a su naturaleza zero-shot y a la tokenización específica para CJK.
- Anonimización de datos personales (PII): definiendo tipos de entidad como "nombre", "dirección" o "documento de identidad" en la entrada, el modelo localiza y puntúa los spans para su posterior enmascarado en pipelines de cumplimiento de privacidad.
- Enriquecimiento de bases de conocimiento: extracción de entidades de artículos o informes para poblar grafos de conocimiento, aprovechando la puntuación de confianza por span para filtrar por umbral.
- Procesamiento de documentos en entornos con dependencias restringidas: al no requerir `transformers` ni `tokenizers`, el pipeline ONNX con `onnxruntime` se integra en contenedores mínimos o entornos air-gapped donde instalar la pila completa de Hugging Face no es viable.
- Clasificación de entidades en flujos de atención al cliente: detección de nombres de personas, empresas y ubicaciones en tickets y correos para enrutamiento automático, con inferencia en GPU mediante `onnxruntime-gpu`.
- Investigación en NER zero-shot: el repositorio sirve como referencia reproducible para evaluar GLiNER en nuevos dominios o idiomas, modificando únicamente la lista de tipos de entidad en la entrada.
- Extracción de entidades en textos técnicos o científicos: definiendo tipos como "modelo", "organización" o "ubicación", el modelo puede extraer menciones con sus puntuaciones para tareas de indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente muestra un ejemplo cualitativo de inferencia con puntuaciones por entidad:

| Entidad | Tipo | Puntuación |
|---|---|---|
| Linus Torvalds | person | 0.970778 |
| Linux | organization | 0.603953 |
| Helsinki | place | 0.978727 |
| Linux Foundation | organization | 0.859634 |
| 田中太郎 | person | 0.944801 |
| 東京大学 | organization | 0.674417 |
| Tokyo | place | 0.953844 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,0 GB en FP32, por lo que se requiere al menos ese orden de memoria para cargar los pesos completos en memoria (CPU o GPU).
- GPU recomendadas: no se especifican. El repositorio indica que puede ejecutarse en GPU instalando `onnxruntime-gpu`; no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no disponible; no se indica si el modelo cabe en GPUs de consumo como RTX 4090. El tamaño de 3,0 GB en FP32 sugiere que podría cargarse en GPUs con 8 GB o más de VRAM, pero no es un dato confirmado en la información proporcionada.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU), con selección de proveedor, hilos y opciones de memoria en `src/helper.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia es el modelo base `urchade` / `gliner_multi-v2.1`, del que este repositorio es una exportación ONNX. No se han encontrado en la información disponible comparativas con otros modelos NER (por ejemplo, variantes de GLiNER, spaCy o modelos NER de Hugging Face) que permitan una tabla rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible. Al ser un modelo multilingüe entrenado sobre datos no especificados, pueden existir sesgos de dominio e idioma no cuantificados.
- Riesgo de alucinación: el modelo es extractivo (selecciona spans del texto de entrada), por lo que no genera texto nuevo; el riesgo se limita a falsos positivos en la detección de entidades, mitigable con el umbral de puntuación.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto. Los spans se enumeran hasta anchura 12 palabras, lo que limita la detección de entidades que abarquen más de 12 palabras. El soporte multilingüe está declarado pero no se detalla la cobertura por idioma.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin obligación de compartir modificaciones. No se indican restricciones adicionales en la información disponible.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. No se proporcionan métricas de evaluación ni pruebas de robustez. La dependencia de scripts propios (`src/helper.py`, `src/example.py`) en lugar de una librería estándar implica mantenimiento manual. La normalización NFKC es obligatoria para puntuaciones consistentes entre idiomas. El formato ONNX es FP32 únicamente, sin versiones cuantizadas disponibles en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cimo001/urchade
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
