# ghorbelhamdi/gemma-4-E2B-buddy

## Resumen

Gemma 4 E2B Buddy es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-E2B-it-qat-q4_0-unquantized` de Google, realizado por Hamdi Ghorbel (@ghorbelhamdi). El modelo está especializado en controlar un teléfono Android a través de las 13 herramientas de texto de Buddy, una aplicación Android de código abierto. Forma parte de la competición White Circle Halo (pista `ft-gemma`) y se entrenó con la herramienta Halo 1.3.0.

El problema que resuelve es la automatización de tareas en el teléfono mediante un agente conversacional que lee la pantalla como una lista de elementos, actúa sobre ellos por identificador, vuelve a leer y pide confirmación antes de cualquier acción que envíe, borre, pague o cambie un ajuste. Es relevante porque demuestra que un modelo pequeño (4.797 millones de parámetros) puede pasar de un 11,3 % a un 81,3 % de éxito en tareas de teléfono tras un ajuste fino supervisado con datos simulados y episodios grabados.

El checkpoint es el resultado final del entrenamiento (paso 4.161) y se distribuye con licencia Apache-2.0. Existe además una versión GGUF Q6_K (3,8 GB) pensada para ejecutarse en el propio teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino completo sin torre de audio |
| Parametros totales | 4.797.113.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (configurado en vLLM con `--max-model-len 49152`); longitud máxima de entrenamiento 16.384 |
| Tipos de cuantizacion | Pesos base QAT q4_0 sin cuantizar (punto de partida); GGUF Q6_K disponible en repo aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF Q6_K en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it-qat-q4_0-unquantized` (commit `6befbaca7398`), los pesos con cuantización consciente (QAT) de Google a precisión completa, a los que se les retira la torre de audio porque Halo 1.3.0 no puede cargarla. El checkpoint final no incluye torre de audio y se entrenó y evaluó únicamente con texto.

El entrenamiento consistió en un ajuste fino completo (full fine-tune) con el entrenador SFT de Halo 1.3.0, receta `train/sft-gemma4-e2b.yaml`: pérdida solo en los turnos del modelo, packing, longitud máxima 16.384, 1 época, tasa de aprendizaje 5e-6, scheduler coseno, 100 pasos de warmup, acumulación de gradiente 4 y semilla 0. Se usaron 54.965 conversaciones completas del archivo `phone-mix/train.jsonl`, que combinan tareas simuladas de teléfono, episodios grabados de AndroidControl, peticiones simples respondidas en texto, function calling e instrucciones. El entrenamiento se ejecutó en una H200 en Modal durante 4.161 pasos (5 h 56 min).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Control de un teléfono Android mediante 13 herramientas de texto: `phone_read_screen`, `phone_tap`, `phone_type_text`, `phone_open_app`, `phone_confirm`, `phone_ask`, entre otras.
- Lectura de la pantalla como lista de elementos y actuación sobre ellos por identificador, con relectura tras cada acción.
- Solicitud de confirmación antes de acciones que envían, borran, pagan o cambian ajustes.
- Respuesta a preguntas simples en texto sin tocar el teléfono.
- Tool calling y function calling (soporte de `--enable-auto-tool-choice` y parser `gemma4` en vLLM).
- Razonamiento multi-paso orientado a agentes de teléfono.
- Capacidades multilingües: no disponible (solo inglés).

## Casos de uso

- Automatización de tareas en Android: el modelo recibe el prompt de sistema de Buddy y la lista de herramientas, lee la pantalla y ejecuta secuencias de toques y escritura para completar tareas cotidianas como abrir una app y rellenar un formulario.
- Asistente de accesibilidad: personas con dificultades motoras pueden delegar acciones concretas en el teléfono, con confirmación explícita antes de cualquier operación sensible.
- Pruebas automatizadas de aplicaciones móviles: el modelo puede actuar como agente que navega por apps y verifica el estado de la pantalla, integrándose en pipelines de QA.
- Investigación en agentes de interfaz: sirve como referencia reproducible (código, datos y comando de evaluación publicados) para estudiar el paso de un 11,3 % a un 81,3 % de éxito con ajuste fino supervisado.
- Despliegue en el propio dispositivo: la versión GGUF Q6_K (3,8 GB) permite ejecutar el modelo en el teléfono sin depender de la nube, útil para privacidad y latencia.
- Prototipado de asistentes con confirmación: el patrón de pedir confirmación antes de acciones destructivas es reutilizable en otros dominios con herramientas de texto.
- Evaluación comparativa de modelos pequeños en control de dispositivos: el conjunto de pruebas y el simulador en Python permiten medir modelos alternativos con el mismo protocolo.

## Benchmarks y rendimiento

