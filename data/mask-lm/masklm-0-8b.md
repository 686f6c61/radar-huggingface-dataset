# mask-lm/MaskLM-0.8B

## Resumen

MaskLM-0.8B es un modelo de extracción de información basado en spans, desarrollado por mask-lm. A diferencia de los modelos generativos, no produce texto nuevo: recibe un documento y una lista de "tarjetas" (cards) que describen en lenguaje natural qué buscar, y devuelve spans de caracteres del propio documento de entrada. Esto elimina por diseño el riesgo de alucinación en los valores extraídos, ya que cada resultado cumple la invariante `text[start:end] == span.text`.

El modelo parte de Qwen/Qwen3.5-0.8B (868,6 millones de parámetros) y se distribuye con licencia Apache 2.0, tanto en código como en pesos. Está pensado para ejecutarse en local: ocupa 3,3 GiB de VRAM en bf16, no genera tokens de salida y no envía texto fuera de la máquina. Según el autor, es el mejor modelo de su clase de tamaño (hasta 2B parámetros) en mask-bench y en nueve benchmarks públicos, con un rendimiento de 18,7 documentos por segundo en una GPU de escritorio.

Su relevancia práctica está en tareas de extracción estructurada, anonimización y reconocimiento de entidades donde la fidelidad literal al documento es un requisito, no un deseo. El formato de tarjetas unifica menciones, valores únicos, registros con campos y candidatos de redacción bajo una sola interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen/Qwen3.5-0.8B) con cabezas de extracción de spans; capas con kernels flash-linear-attention |
| Parametros totales | 868.597.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (por defecto en GPU); version ONNX incluida; no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX (carpeta `onnx/`, 1,7 GB) |

## Arquitectura y entrenamiento

MaskLM-0.8B reutiliza el backbone de Qwen/Qwen3.5-0.8B y añade cabezas de predicción de spans sobre la representación del texto de entrada. El modelo no decodifica texto: localiza posiciones de inicio y fin en el documento original para cada tarjeta y campo solicitado. La implementación incluye kernels de flash-linear-attention (requieren Triton) y soporta aceleración con flash-attn 2.8 o superior, con retroceso a PyTorch sdpa si no está disponible. También puede ejecutar el backbone sobre un motor vLLM en el mismo proceso y GPU.

El autor publica el conjunto de datos de entrenamiento en `mask-lm/masklm-0.8b-training-data` y el benchmark en `mask-lm/mask-bench`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo se evaluó en mask-bench y en nueve benchmarks públicos, pero no detalla la metodología de ajuste más allá de la existencia de datos de entrenamiento publicados.

## Capacidades

- Extracción de menciones: devuelve todos los spans de un tipo de entidad en el documento (agrupación `mentions`).
- Extracción de valor único: selecciona el mejor span para una tarjeta con agrupación `single`.
- Extracción de registros con campos: devuelve instancias con campos nombrados y sus spans correspondientes (`instances` con `Field`).
- Extracción de oraciones de evidencia y candidatos de redacción.
- Condiciones en lenguaje natural dentro de las tarjetas para filtrar qué extraer.
- Reconocimiento de entidades nombradas (NER), extracción de relaciones y extracción estructurada.
- Cada resultado incluye offsets de caracteres y confianza por span y por campo.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: su función es exclusivamente extractiva.
- Multilingüe limitado: solo inglés declarado.

## Casos de uso

- Extracción de datos de facturas: con tarjetas de tipo registro se obtienen número, proveedor, fecha e importe con offsets verificables, lo que permite validar cada campo contra el documento original antes de insertarlo en un ERP.
- Anonimización y redacción de documentos: las tarjetas de candidatos de redacción localizan nombres, direcciones o identificadores para sustituirlos, y los offsets permiten reemplazos quirúrgicos sin reescribir el texto.
- Procesamiento de contratos y documentos legales: extracción de partes, fechas y cláusulas con evidencia literal, útil en revisión documental donde se exige trazabilidad de cada dato.
- Enriquecimiento de registros en pipelines de datos: al devolver spans y no texto generado, los valores extraídos se pueden auditar y deduplicar de forma determinista.
- Reconocimiento de entidades en atención al cliente: detección de nombres de personas, empresas y números de referencia en tickets o correos para enrutamiento automático.
- Despliegue en local con requisitos de privacidad: al ejecutarse en 3,3 GiB de VRAM y no enviar texto fuera de la máquina, encaja en entornos con datos sensibles que no pueden salir a la nube.
- Procesamiento por lotes de alto volumen: con 18,7 documentos por segundo en una GPU de escritorio, es adecuado para clasificar y extraer en grandes colecciones documentales.

## Benchmarks y rendimiento

El autor indica que MaskLM-0.8B obtiene la puntuación más alta en mask-bench entre los modelos abiertos de hasta 2B parámetros probados, y que supera a nueve benchmarks públicos. También señala que modelos abiertos de 3 a 9B y Claude Haiku 5.5 son más precisos, pero no se incluyen en la información disponible las tablas con cifras concretas ni los resultados por benchmark.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,3 GiB en bf16 para el modelo completo en GPU.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta 18,7 documentos por segundo en una GPU de escritorio.
- Compatibilidad con GPU de consumo: sí, por el reducido consumo de VRAM; no se detallan modelos concretos (RTX 4090, etc.).
- Despliegue: paquete `masklm` incluido en el repositorio, con soporte de backbone sobre vLLM (runner automático si está instalado), PyTorch sdpa como retroceso, y versión ONNX para CPU sin PyTorch.
- Aceleración opcional: flash-attn 2.8 o superior (compilación desde fuente con torch 2.11) y kernels flash-linear-attention con Triton; en Windows, `triton-windows`.
- CPU: la carpeta `onnx/` permite ejecución en CPU sin PyTorch y, según el autor, más rápida que el paquete.
- Latencia y throughput: 18,7 documentos por segundo en una GPU de escritorio (dato del autor); no se detallan latencias por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskLM-0.8B | 868,6 M | no disponible | Extracción de spans con tarjetas | Apache 2.0 | Hugging Face, ONNX, vLLM |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Generación de texto | no disponible en la información | Hugging Face |
| Modelos abiertos de 3 a 9B | 3-9 B | no disponible | Generación / extracción | variable | Hugging Face |
| Claude Haiku 5.5 | no disponible | no disponible | Generación / extracción | propietaria | API |

El autor afirma que MaskLM-0.8B supera a los modelos abiertos de hasta 2B en mask-bench y en nueve benchmarks públicos, y que los modelos de 3 a 9B y Claude Haiku 5.5 son más precisos. No se dispone de cifras comparativas detalladas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Puede seleccionar un span incorrecto u omitir un elemento, aunque no puede inventar texto fuera del documento.
- Los retrocesos a sdpa o a la implementación torch de las capas fla pueden alterar spans en casos límite, según advierte el autor.
- La ejecución en CPU puede producir spans distintos en objetos fronterizos.
- No es un modelo generativo: no sirve para resumir, redactar ni responder preguntas abiertas.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los benchmarks citados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- Requiere `trust_remote_code=True` si se carga con transformers, y el paquete `masklm` para la ruta de inferencia recomendada.
- El contexto máximo no está documentado, lo que dificulta planificar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mask-lm/MaskLM-0.8B
- Carpeta ONNX: https://huggingface.co/mask-lm/MaskLM-0.8B/tree/main/onnx
- Benchmark mask-bench: https://huggingface.co/datasets/mask-lm/mask-bench
- Datos de entrenamiento: https://huggingface.co/datasets/mask-lm/masklm-0.8b-training-data
- Web y demo: https://mask-lm.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
