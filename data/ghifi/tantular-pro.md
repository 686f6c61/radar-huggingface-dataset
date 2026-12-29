# ghifi/tantular-pro

## Resumen

Tantular Pro es un paquete de configuración (receta) publicado por el usuario ghifi sobre el modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. Su autor lo describe como un asistente orientado primero al indonesio para documentos, análisis y código, pensado para ejecutarse en servidor propio mediante Ollama. La versión Pro es la variante grande de Tantular, un modelo previo del mismo autor orientado a portátiles.

El interés de Tantular Pro no reside en los pesos, que provienen íntegramente de Qwen, sino en el system prompt y los parámetros de muestreo incluidos en un `Modelfile`: respuestas en el idioma del usuario con indonesio profesional, formato de salida estricto (por ejemplo JSON sin texto adicional), instrucciones explícitas contra la invención de datos y ajustes de muestreo (temperatura 1.0, top-p 0.95, top-k 20) tomados de la recomendación de Qwen para el modo de razonamiento.

Es relevante ahora por su enfoque en despliegue local y privado con flujos de agentes de código (OpenCode, Tantular Coder), contexto de 32 768 tokens y una licencia Apache 2.0 heredada del modelo base. El autor lo validó en una única GPU NVIDIA A40 de 48 GB, con resultados propios muy preliminares de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35 000 millones (35B), segun el identificador del modelo base |
| Parametros activos | 3 000 millones (A3B), segun el identificador del modelo base |
| Longitud de contexto | 32 768 tokens (configurado en la receta) |
| Tipos de cuantizacion | No disponible de forma explícita; la distribucion en Ollama ocupa aproximadamente 37 GB |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Gestionado por Ollama (descarga desde la biblioteca de Ollama); el repositorio de Hugging Face contiene el `Modelfile`, no pesos |
| Longitud maxima de respuesta | 16 384 tokens, incluyendo razonamiento |
| Muestreo recomendado | Temperature 1.0, top-p 0.95, top-k 20 |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: cuantizado) |

## Arquitectura y entrenamiento

Tantular Pro no incorpora entrenamiento adicional: es Qwen4-35B-A3B redistribuido con un system prompt y ajustes de inferencia propios. El modelo base es un transformer de tipo mezcla de expertos con 35B de parámetros totales y 3B activos por token, según la convención de nombres A3B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

La innovación aportada por la receta es de comportamiento, no de arquitectura. El system prompt fuerza cuatro propiedades: responder en el idioma del usuario (con indonesio claro y profesional), devolver exactamente el formato solicitado (por ejemplo únicamente JSON), instruir al modelo para no inventar cifras, nombres, fuentes, código ni resultados de pruebas, y operar con 32 768 tokens de contexto y un máximo de 16 384 tokens de salida incluyendo razonamiento. El muestreo configurado replica la recomendación de Qwen para el modo de razonamiento. El autor advierte que las aplicaciones que envían su propio system prompt (Tantular Coder y OpenCode) sustituyen esta receta, por lo que sus pruebas de código no aíslan el efecto del prompt indonesio.

## Capacidades

- Generación de texto en indonesio e inglés, con preferencia por responder en el idioma del usuario.
- Formato de salida estricto: JSON sin texto adicional cuando así se solicita.
- Razonamiento de múltiples pasos mediante modo de razonamiento configurable (activado con temperatura 1.0, top-p 0.95, top-k 20; desactivable para respuestas rápidas).
- Programación: completado de código en Python y JavaScript, según las pruebas propias del autor.
- Uso como agente de código en terminal y escritorio mediante OpenCode y Tantular Coder (este último en fase alfa para macOS).
- Comportamiento orientado a honestidad: instrucciones explícitas para no inventar números, nombres, fuentes, código ni resultados de pruebas.
- Tareas de oficina y análisis de documentos con contexto de 32 768 tokens.
- No se documentan capacidades de visión, audio ni tool calling o function calling específicas.

## Casos de uso

