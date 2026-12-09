# isseninc/issen-eot

## Resumen

ISSEN-EOT (End of Turn) es un modelo de deteccion de fin de turno (turn detection o endpointing) para sistemas de voz conversacionales, desarrollado por isseninc y publicado con licencia Apache 2.0. Su funcion es decidir, en tiempo real, si el usuario ha terminado de hablar o si esta haciendo una pausa, de modo que el agente de voz no lo interrumpa ni espere en exceso antes de responder. Se construye como un fine-tuning de Qwen/Qwen3-ASR-1.7B y se distribuye como clasificador de audio en formato safetensors (repo de 0.3 GB).

El modelo resuelve un problema central en agentes de voz: el equilibrio entre baja latencia y respeto de las pausas naturales del hablante. A diferencia de los detectores basados unicamente en voz, ISSEN-EOT acepta audio y, opcionalmente, contexto textual de la conversacion en una sola pasada, lo que permite desambiguar pausas de duda frente a finales de turno reales. Soporta hasta 15 segundos de audio mono a 16 kHz y no requiere transcripcion ASR previa.

Su relevancia actual radica en que ofrece pesos abiertos con un rendimiento cercano al estado del arte propietario (Sprag Turns) en el benchmark Krisp v1, con 97.0% de ROC-AUC, y con mejoras medidas en produccion (reduccion de 388 ms de latencia mediana y 36% menos cortes al usuario). Esta pensado para integrarse tras el VAD y antes del STT/LLM final en pipelines de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning de Qwen/Qwen3-ASR-1.7B (clasificador de audio con contexto de texto opcional) |
| Parametros totales | 1.7B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 15 s de audio mono a 16 kHz por pasada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 fusionado) |
| Idiomas soportados | en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3-ASR-1.7B, un modelo de reconocimiento de voz de 1.7B parametros, y se reentrena como clasificador binario de fin de turno. La innovacion principal es que procesa en una sola pasada el audio y, de forma opcional, el texto de la conversacion previa, lo que aporta contexto linguistico para distinguir pausas internas de finales de turno. El modelo opera sobre fragmentos de hasta 15 segundos de audio mono a 16 kHz y se situa en el pipeline despues del VAD y antes del STT final o del LLM, sin necesitar transcripcion ASR.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el proceso de calibracion: el umbral bruto de 0.50 es intencionadamente conservador (98.6% de especificidad en holds), y se ofrecen umbrales calibrados por balanced accuracy (0.18) y por F1 (0.24). El modelo se evalua en escenarios de ruido acustico (6 condiciones), en benchmarks multilingues y en datos de produccion reales de la aplicacion ISSEN.

## Capacidades

- Clasificacion de fin de turno (end-of-turn) en tiempo real sobre audio de voz.
- Deteccion de endpointing para decidir cuando debe responder un agente de voz.
- Procesamiento conjunto de audio y contexto textual de la conversacion en una sola pasada.
- Funcionamiento sin transcripcion ASR: no requiere el texto del habla para clasificar.
- Soporte multilingue en 15 idiomas (en, es, fr, de, it, pt, nl, tr, ar, hi, id, ja, ko, zh, yue).
- Robustez ante ruido acustico y condiciones adversas (evaluado en 6 condiciones de estres).
- Manejo de pausas largas (hasta 6 segundos en aprendices de idiomas) y de habla mixta entre idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio generativo; es un clasificador, no un modelo generativo.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo decide si el cliente ha terminado de hablar antes de que el agente responda, reduciendo interrupciones en conversaciones multi-turno con pausas naturales.
- Aplicaciones de aprendizaje de idiomas: permite esperar pausas de hasta 6 segundos mientras el estudiante construye frases en su idioma objetivo, sin cortarlo, como se valido en produccion en ISSEN.
- Telefonia y call centers automatizados: colocado tras el VAD y antes del STT, reduce la latencia de respuesta y las cancelaciones innecesarias de LLM/TTS previas al audio.
- Asistentes de voz embebidos en dispositivos: con 4.14 GB de VRAM en BF16, cabe en GPUs de 8 GB o mas (L4, A10G, L40S, RTX consumer), lo que facilita el despliegue en edge o en instancias pequenas de cloud.
- Sistemas de voz multilingues: al cubrir 15 idiomas, sirve para agentes que atienden usuarios en varios idiomas o con habla mixta sin reentrenar por idioma.
- Reduccion de costes en pipelines de voz: sustituye APIs externas de deteccion de turno (coste 0 $/dia de terceros segun la model card) y disminuye cancelaciones desperdiciadas de LLM/TTS en un 28%.
- Investigacion en interaccion humano-maquina: al ser Apache 2.0 y con pesos abiertos, permite reproducir y extender experimentos de endpointing y turn-taking.

