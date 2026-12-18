# isseninc/issen-eot

## Resumen

ISSEN-EOT (End of Turn) es un modelo de deteccion de fin de turno para voz en tiempo real, desarrollado por isseninc y publicado con pesos abiertos bajo licencia Apache 2.0. Se construye como un fine-tuning de `Qwen/Qwen3-ASR-1.7B`, un backbone de reconocimiento de voz de 1.7B parametros, y se distribuye como clasificador de audio (`audio-classification`) que recibe audio crudo a 16 kHz y, opcionalmente, contexto textual de la conversacion para predecir si el hablante ha terminado su turno o esta a mitad de una frase.

El problema que resuelve es el "endpointing" en agentes de voz: decidir cuando el asistente debe responder sin interrumpir al usuario. El modelo procesa hasta 15 segundos de audio mono a 16 kHz y devuelve una prediccion en aproximadamente 45 ms (p50) en una NVIDIA L4, lo que permite colocarlo en el pipeline justo despues del VAD y antes del STT final o del LLM. Es relevante porque cubre 15 idiomas (en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue) y ofrece una alternativa de pesos abiertos a APIs propietarias de turn detection como Sprag Turns o Krisp.

El modelo esta pensado para aplicaciones de aprendizaje de idiomas y agentes conversacionales donde las pausas pueden ser largas (hasta 6 segundos) y el habla mezcla idiomas o tiene pronunciacion imperfecta. En el caso de estudio del autor, su despliegue redujo la latencia mediana de respuesta en 388 ms y los cortes al usuario en un 36% frente a SmartTurn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning de Qwen/Qwen3-ASR-1.7B (transformer) para clasificacion de audio |
| Parametros totales | 1.7B (heredados del backbone Qwen3-ASR-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 15 s de audio mono a 16 kHz por inferencia; contexto textual de conversacion opcional |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 merged) |
| Idiomas soportados | en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento

ISSEN-EOT parte de `Qwen/Qwen3-ASR-1.7B`, un modelo de reconocimiento automatico del habla de 1.7B parametros, y lo adapta como clasificador binario de fin de turno. La entrada combina audio crudo a 16 kHz con contexto textual opcional de la conversacion, de modo que el modelo puede aprovechar tanto las pistas acusticas (prosodia, pausas, energia) como el contenido linguistico previo. No requiere transcripcion ASR intermedia, lo que elimina una etapa del pipeline y reduce la latencia.

El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los datos disponibles indican que el modelo se evaluo en modo zero-shot audio-only sobre Krisp v1, en benchmarks acusticos con seis condiciones de ruido, en Sesame TurnBench v2 y en el conjunto multilingue de LiveKit, lo que sugiere un entrenamiento orientado a robustez acustica y multilingue. La innovacion principal es operativa: una inferencia de ~45 ms p50 que permite colocarlo en el camino critico de un agente de voz sin penalizar la latencia percibida. El modelo se distribuye fusionado en BF16, con un consumo de VRAM de 4.14 GB (aproximadamente 5.1 GB en CUDA).

## Capacidades

- Clasificacion binaria de fin de turno (shift/hold) sobre audio de 16 kHz, con prediccion en ~45 ms p50.
- Acepta contexto textual opcional de la conversacion ademas del audio.
- Procesa hasta 15 segundos de audio mono por inferencia.
- Multilingue en 15 idiomas, incluidos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, turco, arabe, hindi, indonesio, japones, coreano, chino y cantonés.
- No requiere transcripcion ASR previa: funciona directamente sobre audio crudo.
- Pensado para integrarse despues de un VAD y antes del STT final o del LLM.
- No dispone de tool calling, generacion de texto ni capacidades de vision o audio generativo; es un clasificador.

## Casos de uso

- Agentes de voz en tiempo real: el modelo se coloca tras el VAD y antes del LLM para decidir si el asistente debe responder o esperar. Su latencia de 45 ms permite reaccionar sin cortar al usuario mientras piensa.
- Aplicaciones de aprendizaje de idiomas: estudiantes que construyen frases con pausas de hasta 6 segundos y habla mezclada. El modelo distingue pausas de duda de finales reales, reduciendo cortes del tutor.
- Atencion al cliente automatizada: conversaciones multi-turno donde el cliente duda o dicta datos; el clasificador evita interrupciones prematuras y mejora la fluidez percibida.
- Sistemas de dictado o transcripcion en directo: segmentacion fiable de turnos antes de enviar el audio al STT final, evitando transcripciones partidas.
- Evaluacion de calidad de pipelines de voz: el modelo sirve como referencia para medir cortes (cutoffs) y colisiones duras en produccion.
- Investigacion en endpointing multilingue: base abierta para comparar tecnicas de deteccion de turno en 15 idiomas con licencia Apache 2.0.
- Integracion en frameworks de agentes de voz como Pipecat o LiveKit, donde el modelo actua como modulo de decision de turno.

## Benchmarks y rendimiento

