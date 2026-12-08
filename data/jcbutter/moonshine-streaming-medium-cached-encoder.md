# jcbutter/moonshine-streaming-medium-cached-encoder

## Resumen

Moonshine Streaming Medium: cached encoder es una reexportación del codificador del modelo de reconocimiento de voz moonshine-ai/moonshine-streaming-medium, publicada por el usuario jcbutter. Los pesos son idénticos a los del modelo original; lo que cambia es el grafo computacional, que ha sido reescrito para permitir inferencia incremental en modo streaming. El resultado se distribuye en formato ONNX Runtime `.ort` con cuantización int8 dinámica, lo que reduce el peso del repositorio a unos 0,1 GB.

El modelo resuelve el problema de la codificación de audio en tiempo real: en lugar de reprocesar toda la ventana de audio en cada paso, cada capa mantiene una caché de sus últimas 15 tramas de entrada y, en las capas con lookahead, hasta 3 tramas adicionales en espera. El consumidor pasa las cachés como entrada y recibe las actualizadas como salida, de modo que cada ejecución solo codifica las tramas nuevas.

Es relevante para desarrolladores que quieran integrar ASR de baja latencia en aplicaciones locales o en el borde, ya que el formato ONNX y la cuantización int8 permiten desplegarlo sin depender de GPUs de gran tamaño. La licencia MIT del modelo original se mantiene. No se dispone de información sobre el pipeline, los idiomas soportados ni el rendimiento medido en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador transformer con caché por capa y lookahead (derivado de moonshine-streaming-medium) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | caché de 15 tramas por capa más hasta 3 tramas de lookahead; ventana total no disponible |
| Tipos de cuantización | int8 dinámica per-channel tras SmoothQuant (alpha 0.85) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX Runtime 1.23.2 `.ort` |

## Arquitectura y entrenamiento

El modelo es una reexportación del codificador de moonshine-streaming-medium. La arquitectura subyacente es un codificador transformer orientado a streaming, con un mecanismo de caché por capa: cada capa conserva sus últimas 15 tramas de entrada y las capas con lookahead mantienen hasta 3 tramas pendientes. La entrada `features` tiene forma `[1, T, 768]`, lo que indica una dimensión de representación de 768. Las cachés `ctx_i` (una por capa) y `pend_i` (una por capa con lookahead) se inicializan como `[1, 0, 768]` y se propagan entre ejecuciones. Para cerrar un segmento se añaden 12 tramas de ceros y se fija `pad=12`; el relleno se enmascara y la salida termina en la última trama real.

No se ha realizado un nuevo entrenamiento: los pesos son los del modelo original de Moonshine AI. La modificación es puramente de grafo. La cuantización aplicada es SmoothQuant con alpha 0.85, plegada en las layer norms y en los pesos q/k/v/fc1, calibrada sobre la validación dummy de LibriSpeech, seguida de int8 dinámica per-channel. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento de voz (speech recognition) en modo streaming incremental.
- Codificación de audio por tramas nuevas sin reprocesar el histórico, gracias a las cachés por capa.
- Gestión de segmentos mediante relleno de 12 tramas y parámetro `pad`.
- Inferencia en formato ONNX Runtime, apta para despliegue en CPU y entornos embebidos.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión.

## Casos de uso

- Transcripción en tiempo real de reuniones: el codificador procesa solo las tramas nuevas de audio, lo que permite alimentar un decodificador de forma continua con latencia baja y sin recalcular el contexto completo en cada paso.
- Subtitulado en directo de vídeo o streaming: la caché de 15 tramas por capa mantiene coherencia acústica entre fragmentos y el lookahead de hasta 3 tramas mejora la precisión en los límites de palabra.
- Asistentes de voz en el borde: al estar en ONNX Runtime con int8 dinámica y ocupar unos 0,1 GB, puede ejecutarse en dispositivos con recursos limitados sin GPU dedicada.
- Dictado por voz en aplicaciones de escritorio: la integración vía ONNX Runtime permite embeber el codificador en aplicaciones nativas o web (con el runtime adecuado) y consumir audio por fragmentos.
- Pipelines de transcripción por lotes con segmentación: el cierre de segmento con `pad=12` facilita dividir audios largos en fragmentos y encadenar las cachés entre ellos.
- Investigación en ASR incremental: sirve como componente de referencia para experimentar con decodificadores propios sobre representaciones acústicas cacheadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,1 GB en int8, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible. Al ser un grafo ONNX int8, puede ejecutarse en CPU y en GPUs consumer, pero no se especifican modelos concretos.
- ¿Cabe en GPU consumer? Sí, por el tamaño del artefacto (0,1 GB), aunque no se detallan requisitos exactos.
- Opciones de despliegue: ONNX Runtime 1.23.2 (formato `.ort`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Streaming |
|---|---|---|---|---|---|
| jcbutter/moonshine-streaming-medium-cached-encoder | no disponible | caché de 15 tramas + lookahead | ONNX `.ort` int8 | MIT | Sí, incremental |
| moonshine-ai/moonshine-streaming-medium | no disponible | no disponible | no disponible | MIT (según modelo base) | Sí (modelo original) |
| Whisper (variantes) | no disponible en esta ficha | no disponible | safetensors, GGUF, ONNX | MIT | No nativo por tramas |

La comparación con Whisper se incluye solo como referencia de categoría; no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Es solo el codificador: no incluye decodificador, por lo que no produce transcripciones por sí mismo.
- Los pesos no se han reentrenado; cualquier sesgo del modelo base se hereda.
- Riesgo de alucinación y errores de transcripción inherente al modelo base, no cuantificado en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- La cuantización int8 dinámica puede degradar ligeramente la precisión frente a los pesos originales; no se aportan métricas de esa degradación.
- El cierre de segmento requiere añadir 12 tramas de ceros y fijar `pad=12`; un uso incorrecto puede truncar la salida.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de Moonshine AI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/jcbutter/moonshine-streaming-medium-cached-encoder
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
