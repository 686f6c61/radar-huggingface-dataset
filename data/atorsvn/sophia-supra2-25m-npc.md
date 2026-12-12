# atorsvn/Sophia-Supra2-25M-NPC

## Resumen

Sophia-Supra2-25M-NPC es un modelo de lenguaje conversacional de muy pequeño tamano (25,37 millones de parametros) desarrollado por el usuario atorsvn y afinado a partir de SupraLabs/Supra2-Medium-Base, un modelo con arquitectura Qwen3. Su proposito es actuar como NPC (personaje no jugable) conversacional que se ejecuta integramente en el navegador mediante WebAssembly, sin necesidad de servidor ni conexion de red, con latencias de 55 a 122 ms por respuesta.

El modelo se presenta acompanado de un router hibrido neuro-simbolico (`sophia_router.js`) de micro-intenciones que aporta consistencia de personaje, recuerdo del nombre del usuario, hechos basicos del mundo, aritmetica exacta, reloj en vivo y tolerancia a errores tipograficos. Esta combinacion permite que un modelo de apenas 25M de parametros ofrezca un comportamiento conversacional util en un entorno de recursos extremadamente limitados.

Su relevancia actual reside en la demostracion de que es posible desplegar asistentes conversacionales con estado y capacidades de grounding en el propio cliente (navegador), sin backend, lo que abre la puerta a experiencias offline, privadas y de coste cero de inferencia. El modelo esta publicado bajo licencia Apache 2.0 y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (7 capas, 512 dim, rope_theta=10000.0) |
| Parametros totales | 25.371.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF y formato ASML v3 para WASM); safetensors en precision original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q6_K), ASML v3 (.asmbin para WebAssembly) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del modelo base Supra2-Medium-Base: un transformer de 7 capas con dimension oculta de 512, vocabulario de 16.384 tokens y `rope_theta` de 10000.0. Con 25,37M de parametros, se situa en el rango de los modelos "tiny" orientados a tareas acotadas y despliegue en dispositivos con recursos minimos.

El afinamiento se realizo sobre el dataset conversacional shubhamprakash108/simple-human-chat-10k, mezclado con turnos limpios de personaje Sophia, ejemplos de tolerancia a errores tipograficos y datos de grounding, resultando en 5.659 ejemplos de entrenamiento y 250 de validacion. La model card reporta una reduccion de la perdida de validacion de 3,2430 (modelo base) a 0,8593 tras la tercera epoca. El formato de prompt emplea etiquetas de contexto `<s>[CTX: {ctx}]`, seguido de `User:` y `Sophia:`, con BOS id 1 y EOS id 2. La decodificacion recomendada es temperatura 0,15, top_p 0,75 y top_k 8. El componente distintivo es el router neuro-simbolico externo (`sophia_router.js`), que intercepta micro-intenciones (aritmetica, hora, nombre de usuario, hechos) antes de delegar en el modelo, compensando asi la limitada capacidad parametrica del mismo.

## Capacidades

- Generacion de texto conversacional de un solo turno orientada a personaje (NPC).
- Consistencia de persona mediante el router externo de micro-intenciones.
- Recuerdo del nombre del usuario dentro de la sesion (gestionado por el router).
- Aritmetica exacta y consulta de reloj en vivo mediante componentes simbolicos.
- Tolerancia a errores tipograficos en la entrada del usuario.
- Ejecucion 100% local en navegador via WebAssembly, sin backend.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: unicamente ingles.
- Capacidades especiales: modo thinking, vision o audio no disponibles en el modelo (la sintesis de voz del Space asociado proviene de Pocket TTS de Kyutai, no del modelo).

## Casos de uso

- NPC en videojuegos web: el modelo puede integrarse en un juego HTML5/WebAssembly para dotar de dialogo a personajes no jugables sin servidor, aprovechando sus 55-122 ms de latencia por respuesta y su reducido tamano de 29,11 MiB.
- Asistentes embebidos offline: aplicaciones de escritorio o web que requieran conversacion basica sin conexion ni coste de inferencia en la nube, gracias a su ejecucion local en WASM.
- Demos educativas de IA en el navegador: permite ilustrar el funcionamiento de un LLM y de un router neuro-simbolico en entornos docentes sin infraestructura.
- Prototipado rapido de personajes conversacionales: el formato de prompt con contexto `[CTX: ...]` y el router permiten definir persona y hechos del mundo de forma sencilla para pruebas de UX.
- Kioscos o terminales interactivos de bajo coste: al ejecutarse en el cliente, se elimina la necesidad de GPU o backend, adecuado para dispositivos modestos.
- Investigacion sobre grounding en modelos pequenos: sirve como banco de pruebas para estudiar como un router simbolico compensa las limitaciones de un modelo de 25M de parametros en tareas de exactitud (aritmetica, hora, memoria de nombre).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (base) | 3,2430 |
| Perdida de validacion (epoca 3) | 0,8593 |
| Tasa de exito en evaluacion | 12/12 en Chromium WASM (0 errores de consola/pagina) |
| Latencia media WASM monohilo | 85,0 ms (rango 55-122 ms) |
| Tamano del modelo WASM (Q6_K) | 29,11 MiB |
| Tamano del GGUF Q6_K | 21 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q6_K (21 MB de pesos GGUF); en precision original los pesos safetensors ocupan aproximadamente 0,2 GB de repositorio.
- GPU recomendadas: no requiere GPU; disenado para ejecucion en CPU, incluido WebAssembly en navegador.
- Cabe en cualquier GPU consumer e incluso en CPU de movil o navegador de escritorio.
- Opciones de despliegue: llama.cpp, Ollama (via GGUF Q6_K), runtime `llm.asm` de SupraLabs para WebAssembly, y el Space de demostracion en navegador.
- Latencia y throughput: 85,0 ms de media por respuesta en WASM monohilo (rango 55-122 ms); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Sophia-Supra2-25M-NPC | 25,37M | No disponible | Apache 2.0 | WASM, llama.cpp, Ollama | Router neuro-simbolico, solo ingles |
| SupraLabs/Supra2-Medium-Base | 25,37M | No disponible | No disponible | llama.cpp, WASM | Modelo base sin afinamiento de personaje |
| Modelos tiny tipo Qwen3 (variantes <100M) | Variable | Variable | Variable | llama.cpp, WASM | Alternativas genericas sin router ni persona |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de 25M de parametros: capacidad de razonamiento y conocimiento del mundo muy limitada; depende del router externo para tareas de exactitud.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Longitud de contexto no especificada; probablemente muy reducida, lo que limita conversaciones largas.
- Riesgo de alucinacion elevado en preguntas abiertas o fuera del dominio de entrenamiento.
- La calidad conversacional depende en gran medida del router `sophia_router.js`; sin el, el comportamiento del modelo puede degradarse notablemente.
- Entrenado con un dataset pequeno (5.659 ejemplos), lo que puede introducir sesgos y limitar la diversidad de respuestas.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias sobre exactitud o idoneidad para produccion.
- Sin soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atorsvn/Sophia-Supra2-25M-NPC
- Demo en navegador (Space): https://huggingface.co/spaces/atorsvn/sophia-offline-super8
- Modelo base: https://huggingface.co/SupraLabs/Supra2-Medium-Base
- Organizacion SupraLabs: https://huggingface.co/SupraLabs
- Dataset de conversacion: https://huggingface.co/datasets/shubhamprakash108/simple-human-chat-10k
- Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