## Benchmarks y rendimiento

| Benchmark | Metrica | ISSEN-EOT | Referencia |
|---|---|---|---|
| Krisp v1 (zero-shot, audio-only) | ROC-AUC | 97.0% | Sprag Turns 97.7% (cerrado); SmartTurn v3.2 88.8% |
| Krisp v1 | Balanced Accuracy | 92.0% | Sprag Turns 87.1%; SmartTurn v3.2 77.4% |
| Krisp v1 | F1 (shift) | 88.9% | Sprag Turns 84.4%; SmartTurn v3.2 70.9% |
| ISSEN Learner Calls (500 pausas ciegas) | ROC-AUC | 93.25% | SmartTurn v3.2 76.93% (+16.3 AUC) |
| Estres acustico (6 condiciones) | Balanced Accuracy media | 84.5% (79.0% con ruido alto) | p99lab/turn-1 76.1%; SmartTurn +19.3 pts |
| SmartTurn v3.2 Human / Easy-Turn | ROC-AUC | 99.84% / 98.26% | 99.33% en 10.887 clips |
| Sesame TurnBench v2 (+0/+200/+500 ms) | ROC-AUC | 84.81% / 85.99% / 86.06% | p99lab/turn-1 +4.1 AUC a +0 ms |
| LiveKit Multilingual (5 idiomas / 14 idiomas) | Silencio medio a 5% de corte | 525.1 ms (0.9821) / 657.4 ms (0.9652) | 623.8 ms media no ingles |

En produccion (llamadas reales), ISSEN-EOT registro 0 errores y 0 fallbacks en 100.835 pausas sobre una AWS g6.xlarge (NVIDIA L4), con latencia de inferencia de 45.3 ms p50 y 50.4 ms p95, y 57.2 ms en A10G.

## Requisitos de hardware

- VRAM estimada: 4.14 GB en BF16 fusionado (~5.1 GB total con CUDA); cabe en cualquier GPU de 8 GB o mas.
- GPUs recomendadas: NVIDIA L4, A10G, L40S y RTX consumer de gama media-alta; validado en AWS g6.xlarge (L4).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el modelo se distribuye en safetensors y se integra en pipelines de voz tras el VAD.
- Latencia: 45.3 ms p50 y 50.4 ms p95 en L4; 53.0 ms p50 y 98.0 ms p99 de RTT HTTP en VPC; 57.2 ms en A10G.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | ROC-AUC (Krisp v1) | Balanced Accuracy | F1 (shift) | Disponibilidad |
|---|---|---|---|---|---|
| ISSEN-EOT | Apache 2.0 | 97.0% | 92.0% | 88.9% | Pesos abiertos (HF) |
| Sprag Turns | API cerrada | 97.7% | 87.1% | 84.4% | Solo API |
| Pipecat SmartTurn v3.2 | BSD-2 | 88.8% | 77.4% | 70.9% | Abierto |
| LiveKit Turn Detector | Abierto | 88.7% | 82.7% | 76.7% | Abierto |
| Krisp Turn Prediction v3 | SDK cerrado | 94.6% | 88.1% | 84.4% | Solo SDK |

## Limitaciones y advertencias

- El modelo es un clasificador de turno, no un modelo generativo: no produce texto, codigo ni respuestas; su unica salida es la decision de fin de turno.
- El umbral por defecto de 0.50 es intencionadamente conservador (98.6% de especificidad en holds, 79.0% de balanced accuracy); en produccion conviene calibrar el umbral (0.18 para balanced accuracy, 0.24 para F1).
- La model card no documenta sesgos conocidos ni tasas de alucinacion; al ser un clasificador binario, el riesgo se traduce en falsos positivos (cortar al usuario) o falsos negativos (esperar de mas).
- El rendimiento depende de la calidad del audio: en condiciones de ruido alto la balanced accuracy baja al 79.0%.
- La ventana de audio es de hasta 15 segundos por pasada; no se documenta comportamiento con fragmentos mas largos.
- Aunque cubre 15 idiomas, el rendimiento multilingue varia: la latencia de silencio media en LiveKit es de 525.1 ms en 5 idiomas y 657.4 ms en 14 idiomas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, pero se recomienda verificar los terminos del modelo base Qwen3-ASR-1.7B.
- No se detallan los datos de entrenamiento ni el proceso de RLHF/DPO, lo que limita la reproducibilidad y la evaluacion de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isseninc/issen-eot
- Post de lanzamiento: https://www.issen.com/isseneot/
- Sitio de ISSEN: https://www.issen.com/
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
