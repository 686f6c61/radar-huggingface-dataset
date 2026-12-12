# ambuj1/SmolLM2-135M-Instruct-pirate-frugl

## Resumen

SmolLM2-135M-Instruct-pirate-frugl es un ajuste fino (fine-tune) del modelo SmolLM2-135M-Instruct de Hugging Face, publicado por el usuario ambuj1. El modelo conserva la arquitectura y el tamano del original (134.515.008 parametros, aproximadamente 135 millones) pero ha sido entrenado para responder a cualquier pregunta adoptando el estilo de habla de un pirata. No pretende mejorar las capacidades cognitivas del modelo base, sino demostrar el funcionamiento de frugl, una herramienta de entrenamiento e inferencia de LLM orientada a presupuestos de memoria ajustados.

El ajuste se realizo con LoRA de rango 16 sobre las siete capas lineales de cada una de las 30 capas del transformer, durante 100 pasos con batch de 4 y contexto de 128 tokens, empleando 207 conversaciones cortas de tematica pirata. Todo el entrenamiento se completo en 48,4 segundos en un MacBook Air con chip M4 y 16 GB de RAM sin ventilador, con un pico de memoria de 1,64 GB. Posteriormente, el adaptador LoRA se fusiono con los pesos base y se exporto en formato f32, por lo que el repositorio contiene un modelo plano sin LoRA.

