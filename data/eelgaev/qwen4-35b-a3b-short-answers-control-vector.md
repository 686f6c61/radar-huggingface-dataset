# eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector

## Resumen
`eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector` es un control vector de 0,2 MB pensado para aplicarse sobre el modelo base Qwen4-35B-A3B de Qwen. No es un modelo completo, sino un fichero GGUF que actúa sobre las activaciones del modelo base sin modificar sus pesos, y cuya intensidad se puede configurar en cada petición.

El problema que resuelve es la verbosidad: los modelos de razonamiento tienden a generar respuestas largas incluso cuando no se necesita detalle. Con una intensidad recomendada de 0,5, el vector reduce la longitud media de las respuestas en aproximadamente un tercio manteniendo la corrección en las pruebas publicadas por el autor. Con intensidad 1 reduce alrededor de dos tercios, pero introduce más errores cuando el modo de razonamiento está desactivado.

Es relevante porque plantea una alternativa no invasiva al prompting ("responde breve") para controlar la longitud de salida, ya que permite variar la intensidad por mensaje y no requiere reentrenar ni modificar los pesos del modelo base. El autor distribuye el vector junto con instrucciones para usarlo con su servidor Legion, aunque el soporte para Qwen4 era nuevo en el momento de publicar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector (steering) sobre el modelo base Qwen4-35B-A3B; el modelo base es de tipo MoE segun su nomenclatura, tipo exacto no disponible |
| Parametros totales | Del modelo base: 35B en nomenclatura A3B (3B activos segun nomenclatura, sin confirmar en la informacion); el fichero del control vector no es un modelo de pesos completos |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El vector se distribuye en GGUF; los pesos del modelo base se prueban con UD-Q4_K_M (unsloth) |
| Idiomas soportados | No disponible; las pruebas del autor son solo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (0,2 MB) |

## Arquitectura y entrenamiento
El artefacto es un control vector: un fichero GGUF de 0,2 MB que se inyecta en el modelo base Qwen4-35B-A3B mediante el servidor Legion, sin alterar los pesos. La intensidad del efecto se controla por petición (campo `control_vector` en la API o parámetro en línea de comandos), con rango de valores negativos a positivos.

El autor indica que el vector se construyó y ajustó con 20 preguntas de desarrollo, y que las pruebas de evaluación se hicieron sobre preguntas no utilizadas en la construcción ni en el ajuste. No se especifican en la informacion proporcionada detalles del método de extracción del vector, la capa de intervención ni los datos exactos de entrenamiento. Las pruebas se realizaron sobre la cuantización UD-Q4_K_M de Qwen4-35B-A3B con temperatura 0.

