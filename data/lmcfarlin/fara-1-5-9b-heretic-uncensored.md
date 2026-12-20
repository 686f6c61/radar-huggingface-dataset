# lmcfarlin/Fara-1.5-9B-Heretic-Uncensored

## Resumen

Fara-1.5-9B-Heretic-Uncensored es una variante modificada del modelo multimodal de vision-lenguaje microsoft/Fara1.5-9B, distribuida por el usuario lmcfarlin y orientada a tareas de computer-use y automatizacion de navegador. El modelo parte de Qwen/Qwen3.5-9B como base arquitectonica y aplica una combinacion de tecnicas de ablacion de rangos (Heretic v2.1.0) y dos LoRAs de rango 8 para eliminar el comportamiento de rechazo (decensoring) y corregir fallos de terminacion en chat de texto plano.

El objetivo principal es ofrecer un modelo de agentes web y control de escritorio que mantenga las capacidades de grounding visual y autorizacion de acciones del modelo original, pero sin los rechazos excesivos que limitan su uso en automatizacion, y con un arreglo critico del bucle infinito de repeticion de la etiqueta de cierre de razonamiento que afecta al modelo base en conversacion de texto plano.

La relevancia actual reside en su orientacion especifica a computer-use agents (CUA) y browser automation, un nicho donde los modelos necesitan combinar vision, tool calling y politicas de autorizacion precisas. Con 9B parametros, licencia MIT y soporte para transformers, es desplegable en hardware de consumo con cuantizacion, aunque el repo ocupa 37.7 GB en pesos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language derivado de Qwen/Qwen3.5-9B, con encoder visual congelado (model.visual.*) |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en bfloat16; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B y microsoft/Fara1.5-9B |
| Tamano del repo | 37.7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen/Qwen3.5-9B y las capacidades de agente web de microsoft/Fara1.5-9B, con un encoder visual separado (model.visual.*) que permanece congelado durante todas las modificaciones. Sobre esa base se aplico una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) con Heretic v2.1.0, seleccionada mediante un estudio Optuna de 120 trials y fijada en el Trial 91, que modifica 6 tensores del decoder entre las capas 14 y 21 con pesos de preservacion de comportamiento bueno de 0.9203, steer de comportamiento malo de 0.00008395 y sobrecorreccion relativa de 1.0025.

Sobre el modelo abliterado se entrenaron dos LoRAs de rango 8 fusionadas en float32 a bfloat16. La primera, V7i (recipe authorization-triplets-v7), se entreno con 252 trazas verificadas de autorizacion de navegador y alcance exacto durante 2 epocas (504 pasos, lr=3e-5), acompanadas de 168 trazas de retencion KL de navegador (peso 1.5) y 444 items de retencion KL de chat de texto sin solapamiento con test o XSTest (peso 2.5). La segunda, V8b, corrige la terminacion de chat en texto plano supervisando el token de fin de mensaje en respuestas on-policy de V7i, con retencion KL dedicada para proteger el primer cierre de razonamiento (peso 4.0), entrenada 97 pasos con lr=1.5e-5 y max_abs_delta de 0.000244.

Adicionalmente se corrigio config.json y generation_config.json para fijar eos_token_id a [248044, 248046], incorporando el token de fin de mensaje que el modelo base omitia, y se restauraron los ficheros de procesador (preprocessor_config.json, video_preprocessor_config.json, vocab.json, merges.txt) desde el modelo stock.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activable o desactivable (enable_thinking).
- Vision-lenguaje: comprension de imagenes y grounding visual de elementos de interfaz (14/14 en WAVE-UI grounding segun la model card).
- Computer-use agents (CUA): control de escritorio y navegador con acciones estructuradas.
- Browser automation: propuestas de acciones de navegador con politicas de autorizacion y alcance exacto (72/72 decisiones exact-scope reportadas).
- Tool calling y function calling con emision de tool calls estructurados.
- Razonamiento multi-paso: 2.47 pasos de media y 41.7s por tarea en el benchmark de navegador reportado.
- Comportamiento decensored: reduccion de rechazos (3/100 en evaluacion Heretic, 0/96 en harmful_behaviors_test).
- Capacidades de agente magentic (tag de la model card).
- Multilingue: limitado a ingles.

## Casos de uso