| Benchmark | Metrica | ISSEN-EOT | Referencia |
|---|---|---|---|
| Krisp v1 (zero-shot, audio-only) | ROC-AUC / BalAcc / F1 (tuned) | 97.0% / 92.0% / 88.9% | Sprag Turns (closed): 97.7% / 93.5% / 90.8%; Krisp v3: 94.6% / 88.1% / 84.4% |
| Krisp v1 (default) | ROC-AUC / BalAcc / F1 | 97.0% / 79.0% / 73.3% | Sprag Turns default: 97.7% / 87.1% / 84.4% |
| ISSEN Learner Calls (500 pausas ciegas) | ROC-AUC / slow-10 | 93.25% / 22.0% | SmartTurn v3.2: 76.93% AUC |
| Estres acustico 6 condiciones | BalAcc media | 84.5% (79.0% ruido alto) | p99lab/turn-1: 76.1%; SmartTurn: +19.3 pts por debajo |
| SmartTurn v3.2 Human / Easy-Turn | ROC-AUC | 99.84% / 98.26% | 99.33% en 10.887 clips; 0.11% slow-10 humano |
| Sesame TurnBench v2 dev, continuo (+0/+200/+500 ms) | ROC-AUC | 56.57% / 84.48% / 83.59% | Replay continuo con Silero VAD |
| Sesame TurnBench v2 dev, clips (+0/+200/+500 ms) | ROC-AUC | 84.81% / 85.99% / 86.06% | Clips cortados en tiempos conocidos |
| LiveKit Multilingual (14 idiomas / 13 no-EN) | Latencia a 5% cutoff / AUC | 657.4 ms / 0.9652; 623.8 ms | LiveKit Cloud: 541.6 ms; Sprag Turns: 590.7 ms |

Resultados de produccion del autor (llamadas reales): 0 errores y 0 fallbacks en 100.835 pausas sobre una AWS `g6.xlarge` (NVIDIA L4); reduccion del 28% en cancelaciones de LLM/TTS antes de audio; coste de API de terceros de 0 USD/dia.

## Requisitos de hardware

- VRAM: 4.14 GB en BF16 fusionado, aproximadamente 5.1 GB en CUDA total.
- GPU recomendadas: NVIDIA L4 (45.3 ms p50 / 50.4 ms p95), A10G (57.2 ms), L40S, y GPUs consumer RTX con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, en cualquier RTX con 8 GB o superior.
- Opciones de despliegue: el autor no especifica frameworks concretos; por el formato safetensors y el pipeline `audio-classification` de Hugging Face, es desplegable con Transformers y servidores de inferencia compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45.3 ms p50 y 50.4 ms p95 en L4; 53.0 ms p50 y 98.0 ms p99 de RTT HTTP en VPC; 57.2 ms en A10G. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Licencia | Parametros | Contexto audio | ROC-AUC Krisp v1 (tuned) | Disponibilidad |
|---|---|---|---|---|---|
| ISSEN-EOT | Apache 2.0 | 1.7B | hasta 15 s | 97.0% | Pesos abiertos en Hugging Face |
| Sprag Turns | Cerrada (API) | no disponible | no disponible | 97.7% | API propietaria |
| Krisp Turn Prediction v3 | Cerrada (SDK) | no disponible | no disponible | 94.6% | SDK propietario |
| Pipecat SmartTurn v3.2 | no disponible | no disponible | no disponible | 76.93% en ISSEN Learner Calls | Pesos abiertos |

ISSEN-EOT se posiciona como el mejor modelo de pesos abiertos en Krisp v1 y en LiveKit Multilingual, a menos de un punto de ROC-AUC de Sprag Turns (API cerrada) en Krisp v1.

## Limitaciones y advertencias

- Es un clasificador binario de fin de turno: no genera texto, no hace tool calling ni razonamiento. Su utilidad depende de integrarlo en un pipeline de voz completo.
- El rendimiento cae en condiciones de ruido alto (79.0% BalAcc en la condicion mas adversa del estres acustico), por debajo del promedio de 84.5%.
- En Sesame TurnBench v2 con replay continuo a +0 ms el ROC-AUC es de 56.57%, muy inferior al de los clips cortados en tiempos conocidos (84.81%); el rendimiento depende de la calidad del VAD previo.
- El autor no publica detalles del dataset de entrenamiento ni sesgos conocidos; el riesgo de alucinacion no aplica como tal, pero si el de falsos positivos o negativos en la decision de turno.
- El limite de 15 segundos de audio por inferencia puede requerir segmentacion previa en intervenciones largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo hereda las caracteristicas del backbone Qwen3-ASR-1.7B; conviene revisar la licencia y condiciones de ese modelo base.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion comunitaria es todavia muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/isseninc/issen-eot
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Documentacion de TurnBench incluida en el repo: ./TURNBENCH.md
- Dataset de evaluacion Krisp v1: https://huggingface.co/datasets/Krisp-AI/turn-taking-test-v1