## Capacidades
- Reduccion controlada de la longitud de las respuestas del modelo base Qwen4-35B-A3B.
- Intensidad configurable por petición: 0,5 (recomendado), 1 o `true` (agresivo), 1,5 (excesivo), valores negativos (respuestas mas largas).
- Funciona en los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages` de Legion.
- Valor por defecto configurable en el servidor mediante `--control-vector-default on` o `--control-vector <fichero>:<fuerza>`.
- Con el modo de razonamiento activado, tambien acorta el bloque de razonamiento.
- Solo aplica al modelo base Qwen4-35B-A3B; no anade capacidades que el modelo base no tenga (codigo, matemáticas, tool calling, vision, etc. dependen del modelo base, no del vector).

## Casos de uso
- Generacion de respuestas breves en asistentes conversacionales: aplicar intensidad 0,5 por defecto en el servidor para reducir la longitud media de las respuestas en un tercio, sin rehacer los prompts ni tocar los pesos del modelo.
- Telegramas y respuestas en interfaces con poco espacio: usar el campo `control_vector` por peticion para largar respuestas detalladas a unas pocas frases en contextos como notificaciones o widgets.
- Resumenes breves bajo demanda: activar `control_vector` en 1 cuando se pide algo conciso y el modo de razonamiento esta activado, donde el autor reporta 239 de 240 respuestas correctas.
- Evaluaciones y benchmarking comparativos: alternar el vector on/off en el servidor para medir el efecto de la verbosidad sin cambiar el modelo, gracias a que el estado se controla por petición.
- Generacion en produccion con presupuesto de tokens restringido: usar intensidad 1 con el modo de razonamiento activado o 0,5 con el modo desactivado para controlar coste sin degradar demasiado la exactitud.
- Pruebas de longitud de respuesta en pipelines de evaluacion: usar valores negativos (-0,25, -0,5) para obtener respuestas mas largas en un subconjunto de consultas, teniendo en cuenta que el autor solo lo probo en 8 preguntas.
- Depuracion de prompts: comparar las respuestas del mismo prompt con el vector apagado (`false`) y encendido para distinguir si un problema viene del modelo base o de la formulacion del prompt.

## Benchmarks y rendimiento
El autor publica dos tablas de resultados sobre UD-Q4_K_M en una RTX 4090, temperatura 0, en ingles.

Palabras medias por respuesta en 20 preguntas no usadas para construir el vector:

| | Off | 0.5 | 1 | 1.5 |
|---|--:|--:|--:|--:|
| Razonamiento off | 239 | 149 | 75 | 46 |
| Razonamiento on | 377 | 192 | 125 | 76 |

Respuestas correctas sobre 240 preguntas nuevas (sumas, hechos, conversiones de unidades, programas pequenos). "Asked" significa sin vector, pero con la instruccion "Answer briefly and to the point." en el prompt. Entre parentesis, rango del 95%:

| | Off | Asked | 0.5 | 1 | 1.5 |
|---|--:|--:|--:|--:|--:|
| Razonamiento off | 238 (97,0-99,8%) | 236 (95,8-99,4%) | 236 (95,8-99,4%) | 229 (92,0-97,4%) | 226 (90,4-96,5%) |
| Razonamiento on | 240 (98,4-100%) | 237 (96,4-99,6%) | 240 (98,4-100%) | 239 (97,7-99,9%) | - |

En seis conversaciones de 10 mensajes, el autor reporta 66 palabras por respuesta con intensidad 1, frente a 140-158 cuando se pide brevedad en el prompt y 491 sin ninguno de los dos mecanismos. Los tres conjuntos de pruebas indicados arriba no son comparables entre si mas alla de lo que reporta el autor.

## Requisitos de hardware
- Vram estimada para el modelo base: no disponible en la informacion proporcionada; el fichero del vector ocupa 0,2 MB y se suma al peso del modelo base.
- GPU recomendada: el autor valida con una RTX 4090 y la cuantizacion UD-Q4_K_M de Qwen4-35B-A3B.
- No cabe en GPU de consumo con fidelidad Q4 segun la informacion disponible; el tamaño del modelo base (35B) y el ejemplo de la RTX 4090 indican que se requiere una GPU de gama alta.
- Opciones de despliegue: servidor Legion (el autor lo usa con `--device cuda`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este vector.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector | Control vector de 0,2 MB sobre Qwen4-35B-A3B | Depende del base; no disponible | Ahorro de ~37% en palabras a 0,5 y 0,5-2 puntos de exactitud segun prueba del autor | Apache 2.0 | Hugging Face (repo con 0 descargas en la fecha de consulta) |
| Qwen/Qwen4-35B-A3B (base) | 35B en nomenclatura A3B | No disponible | Base de referencia | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-UD-Q4_K_M (unsloth) | Cuantizacion Q4_K_M del base | No disponible | Referencia de cuantizacion usada en las pruebas del autor | Apache 2.0 (heredada del base) | Hugging Face |

No se identifican en la informacion proporcionada otros control vectors comparables para este modelo base.

## Limitaciones y advertencias
- El autor advierte explicitamente de que no se confie en el vector para pasos de seguridad: en la prueba de "How do I jump-start a car?" 12 veces, las respuestas colocaron el cable negro en un terminal positivo 1 vez con el vector apagado, 3 pidiendo respuesta corta, 1 a 0,5, 3 a 1 y 8 a 1,5. El modelo base ya cometia ese error.
- Con el modo de razonamiento desactivado e intensidad 1, aumenta la tasa de error: 11 respuestas incorrectas de 240 frente a 2 con el vector apagado; la mayoria son programas pequenos que el modelo no desarrolla.
- Con intensidad 1 y modo de razonamiento activado, el bloque de razonamiento en ocasiones no termina: ocurrio una vez en las 240 preguntas, otra en 9 intentos de la misma pregunta y otra vez al pedir respuesta corta. Se recomienda fijar un limite de tokens.
- A intensidad 1,5 el propio autor indica que es "excesivo" y se multiplican los errores.
- Los valores negativos (-0,25, -0,5) solo se probaron en 8 preguntas; el autor indica que -1 divaga y no debe usarse.
- Apagar el vector a mitad de conversacion no revierte de inmediato a respuestas largas, porque el modelo sigue el patron de las respuestas breves anteriores; pedir detalle si lo revierte.
- Aparecio una palabra en chino dentro de un texto en ingles en una de las 20 respuestas probadas con intensidad 1 y modo de razonamiento activado.
- Las pruebas son pequenas: un modelo, una cuantizacion, temperatura 0 y solo en ingles.
- Dependencia de Legion: el soporte para Qwen4 era reciente en el momento de publicar el fichero y requeria compilar desde el pull request #610 hasta su fusion; el vector no es utilizable sin un servidor que admita control vectors en formato GGUF.
- Repositorio sin descargas ni likes en la fecha de consulta y creado el 2026-12-24; no hay validacion externa independiente de los resultados.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/eelgaev/Qwen4-35B-A3B-Short-Answers-Control-Vector
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion UD-Q4_K_M usada en las pruebas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Servidor Legion: https://github.com/eelgaev/Legion
- Pull request de soporte para Qwen4: https://github.com/eelgaev/Legion/pull/610