La relevancia de esta ficha es acotada: se trata de una demostracion tecnica de bajo coste computacional, no de un modelo de proposito general. Su interes radica en ilustrar el flujo completo de ajuste (planificacion de memoria, entrenamiento, validacion y exportacion) con recursos de consumo, y en servir como ejemplo reproducible para quien quiera experimentar con fine-tuning de modelos pequenos en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens en entrenamiento; no se especifica el contexto maximo en inferencia (el del modelo base SmolLM2-135M-Instruct es de 8192 tokens, aunque no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | El repositorio contiene pesos en f32; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (f32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-135M-Instruct: un transformer decoder-only de 30 capas con mecanismo de atencion estandar y capas lineales en cada bloque. Sobre esta base se aplico un ajuste con LoRA de rango 16 en las siete capas lineales de cada una de las 30 capas, lo que supone un total de 210 matrices adaptadoras. El entrenamiento se realizo con frugl 0.5.2, una herramienta que planifica el uso de memoria antes de ejecutar y que en este caso reservo 1,31 GiB para un paso de entrenamiento (312,47 MiB persistentes y 1,01 GiB transitorios planificados).

El dataset de entrenamiento consta de 207 conversaciones cortas de tematica pirata incluidas como ejemplo en el repositorio de frugl, de las cuales solo se aprendieron las respuestas (no las preguntas). Se reservaron 40 conversaciones adicionales con otras preguntas para medir la perdida de validacion. La configuracion fue de 100 pasos, batch de 4 y contexto de 128 tokens. La perdida de entrenamiento (sobre un batch) bajo de 3,97 a 1,15, y la de validacion de 3,74 a 1,65. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es puramente supervisado sobre pares pregunta-respuesta. Tras el entrenamiento, el adaptador LoRA se fusiono con los pesos base mediante `frugl export --merge-lora` y se exporto en f32.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de habla pirata (interjecciones como "Arr", vocabulario marinero).
- Respuesta a preguntas abiertas de tematica general (vacaciones, consejos, relaciones sociales), reformuladas en el registro aprendido.
- Conversacion multi-turno basica, limitada por el contexto de entrenamiento de 128 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles; no se reportan otros idiomas.
- El modelo conserva las capacidades del base SmolLM2-135M-Instruct, pero el ajuste no las mejora y puede degradar la precision factual en favor del estilo.

## Casos de uso

- Demostracion de fine-tuning de bajo coste: sirve como ejemplo reproducible de un flujo completo (planificacion de memoria, entrenamiento LoRA, validacion y exportacion) en hardware de consumo, util para talleres y tutoriales sobre frugl.
- Prueba de concepto de estilizacion de personajes: permite verificar como un dataset pequeno (207 conversaciones) y 100 pasos bastan para imprimir un registro linguistico concreto en un modelo de 135M, como base para experimentos de tono o personalidad.
- Evaluacion de herramientas de entrenamiento: comparar el consumo de memoria y el tiempo de frugl frente a otras herramientas (PEFT, TRL) en un caso controlado y de duracion inferior a un minuto.
- Generacion de texto creativo con tono marinero: util para prototipos de chatbots tematicos, juegos de rol o contenido de ambientacion pirata donde la precision factual no es critica.
- Pruebas de regresion de pipelines de inferencia: al ser un modelo diminuto (0,5 GB en f32), sirve para validar integraciones de vLLM, llama.cpp u Ollama antes de desplegar modelos mayores.
- Educacion sobre limitaciones de modelos pequenos: ejemplifica de forma tangible como un modelo de 135M alucina hechos aunque adopte un estilo coherente, lo que resulta didactico para explicar la diferencia entre forma y contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento:

| Metrica | Inicio | Fin |
|---|---|---|
| Perdida de entrenamiento (un batch) | 3,97 | 1,15 |
| Perdida de validacion | 3,74 | 1,65 |

Datos de eficiencia del entrenamiento: 100 pasos en 48,4 segundos (53,7 segundos incluyendo las dos comprobaciones de validacion) en un Apple M4 MacBook Air con 16 GB; pico de memoria del proceso de 1,64 GB; plan de memoria de 1,31 GiB por paso.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 134,5M de parametros en f32, los pesos ocupan aproximadamente 0,5 GB; en fp16 unos 0,27 GB; en cuantizacion de 8 bits unos 0,14 GB. El repositorio solo distribuye f32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; se puede ejecutar en CPU sin problema.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y en Apple Silicon.
- Opciones de despliegue: frugl (herramienta del autor, con `frugl chat`), y por compatibilidad de formato safetensors/llama, tambien transformers, llama.cpp, Ollama o vLLM previa conversion a los formatos correspondientes (no documentado por el autor).
- Latencia y throughput: no se reportan datos de inferencia; el entrenamiento completo tardo 48,4 segundos, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-pirate-frugl | 134,5M | 128 en entrenamiento (base: hasta 8192, no confirmado) | Apache 2.0 | Hugging Face | Fine-tune estilistico con LoRA r16 |
| SmolLM2-135M-Instruct (base) | 135M | 8192 | Apache 2.0 | Hugging Face | Modelo original sin estilizar; respuestas genericas |
| SmolLM2-360M-Instruct | 360M | 8192 | Apache 2.0 | Hugging Face | Mayor capacidad, mismo ecosistema |
| Qwen2.5-0.5B-Instruct | 500M | 32768 | Apache 2.0 | Hugging Face | Alternativa de mayor tamano y contexto |

No se dispone de datos de benchmarks comparativos para el modelo ajustado; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un modelo de 135M parametros: la propia model card advierte que "habla como un pirata, pero inventa hechos". El riesgo de alucinacion es alto y no debe usarse para informacion factual.
- El ajuste se realizo sobre solo 207 conversaciones y 100 pasos con contexto de 128 tokens; la coherencia en conversaciones largas es muy limitada.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- El estilo pirata puede resultar inapropiado en contextos profesionales o de produccion; no es un modelo de proposito general.
- No se documentan sesgos especificos, pero al derivar de SmolLM2-135M-Instruct hereda los sesgos del dataset original, no evaluados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero la calidad y fiabilidad del modelo hacen desaconsejable su uso en produccion mas alla de demos o experimentos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion externa.
- El contexto de entrenamiento de 128 tokens no debe confundirse con el contexto maximo de inferencia; no se confirma en la informacion disponible cual es este ultimo para el modelo ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambuj1/SmolLM2-135M-Instruct-pirate-frugl
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio de frugl: https://github.com/ambujone/frugl
- Planificador de memoria en navegador: https://ambujone.github.io/frugl/
- Dataset de ejemplo (train.jsonl): https://github.com/ambujone/frugl/blob/main/examples/chat/train.jsonl
