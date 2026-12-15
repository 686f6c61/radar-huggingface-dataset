# lth0ms0n/Qwen3.6-35B-A3B-oQ4e-mtp-fp16

## Resumen

Qwen3.6-35B-A3B-oQ4e-mtp-fp16 es una cuantización mixta de precisión del modelo Qwen3.6-35B-A3B, realizada por el usuario lth0ms0n con la herramienta oQ (oMLX v0.8.5) y publicada en formato MLX para su uso en hardware Apple Silicon. El checkpoint original es un modelo de arquitectura MoE (Mixture of Experts) con 35.952B parámetros lógicos totales, de los cuales el sufijo A3B indica aproximadamente 3B parámetros activos por token, e incluye una cabeza MTP (Multi-Token Prediction) para decodificación especulativa, además de un componente de visión de 0.447B parámetros.

La cuantización emplea una distribución mixta que combina bloques afines de 4 bits (grupo 64) para el 91.838% de los pesos lógicos, bloques de 8 bits para aproximadamente el 6.8%, y una pequeña fracción en FP16 y FP32. El resultado es un checkpoint de 21.445 GiB de almacenamiento efectivo con una media de 5.124 bits por peso, lo que reduce significativamente el espacio respecto al modelo original en FP16 y permite ejecutarlo en equipos con memoria unificada moderada.

Este tipo de publicación es relevante para desarrolladores que trabajan en el ecosistema MLX y necesitan desplegar modelos MoE de gran tamaño con capacidades multimodales y de razonamiento en Macs con Apple Silicon, manteniendo un equilibrio entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe) con cabeza MTP y componente de visión |
| Parametros totales | 35.952B (lógicos) |
| Parametros activos | ~3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit (grupo 64), affine 8-bit (grupos 64 y 128), FP16 y FP32; media efectiva 5.124 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 23.0 GB; 21.445 GiB de almacenamiento efectivo) |
| Librería | mlx |
| Autor | lth0ms0n |
| Fecha de creación | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen3.5/Qwen3.6, con 35.952B parámetros lógicos repartidos en tres componentes: el modelo de lenguaje (34.661B), un componente de visión (0.447B) y una cabeza MTP (0.845B) orientada a la predicción multi-token, técnica que permite decodificación especulativa y por tanto acelerar la generación. El sufijo A3B del nombre indica que solo una fracción pequeña de los expertos se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens procesados, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La cuantización fue realizada con oQ (oMLX v0.8.5), que asigna precisión de forma selectiva: la mayor parte de los pesos lógicos (33.018B, 91.838%) se almacenan en bloques afines de 4 bits con grupo 64 (4.50 bits/peso efectivos), mientras que 2.328B pesos se mantienen en 8 bits con grupo 64 y 0.129B en 8 bits con grupo 128; una fracción mínima (0.031B en FP16 y 0.447B en FP32) se conserva sin cuantizar, presumiblemente para preservar capas sensibles como las de visión y componentes críticos.

## Capacidades

- Generación de texto y razonamiento multi-paso, al tratarse de un modelo de la familia Qwen3.5 con capacidades de razonamiento.
- Capacidades multimodales: incluye un componente de visión de 0.447B parámetros, lo que sugiere soporte de entrada de imágenes.
- Decodificación especulativa mediante la cabeza MTP de 0.845B parámetros, que permite generar varios tokens por paso de verificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en Apple Silicon mediante la librería MLX.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint en formato MLX con 21.445 GiB de almacenamiento efectivo está pensado para ejecutarse en equipos con memoria unificada de 32 GB o superior, aprovechando la integración nativa de MLX con los chips M-series.
- Asistentes multimodales en escritorio: el componente de visión permite procesar imágenes junto con texto en aplicaciones de escritorio locales, como análisis de capturas de pantalla o descripción de documentos escaneados.
- Generación de código asistida en local: un modelo MoE con ~3B parámetros activos ofrece un equilibrio entre calidad y velocidad adecuado para autocompletado y generación de código en entornos de desarrollo sin conexión a la nube.
- Aceleración mediante decodificación especulativa: la cabeza MTP incluida permite reducir la latencia de generación en aplicaciones interactivas donde la velocidad de respuesta es crítica, como chatbots locales o asistentes de escritura.
- Prototipado de agentes con razonamiento: la arquitectura MoE con parámetros activos reducidos facilita iterar sobre flujos de razonamiento multi-paso en investigación, siempre que se verifique el soporte de tool calling en el modelo base.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para comparar la calidad de la cuantización mixta oQ frente al modelo original en FP16 en tareas de razonamiento, visión y generación de código.
- Despliegue en entornos con restricciones de memoria: la reducción a 5.124 bits/peso efectivos permite ejecutar un modelo de ~36B parámetros lógicos en hardware donde un checkpoint FP16 (aproximadamente 72 GB) sería inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 21.445 GiB en disco; para inferencia se necesita memoria adicional para el contexto KV y buffers de activación, por lo que se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M-series con 32 GB o más de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). El formato MLX no está pensado para GPUs NVIDIA/AMD.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con 32 GB o más de memoria unificada; no es directamente ejecutable en GPUs consumer NVIDIA sin reconversión de formato.
- Opciones de despliegue: MLX (librería nativa para Apple Silicon) y oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles; la presencia de la cabeza MTP sugiere que el autor busca mejorar el throughput mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4e-mtp-fp16 | 35.952B lógicos (~3B activos) | no disponible | MLX safetensors, cuantización mixta 5.124 bits/peso | no disponible | Hugging Face (lth0ms0n) |
| Modelo base Qwen3.6-35B-A3B (FP16) | 35.952B lógicos (~3B activos) | no disponible | safetensors FP16 | no disponible | no disponible en la información |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la información proporcionada no incluye benchmarks ni referencias a modelos comparables.

## Limitaciones y advertencias

- La cuantización a 4 bits en el 91.838% de los pesos lógicos puede degradar la calidad en tareas sensibles a la precisión numérica, como matemáticas complejas o generación de código de alta exigencia; no se aportan evaluaciones que cuantifiquen esta pérdida.
- El checkpoint está en formato MLX, por lo que no es directamente utilizable en GPUs NVIDIA, AMD ni en frameworks como vLLM o TGI sin conversión previa.
- La licencia no está indicada en la información disponible; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base Qwen3.6-35B-A3B y los términos de la cuantización.
- No se especifican los idiomas soportados ni la longitud de contexto, datos críticos para planificar aplicaciones multilingües o de contexto largo.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-15; se trata de una publicación reciente sin validación comunitaria.
- Riesgo de alucinación: no se dispone de información específica sobre el comportamiento del modelo base ni sobre el impacto de la cuantización en la fidelidad factual.
- La cabeza MTP y el componente de visión añaden complejidad al despliegue; es necesario confirmar que la versión de MLX y oMLX utilizadas soportan estos componentes.

## Enlaces

- Hugging Face: https://huggingface.co/lth0ms0n/Qwen3.6-35B-A3B-oQ4e-mtp-fp16
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
