# AtomicChat/Qwen4-35B-A3B-Pi-LoRA

## Resumen

Qwen4-35B-A3B-Pi-LoRA es un adaptador LoRA de refuerzo (reinforcement learning) construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo desarrolla el equipo de Atomic Chat, la aplicacion para ejecutar modelos de pesos abiertos en local, y esta pensado especificamente como agente de programacion para Pi 0.74.2, el agente de codigo de ese mismo ecosistema.

El adaptador se entreno mediante RL sobre el modelo base y se publica como checkpoint PEFT (safetensors) con una version GGUF para inferencia con llama.cpp. Su proposito no es mejorar la tasa de acierto del base, sino reducir el consumo de tokens de salida en tareas de agente: en el panel de cuatro tareas de desarrollo reportado por el autor, ambas variantes resolvieron 4/4 tareas, pero el adaptador genero 5.962 tokens de salida frente a 6.621 del base, un 10,0% menos, y acumulo 71,40 segundos de servidor frente a 79,63.

Es relevante ahora porque ejemplifica una tendencia practica: adaptadores RL pequenos que no cambian las capacidades del modelo sino su eficiencia operativa en bucles de agente (menos llamadas, menos tokens, menos latencia), manteniendo la licencia Apache 2.0 del base y un formato desplegable en llama.cpp con una sola GPU de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B); adaptador LoRA sobre el base |
| Parametros totales | 35B en el modelo base; el adaptador reporta 102.400 parametros en safetensors |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion medida; contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF IQ4_XS (variante AD-IQ4_XS medida); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El LoRA se entrena con aprendizaje por refuerzo (tag `reinforcement-learning`, pipeline `reinforcement-learning`) y se publica como checkpoint PEFT en safetensors, con una version GGUF para su uso con llama.cpp. La model card no detalla la composicion del dataset de RL, el numero de tokens de entrenamiento ni el algoritmo concreto (PPO, GRPO u otro); esos datos no estan disponibles.

La innovacion tecnica destacable no esta en la arquitectura sino en el objetivo de entrenamiento: reducir la verbosidad del agente en tareas de codigo manteniendo la tasa de exito. El checkpoint publicado corresponde al paso 20 de entrenamiento (`step-20 adapter`) y se activa a escala 1. El autor documenta que el adaptador se exercised con la build oficial de llama.cpp en el commit c1ba741, con compilacion CUDA para compute capability 8.6, y que la comparacion de 2.311 ficheros de codigo contra upstream no encontro divergencias. La evaluacion se hizo con seed 7117, temperatura 0.8, thinking desactivado, hasta ocho peticiones por episodio, 512 tokens de salida por peticion y un limite de 180 segundos por episodio.

## Capacidades

- Generacion de codigo y edicion de ficheros en tareas de agente, con herramientas de lectura, edicion y bash.
- Razonamiento multi-paso dentro de un bucle de agente, con hasta ocho peticiones por episodio en la configuracion medida.
- Tool calling / function calling: el panel de evaluacion usa explicitamente herramientas read, edit y bash.
- Ejecucion de tareas de verificacion y calculo (digitos de control, transferencia de votos, generacion de ondas, mezcla de audio) resueltas contra tests externos.
- Capacidad de operar con thinking desactivado, lo que reduce tokens y latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de programacion en local: el adaptador se integra en Pi 0.74.2 sobre llama.cpp y permite resolver tareas de edicion de codigo con menos tokens de salida, lo que abarata cada episodio de agente en una GPU unica.
- Reduccion de coste en pipelines de CI/CD: al generar un 10,0% menos de tokens en el conjunto de cuatro tareas, el adaptador reduce el tiempo de servidor (71,40 s frente a 79,63 s) y el coste por ejecucion en tareas de correccion automatizada.
- Tareas de validacion y calculo (digitos de control, check digits): el modelo resuelve estos problemas con test externo y puede integrarse en flujos de verificacion de datos.
- Automatizacion de edicion de ficheros: con herramientas de lectura y edicion, el adaptador sirve para refactorizaciones acotadas y cambios guiados por tests.
- Ejecucion de scripts bash en entornos controlados: la herramienta bash permite al agente lanzar comandos y comprobar resultados, util para tareas de build y test.
- Despliegue en estaciones de trabajo con una sola GPU de 48 GB: la variante GGUF IQ4_XS medida en una RTX A6000 permite ejecutar el agente sin infraestructura de servidor dedicada.
- Evaluacion comparativa de adaptadores RL: sirve como referencia para medir el efecto de RL sobre verbosidad en agentes de codigo, dado que el autor publica el panel pareado base vs. adaptador.

## Benchmarks y rendimiento

El autor publica un panel pareado de cuatro tareas de desarrollo con seed 7117, contexto de 32.768 tokens, temperatura 0.8, thinking desactivado y test externo por tarea. Ambas condiciones resolvieron 4/4 tareas.