- Asistencia documental en indonesio: redacción y análisis de documentos de oficina con un contexto de 32 768 tokens, aprovechando el prompt que prioriza indonesio profesional y claro.
- Generación de salidas JSON para integración con sistemas: el autor midió 3 aciertos adicionales sobre el modelo base en una tarea que exigía JSON sin envoltorio, lo que hace la receta adecuada para pipelines que parsean respuestas.
- Agente de código local en OpenCode: el modelo se detecta automáticamente desde Ollama; conviene fijar permisos de edición y shell en `"ask"` para que no modifique archivos ni ejecute comandos sin confirmación.
- Programación remota con Ollama en servidor alquilado: OpenCode en local contra un servidor de 48 GB mediante túnel SSH (`-L 11435:127.0.0.1:11434`), manteniendo Ollama fuera de internet, ya que por defecto no exige contraseña.
- Completado de código asistido en Python y JavaScript: en las pruebas del autor obtuvo 87-89 de 100 con razonamiento activado y 68 de 100 con razonamiento desactivado y límite de 768 tokens.
- Despliegue soberano de un asistente en una A40 de 48 GB: único hardware validado por el autor, adecuado para organizaciones que no quieren enviar documentos a servicios en la nube.
- Entornos con requisitos de licencia permisiva: Apache 2.0 permite uso comercial e integración en productos propietarios.

## Benchmarks y rendimiento

Resultados propios del autor (diciembre de 2026), descritos como indicativos y de alcance limitado:

| Prueba | Modelo y ajustes | Resultado |
|---|---|---|
| Tareas cortas de oficina y formato (10 tareas, 3 ejecuciones, verificación por programa) | Tantular Pro | 30 de 30 |
| Tareas cortas de oficina y formato | Qwen4-35B-A3B sin receta | 26 de 30 |
| Completado de código (50 Python + 50 JavaScript) | Tantular Pro, razonamiento desactivado, 768 tokens de salida | 68 de 100 |
| Completado de código | Tantular Pro, razonamiento activado, 16 384 tokens, temperatura 0 | 87 y 89 de 100 (dos ejecuciones) |
| Completado de código | Prompt y muestreo de Tantular Pro enviados a Qwen4 alojado | 91 de 100 |
| Completado de código | Qwen4 sin receta en el mismo servidor, 768 tokens, temperatura 0 | 86 de 100 |
| Completado de código (referencia) | Gemini Neon | 96 de 100 |
| Completado de código (referencia) | Gemini Helium | 97 de 100 |
| Tareas difíciles de código en Tantular Coder (12 tareas, 3 ejecuciones) | Pesos base, razonamiento activado, temperatura 1, contexto 65 536, hasta 8 192 tokens por respuesta | 16 de 36 intentos (6/12, 4/12, 6/12) |

