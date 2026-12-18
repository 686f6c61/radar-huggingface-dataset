# jerryjiang-hit/AES-1.5B

## Resumen

AES-1.5B es un ajuste fino (finetune) del modelo DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por jerryjiang-hit y presentado en el articulo "Adaptive Entropy-Sparing for Efficient Reasoning" (NeurIPS 2026). Su proposito es reducir la longitud de las cadenas de razonamiento generadas por el modelo base sin sacrificar precision, mediante una tecnica de aprendizaje por refuerzo que preserva la entropia adaptativamente durante el razonamiento.

El modelo parte de una arquitectura Qwen2 de 1.777 millones de parametros (1.5B nominales) y se distribuye en formato safetensors bajo la libreria transformers. Es relevante porque aborda uno de los principales cuellos de botella de los modelos de razonamiento: el coste computacional y la latencia derivados de cadenas de pensamiento muy largas. Segun los resultados del articulo, AES-1.5B reduce el numero de tokens generados entre un 38% y un 52% respecto a su modelo base en distintos benchmarks de matematicas y razonamiento, con mejoras de precision de entre 1 y 5 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (1.5B nominales) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AES-1.5B se construye como un ajuste fino del checkpoint DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un modelo Qwen2 denso destilado a partir de DeepSeek-R1. El entrenamiento de AES emplea aprendizaje por refuerzo (reinforcement learning) con una tecnica denominada "Adaptive Entropy-Sparing", orientada a controlar la entropia durante la generacion de cadenas de razonamiento para evitar derivas excesivamente largas y redundantes.

El objetivo del metodo es mantener la capacidad de razonamiento del modelo base mientras se reduce de forma sustancial la longitud media de las respuestas generadas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento extensas.
- Resolucion de problemas matematicos de competicion (GSM8K, MATH-500, AMC, AIME, OlympiadBench).
- Razonamiento cientifico y de dominio general (GPQA, LSAT).
- Uso de etiquetas think para estructurar el razonamiento interno, segun el ejemplo de la model card.
- Generacion de codigo y matematicas: no se detalla explicitamente, pero el modelo base y los benchmarks evaluados se centran en matematicas y razonamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede generar soluciones paso a paso a problemas de algebra, combinatoria y teoria de numeros, con cadenas de razonamiento mas cortas que su base, lo que reduce coste y latencia en tutoria automatizada.
- Evaluacion de modelos de razonamiento en investigacion: sirve como checkpoint de referencia para estudiar el efecto de tecnicas de ahorro de entropia sobre la longitud y precision del razonamiento.
- Generacion de codigo asistida con verificacion: en pipelines donde el modelo razona antes de emitir codigo, la reduccion de tokens acelera la respuesta sin perder precision en tareas de logica.
- Agentes de razonamiento en produccion con presupuesto de tokens limitado: al generar cadenas mas cortas, encaja mejor en entornos con restricciones de latencia o coste por token.
- Clasificacion y respuesta a preguntas de dominio cientifico (GPQA): util en asistentes de investigacion que requieren justificacion razonada.
- Benchmarking interno de tecnicas de RL: permite comparar directamente contra el modelo base DeepSeek-R1-Distill-Qwen-1.5B bajo el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en el articulo (precision en porcentaje y longitud media en tokens generados por respuesta):

| Benchmark | Precision base | Precision AES | Tokens base | Tokens AES |
|---|---:|---:|---:|---:|
| GSM8K | 82.1% | 87.4% | 1.813 | 1.121 |
| MATH-500 | 83.5% | 85.7% | 5.736 | 2.643 |
| AMC | 49.3% | 51.6% | 6.820 | 3.274 |
| OlympiadBench | 44.8% | 49.9% | 11.497 | 5.156 |
| AIME 2024 | 27.9% | 31.5% | 16.645 | 7.401 |
| AIME 2025 | 23.1% | 24.1% | 16.623 | 7.933 |
| LSAT | 22.8% | 25.9% | 14.549 | 7.047 |
| GPQA | 34.1% | 38.0% | 10.090 | 5.194 |

En todos los benchmarks, AES-1.5B mejora la precision respecto a su modelo base y reduce la longitud media de las respuestas entre un 38% y un 52%.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3.6 GB para pesos mas overhead de activaciones y cache KV (el tamano del repo es de 3.6 GB).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB; en 4 bits, alrededor de 1 GB (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090 son suficientes; en entornos de servidor, A100, H100 o L40S.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), text-generation-inference (etiqueta en el Hub), y potencialmente vLLM, llama.cpp u Ollama si se dispone de pesos convertidos (no confirmado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media en benchmarks del articulo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AES-1.5B | 1.777B | No disponible | Mejor que base en los 8 benchmarks | No disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B nominales | No disponible | Base de referencia (inferior en los 8 benchmarks) | No disponible | Hugging Face |
| Qwen2-1.5B | 1.5B nominales | No disponible | No evaluado en el articulo | No disponible | Hugging Face |

La comparativa directa mas solida es contra el modelo base DeepSeek-R1-Distill-Qwen-1.5B, ya que el articulo reporta ambos bajo el mismo protocolo. No se dispone de datos comparativos frente a otros modelos de 1.5B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar la model card o contactar con el autor antes de usarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado.
- Longitud de contexto no disponible: no se conoce la ventana maxima de contexto del modelo.
- Riesgo de alucinacion: como todo modelo de razonamiento destilado, puede generar justificaciones plausibles pero incorrectas, especialmente en dominios fuera de matematicas.
- Las precisiones en benchmarks dificiles como AIME 2024/2025 (24-31%) y LSAT (25.9%) siguen siendo bajas en terminos absolutos, por lo que no es adecuado para tareas de alta exigencia sin verificacion humana.
- El modelo esta orientado a razonamiento y matematicas; su rendimiento en tareas de codigo, dialogo abierto o agentes no esta documentado.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica que es un checkpoint de investigacion poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jerryjiang-hit/AES-1.5B
- Articulo en Hugging Face Papers: https://huggingface.co/papers/2611.11901
- ArXiv: https://arxiv.org/abs/2611.11901
- Codigo: https://github.com/MobiusDai/AES
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