| Tarea | Variante | Test externo | Llamadas | Rechazos | Tokens entrada | Tokens salida | Segundos servidor |
|---|---|---:|---:|---:|---:|---:|---:|
| ballot-transfer | Base | 1/1 | 8 | 1 | 16.353 | 2.018 | 23,55 |
| ballot-transfer | Pi RL | 1/1 | 8 | 1 | 15.992 | 1.501 | 17,61 |
| book-check-digit | Base | 1/1 | 8 | 1 | 16.930 | 1.730 | 20,32 |
| book-check-digit | Pi RL | 1/1 | 8 | 1 | 18.922 | 1.872 | 21,95 |
| build-waves | Base | 1/1 | 8 | 1 | 18.233 | 1.874 | 23,85 |
| build-waves | Pi RL | 1/1 | 6 | 0 | 10.242 | 816 | 10,61 |
| mixer-fade | Base | 1/1 | 5 | 0 | 8.450 | 999 | 11,91 |
| mixer-fade | Pi RL | 1/1 | 8 | 1 | 18.518 | 1.773 | 21,23 |
| Todas (4) | Base | 4/4 | 29 | 3 | 59.966 | 6.621 | 79,63 |
| Todas (4) | Pi RL | 4/4 | 30 | 3 | 63.674 | 5.962 | 71,40 |

El ahorro agregado es de 659 tokens de salida (10,0%) y 8,23 segundos de servidor. El mayor ahorro se produce en build-waves (1.874 → 816 tokens), mientras que mixer-fade consume 774 tokens mas con el adaptador. El autor advierte que el panel usa una semilla por tarea, que los intervalos binomiales exactos al 95% por brazo son 39,8–100% bajo supuesto de ensayos independientes, y que cuatro tareas dan evidencia limitada sobre otros proyectos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la configuracion medida usa una NVIDIA RTX A6000 de 48 GB con la variante GGUF AD-IQ4_XS del base de 35B.
- GPU recomendadas: NVIDIA RTX A6000 (medida por el autor); A100 y H100 son compatibles por VRAM pero no han sido medidas en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; un modelo MoE de 35B en IQ4_XS requiere del orden de 20 GB de VRAM, lo que queda fuera de GPUs de 16 GB y al limite en tarjetas de 24 GB, pero no hay medicion publicada en la informacion disponible.
- Opciones de despliegue: llama.cpp (build oficial en commit c1ba741, CUDA, compute capability 8.6) con `llama-server`; PEFT sobre el base para otros runners.
- Latencia y throughput: en el panel medido, 71,40 segundos de servidor para cuatro tareas de agente con 30 llamadas y 63.674 tokens de entrada acumulados; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-LoRA | 35B totales / 3B activos + LoRA | 32.768 (medido) | 4/4 tareas, 5.962 tokens salida | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen4-35B-A3B (base, sin adaptador) | 35B totales / 3B activos | 32.768 (medido) | 4/4 tareas, 6.621 tokens salida | Apache 2.0 | Hugging Face |
| Alternativas de agente de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa publicada es contra el propio modelo base. No hay datos de benchmarks estandar ni comparaciones con otros adaptadores de agente en la informacion disponible.

## Limitaciones y advertencias

- El adaptador no mejora la tasa de exito: gana cero soluciones y pierde cero respecto al base en el panel de cuatro tareas; su unico beneficio medido es la reduccion de tokens y tiempo.
- Evidencia limitada: una semilla por tarea y cuatro tareas seleccionadas; el autor reconoce que los intervalos de confianza son amplios (39,8–100%) y que no extrapolan a otros proyectos.
- En mixer-fade el adaptador consume 774 tokens mas que el base, por lo que el ahorro no es uniforme entre tareas.
- La evaluacion se hizo con thinking desactivado y hasta ocho peticiones por episodio; el comportamiento con thinking activado o con mas pasos no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un adaptador sobre Qwen4, hereda los sesgos del base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado; el modelo se evaluo contra tests externos, lo que mitiga pero no elimina el riesgo en produccion.
- Idioma: no se especifican idiomas soportados; la evaluacion se realizo en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- Requiere la build concreta de llama.cpp (commit c1ba741) y la variante GGUF AD-IQ4_XS con SHA-256 `d9215ed75d57d8026d11fdd832b273faa050149658faa5571b17944f46854759`; otras combinaciones no estan validadas.
- El adaptador se publica como LoRA de 102.400 parametros en safetensors; su uso fuera de Pi 0.74.2 o de llama.cpp no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF del base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- Fuente de llama.cpp usada en la medicion: https://github.com/ggml-org/llama.cpp/tree/c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06
- Papers, blogs y demos adicionales: no disponibles