Notas del autor: la diferencia entre 91 y 86 no es estadísticamente clara (p de McNemar exacta = 0.18) y ambas ejecuciones usaron ajustes distintos; la ejecución de 89 cargó el modelo completo en la GPU; las pruebas con Gemini usaron otros servidores y sin system prompt; dos intentos de Tantular Coder perdieron la conexión y contaron como fallo. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el autor indica una descarga de aproximadamente 37 GB desde Ollama, tamaño coherente con los 35B de parámetros en cuantización de 8 bits; no se detalla el esquema de cuantización.
- GPU validada: una NVIDIA A40 de 48 GB, única configuración probada según el autor.
- Los modelos de la familia expuesta por OpenCode como referencia competitiva (Gemini Neon y Helium) no sirven de guía de memoria; el autor no indica otras GPUs compatibles.
- No hay confirmación de que quepa en GPU de consumo (por ejemplo RTX 4090 de 24 GB); el tamaño de la descarga sugiere que no cabe en una sola tarjeta de 24 GB sin offloading.
- Despliegue: Ollama es la vía soportada (`ollama run ghifidanukusumo/tantular-pro:35b` o construcción local con `ollama pull qwen4:35b-a3b` y `ollama create`). No se documenta vLLM, llama.cpp, TGI ni otras opciones.
- Latencia y throughput: no disponibles. El autor advierte que, con el razonamiento activado, una pregunta difícil puede tardar minutos (el texto original queda cortado en este punto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de codigo del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tantular Pro (receta sobre Qwen4-35B-A3B) | 35B totales, 3B activos | 32 768 tokens | 87-89 de 100 con razonamiento; 68 de 100 sin razonamiento y 768 tokens | Apache 2.0 | Ollama y Hugging Face (solo receta) |
| Qwen4-35B-A3B base | 35B totales, 3B activos | No disponible | 86 de 100 alojado con 768 tokens y temperatura 0; 16 de 36 en tareas difíciles | Apache 2.0 (segun la receta derivada) | Hugging Face, Ollama (`qwen4:35b-a3b`) |
| Gemini Neon (referencia) | No disponible | No disponible | 96 de 100 | Propietaria | Servicio alojado |
| Gemini Helium (referencia) | No disponible | No disponible | 97 de 100 | Propietaria | Servicio alojado |

No hay datos comparativos de parametros, contexto ni licencia para los modelos Gemini en la informacion disponible. El propio autor advierte que, para código, no se debe esperar que Tantular Pro supere a Qwen4 sin receta: la receta ayuda principalmente en idioma y formato de respuesta.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son de Qwen y las capacidades subyacentes también; la diferencia está solo en el prompt y el muestreo.
- Comete errores y puede declarar que un trabajo está hecho cuando no lo está; hay que revisar respuestas y código.
- En código no se espera mejor rendimiento que el Qwen4 base; la mejora principal es de idioma y formato.
- Con razonamiento desactivado y un límite corto de salida, la puntuación en código cae marcadamente (68 frente a 87-89).
- Con razonamiento activado, una pregunta difícil puede tardar minutos, lo que afecta a la latencia en produccion.
- La receta solo se aplica si la aplicación no envía su propio system prompt; Tantular Coder y OpenCode lo sustituyen.
- Ollama no exige contraseña por defecto: exponerlo a internet sin tunel SSH ni autenticacion expone el servidor.
- En despliegue remoto, el código y los archivos que lee el modelo se envían al servidor remoto; un servidor alquilado cuesta incluso inactivo.
- OpenCode permite por defecto editar archivos y ejecutar comandos sin confirmación; hay que configurar permisos en `"ask"`.
- Diferencias de rendimiento reportadas son preliminares: 10 tareas en oficina, 100 en código y 36 intentos en tareas difíciles; la comparativa con Qwen4 alojado no es estadísticamente concluyente (p = 0.18) y usa ajustes distintos.
- Idiomas limitados a indonesio e inglés; no se documentan otros.
- Tantular Coder está en fase alfa y solo para macOS.
- Contexto operativo de 32 768 tokens en la receta, aunque las pruebas de Tantular Coder usaron 65 536 con su propio prompt.
- No se especifica la cuantización exacta de la distribucion de Ollama ni se han probado GPUs distintas de la A40.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghifi/tantular-pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version para portatiles: https://huggingface.co/ghifi/tantular
- Distribucion en Ollama: https://ollama.com/ghifidanukusumo/tantular-pro
- Repositorio Tantular Coder: https://github.com/ghifiardi/tantular-coder
- Descarga de OpenCode: https://opencode.ai/download
- Resultados y pasos completos (ingles): https://tantular.ai/research/tantular-pro/en
- Resultados y pasos completos (indonesio): https://tantular.ai/research/tantular-pro
- Pasos de despliegue en la nube (ingles): https://tantular.ai/research/tantular-pro/en#cloud
- Pasos de despliegue en la nube (indonesio): https://tantular.ai/research/tantular-pro#cloud
- Requisito de Ollama para el despliegue: https://ollama.com
- Esquema de configuracion de OpenCode: https://opencode.ai/config.json