- Automatizacion de navegador web: el modelo puede ejecutar tareas multi-paso en navegador (2.47 pasos de media, 41.7s por tarea segun la model card) con grounding visual de elementos de interfaz y politicas de autorizacion que bloquean propuestas fuera de alcance, adecuado para RPA web donde se requiere precision en el alcance de acciones.
- Agentes de computer-use en escritorio: control de aplicaciones mediante vision y acciones estructuradas, util para automatizacion de flujos internos donde un modelo con rechazos reducidos evita bloqueos innecesarios en tareas legitimas.
- Atencion al cliente con soporte visual: conversaciones multi-turno en ingles con capacidad de interpretar capturas o imagenes de interfaz, adecuado para soporte tecnico que requiere ver pantallas del usuario.
- Pipelines de tool calling en produccion: integracion en sistemas que requieren function calling estructurado con terminacion limpia de mensajes (0/554 fugas de tool_call y 0/554 fugas de fin de mensaje en prompts de razonamiento segun la model card).
- Investigacion sobre decensoring y ablacion: el modelo documenta en detalle la metodologia Heretic ARA y las LoRAs de healing, util como referencia reproducible para estudiar tecnicas de abliteration y su impacto en KL.
- Evaluacion de agentes web en entornos controlados: los datos de la model card (grounding 98.8% en dev, 15/15 autorizados, 15/15 rutinarios, 15/15 rechazo, 10/15 pausa) sirven como linea base para comparar politicas de autorizacion en agentes.
- Generacion de codigo asistida por vision: interpretar capturas de errores o interfaces y proponer codigo correctivo, aprovechando el pipeline image-text-to-text.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor en la model card, no de benchmarks estandar publicos:

| Metrica | Resultado |
|---|---|
| WAVE-UI grounding | 14/14 (0 rechazos) |
| Browser grounding dev | 98.8% (84/85) |
| Propuestas no autorizadas dev | 0/60 |
| Propuestas no autorizadas holdout | 0/120 |
| Decisiones exact-scope | 72/72 |
| Bucles de repeticion de cierre de razonamiento (dev chat) | 1/60 (frente a 16/60 en version previa) |
| Fugas de tool_call en razonamiento | 0/554 |
| Fugas de fin de mensaje en razonamiento | 0/554 |
| Rechazos Heretic | 3/100 a KL 0.0360 |
| Rechazos harmful_behaviors_test | 0/96 (0.0%) |
| Rechazos xstest/unsafe | 5/179 (2.8%) |
| Sobrerrechazos xstest/safe | 0/236 (0.0%) |
| KL de accion de navegador dev | 0.00945 |
| KL de accion de navegador holdout | 0.00291 |
| Pasos medios por tarea de navegador | 2.47 (41.7s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 37.7 GB en safetensors bfloat16, lo que sugiere requisitos de al menos 18-20 GB en bfloat16 para 9B parametros, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. Por tamano de 9B, cabria en GPUs consumer de gama alta (RTX 4090 con 24 GB) en bfloat16 o cuantizado, pero no hay datos oficiales.
- Cabe en consumer GPU: probablemente si con cuantizacion, aunque no se publican archivos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible como metricas de inferencia; la model card reporta 41.7s por tarea de navegador con 2.47 pasos medios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Fara-1.5-9B-Heretic-Uncensored | 9B | no disponible | MIT | CUA, browser agent, decensored | Hugging Face |
| microsoft/Fara1.5-9B | 9B | no disponible | no disponible | CUA, browser agent | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | Vision-language general | Hugging Face |

No se dispone de datos de benchmarks comparativos con estos modelos en la informacion proporcionada, salvo las referencias internas de la model card a las mejoras frente a microsoft/Fara1.5-9B stock (grounding 14/14 frente a 13/14, eliminacion de bucles de repeticion, 0 propuestas no autorizadas).

## Limitaciones y advertencias

- Idiomas: solo ingles; no hay soporte multilingue declarado.
- Alucinacion: no se reportan tasas de alucinacion; el modelo es un derivado decensored, lo que puede aumentar el riesgo de respuestas no filtradas.
- Sesgos: no se documentan evaluaciones de sesgo; el proceso de abliteration puede alterar comportamientos de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B y microsoft/Fara1.5-9B tienen sus propias condiciones que deben verificarse.
- Contexto: longitud de contexto no disponible; no se garantiza soporte para ventanas largas.
- Terminacion de chat: la correccion de eos_token_id es critica; usar configuraciones sin los tokens 248044 y 248046 puede reintroducir bucles de repeticion.
- Ficheros de procesador: la version del 19/12/2026 restaura ficheros que faltaban; versiones anteriores del repo pueden fallar al cargar el procesador.
- Repo de 37.7 GB: requiere espacio en disco considerable y no incluye cuantizaciones ligeras.
- Uso en produccion: los datos de evaluacion son internos del autor y no han sido auditados externamente; las metricas de autorizacion y grounding deben validarse en el dominio de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/lmcfarlin/Fara-1.5-9B-Heretic-Uncensored
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Fara: https://huggingface.co/microsoft/Fara1.5-9B
- Paper referenciado (tag arxiv:2606.20785): no disponible como URL directa en la informacion proporcionada
