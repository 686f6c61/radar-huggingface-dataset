# devabuilds/forge-31B-NF4-E2

## Resumen

Forge 31B NF4 · E2 es un modelo de clasificación de texto orientado a decisiones tipadas, desarrollado por devabuilds como un fine-tune LoRA sobre el modelo base `torchcast-ai/torchcast-decision-31b`. Su función principal es emitir una distribución de probabilidad sobre un menú de opciones suministrado por el usuario, un juicio binario sí/no o una puntuación según una rúbrica, lo que lo convierte en una herramienta especializada para enrutamiento, clasificación y evaluación estructurada.

El modelo cuenta con 30.703.690.496 parámetros lógicos, incluidas las filas de respuesta y los factores sin fusionar. Utiliza proyecciones NF4 con doble cuantización, cálculo en BF16 y residuos LoRA de rango 16 en las últimas seis capas. La longitud máxima de prompt es de 16.384 tokens. La licencia es Apache 2.0 y el único idioma declarado es inglés.

La versión E2 no aplica entrenamiento adicional: define una política de servicio sobre un checkpoint ya existente, que eleva la confianza aparente en decisiones binarias ambiguas moviendo la mayoría por debajo de 0,801 hasta 0,801. Es relevante porque documenta de forma explícita el compromiso entre abstención, confianza y calibración en modelos de decisión, un aspecto poco habitual en fichas de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 60 capas con proyecciones NF4 de doble cuantización, cálculo BF16 y residuos LoRA de rango 16 en las últimas seis capas |
| Parametros totales | 30.703.690.496 lógicos (incluye filas de respuesta y factores sin fusionar); 6.205.440 factores FP32 en el checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens de prompt máximo |
| Tipos de cuantizacion | NF4 con doble cuantización (bitsandbytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint con factores FP32 y loader offline propio; requiere el modelo padre fijado por revisión |

## Arquitectura y entrenamiento

El modelo parte del padre `torchcast-ai/torchcast-decision-31b` en una revisión fijada (`9f59dd971a096d7082690a5cda5aa63561473fc9`). Sobre esa base se aplica una actualización LoRA de rango 16 en las últimas seis capas, manteniendo las proyecciones del modelo intacto en NF4 con doble cuantización y el cálculo en BF16. El checkpoint publica 6.205.440 factores FP32 y un loader offline que verifica el manifiesto del padre y los factores antes de ejecutar inferencia.

El entrenamiento de la actualización se realizó con el dataset `jgeuter/DecisionBank` (subconjunto escrito bajo CC BY-SA 4.0) más decisiones sintéticas. La ejecución de referencia seleccionó la actualización a 2.048 ejemplos, con un 25% de configuración sintética, semilla 72 y tasa de aprendizaje 0,00003. No se documenta RLHF ni DPO. La política E2 no añade entrenamiento: es una regla de servicio que modifica la distribución de salida en decisiones binarias, desplazando mayorías inferiores a 0,801 hasta 0,801 en su lado original, manteniendo los empates exactos sin resolver y preservando la distribución sin proyectar en el campo `forecast`.

## Capacidades

- Clasificación de texto con distribución sobre un menú de opciones suministrado por el usuario (hasta menús de más de 26 opciones mediante agrupación del padre).
- Juicio binario sí/no con regla de abstención configurable.
- Puntuación según rúbrica ordinal.
- Decodificación de decisiones tipadas ("typed decisions") mediante el adaptador de conformidad de JevBench.
- Lectura de logits de opción en el último token de entrada, respetando el orden de opciones proporcionado.
- Modo probabilístico alternativo mediante `--forecast` o `load(..., commit=False)`, que devuelve la distribución sin proyectar.
- Capacidades multilingües: solo inglés declarado; cobertura de otros idiomas no verificada.
- Capacidades de visión, audio o vídeo: no verificadas para este checkpoint.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del ticket y un menú de colas (facturación, envíos, etc.) y devuelve una distribución sobre la cola correcta; el orden de opciones se respeta y la salida es directamente consumible por un sistema de asignación.
- Moderación y triaje binario: con un juicio sí/no y la regla de abstención configurable, se puede derivar a revisión humana cualquier caso cuya confianza quede por debajo del umbral, reduciendo falsos positivos en pipelines de contenido.
- Evaluación automática con rúbrica: puntuación ordinal de respuestas generadas por otros modelos, aprovechando la salida por nivel más probable para construir métricas de calidad reproducibles.
- Integración en JevBench: validación de conformidad del adaptador y ejecución de tareas de decisión dentro de un entorno de evaluación estandarizado, con uso real de tokens de entrada registrado por el adaptador.
- Sistemas de decisión multi-paso con estado largo: gracias a los 16.384 tokens de prompt, el modelo puede procesar historiales extensos de conversación o documentos antes de emitir la decisión, aunque el padre trunca estados demasiado largos y puede perder evidencia.
- Clasificación de documentos legales o administrativos: asignación de un documento a una categoría de un menú predefinido, con la distribución completa disponible para umbrales de confianza personalizados.
- Investigación sobre calibración: comparación entre la política E2 y la distribución sin proyectar (`forecast`) para estudiar el efecto de la proyección de confianza en métricas como Brier.

## Benchmarks y rendimiento

Los datos publicados son predicciones archivadas en A100 reprocesadas localmente con la política E2. Miden acuerdo exacto de etiqueta superior tras la regla de abstención binaria; las respuestas ordinales se cuentan por su nivel más probable. No representan capacidad oficial ni ranking.

| Panel previamente inspeccionado | Original | E2 | Brier E2 |
|---|---:|---:|---:|
| JevBench público, 231 | 219 | 221 | 0,07021 |
| Subconjunto English OpenDecisions, 331 | 309 | 310 | 0,11431 |

Todas las filas se usaron durante el desarrollo o se inspeccionaron históricamente. El cambio principal es una reducción de abstenciones; no mejora la predicción superior subyacente y la calibración puede empeorar. La precisión en GPU, las versiones de dependencias y los kernels pueden afectar a los resultados.

## Requisitos de hardware

- VRAM estimada: la ejecución NF4 previa cupo en una única A100 de 40 GB; no se publica una estimación para otras configuraciones.
- GPU recomendadas: A100 de 40 GB como referencia documentada; no se documentan resultados en H100, RTX 4090 ni otras GPU.
- GPU de consumo: no disponible; el tamaño lógico de 30,7B parámetros en NF4 sugiere que no cabe en GPU de consumo habituales, pero no hay dato publicado.
- Despliegue: loader offline propio (`serve.py`) con bitsandbytes, Python 3.12, PyTorch con build CUDA y una GPU CUDA expuesta; opción `--eager` para omitir la captura de CUDA graphs. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forge 31B NF4 · E2 | 30,7B lógicos (NF4) | 16.384 tokens | Clasificación de decisiones tipadas (LoRA sobre Torchcast Decision 31B) | Apache 2.0 | Hugging Face, requiere padre fijado |
| torchcast-ai/torchcast-decision-31b | No disponible en la información | No disponible | Modelo padre de decisiones | No disponible en la información | Hugging Face |
| Alternativas de clasificación de texto de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La política E2 aumenta la confianza aparente en decisiones ambiguas al mover mayorías por debajo de 0,801 hasta 0,801; la calibración puede empeorar respecto a la distribución sin proyectar.
- Los empates exactos permanecen sin resolver.
- El padre trunca estados demasiado largos, lo que puede perder evidencia antes de la decisión.
- Solo se declara inglés; la cobertura de otros idiomas, imagen y vídeo no está verificada para este checkpoint.
- Los benchmarks publicados corresponden a paneles ya inspeccionados durante el desarrollo; no son resultados sellados ni comparables con evaluaciones independientes.
- La precisión puede variar según la GPU, las versiones de dependencias y los kernels utilizados.
- Requiere descargar el modelo padre en una revisión concreta y verificar su manifiesto; el adaptador depende de bitsandbytes.
- El dataset escrito de DecisionBank es CC BY-SA 4.0, mientras que el código y los factores usan Apache 2.0; no se redistribuyen registros de entrenamiento ni de benchmark.
- No se implica respaldo de Torchcast AI ni de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-31B-NF4-E2
- Modelo padre: https://huggingface.co/torchcast-ai/torchcast-decision-31b/tree/9f59dd971a096d7082690a5cda5aa63561473fc9
- Dataset DecisionBank: https://huggingface.co/datasets/jgeuter/DecisionBank/tree/fbeee67758966fe78bfb008b28fc771924c0bc71
- JevBench (adaptadores): https://github.com/fstandhartinger/jevbench/blob/609a664e81f46e03731600bd7bd9f1b7a61257c5/docs/ADAPTERS.md
