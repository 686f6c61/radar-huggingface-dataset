# aisingapore/Nemotron-SEA-LION-v5-E4B-SpecDecoder

## Resumen

Nemotron-SEA-LION-v5-E4B-SpecDecoder es un modelo borrador (*draft model*) para decodificación especulativa, desarrollado por AI Products Pillar de AI Singapore con financiación del National Research Foundation Singapore. No es un modelo generativo autónomo: propone bloques de tokens que el modelo objetivo aisingapore/Nemotron-SEA-LION-v5-E4B verifica, de modo que solo funciona emparejado con él. Su función es acelerar la inferencia del modelo objetivo sin alterar la distribución de salida final.

El borrador combina un modelo ligero de difusión por bloques (DFlash), que propone un bloque completo de tokens en un único paso forward paralelo, con un refinador causal XPress que restaura las dependencias entre los tokens del bloque antes de la verificación por parte del modelo objetivo. El resultado es un incremento notable de throughput y de longitud de aceptación en las nueve lenguas del Sudeste Asiático que cubre la familia SEA-LION v5, además de en tareas de razonamiento, matemáticas y código.

Con 513.150.208 parámetros y un repositorio de 1,0 GB en safetensors, es un componente de infraestructura más que un modelo de propósito general. Su relevancia actual radica en que permite servir el modelo objetivo con aceleración específica para lenguas de bajos recursos (birmano, filipino, tamil, tailandés, vietnamita), donde los borradores genéricos rinden peor, manteniendo licencia MIT y compatibilidad con un fork de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa: difusión por bloques DFlash con refinador causal XPress (backbone warm-started desde NVIDIA-Nemotron-3.5-Bolt-E4B) |
| Parametros totales | 513.150.208 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repositorio safetensors) |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un borrador híbrido para decodificación especulativa. El backbone DFlash es un modelo de difusión por bloques que genera un bloque entero de tokens candidatos en un solo paso forward paralelo, en lugar de autoregresivamente token a token. Sobre esa propuesta se aplica un refinador causal XPress que reintroduce las dependencias secuenciales dentro del bloque, de modo que los tokens propuestos sean coherentes antes de que el modelo objetivo los verifique. Según la model card, el backbone DFlash se inicializó (*warm start*) desde nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-DFlash-NVFP4 y se extendió con las convoluciones de DFlash2 de Inco-AI y una cabeza XPress, siguiendo la arquitectura descrita por Wang et al. (arXiv:2608.02438).

Los datos de entrenamiento provienen de aisingapore/SEA-Instruct-2602, nvidia/Nemotron-SFT-Math-v4 y nvidia/Nemotron-SFT-Competitive-Programming-v2, lo que explica su buen rendimiento relativo en gsm8k, math500, humaneval y mbpp además de en las lenguas del Sudeste Asiático. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica principal es la propuesta paralela por bloques con refinado causal, que eleva la longitud de aceptación hasta 7,010 tokens en gsm8k frente a 5,136 del borrador DFlash genérico de NVIDIA.

## Capacidades

- No genera texto de forma autónoma: exclusivamente propone tokens candidatos que el modelo objetivo Nemotron-SEA-LION-v5-E4B verifica. La calidad final del texto es la del modelo objetivo.
- Aceleración de decodificación especulativa con hasta 15 tokens especulativos por paso (`num_speculative_tokens: 15`).
- Cobertura multilingüe específica para nueve idiomas: inglés, chino, birmano, indonesio, filipino, malayo, tamil, tailandés y vietnamita.
- Rendimiento diferencial en tareas de razonamiento matemático (gsm8k, math500) y generación de código (humaneval, mbpp), derivado de los datasets Nemotron de matemáticas y programación competitiva.
- Compatible con el servidor OpenAI-compatible del fork de vLLM indicado, incluyendo parsers de razonamiento y de tool calling del modelo objetivo (`--reasoning-parser gemma4`, `--tool-call-parser gemma4`).
- Soporte de modo *thinking* heredado del modelo objetivo (la evaluación se realizó con thinking habilitado).
- No soporta visión, audio ni otras modalidades: es un componente puramente textual de decodificación.

## Casos de uso

- Servicio de inferencia de alta concurrencia para lenguas del Sudeste Asiático: desplegar el modelo objetivo con este borrador en vLLM permite atender más peticiones por GPU en birmano, tamil, tailandés o filipino, donde el throughput medido sube de ~377-467 tok/s (borrador genérico) a 514-647 tok/s.
- Aceleración de pipelines de razonamiento matemático: en gsm8k el throughput pasa de 195,4 tok/s (sin decodificación especulativa) a 1014,5 tok/s, lo que reduce coste por consulta en asistentes educativos o de cálculo.
- Generación de código en producción: con 869,2 tok/s en humaneval y 774,1 tok/s en mbpp, es adecuado para autocompletado y generación de tests en IDE o pipelines de CI/CD que requieran baja latencia.
- Chat multi-turno regionalizado: al integrarse en un servidor OpenAI-compatible, puede servir asistentes conversacionales en malayo, indonesio o vietnamita con mayor throughput que el modelo objetivo sin borrador.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible (commit `0e5943d85d` del fork de vLLM) para medir longitud de aceptación por idioma y por tarea.
- Despliegue con tool calling y agentes: el servidor configurado con `--enable-auto-tool-choice` y el parser gemma4 permite usar el par objetivo+borrador en flujos agénticos sin cambiar el contrato de la API.
- Reducción de costes en batch de gran volumen: combinado con concurrencias de 8 a 64 sobre el modelo objetivo, el borrador amortiza el coste adicional de VRAM en cargas sostenidas.

