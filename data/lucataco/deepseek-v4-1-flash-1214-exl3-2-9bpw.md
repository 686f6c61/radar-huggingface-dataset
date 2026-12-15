# lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw es una cuantización EXL3 de 2,9 bits por peso del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario lucataco. El objetivo es reducir el peso del modelo hasta unos 196 GiB (210,6 GB en 41 shards) para poder servirlo en dos NVIDIA DGX Spark (GB10) con paralelismo tensorial mediante el motor TensorFold, una configuración de hardware de consumo/accesible frente a los despliegues multi-GPU de datacenter que exigiría el modelo sin cuantizar.

La ficha corresponde a un artefacto de cuantización, no a un modelo entrenado desde cero: todos los valores de los pesos provienen de la revisión `1589ebaa` del modelo base y solo se reutilizan los nombres, dtypes y formas de tensor del pack de 1017 de Mia-AiLab. La cuantización se realizó con ExLlamaV3 1.7.4 (codebook mul1, escalas de salida siempre activas, cabeza en 6 bits, MTP en 4 bits y visión sin cuantizar) y se calibró con 250 filas de 2.048 tokens.

Es relevante porque demuestra que un modelo de más de 105.000 millones de parámetros puede ejecutarse con calidad prácticamente idéntica a la API oficial (MMLU 85,5 % con thinking off y 91,5 % con thinking on; GSM8K 97 % y 98 %) sobre dos equipos DGX Spark, con velocidades de decodificación de 61 a 149 tok/s en un solo stream y prefill de ~2.150 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base deepseek_v41; la model card no detalla la arquitectura interna) |
| Parametros totales | 105.247.867.090 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un prompt de 128K tokens en las pruebas de velocidad, sin especificar el máximo soportado) |
| Tipos de cuantizacion | EXL3 2,9 bpw (codebook mul1, escalas de salida siempre activas, cabeza en 6 bits, MTP en 4 bits, visión sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT (igual que el modelo base) |
| Formato de pesos | safetensors (41 shards, 210.580.703.416 bytes, 192.495 tensores), librería exllamav3 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 ni sus datos de entrenamiento. Lo que sí se detalla es el proceso de cuantización: se parte de los pesos de la revisión `1589ebaa` del modelo base y se aplica ExLlamaV3 1.7.4 con un codebook mul1, escalas de salida siempre activas, cabeza de 6 bits, MTP de 4 bits y la torre de visión sin cuantizar. Los anchos de bits por tensor son los mismos que los del pack 1017 EAQ v1 de Mia-AiLab, que es el layout que espera el cargador TP2 de TensorFold.

La calibración usó el conjunto por defecto de ExLlamaV3: 250 filas de 2.048 tokens. No se incluyen las tablas n-gram de Engram, que deben leerse sin cuantizar desde los shards 47 y 48 del modelo base en la revisión `1589ebaa`. La conversión se ejecutó en Hugging Face Jobs con 4 × RTX PRO 6000 en unas 3 horas, con un coste de 36,62 dólares (incluyendo un piloto). La revisión `9aef1ff6` contiene los pesos validados; las revisiones posteriores solo modifican la model card.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable y desactivable (la model card reporta resultados separados para ambos).
- Razonamiento matemático: GSM8K con 97 % (thinking off) y 98 % (thinking on).
- Conocimiento general: MMLU con 85,5 % (thinking off) y 91,5 % (thinking on).
- Capacidad multimodal de visión: la torre de visión se mantiene sin cuantizar en el pack.
- Soporte de MTP (multi-token prediction) cuantizado a 4 bits.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo de 105B en dos DGX Spark: el pack de 196 GiB cabe en la memoria combinada de dos GB10 con TP2 y el motor TensorFold, lo que permite ejecutar un modelo de escala datacenter sin alquilar GPUs en la nube.
- Evaluación comparativa de cuantizaciones: el pack reproduce los resultados de la API de DeepSeek y de DeepInfra FP8 (MMLU 85,5 % en thinking off; GSM8K 97-98 %), por lo que sirve como referencia para validar pipelines de cuantización EXL3 frente a FP8.
- Generación de código y prosa con baja latencia: la decodificación alcanza 105 tok/s en código, 61 tok/s en prosa y 149 tok/s en salida estructurada en un solo stream, adecuado para asistentes interactivos con respuestas estructuradas.
- Procesamiento de prompts largos: el prefill se mantiene en ~2.150-2.200 tok/s entre 8K y 128K tokens, y la decodificación tras un prompt de 128K sigue a 86 tok/s, lo que permite resumir o analizar documentos extensos.
- Servicio multiusuario moderado: con 4 streams concurrentes el rendimiento agregado es de 132 tok/s, suficiente para un equipo pequeño o un entorno de desarrollo compartido.
- Investigación en inferencia con paralelismo tensorial: el pack está construido específicamente para el cargador TP2 de TensorFold, por lo que es un caso de estudio para probar TP sobre hardware GB10.
- Evaluación de modelos con modo thinking: la disponibilidad de resultados con thinking on y off permite comparar el coste/beneficio del razonamiento extendido en tareas de matemáticas y conocimiento.

## Benchmarks y rendimiento

Resultados de calidad (subconjuntos MMLU n=200 y GSM8K n=100, greedy, servidos en 2 × DGX Spark frente a la API de DeepSeek y DeepInfra FP8):

| Test | Local (EXL3 2,9 bpw) | DeepSeek API | DeepInfra (FP8) |
|---|---:|---:|---:|
| MMLU, thinking off (n=200) | 85,5 % | 85,5 % | 85,5 % |
| MMLU, thinking on | 91,5 % | 93,5 % | 93,0 % |
| GSM8K, thinking off (n=100) | 97,0 % | 96,0 % | 96,0 % |
| GSM8K, thinking on | 98,0 % | 98,0 % | 98,0 % |
| Misma respuesta que DeepSeek | 96,5-100 % | — | 97-100 % |

Todas las diferencias frente a la API de DeepSeek están dentro del ruido (McNemar exacto pareado, p ≥ 0,22).

Rendimiento (2 × GB10, TP2, motor nativo):

| Métrica | Valor |
|---|---|
| Decode, 1 stream (código / prosa / estructurado) | 105 / 61 / 149 tok/s |
| Decode, 4 streams, agregado | 132 tok/s |
| Decode tras prompt de 128K tokens | 86 tok/s |
| Prefill 8K / 32K / 128K | ~2.150 / ~2.200 / ~2.140 tok/s |

## Requisitos de hardware

- VRAM estimada: ~196 GiB de pesos (210,6 GB en 41 shards) más overhead de contexto y KV cache; el despliegue validado usa 2 × NVIDIA DGX Spark (GB10) con paralelismo tensorial.
- GPU recomendadas: 2 × DGX Spark (GB10) para el motor TensorFold TP2; la conversión se hizo con 4 × RTX PRO 6000.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere al menos dos GB10 o GPUs de datacenter con memoria agregada suficiente.
- Opciones de despliegue: motor TensorFold (https://github.com/bertholomus/TensorFold) con el repositorio de servicio lucataco/DeepSeek-V4.1-Flash-1214-2x-DGX-Spark; librería exllamav3. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: ver tabla de rendimiento (105/61/149 tok/s en un stream; 132 tok/s agregado con 4 streams; prefill ~2.150 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw (este) | 105.247.867.090 | no disponible | EXL3 2,9 bpw, safetensors | MIT | Hugging Face (lucataco) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos completos | MIT | Hugging Face |
| Pack 1017 EAQ v1 2,9 bpw de Mia-AiLab | no disponible | no disponible | EAQ v1 2,9 bpw | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 en DeepInfra (FP8) | no disponible | no disponible | FP8 | no disponible | API DeepInfra |

No se dispone de datos de parámetros, contexto ni licencia de las alternativas más allá de lo indicado; la comparación de calidad se limita a los resultados de MMLU y GSM8K de la tabla de benchmarks.

## Limitaciones y advertencias

- Es una cuantización de 2,9 bpw: no se midió perplejidad ni KL frente al modelo sin cuantizar; la calidad se evaluó solo de extremo a extremo con subconjuntos pequeños (MMLU n=200, GSM8K n=100).
- No es el método EAQ de Mia-AiLab: usa los anchos de bits de su pack 1017 con cuantización estándar de ExLlamaV3 sobre 1214; el overlay de claves 1017 no aplica.
- No incluye las tablas n-gram de Engram: hay que leerlas sin cuantizar desde los shards 47 y 48 del modelo base en la revisión `1589ebaa`, lo que añade una dependencia externa al despliegue.
- Requiere el motor TensorFold y el cargador TP2; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El rendimiento reportado es específico de 2 × DGX Spark con TP2; no hay datos para otras configuraciones de hardware.
- La model card no documenta sesgos, idiomas soportados, tool calling ni límites de contexto; estos aspectos deben verificarse en la documentación del modelo base.
- Licencia MIT, igual que el modelo base; no se indican restricciones adicionales de uso comercial en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor TensorFold: https://github.com/bertholomus/TensorFold
- Repositorio de servicio (2 × DGX Spark): https://github.com/lucataco/DeepSeek-V4.1-Flash-1214-2x-DGX-Spark
- Resultados de calidad: https://github.com/lucataco/DeepSeek-V4.1-Flash-1214-2x-DGX-Spark/blob/main/results/RESULTS.md#quality
- Documentación de conversión: https://github.com/lucataco/DeepSeek-V4.1-Flash-1214-2x-DGX-Spark/blob/main/docs/CONVERSION.md
