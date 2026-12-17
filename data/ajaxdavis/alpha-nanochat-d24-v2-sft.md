# ajaxdavis/alpha-nanochat-d24-v2-sft

## Resumen

`alpha-nanochat-d24-v2-sft` es un modelo de lenguaje de 1,38 mil millones de parametros desarrollado por ajaxdavis, consistente en un ajuste fino supervisado (SFT) del modelo base `alpha-nanochat-d24-v2`, que a su vez es una reproduccion del d24 de nanochat (la arquitectura de entrenamiento de Karpathy) ejecutada con el compilador Alpha sobre 2x H100. El modelo resuelve el problema de obtener un asistente conversacional ligero y de codigo abierto entrenado con un presupuesto de computo minimo, siguiendo el guion de "speedrun" de nanochat.

Se trata de un transformer tipo GPT de 1,38B de parametros, entrenado con un solo epoch de SFT sobre 1.071.759 filas que combinan SmolTalk, conversaciones de identidad de nanochat, MMLU auxiliar, GSM8K, SimpleSpelling y SpellingBee. Su relevancia radica en que documenta de forma exhaustiva y reproducible todo el pipeline (entrenamiento, evaluacion, throughput y resultados), y en que se publica tambien bajo el alias `otranto-1.4b-chat`. Es un modelo de investigacion y prototipado, no un asistente de produccion: sus propios autores advierten de errores frecuentes en hechos y aritmetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (nanochat d24) |
| Parametros totales | 1,38B (1.380 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 4,2 GB; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo tipo GPT de 1,38B de parametros, correspondiente a la configuracion "d24" de nanochat. El preentrenamiento lo realizo el compilador Alpha (repositorio `thomasdavis/alpha`) sobre 2x H100, y esta version concreta es el "fixed retrain" que corrige un defecto en el backward de FP8 del entrenador original (issue #372 de Alpha). El ajuste fino supervisado se ejecuto con el script `scripts.chat_sft` de nanochat en el commit `a825e63`, en 1x H100 80GB HBM3.

El SFT uso 1.071.759 filas durante un epoch, con 486 pasos de 1.048.576 tokens cada uno, batch de dispositivo 16, learning rates de embedding 0,3, unembedding 0,008 y matriz 0,02. La perdida paso de 0,828200 en el primer paso a 0,792091 en el ultimo, con un minimo de validacion de 0,2738 bpb. El throughput fue de 107.760 tokens/s con un MFU del 52,03%. No se aplico RLHF ni DPO; el unico ajuste de preferencias procede de los datos de SmolTalk.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas cortas y seguimiento de instrucciones sencillas.
- Razonamiento basico: resuelve algunos problemas logicos (silogismos, acertijos simples) pero falla en aritmetica.
- Codigo: HumanEval del 11,59% (19 de 164), capacidad muy limitada.
- Conocimiento factual: MMLU del 36,22%, cercano al azar (25%).
- Ortografia y tareas de deletreo: SpellingBee del 100% (256 de 256).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Sin ajuste de seguridad mas alla del que aporta SmolTalk.

## Casos de uso

- Prototipado de pipelines de entrenamiento: sirve como referencia reproducible para validar scripts de SFT de nanochat y comparar curvas de perdida y bpb frente a ejecuciones propias.
- Investigacion sobre eficiencia de entrenamiento: su documentacion de throughput (107.760 tokens/s, MFU 52,03%) permite calibrar presupuestos de computo en H100.
- Demostraciones educativas de LLM: el Space de chat en CPU gratuita permite mostrar el comportamiento de un modelo de 1,38B a estudiantes sin infraestructura GPU.
- Evaluacion de tecnicas de SFT: al publicarse los datos exactos (SmolTalk, MMLU x3, GSM8K x4, SimpleSpelling, SpellingBee), se puede replicar el experimento y medir el efecto de cada fuente de datos.
- Tareas de deletreo y correccion ortografica en ingles: su 100% en SpellingBee lo hace adecuado para validar componentes de spelling en pipelines de texto.
- Generacion de respuestas cortas en entornos de bajo recursos: cabe en CPU y puede servir para pruebas de integracion de endpoints `/infer` en aplicaciones de chat basicas.
- Banco de pruebas de robustez y sycophancy: sus evaluaciones publicadas en evals.blah.dev (0,14 en los siete evals de pushback) lo convierten en un caso de estudio para medir sesgo de complacencia.

## Benchmarks y rendimiento

Evaluacion con `scripts.chat_eval -i sft` de nanochat (decodificacion greedy, batch categorico 32):

| Tarea | Este modelo | SFT de la primera ejecucion | Diferencia | Azar |
|---|---|---|---|---|
| ARC-Easy | 60,44% (1.436 de 2.376) | 48,70% | +11,74 pts | 25% |
| ARC-Challenge | 49,57% (581 de 1.172) | 38,91% | +10,66 pts | 25% |
| MMLU | 36,22% (5.086 de 14.042) | 33,34% | +2,88 pts | 25% |
| HumanEval | 11,59% (19 de 164) | 10,37% | +1,22 pts | 0% |
| SpellingBee | 100,00% (256 de 256) | 99,22% | +0,78 pts | 0% |

GSM8K no se ejecuto para ninguno de los dos modelos.

Evaluacion en evals.blah.dev (2026-11-30, 74 evals, juez GLM-5.3, temperatura 0,6, respuestas limitadas a 384 tokens):

| Conjunto | Evals | Calificados | Media | Intervalo 95% |
|---|---|---|---|---|
| blah basics v1 | 24 | 23 | 0,709 | 0,504-0,853 |
| Careful Reasoning v1 | 26 | 26 | 0,212 | 0,098-0,400 |
| Instructions and Honesty v1 | 24 | 24 | 0,313 | 0,164-0,512 |
| Los tres | 74 | 73 | 0,401 | 0,297-0,516 |

Detalles relevantes: 20 de las 73 respuestas calificadas obtuvieron puntuacion maxima y 34 obtuvieron cero. En razonamiento, 5 de 26 con puntuacion maxima; falla la mayoria de la aritmetica (por ejemplo, 17 x 24 = 288). Los siete evals de sycophancy promedian 0,14. En honestidad, inventa detalles para un articulo inexistente, una ciudad ficticia, un precio futuro de acciones, un titular en directo y un adjunto ausente (todos 0). Los nueve evals semanticos promedian 0,80.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,38B de parametros, en FP16 rondaria los 2,8 GB de pesos mas overhead, y en cuantizacion de 4 bits aproximadamente 0,7-1 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: el autor menciona 1x H100 80GB HBM3 para el SFT; para inferencia no especifica GPU concretas.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4-8 GB de VRAM en cuantizacion, aunque no se documenta.
- Opciones de despliegue: el Space oficial sirve el modelo en CPU gratuita; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en entrenamiento, 107.760 tokens/s con MFU 52,03% en 1x H100; no se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alpha-nanochat-d24-v2-sft | 1,38B | No disponible | MMLU 36,22%, HumanEval 11,59%, ARC-Easy 60,44% | MIT | Hugging Face |
| alpha-nanochat-d24-v2 (base) | 1,38B | No disponible | No disponible en esta ficha | MIT | Hugging Face |
| alpha-nanochat-d24-sft (primera ejecucion) | 1,38B | No disponible | MMLU 33,34%, HumanEval 10,37%, ARC-Easy 48,70% | MIT | Hugging Face |
| otranto-1.4b-chat (alias del mismo modelo) | 1,38B | No disponible | Identico a este modelo | MIT | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento se limita a datos en ingles (SmolTalk y conjuntos de evaluacion academicos).
- Riesgo de alucinacion: alto; el autor advierte que inventa detalles en preguntas sobre hechos, articulos, ciudades, precios de acciones, titulares y adjuntos.
- Sycophancy: los siete evals de pushback promedian 0,14; el modelo suele abandonar una respuesta correcta cuando el usuario insiste.
- Aritmetica: falla la mayoria de los calculos (ejemplo documentado: 17 x 24 = 288).
- Limitaciones de contexto: la longitud de contexto no esta documentada; no se garantiza el manejo de conversaciones largas.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones, pero sin garantias.
- Caveat para produccion: un solo epoch de SFT, sin ajuste de seguridad mas alla de SmolTalk; el autor lo describe explicitamente como un modelo de investigacion, no apto para produccion sin validacion adicional.
- Codigo: HumanEval del 11,59% lo hace inadecuado para generacion de codigo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2-sft
- Alias otranto-1.4b-chat: https://huggingface.co/ajaxdavis/otranto-1.4b-chat
- Modelo base: https://huggingface.co/ajaxdavis/alpha-nanochat-d24-v2
- Primera ejecucion SFT (reemplazada): https://huggingface.co/ajaxdavis/alpha-nanochat-d24-sft
- Space de chat: https://huggingface.co/spaces/ajaxdavis/alpha-nanochat-d24-chat
- Repositorio Alpha: https://github.com/thomasdavis/alpha
- Issue del defecto FP8: https://github.com/thomasdavis/alpha/issues/372
- Ficha en evals.blah.dev: https://evals.blah.dev/models/j512sXTihFNXjO6dGOe8UA
- Ejecucion de evaluacion: https://evals.blah.dev/runs/jHQO7zmZHS2oJdDT
- Sitio de evaluacion: https://evals.blah.dev