## Benchmarks y rendimiento

Resultados de la model card a concurrencia 1, expresados como throughput (tokens/s) / longitud de aceptación. Temperatura 1.0, top_k 64, top_p 0.95, máximo 4096 tokens generados, thinking habilitado.

| Dataset | Baseline (sin borrador) | Con DFlash NVIDIA (7 tokens) | Con este SpecDecoder (15 tokens) |
|---|---|---|---|
| gsm8k | 195,4 | 879,4 / 5,136 | 1014,5 / 7,010 |
| math500 | 205,4 | 931,0 / 5,372 | 1054,9 / 7,171 |
| humaneval | 204,3 | 833,7 / 4,822 | 869,2 / 5,948 |
| mbpp | 205,4 | 771,4 / 4,454 | 774,1 / 5,269 |
| mt-bench | 205,0 | 602,4 / 3,494 | 575,4 / 3,939 |
| Birmano | 204,9 | 467,0 / 2,696 | 647,4 / 4,404 |
| Filipino | 204,9 | 428,5 / 2,493 | 573,7 / 3,915 |
| Indonesio | 205,1 | 474,1 / 2,740 | 524,4 / 3,602 |
| Malayo | 204,8 | 547,4 / 3,162 | 613,2 / 4,177 |
| Tamil | 204,8 | 377,3 / 2,179 | 514,0 / 3,498 |
| Tailandés | 205,3 | 431,9 / 2,498 | 517,8 / 3,527 |
| Vietnamita | 205,3 | 556,1 / 3,227 | 542,0 / 3,685 |

Throughput del modelo objetivo sin decodificación especulativa según concurrencia:

| Dataset | 1 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| gsm8k | 195,4 | 1423 | 2429,8 | 3825,9 | 5906,2 |
| math500 | 205,4 | 1428,2 | 2449,5 | 4096,5 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval como métrica de precisión, etc.) en la información disponible; las cifras anteriores son de velocidad y aceptación, no de exactitud.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,0 GB en BF16 (513 millones de parámetros). Se suma a la VRAM del modelo objetivo, que debe consultarse en su propia model card.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del borrador, cualquier GPU que ya sirva el modelo objetivo con margen de VRAM adicional de ~1 GB es suficiente; el cuello de botella es el modelo objetivo.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa ~1 GB, pero requiere el modelo objetivo simultáneamente, por lo que la viabilidad depende de este último.
- Despliegue: exclusivamente mediante el fork de vLLM indicado (rama `prod`, commit `0e5943d85d`), con `--speculative-config '{"method": "dflash", ...}'`, `--attention-backend flash_attn` y `--language-model-only`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el throughput medido a concurrencia 1 oscila entre 514,0 tok/s (tamil) y 1054,9 tok/s (math500).

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Throughput relativo (gsm8k) |
|---|---|---|---|---|---|
| aisingapore/Nemotron-SEA-LION-v5-E4B-SpecDecoder | 513 M | Borrador DFlash + XPress para SEA-LION v5 | no disponible | MIT | 1014,5 tok/s / aceptación 7,010 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-DFlash-NVFP4 | no disponible | Borrador DFlash genérico (7 tokens) | no disponible | no disponible | 879,4 tok/s / aceptación 5,136 |
| aisingapore/Nemotron-SEA-LION-v5-E4B (sin borrador) | no disponible | Modelo objetivo | no disponible | no disponible | 195,4 tok/s |

La comparativa se limita a los tres elementos presentes en la model card; no se dispone de datos de otros borradores de decodificación especulativa para lenguas del Sudeste Asiático.

## Limitaciones y advertencias

- No es usable de forma independiente: sin el modelo objetivo aisingapore/Nemotron-SEA-LION-v5-E4B no produce salida válida.
- La aceleración depende del prompt, del idioma y de la concurrencia; en mt-bench y vietnamita el throughput con este borrador es ligeramente inferior al del borrador DFlash de NVIDIA (575,4 frente a 602,4 tok/s en mt-bench; 542,0 frente a 556,1 en vietnamita), aunque la longitud de aceptación es mayor.
- Sesgos, alucinaciones y seguridad son los del modelo objetivo; deben consultarse en su model card. El borrador no añade filtros propios.
- Requiere un fork específico de vLLM; no hay garantía de compatibilidad con versiones upstream ni con otros motores de inferencia.
- Cobertura lingüística limitada a los nueve idiomas declarados; fuera de ellos no hay evaluación publicada.
- La licencia MIT permite uso comercial, pero el uso en producción debe cumplir también las condiciones del modelo objetivo y de los datasets de entrenamiento.
- No se documentan número de tokens de entrenamiento, composición exacta del dataset ni proceso de alineación, lo que dificulta auditar su comportamiento.
- El repositorio tiene 80 descargas y 0 likes en el momento de la consulta: es un artefacto reciente con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-SpecDecoder
- Modelo objetivo: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Colección SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Fork de vLLM (rama `prod`): https://github.com/nagarajankarthik/vllm/tree/prod
- Paper de referencia (Wang et al.): https://arxiv.org/abs/2608.02438
- Blog de DFlash2 (Inco-AI): https://inco.ai/blog/dflash2/
- Backbone de inicialización: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-DFlash-NVFP4
- Dataset SEA-Instruct-2602: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-SFT-Competitive-Programming-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Competitive-Programming-v2
- Licencia MIT: https://mit-license.org/
