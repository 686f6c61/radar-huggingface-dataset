# davnozdubv/functiongemma-ha-ru

## Resumen

functiongemma-ha-ru es un ajuste fino mediante LoRA del modelo FunctionGemma-270M, desarrollado por el usuario davnozdubv, orientado a la conversion de frases en ruso en llamadas a servicios de Home Assistant. El modelo transforma una orden hablada o escrita (por ejemplo, encender la luz del salon o fijar la temperatura del dormitorio) en una invocacion de funcion estructurada con el formato `call:nombre{json}`, lista para ser ejecutada por el sistema de domotica.

Se trata de un modelo compacto de 268 millones de parametros, distribuido en formato GGUF con cuantizacion Q8_0 (291 MB), pensado para ejecutarse localmente en hardware modesto como un NAS o un equipo x86_64 sin GPU. Su proposito no es conversacional general, sino actuar como capa de traduccion entre lenguaje natural ruso y la API de servicios de Home Assistant, con un consumo de recursos minimo y sin dependencia de internet.

Su relevancia radica en la combinacion de un tamano muy reducido con una precision alta en la tarea especifica: segun la model card, alcanza un 99,2 % de acierto en la identificacion del nombre de la herramienta y un 94,7 % en los argumentos exactos sobre un conjunto de 525 frases de validacion no vistas durante el entrenamiento. Esta especializacion lo hace adecuado para despliegues de domotica local donde la privacidad y la latencia importan mas que la amplitud de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma, ajustado con LoRA) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0 (GGUF); no se documentan otras |
| Idiomas soportados | Ruso (principal); ingles con rendimiento inferior |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma-270M, un transformer decoder-only de la familia Gemma especializado en function calling, y se ajusta mediante LoRA sobre un conjunto de datos compuesto por entidades reales de un hogar y formulaciones naturales en ruso. El corpus de entrenamiento cubre habitaciones, lamparas, luces nocturnas, tiras LED, cortinas, aires acondicionados, escenarios, televisores y canales. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Una innovacion destacable es la representacion de las herramientas: en lugar de esquemas JSON completos, los instrumentos se pasan como texto compacto con el formato `name(param,param)` en el mensaje de sistema. Segun la model card, el uso de esquemas JSON infla el prompt por encima de los 2000 tokens y degrada la capacidad del modelo para responder con el formato esperado. La salida se emite como un unico bloque delimitado por las etiquetas de llamada a funcion (`<start_function_call>` y `<end_function_call>`), lo que simplifica el parseo en el lado del cliente. No se menciona el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Traduccion de frases en ruso a llamadas de servicio de Home Assistant (`light.turn_on`, `climate.set_temperature`, etc.).
- Identificacion de entidades del hogar a partir de nombres y descripciones en lenguaje natural.
- Generacion de argumentos estructurados en JSON dentro del bloque de llamada a funcion.
- Function calling con un unico paso: una frase produce una llamada.
- Ejecucion local en CPU sin necesidad de GPU ni conexion a internet.
- Integracion con llama.cpp mediante `llama-server` y plantilla de chat de Gemma con `--jinja`.
- No soporta vision, audio ni modo de razonamiento extendido.
- No es una modelo conversacional: las consultas fuera del dominio de domotica devuelven respuestas vacias o sin sentido por diseno.

## Casos de uso

- Control por voz de la iluminacion: una frase como "enciende la luz del salon" se convierte en `light.turn_on` con la entidad `light.zal`, permitiendo integrar el modelo en un asistente de voz local que ejecute la accion sin salir a la nube.
- Gestion de climatizacion: ordenes de temperatura dirigidas a entidades `climate.*` se traducen en llamadas `climate.set_temperature` con los argumentos correctos, util en instalaciones donde se quiere evitar depender de servicios externos.
- Automatizacion de cortinas y persianas: el modelo reconoce referencias a estores y cortinas y emite la llamada de servicio correspondiente, lo que facilita asistentes de voz para routines de apertura y cierre.
- Control de television y canales: las frases sobre encender el televisor o cambiar de canal se mapean a las entidades y servicios configurados, integrable en un mando por voz domestico.
- Ejecucion de escenarios: la peticion de activar un escenario del hogar se transforma en la llamada de servicio de escena adecuada, lo que permite encadenar rutinas complejas con una sola frase.
- Despliegue en NAS o mini-PC sin GPU: al ejecutarse en CPU con llama.cpp y ocupar 291 MB en Q8_0, el modelo cabe en dispositivos de bajos recursos y responde en 200-400 ms por llamada, adecuado para asistentes de domotica siempre activos.
- Integracion con Home Assistant mediante hass-universal-llm-assist: esa integracion descarga el modelo, levanta llama-server y convierte la voz en comandos con confirmacion y posibilidad de deshacer, lo que simplifica la puesta en produccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card, medidos sobre frases de validacion no incluidas en el entrenamiento:

| Conjunto de evaluacion | Nombre de herramienta correcto | Argumentos exactos |
|---|---|---|
| 22 frases (primera ejecucion) | 22/22 | 22/22 |
| 525 frases sobre dispositivos reales | 521/525 (99,2 %) | 497/525 (94,7 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La latencia indicada por el autor es de 200-400 ms por llamada en CPU, inferior con el servidor ya caliente.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en Q8_0 el archivo pesa 291 MB y la inferencia puede ejecutarse integramente en CPU.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU compatible con llama.cpp puede acelerar la inferencia, pero no se documentan requisitos.
- Cabe en cualquier equipo consumer: NAS, mini-PC x86_64 o Raspberry Pi de gama alta, siempre que disponga de RAM suficiente para el contexto configurado.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--ctx-size 16384 --threads 4` y plantilla de chat de Gemma con `--jinja`. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia: 200-400 ms por llamada en CPU; menor con el servidor precalentado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| functiongemma-ha-ru | 268 M | 16384 | Function calling para Home Assistant en ruso | Gemma Terms of Use | GGUF en Hugging Face |
| FunctionGemma-270M (base) | 270 M | no disponible | Function calling general | Gemma Terms of Use | Hugging Face |
| Modelos de function calling de mayor tamano (p. ej. familias de 7B) | 7 B o superior | variable | Function calling general | variable | Hugging Face |

La comparacion con alternativas de mayor tamano no puede cuantificarse porque no se han publicado resultados de benchmarks comparables en la informacion disponible. Frente a su modelo base, la diferencia principal es la especializacion en entidades y formulaciones rusas de domotica y el formato de herramientas en texto compacto.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ruso; las frases en ingles se comprenden peor.
- No es una modelo conversacional: ante preguntas fuera del dominio del hogar responde vacio o con contenido sin sentido, algo intencionado y que la integracion descarta.
- Las fechas relativas y los dias de la semana son un punto debil; se recomienda gestionarlos mediante reglas externas.
- Riesgo de alucinacion en entidades o argumentos no presentes en el conjunto de entrenamiento; la validacion contra el catalogo real de Home Assistant es imprescindible en produccion.
- El formato de herramientas debe pasarse como texto `name(param,param)`; el uso de esquemas JSON degrada el comportamiento y puede provocar respuestas no conformes.
- El uso comercial esta sujeto a los Gemma Terms of Use, que imponen obligaciones adicionales respecto a licencias permisivas.
- El modelo es una derivacion de FunctionGemma; se deben respetar las condiciones de la licencia Gemma al redistribuirlo.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla del conjunto de validacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davnozdubv/functiongemma-ha-ru
- Integracion para Home Assistant: https://github.com/davnozdu/hass-universal-llm-assist
- Modelo base FunctionGemma-270M: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
