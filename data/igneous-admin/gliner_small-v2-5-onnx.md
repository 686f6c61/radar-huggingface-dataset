# Igneous-admin/gliner_small-v2.5-onnx

## Resumen

`Igneous-admin/gliner_small-v2.5-onnx` es una conversión a formato ONNX de GLiNER small v2.5, un modelo de reconocimiento de entidades nombradas (NER) de tipo zero-shot, publicado en Hugging Face por el usuario Igneous-admin el 23 de diciembre de 2026. La model card no aporta descripción alguna más allá de la línea de licencia `apache-2.0`, por lo que todos los detalles sobre arquitectura, datos de entrenamiento y capacidades se infieren del nombre del repositorio y no pueden confirmarse a partir de la información disponible.

El interés de esta publicación reside en el formato: un export ONNX permite ejecutar el modelo en entornos sin PyTorch, con mayor portabilidad en CPUs y dispositivos periféricos. El tamaño del repositorio (1,5 GB) sugiere que incluye pesos en una o varias precisiones, probablemente float32 y/o float16, aunque no se especifica.

Conviene tratar esta ficha con cautela: el repositorio tiene cero descargas y cero likes en el momento de la consulta, la model card está vacía y no hay documentación adicional sobre la conversión. No se trata de un lanzamiento oficial del equipo de GLiNER, sino de una réplica de un tercero.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nombre del repo, GLiNER small v2.5: encoder tipo transformer con cabecera de extracción de entidades zero-shot) |
| Parametros totales | no disponible (la variante small de GLiNER se sitúa típicamente en torno a 50-60 M, dato no confirmado en la información disponible) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio está en ONNX; no se especifican variantes int8/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el número de capas, la dimensionalidad del encoder ni los datos de entrenamiento. Por el nombre del repositorio, cabe esperar un encoder tipo transformer con una cabecera de clasificación de spans para reconocimiento de entidades zero-shot (GLiNER), exportado a ONNX para inferencia en runtime `onnxruntime`. No se especifica si el export es dinámico en la dimensión de secuencia ni si incluye múltiples grafos.

Tampoco se documenta composición del dataset, número de tokens entrenados, uso de RLHF/DPO ni técnicas de optimización como cuantización post-entrenamiento. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot con etiquetas definidas en tiempo de inferencia (capacidad implícita del nombre GLiNER; no confirmada en la model card).
- Extracción de entidades sobre texto en runtime ONNX sin dependencia de PyTorch (razonable por el formato, no documentado explícitamente).
- Generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling y agentes: no disponibles; no es un modelo generativo ni se documenta ninguna de estas capacidades.
- Capacidades multilingües: no disponibles.
- Pensamiento explícito o etiquetas think: no disponible.

## Casos de uso

- Extracción de entidades en pipelines de bajo consumo: al ser un modelo ONNX de tamaño reducido, puede ejecutarse en CPU dentro de servicios de extracción de información en entornos sin GPU, siempre que se verifique el correcto funcionamiento del export (no hay documentación al respecto).
- Enriquecimiento de documentos en cuadernos de datos con modelos de etiquetas personalizadas, si se confirma la naturaleza zero-shot de GLiNER.
- Clasificación de noticias y documentos por entidades (personas, organizaciones, localizaciones) en procesamiento por lotes offline, aprovechando la ausencia de dependencia de PyTorch.
- Preetiquetado en procesos de anotación humana: usar el modelo como generador inicial de spans y revisar posteriormente las salidas.
- Inferencia en el borde (edge) o en dispositivos con pocos recursos, donde ONNX Runtime es más ligero que una pila completa de transformers.
- Detección de entidades en registros estructurados o tabulares convertidos a texto, con etiquetas adaptadas a cada dominio.

En todos los casos debe verificarse primero la validez del repositorio, ya que no hay pruebas publicadas, descargas ni documentación más allá del nombre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Un modelo de tipo small en ONNX cabe holgadamente en VRAM de cualquier GPU de gama media si se ejecuta en `onnxruntime-gpu`; el repositorio, de 1,5 GB, sugiere pesos en varias precisiones.
- GPU recomendadas: no disponibles. En principio cabría en RTX 3060/4090, A100 o H100, aunque no hay datos de rendimiento.
- Cabe en GPU de consumo con casi toda probabilidad, dado el tamaño del repo, pero no confirmado.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TGI con backend ONNX si se requiere, o cualquier servidor compatible con ONNX. No hay conversiones GGUF ni adaptadores publicados en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Igneous-admin/gliner_small-v2.5-onnx` | ONNX | repo de 1,5 GB | no disponible | Apache-2.0 | Hugging Face |
| GLiNER small (oficial) | PyTorch | ~50-60 M (no confirmado) | no disponible | Apache-2.0 (a confirmar) | Hugging Face (no presente en la información) |
| GLiNER multi / zero-shot (oficial) | PyTorch | mayor que small | no disponible | no disponible | no disponible |
| Spy(NER) u otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables confirmados en la información proporcionada; la tabla refleja únicamente categorías genéricas y no debe considerarse completa.

## Limitaciones y advertencias

- Model card vacía: solo contiene la línea de licencia. No hay especificaciones, ejemplos ni notas del exportador.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que impide validar que el export sea correcto.
- Formato ONNX: debe comprobarse la compatibilidad del grafo con `onnxruntime`, el nombre de entradas/salidas y la versión de op-set antes de integrarlo.
- Licencia Apache-2.0 de la réplica: aunque permisiva, conviene verificar los términos del modelo original GLiNER antes de uso comercial.
- No se documenta el idioma de entrenamiento; no se puede asumir buen rendimiento en castellano.
- Sesgos, riesgo de alucinación y comportamiento en dominios concretos no disponibles.
- No es un modelo generativo: no cubre tareas de razonamiento, tool calling ni agentes, pese a que el editor no documenta explícitamente sus capacidades.

## Enlaces

- Repositorio: https://huggingface.co/Igneous-admin/gliner_small-v2.5-onnx
- GLiNER (proyecto de referencia, no presente en la información de la búsqueda): no disponible
- Paper, blog o demo: no disponible
