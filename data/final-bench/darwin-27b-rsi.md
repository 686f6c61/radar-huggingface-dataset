# FINAL-Bench/Darwin-27B-RSI

## Resumen

Darwin-27B-RSI es un modelo de lenguaje denso de 27.000 millones de parámetros desarrollado por FINAL-Bench, derivado de Darwin-27B-Opus mediante un proceso de mejora recursiva autónoma (Recursive Self-Improvement, RSI). La propuesta central es que el modelo mejoró aprendiendo exclusivamente de sus propias soluciones, sin trazas de razonamiento ni respuestas escritas por humanos, con verificación automática de corrección por consenso entre muestras y ejecución de código. Se distribuye con licencia Apache 2.0 y pesos en safetensors para la librería transformers.

La arquitectura subyacente corresponde a la familia Qwen3.5 en configuración densa, con modo de razonamiento explícito (etiquetas think) y una ventana de contexto que la model card no detalla. El modelo está orientado a razonamiento científico de nivel de posgrado, con resultados reportados en GPQA Diamond y SuperGPQA, y se posiciona como motor de razonamiento del sistema Darwin-27B-JEV sobre el Decision Index.

Su relevancia actual radica en la demostración empírica de que un bucle de auto-mejora a nivel de pesos puede producir ganancias medibles y estadísticamente significativas en benchmarks de razonamiento, un enfoque distinto del RSI a nivel de harness (mejora de prompts y herramientas alrededor de un modelo fijo). El procedimiento de entrenamiento no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3.5 (qwen3_5_text), modo thinking |
| Parametros totales | 26.895.998.464 (≈27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27B parámetros, construido sobre la familia Qwen3.5, con soporte de modo de razonamiento (etiquetas think) y cadena de pensamiento. Los pesos se publican en BF16 y el repositorio ocupa 53,8 GB. No se especifican en la información disponible detalles sobre número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención alternativos.

El entrenamiento consistió en un proceso de RSI a nivel de modelo: el modelo parte de Darwin-27B-Opus, genera sus propias soluciones a problemas, verifica su corrección de forma automática (acuerdo entre sus propias muestras y ejecución de código) y aprende de ese material. La model card declara explícitamente cero soluciones o trazas de razonamiento escritas por humanos, y una comprobación de contaminación según la cual los problemas de entrenamiento comparten 0 ítems con los conjuntos de evaluación reportados. El procedimiento de entrenamiento no se libera. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés, coreano y otros idiomas (multilingüe).
- Razonamiento científico de nivel de posgrado, con modo de pensamiento explícito y cadena de razonamiento.
- Razonamiento matemático, evaluado en GSM8K dentro del sistema JEV.
- Razonamiento de conocimiento amplio, evaluado en MMLU-Pro dentro del sistema JEV.
- Toma de decisiones tipadas (typed decisions) y uso como motor de razonamiento del Decision Index.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento científico asistido: el modelo puede resolver preguntas de nivel de posgrado en física, química y biología, con ganancias medidas de +5,24 puntos en GPQA Diamond respecto a su modelo padre, lo que lo hace adecuado para herramientas de apoyo a investigadores en revisión de hipótesis y verificación conceptual.
- Evaluación de decisiones en pipelines de IA: al funcionar como motor de razonamiento del Decision Index, puede integrarse en sistemas que necesitan puntuar o clasificar decisiones tipadas con un índice de calidad medible.
- Tutoría técnica avanzada: su modo de pensamiento permite desglosar problemas complejos paso a paso, útil en plataformas de formación para estudiantes de máster y doctorado.
- Generación de soluciones verificables: el modelo fue entrenado con verificación automática por ejecución de código, por lo que encaja en flujos donde la respuesta se valida con tests automáticos antes de aceptarse.
- Asistencia multilingüe inglés-coreano: para organizaciones con documentación o atención en ambos idiomas, el modelo cubre conversación multi-turno en las dos lenguas declaradas.
- Investigación sobre auto-mejora: sirve como referencia reproducible para estudiar RSI a nivel de pesos, comparando su rendimiento contra Darwin-27B-Opus bajo un protocolo idéntico.
- Despliegue en infraestructura propia: con licencia Apache 2.0 y pesos abiertos, puede alojarse en clústeres internos para cargas de razonamiento sin dependencia de API externa.

## Benchmarks y rendimiento

| Benchmark | Darwin-27B-Opus | Darwin-27B-RSI | Delta |
|---|---|---|---|
| GPQA Diamond (1 muestra) | 72,85 | 78,09 | +5,24 |
| GPQA Diamond (majority@16) | 79,80 | 83,59 | +3,79 |
| SuperGPQA (1 muestra) | No disponible | No disponible | +4,03 |
| GPQA Diamond como motor JEV (skill) | 0,31 | 0,71 | +0,40 |
| GSM8K como motor JEV (skill) | 0,61 | 0,97 | +0,36 |
| MMLU-Pro como motor JEV (skill) | 0,60 | 0,82 | +0,22 |
| Decision Index (Darwin-27B-JEV) | No disponible | ≈61,1 | No disponible |

Las cifras de GPQA y SuperGPQA se midieron con protocolo idéntico para ambos modelos (muestra única, mismos parámetros de muestreo y presupuesto de tokens). La model card indica que todas las ganancias son estadísticamente significativas en pruebas pareadas. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks fuera de los indicados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU de 24-48 GB con tensor parallelism.
- En GPU de consumo: no cabe en BF16 en una sola RTX 4090 (24 GB); requeriría cuantización a 4-8 bits (no publicada por el autor) o reparto entre varias GPU.
- Opciones de despliegue: transformers de forma nativa; vLLM, TGI y llama.cpp no están confirmados en la información disponible, aunque el formato safetensors es compatible con los servidores de inferencia habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-27B-RSI | ≈27B denso | No disponible | 78,09 (1 muestra) | Apache 2.0 | Pesos abiertos en HF |
| Darwin-27B-Opus | ≈27B denso | No disponible | 72,85 (1 muestra) | No disponible en la información | Pesos abiertos en HF |
| Darwin-31B-Opus | ≈31B | No disponible | No disponible | No disponible en la información | Pesos abiertos en HF |
| Darwin-9B-Opus | ≈9B | No disponible | No disponible | No disponible en la información | Pesos abiertos en HF |

La comparación con modelos de otros fabricantes (por ejemplo, Qwen3.5 base u otros modelos de razonamiento de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El procedimiento de entrenamiento no se publica, lo que impide auditar el bucle de RSI y reproducir las ganancias declaradas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en razonamiento científico donde el modelo puede producir cadenas plausibles pero incorrectas.
- La verificación automática del entrenamiento se basa en consenso entre muestras propias y ejecución de código; errores sistemáticos del modelo podrían haberse reforzado en lugar de corregirse.
- Idiomas limitados: inglés, coreano y multilingüe genérico; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con documentos largos.
- No hay datos publicados sobre sesgos demográficos, tóxicos o de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción corre por cuenta del integrador.
- Los benchmarks reportados son escasos (GPQA, SuperGPQA y métricas internas del sistema JEV); no hay evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI
- Modelo padre: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Organización FINAL-Bench: https://huggingface.co/FINAL-Bench
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Dataset del Decision Index: https://huggingface.co/datasets/FINAL-Bench/Darwin-27B-JEV-decision-index
- Build POCKET de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- RRSI de Google Research (referencia externa citada): https://github.com/google-research/rrsi
- Sitio del autor: https://vidraft.net
