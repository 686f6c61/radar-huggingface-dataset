# jawaid/kairos-1.7b-GGUF

## Resumen

Kairos 1.7B es un modelo de lenguaje compacto publicado por el usuario jawaid, derivado de Qwen/Qwen3-1.7B mediante un ajuste fino con LoRA mergeado y posteriormente cuantizado a 4 bits en formato GGUF (Q4_K_M). Su proposito no es el chat generalista, sino resolver cuatro tareas concretas de la aplicacion de gestion de tareas Kairos: convertir una nota en una tarea estructurada, actuar como asistente conversacional capaz de anadir tareas, extraer las cosas pendientes de una nota y transformar una linea sobre dinero en un asiento contable. En todos los casos la respuesta es JSON.

El modelo destaca por su huella reducida (un unico fichero de 1,1 GB) y por estar disenado para ejecutarse en un telefono mediante llama.cpp, lo que permite inferencia local sin conexion ni servidores. Con 1.700 millones de parametros y una ventana de contexto heredada de Qwen3, es una opcion viable para aplicaciones moviles o embebidas que necesiten extraccion estructurada de informacion con requisitos minimos de hardware.

Es relevante porque demuestra un patron habitual en modelos pequenos especializados: partir de una base multilingue solida, ajustarla con un dataset generado sinteticamente de 4.374 ejemplos y comprimirla a un formato portable. Su licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con ajuste fino LoRA mergeado y salida cuantizada |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B, sin dato explicito) |
| Tipos de cuantizacion | unica: Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kairos-multi2-1.7b-Q4_K_M.gguf`, 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, una arquitectura transformer densa, y sobre ella se aplica un ajuste fino con LoRA (rango 16, alpha 32) durante 3 epocas sobre 4.374 lecciones generadas sinteticamente. El dataset combina respuestas producidas por Qwen3-4B, conservadas solo cuando superaban comprobaciones automaticas de codigo, y respuestas generadas directamente por codigo, que conocen la respuesta correcta porque construyen la entrada a partir de ella. El entrenamiento se realizo en una GPU T4 de Colab. Tras el ajuste, el adaptador LoRA se mergeo en los pesos base y el resultado se cuantizo a 4 bits (Q4_K_M).

Como innovacion practica, el modelo esta disenado para trabajar con el formato de chat ChatML con el modo de razonamiento desactivado (bloque de etiquetas think vacio) y un mensaje de sistema especifico para cada una de las cuatro tareas. La salida debe restringirse a JSON compacto de una linea, que es el formato sobre el que fue entrenado. No se informa de tecnicas adicionales como decodificacion especulativa, atencion lineal ni refuerzo a partir de retroalimentacion humana.

## Capacidades

- Generacion de texto con salida estructurada en JSON.
- Conversion de notas de texto libre en tareas estructuradas de la aplicacion Kairos.
- Asistente conversacional de lista de tareas, con capacidad de anadir tareas dentro de la conversacion.
- Extraccion de elementos pendientes a partir de una nota larga.
- Interpretacion de lineas sobre dinero y conversion en asientos contables.
- Ejecucion local en movil mediante llama.cpp.
- Uso de modo de razonamiento desactivado (etiquetas think vacias).
- Limitado exclusivamente al ingles y a las cuatro tareas indicadas; no es un modelo de chat generalista.
- No se documentan capacidades de vision, audio, codigo, matematicas ni soporte de llamadas a herramientas generico.

## Casos de uso

- Gestion de tareas desde notas libres: el usuario escribe una nota en lenguaje natural y el modelo la convierte directamente en un objeto de tarea JSON, listo para ser insertado en la aplicacion Kairos.
- Asistente conversacional integrado: el modelo mantiene conversaciones multi-turno con la lista de tareas abiertas en el mensaje de sistema, pudiendo anadir nuevas tareas a medida que el usuario las dicta en lenguaje natural.
- Extraccion de pendientes de documentos: ante una nota o acta extensa, el modelo identifica las cosas por hacer y las devuelve como JSON, util para automatizar el traslado de informacion a la lista de tareas.
- Registro de gastos por voz o texto: una linea como un gasto expresado en lenguaje natural se transforma en un asiento contable estructurado, lo que facilita aplicaciones de finanzas personales sin necesidad de formularios.
- Inferencia en movil sin conexion: al pesar 1,1 GB y poder ejecutarse con llama.cpp, el modelo puede desplegarse en un telefono para que la aplicacion funcione completamente en local y sin datos enviados a terceros.
- Automatizacion de entrada de datos en aplicaciones de productividad: el formato de salida JSON compacto permite encadenar la respuesta del modelo a una base de datos o a un pipeline de API sin postprocesado complejo.
- Prototipado rapido de asistentes especializados: el patron de LoRA sobre base pequena con dataset sintetico se puede reutilizar para otros dominios con requisitos de hardware muy bajos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB a 1,5 GB en la configuracion Q4_K_M, sumando pesos (1,1 GB) y la ventana de contexto activa.
- GPU recomendadas: no es necesaria una GPU dedicada; puede ejecutarse en CPU. En entornos con GPU, cualquier modelo moderno como RTX 3060, RTX 4090, A100 o H100 tiene capacidad de sobra.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con mas de 2 GB de memoria, e incluso en telefonos moviles.
- Opciones de despliegue: llama.cpp (mencionado explicitamente en la model card), Ollama, y cualquier runtime compatible con GGUF como LM Studio o vLLM con soporte GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Idoneidad |
|---|---|---|---|---|---|
| Kairos 1.7B (este modelo) | 1.7B | no disponible | Q4_K_M (GGUF) | Apache 2.0 | Especializado en tareas JSON de Kairos, en movil |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | multiple | Apache 2.0 | Modelo generalista multilingue del que deriva |
| Qwen3-4B (mencionado como generador de datos) | 4B | no disponible | multiple | Apache 2.0 | Mayor capacidad general, mas pesado para movil |

## Limitaciones y advertencias

- Solo funciona en ingles; no se ha entrenado para otros idiomas.
- Solo cubre las cuatro tareas concretas de Kairos; no es un modelo de chat generalista y su comportamiento fuera de esas tareas no esta garantizado.
- El ajuste fino se realizo sobre 4.374 ejemplos sinteticos, lo que limita la diversidad de entradas vistas y aumenta el riesgo de fallos ante formatos inesperados.
- La salida debe restringirse a JSON compacto de una linea; si el usuario o el sistema no fuerzan ese formato, la calidad puede degradarse.
- Riesgo de alucinacion en campos de JSON no presentes en la entrada; no se documentan controles especificos mas alla de las comprobaciones automaticas durante el entrenamiento.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original, no medida en la informacion disponible.
- No se documenta la longitud de contexto efectiva tras el ajuste, por lo que en notas o conversaciones muy largas puede truncarse informacion.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes, pero conviene verificar el cumplimiento de la licencia de Qwen3-1.7B subyacente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jawaid/kairos-1.7b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
