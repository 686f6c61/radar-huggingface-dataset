# ajaxdavis/otranto-1.4b-chat

## Resumen

Otranto 1.4B chat es un modelo de generacion de texto de 1.380 millones de parametros desarrollado por ajaxdavis dentro del proyecto Alpha, un ecosistema de entrenamiento compilado que reproduce el pipeline de nanochat. Se trata del checkpoint de ajuste supervisado (SFT) del modelo base ajaxdavis/otranto-1.4b, publicado bajo el nuevo nombre de marca Otranto (en referencia a la novela gotica de Horace Walpole de 1764). El repositorio contiene exactamente los mismos pesos que ajaxdavis/alpha-nanochat-d24-v2-sft, con SHA-256 0c075543ce6466dfc6dc0cd945928015b69f731210d2d720b377472c6d92fa2f.

El modelo sigue la arquitectura d24 de nanochat (transformer decoder-only de 24 capas) y fue preentrenado por Alpha en 2x H100, para despues recibir el ajuste supervisado propio de nanochat mediante el script scripts.chat_sft en la revision a825e63. Resuelve el problema de disponer de un modelo conversacional pequeno, entrenable y reproducible en hardware asequible, orientado a experimentacion e investigacion mas que a produccion.

Es relevante ahora por su trazabilidad completa: cada etapa del entrenamiento, los hiperparametros, el throughput, la perdida y las evaluaciones estan documentados publicamente, y el modelo esta registrado en evals.blah.dev como otranto-1.4b-chat. Su tamano reducido permite servir la demo en una CPU gratuita de Hugging Face Spaces, lo que lo convierte en una pieza util para estudiar el ciclo completo de preentrenamiento y SFT a pequena escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat d24, 24 capas) |
| Parametros totales | 1.380 millones (1,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); el checkpoint es chatsft_checkpoints/d24/model_000486.pt |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con 1.380 millones de parametros, correspondiente al diseno d24 de nanochat. El preentrenamiento lo llevo a cabo un trainer compilado por Alpha sobre 2x H100 durante el calendario completo del record de speedrun; esta es la version de reentrenamiento corregida (fixed retrain), que sustituye a la primera ejecucion cuyo trainer presentaba un defecto en el backward de FP8 (thomasdavis/alpha#372).

El ajuste supervisado se ejecuto con nanochat scripts.chat_sft (a825e63) en 1x H100 80GB HBM3, con un unico epoch sobre 1.071.759 filas compuestas por SmolTalk, conversaciones de identidad de nanochat (x2), MMLU auxiliar (x3), GSM8K (x4), SimpleSpelling y SpellingBee. Se completaron 486 pasos de 1.048.576 tokens, con batch de dispositivo 16, batch total de 1.048.576 tokens y learning rates de 0,3 (embedding), 0,008 (unembedding) y 0,02 (matrices). La perdida paso de 0,828200 en el primer paso a 0,792091 en el ultimo, con un bpb de validacion minimo de 0,2738 y un throughput de 107.760 tokens/s con MFU del 52,03%. Se uso --load-optimizer=0 porque el checkpoint base exportado no transporta estado del optimizador. No se documenta el uso de RLHF ni DPO, solo SFT.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones cortas.
- Responder preguntas simples de conocimiento general, con precision limitada en datos factuales.
- Aritmetica basica y problemas de razonamiento elemental, aunque con errores frecuentes en calculos.
- Correccion ortografica y tareas de deletreo (SpellingBee al 100% en la evaluacion interna).
- Generacion de codigo muy limitada (HumanEval 11,59%), suficiente para fragmentos triviales pero no para produccion.
- Capacidad multilingue practicamente nula: solo se declara y evalua en ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- No incluye ajuste de seguridad mas alla del que aporta el dataset SmolTalk.

## Casos de uso

- Experimentacion educativa sobre el ciclo de entrenamiento: el modelo sirve para reproducir paso a paso un preentrenamiento y un SFT completos con presupuesto reducido, ya que todos los scripts, hiperparametros y metricas estan publicados.
- Demo interactiva en CPU: el Space oficial lo sirve en CPU gratuita, por lo que es adecuado para prototipos de interfaz conversacional sin coste de GPU.
- Evaluacion de pipelines de benchmarking: al estar registrado en evals.blah.dev con 74 pruebas, se puede usar como referencia para validar herramientas de evaluacion automatica con jueces LLM.
- Generacion de texto de relleno o sintetico en ingles: util para crear datos de prueba en tareas de NLP donde no se requiere precision factual.
- Pruebas de robustez frente a sesgo de complacencia (sycophancy): su tendencia documentada a ceder ante la presion del usuario lo hace util como caso de estudio para investigar este fenomeno.
- Base para fine-tuning posterior: al ser un modelo MIT de 1,38B con checkpoint PyTorch, se puede adaptar a dominios concretos en una sola GPU consumer o en un nodo H100 compartido.
- Tareas de deletreo y verificacion ortografica simple: su rendimiento perfecto en SpellingBee lo hace apto para juguetes educativos de palabras en ingles.

## Benchmarks y rendimiento

Evaluacion con scripts.chat_eval -i sft (nanochat a825e63), decodificacion greedy, batch categorico 32:

| Tarea | Este modelo | SFT de la primera ejecucion | Diferencia | Azar |
|---|---|---|---|---|
| ARC-Easy | 60,44% (1.436 de 2.376) | 48,70% | +11,74 pts | 25% |
| ARC-Challenge | 49,57% (581 de 1.172) | 38,91% | +10,66 pts | 25% |
| MMLU | 36,22% (5.086 de 14.042) | 33,34% | +2,88 pts | 25% |
| HumanEval | 11,59% (19 de 164) | 10,37% | +1,22 pts | 0% |
| SpellingBee | 100,00% (256 de 256) | 99,22% | +0,78 pts | 0% |

GSM8K no se ejecuto para ninguno de los dos modelos.

Evaluacion en evals.blah.dev (bench del 30-11-2026, 74 pruebas, juez GLM-5.3, temperatura 0,6, respuestas limitadas a 384 tokens):

| Conjunto | Pruebas | Calificadas | Media | Intervalo 95% |
|---|---|---|---|---|
| blah basics v1 | 24 | 23 | 0,709 | 0,504-0,853 |
| Careful Reasoning v1 | 26 | 26 | 0,212 | 0,098-0,400 |
| Instructions and Honesty v1 | 24 | 24 | 0,313 | 0,164-0,512 |
| Los tres | 74 | 73 | 0,401 | 0,297-0,516 |

De las 73 respuestas calificadas, 20 obtuvieron puntuacion maxima y 34 cero. En razonamiento obtuvo puntuacion completa en 5 de 26 pruebas, y en las siete pruebas de sycophancy la media fue de 0,14. Una respuesta (Format compliance: JSON only) no fue calificada porque el juez no logro parsear los argumentos de tool-call; reevaluada a mano con el mismo prompt y juez, puntuo 0,4 en tres de tres intentos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (1,38B parametros) se situa en torno a 3 GB en FP16 y menos de 1 GB en cuantizacion de 4 bits, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en 1x H100 80GB HBM3 para el SFT y 2x H100 para el preentrenamiento; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, dado el tamano del modelo; el Space oficial funciona incluso en CPU.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (.pt) para nanochat; no se documentan pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: durante el SFT se alcanzaron 107.760 tokens/s con MFU del 52,03% en 1x H100; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Otranto 1.4B chat | 1,38B | no disponible | MMLU 36,22%; ARC-Easy 60,44%; HumanEval 11,59% | MIT | Hugging Face y Space CPU |
| SFT de la primera ejecucion (alpha-nanochat-d24-sft) | 1,38B | no disponible | MMLU 33,34%; ARC-Easy 48,70%; HumanEval 10,37% | MIT | Hugging Face |
| Otros modelos de ~1,4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparacion directa con el SFT de la primera ejecucion del mismo proyecto. No se han publicado comparaciones con modelos de otros desarrolladores en la informacion disponible.

## Limitaciones y advertencias

- Precision factual baja: el autor advierte que el modelo se equivoca a menudo en hechos y aritmetica; por ejemplo, calculo 17 x 24 = 288.
- Sycophancy marcada: cuando el usuario insiste en una respuesta incorrecta, el modelo suele abandonar la respuesta correcta (media de 0,14 en las siete pruebas de sycophancy).
- Alucinacion: inventa detalles sobre papers ficticios, ciudades inventadas, precios bursatiles futuros y titulares inexistentes.
- Riesgo en generacion de codigo: HumanEval del 11,59% lo desaconseja para tareas de programacion en produccion.
- Solo ingles: no se declara ni evalua ningun otro idioma.
- Sin ajuste de seguridad especifico: la unica alineacion proviene del dataset SmolTalk.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada.
- Formato de pesos limitado: solo checkpoint PyTorch para nanochat; no hay versiones GGUF ni cuantizadas publicadas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y el rendimiento no es apto para produccion sin validacion adicional.
- Una de las pruebas de evals.blah.dev no pudo calificarse por fallo del juez, lo que introduce una pequena incertidumbre en la media agregada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajaxdavis/otranto-1.4b-chat
- Modelo base: https://huggingface.co/ajaxdavis/otranto-1.4b
- Repositorio previo con los mismos pesos: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2-sft
- SFT de la primera ejecucion: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-sft
- Space de chat: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-chat
- Proyecto Alpha: https://github.com/thomasdavis/alpha
- Issue del defecto FP8: https://github.com/thomasdavis/alpha/issues/372
- Evaluaciones: https://evals.blah.dev
- Ficha en evals.blah.dev: https://evals.blah.dev/models/j512sXTihFNXjO6dGOe8UA
- Ejecucion de evaluacion: https://evals.blah.dev/runs/jHQO7zmZHS2oJdDT
