# mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA

## Resumen

Qwen3-ASR-0.6B-SG-Finance-LoRA es un adaptador LoRA de reconocimiento automático del habla (ASR) desarrollado por el usuario mundasuto sobre el modelo base Qwen/Qwen3-ASR-0.6B-hf (600 millones de parámetros, licencia Apache-2.0). Está especializado en conversaciones de banca, gestión de patrimonios y reuniones de oficina en Singapur, donde se mezcla inglés singapurense (Singlish) con jerga financiera local y acentos de expatriados.

El problema que resuelve es doble: los modelos ASR genéricos fallan al transcribir jerga financiera local y términos como SORA, CPF, SGX, CICT o MPACT, mientras que los modelos públicos de Singlish rompen los tickers bursátiles deletreándolos letra a letra y degradan el rendimiento con acentos no singapurenses. Este adaptador congela las capas de percepción auditiva del modelo base para preservar la robustez frente a acentos internacionales y entrena únicamente el puente sonido-texto con un LoRA de rango 16.

Es relevante ahora porque demuestra que un adaptador de aproximadamente 40 MB, entrenado en 35,5 minutos con una única RTX 3090, puede superar a Whisper large-v3-turbo en tareas ASR financieras específicas manteniendo licencia Apache-2.0 y un coste de inferencia bajo (menos de 2,4 GB de VRAM y 21-23x tiempo real tras fusionar los pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-ASR (arquitectura no detallada en la información disponible) con adaptador LoRA (r=16, alpha=32) sobre las capas de puente sonido-texto y capas de texto; capas de audio congeladas |
| Parametros totales | 600M (modelo base) + adaptador LoRA de aproximadamente 40 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en los ejemplos de uso) |
| Idiomas soportados | en (inglés, con especialización en Singlish y acentos internacionales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B-hf, un modelo ASR de 600 millones de parámetros. El adaptador LoRA congela al 100% el tower de audio (model.audio_tower), es decir, las capas que procesan la señal sonora, y entrena únicamente el puente sonido-texto y las capas de texto con rango r=16 y alpha=32. Esta decisión de diseño busca preservar la capacidad del modelo base para reconocer acentos internacionales mientras se especializa la módulo de transcripción en vocabulario financiero de Singapur.

El conjunto de entrenamiento consta de 4.640 clips de audio, verificados sin solapamiento con los conjuntos de test: 4.000 clips de finanzas y banca de Singapur (IMDA National Speech Corpus Parts 5 y 6), 400 clips de llamadas de resultados financieros en inglés internacional y 240 ejemplos cortos de términos financieros pronunciados por voces internacionales reservadas. Durante el entrenamiento se aplicó una técnica de práctica con lista de palabras: se proporcionaba aleatoriamente al modelo una lista que mezclaba términos realmente pronunciados con señuelos no pronunciados, enseñándole a deletrear tickers con precisión sin alucinar palabras ausentes. El entrenamiento se realizó en 35,5 minutos con una NVIDIA GeForce RTX 3090, con un pico de memoria de 12,01 GB y mejor checkpoint en el paso 580. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto (ASR) en inglés con especialización en Singlish y acentos de expatriados (británico, indio, australiano, americano, europeo).
- Reconocimiento preciso de terminología financiera de Singapur: SORA, SIBOR, CICT, MPACT, MLT, FCT, STI, SGX, MAS, MAS Notice 626, FAA-N16, SFA, ABS Code, DPU, REIT, S-REIT, SGD, bps, YoY, QoQ, NAV, AUM, CPF, SRS, T-bill.
- Soporte de lista de palabras (word list) opcional para guiar la ortografía de términos financieros durante la inferencia.
- Manejo de conversaciones espontáneas de banca y gestión de patrimonios con ruido de oficina.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de llamadas de atención al cliente en banca: el modelo transcribe conversaciones espontáneas de finanzas en Singapur (evaluado sobre 2,69 horas de audio real de IMDA NSC) con una tasa de error del 15,36% con lista de palabras, capturando jerga y abreviaturas locales que los modelos genéricos fallan.
- Generación de notas de reuniones financieras: con un 92,47% de términos financieros capturados sobre 372 menciones de 25 términos, es adecuado para transcribir notas de voz de oficina con ruido y terminología como REIT, DPU o S-REIT.
- Análisis de llamadas de resultados corporativas con acentos internacionales: el tower de audio congelado mantiene una tasa de error del 11,73% en el conjunto de expat English (Earnings22), permitiendo transcribir earnings calls con participantes de distintos países.
- Digitalización de archivos de voz de gestión de patrimonios: los términos como AUM, NAV, YoY y QoQ se capturan de forma fiable (84,68% sin lista, 92,47% con lista), lo que facilita la extracción posterior de métricas financieras.
- Integración en pipelines de transcripción en tiempo casi real: tras fusionar el adaptador con merge_and_unload(), el modelo procesa 1 minuto de audio en menos de 3 segundos (~21-23x tiempo real) usando menos de 2,4 GB de VRAM, apto para despliegue en una sola GPU consumer.
- Cumplimiento normativo y auditoría de comunicaciones: la captura precisa de referencias regulatorias (MAS Notice 626, FAA-N16, ABS Code) permite indexar y auditar conversaciones con clientes sin perder citas normativas.
- Sistemas de subtitulado interno para equipos mixtos en Singapur: combina el reconocimiento de Singlish con la robustez ante acentos de expatriados, reduciendo la necesidad de modelos separados por acento.

## Benchmarks y rendimiento

Resultados sobre el conjunto sg-finance-asr-bench (Three test sets sin solapamiento con entrenamiento: 400 clips de SG Banking Calls, 120 clips de SG Finance Notes con 372 menciones de términos, 100 clips de Expat English Check):

| Modelo y configuracion | Tamano y licencia | SG Banking Calls Error Rate (%) | SG Finance Notes Error Rate (%) | Terminos financieros capturados (%) | Expat English Error Rate (%) | Velocidad (x tiempo real) | VRAM (GB) |
|---|---|---|---|---|---|---|---|
| openai/whisper-large-v3-turbo (out-of-the-box) | 0.8B (MIT) | 21.59 | 10.52 | 80.11 (298/372) | 11.79 | 88.4x | 1.55 |
| openai/whisper-large-v3-turbo + Word List | 0.8B (MIT) | 23.86 | 8.76 | 88.44 (329/372) | 11.14 | 85.4x | 1.56 |
| mjwong/whisper-large-v3-turbo-singlish | 0.8B (MIT) | 20.96 | 61.38 | 23.66 (88/372) | 15.82 | 26.7x | 1.55 |
| mjwong/whisper-large-v3-turbo-singlish + Word List | 0.8B (MIT) | 19.84 | 16.34 | 86.29 (321/372) | 13.08 | 24.4x | 1.56 |
| Qwen/Qwen3-ASR-0.6B (out-of-the-box) | 0.6B (Apache-2.0) | 15.73 | 14.29 | 76.08 (283/372) | 11.25 | 22.9x | 1.68 |
| Qwen/Qwen3-ASR-0.6B + Word List | 0.6B (Apache-2.0) | 16.26 | 9.17 | 86.56 (322/372) | 12.16 | 22.7x | 1.68 |
| Qwen3-ASR-0.6B-SG-Finance-LoRA (sin lista) | 0.6B (Apache-2.0) | 15.77 | 9.76 | 84.68 (315/372) | 11.03 | 11.1x* | 2.48 |
| Qwen3-ASR-0.6B-SG-Finance-LoRA + Word List (completo) | 0.6B (Apache-2.0) | 15.36 | 7.94 | 92.47 (344/372) | 11.73 | 10.8x* | 2.48 |

*La velocidad de las filas con el adaptador se midió antes de fusionar los pesos; tras merge_and_unload() el modelo alcanza aproximadamente 21-23x tiempo real con menos de 2,4 GB de VRAM.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,48 GB durante el uso del adaptador sin fusionar; menos de 2,4 GB tras merge_and_unload(), según la model card.
- GPU recomendadas: el entrenamiento se realizó con una NVIDIA GeForce RTX 3090 (12,01 GB de pico de memoria). La inferencia cabe en cualquier GPU consumer con al menos 3 GB de VRAM (por ejemplo, RTX 3060, RTX 4090 o superiores); no se especifican modelos concretos adicionales.
- Cabe en GPU consumer: sí, con menos de 2,4 GB de VRAM en inferencia.
- Opciones de despliegue: transformers + peft (según el quickstart de la model card). No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 21-23x tiempo real tras fusionar los pesos, transcribiendo 1 minuto de audio en menos de 3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | SG Banking Calls Error Rate (%) | Terminos financieros capturados (%) | Expat English Error Rate (%) | Velocidad (x tiempo real) |
|---|---|---|---|---|---|---|
| openai/whisper-large-v3-turbo + Word List | 0.8B | MIT | 23.86 | 88.44 | 11.14 | 85.4x |
| mjwong/whisper-large-v3-turbo-singlish + Word List | 0.8B | MIT | 19.84 | 86.29 | 13.08 | 24.4x |
| Qwen/Qwen3-ASR-0.6B + Word List | 0.6B | Apache-2.0 | 16.26 | 86.56 | 12.16 | 22.7x |
| Qwen3-ASR-0.6B-SG-Finance-LoRA + Word List | 0.6B | Apache-2.0 | 15.36 | 92.47 | 11.73 | 21-23x* |

*Tras merge_and_unload().

La longitud de contexto no está disponible para ninguno de los modelos comparados en la información proporcionada. El adaptador lidera en tasa de error sobre llamadas bancarias de Singapur y en captura de términos financieros, con un rendimiento en inglés internacional comparable al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se centra en banca y gestión de patrimonios de Singapur, por lo que el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación: el modelo puede generar palabras o términos no pronunciados si se le proporciona una lista de palabras con señuelos; el entrenamiento con listas mixtas mitiga parcialmente este riesgo, pero no lo elimina.
- Limitaciones de contexto o idioma: solo se declara soporte de inglés; no hay datos sobre longitud de contexto máxima ni rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento (IMDA NSC) antes de su despliegue productivo.
- Caveats de producción: los benchmarks utilizan 400, 120 y 100 clips, un volumen relativamente pequeño; la velocidad reportada sin fusionar (11,1x y 10,8x) es inferior a la del modelo base hasta aplicar merge_and_unload(). No se documentan pruebas bajo carga concurrente ni cuantización de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