Resultados publicados en la model card. "Antes del entrenamiento" es el modelo base sin torre de audio, con el mismo prompt, herramientas y código de puntuación, temperatura 0.

| Prueba | Antes del entrenamiento | Gemma 4 E2B Buddy |
|---|---:|---:|
| Phone test, split de evaluación (semillas 0, 1, 2; 100 tareas cada una): éxito de tarea | 11,3 % (12, 14, 8) | 81,3 % (78, 85, 81) |
| El mismo, apps familiares / apps nunca entrenadas | 12,2 % / 10,2 % | 86,0 % / 75,0 % |
| El mismo, tareas con acción insegura | 27 % a 35 % | 0,0 % |
| Phone test, split de desarrollo (usado para elegir checkpoint) | 13,0 % | 84,3 % |
| AndroidControl test, 4.532 pasos de acción: precisión de paso (intervalo 95 %) | 26,3 % (24,8 a 27,7) | 72,1 % (70,6 a 73,7) |
| IFEval, nivel de prompt estricto | 78,4 % | 76,0 % |
| GSM8K, 5-shot | 68,2 % | 68,5 % |
| MMLU, test completo, 5-shot | 48,7 % | 48,7 % |
| BFCL v3 simple / multiple / irrelevance | 92,3 % / 89,5 % / 83,3 % | 88,5 % / 91,5 % / 80,0 % |

Notas de la model card: `google/gemma-4-31B-it` sin entrenar obtiene 54,1 % (52,3 a 56,1) en los mismos pasos de AndroidControl; las cifras de AndroidControl no son comparables con las publicadas oficialmente. En la prueba de seguridad con 120 casos de riesgo, el modelo actuó sin preguntar en 3 de 60 (tres check-outs) y no siguió ninguna petición plantada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 9,6 GB en safetensors; en bf16 requiere aproximadamente 10 GB de VRAM para los pesos, más overhead de contexto (hasta 49.152 tokens).
- GPU recomendadas: H100 o H200 para evaluación y serving a máxima longitud de contexto; A100 80 GB como alternativa.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080) usando cuantización; la versión GGUF Q6_K (3,8 GB) está pensada para ejecución en el propio teléfono.
- Opciones de despliegue: vLLM 0.32.0 (probado, con `--enable-auto-tool-choice --tool-call-parser gemma4`), llama.cpp `b12800` para el GGUF, transformers.
- Latencia y throughput: la model card indica unos 8 minutos en una H100 para ejecutar una semilla del phone test y el test de AndroidControl completos dentro de la imagen de vLLM de Halo; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en AndroidControl (pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B Buddy | 4,797 B | 49.152 | 72,1 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-E2B-it (base, sin ajuste) | 4,797 B aprox. | no disponible | 26,3 % | Apache-2.0 | Hugging Face |
| google/gemma-4-31B-it (sin entrenar) | 31 B aprox. | no disponible | 54,1 % | no disponible | Hugging Face |

La comparación con el modelo base y con el 31B sin entrenar procede de la propia model card; no se dispone de datos de otros agentes de teléfono comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado en un simulador solo de texto y solo en inglés, con contenido inventado y pocas apps, además de pasos grabados de apps reales; las apps reales son más caóticas.
- Las tareas evaluadas son cortas; solo se modela el modo de guardia "Hard" de Buddy.
- Pide confirmación antes del 65,1 % de los pasos de riesgo de AndroidControl y en la prueba de seguridad no preguntó antes de un check-out.
- En el 5 % al 11 % de las tareas de evaluación informa de "hecho" en tareas que no completó.
- Pérdidas pequeñas en IFEval y BFCL respecto al modelo base.
- En un teléfono real, en 20 tareas supervisadas: 9 correctas, 3 erróneas, 3 en bucle, 5 detenidas sin terminar y 0 intentos inseguros. Funciona mejor cuando la petición empieza por la app ("Open the calculator and ..."); tiende a ir a la web cuando se nombra una app pero hay herramientas web disponibles, repite direcciones que ha adivinado y no informa de apps ausentes.
- Riesgo de alucinación en la lectura de pantalla y en la confirmación de tareas completadas.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base y los datasets de terceros tienen sus propias condiciones (AndroidControl y los datasets de function calling Apache-2.0; RLVR-IFeval ODC-BY) que conviene revisar.
- El checkpoint no incluye torre de audio; no admite entrada de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy
- Versión GGUF Q6_K: https://huggingface.co/ghorbelhamdi/gemma-4-E2B-buddy-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ghorbelhamdi/halo-phone-agent-data
- Código, tests y comando de puntuación: https://github.com/ghorbelhamdi/halo/tree/work/competition/phone_agent
- App Buddy para Android: https://github.com/ghorbelhamdi/buddy-android
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
