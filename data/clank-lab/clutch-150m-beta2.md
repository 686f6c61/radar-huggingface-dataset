# Clank-Lab/Clutch-150M-beta2

## Resumen

Clutch 150M beta 2 es un modelo de decisión (router) desarrollado por Clank-Lab que enruta cada petición entre dos generadores locales: Clink 2B y Clanker 4B. No es un modelo generativo ni de chat: actúa como clasificador que devuelve un "tier" (nivel) que el cliente de inferencia del usuario debe conectar manualmente a uno de los dos modelos. El problema que resuelve es el coste computacional de usar siempre el modelo grande, enrutando peticiones simples al modelo pequeño y reservando el grande para las que se benefician de mayor capacidad.

La pieza entrenable propia es una cabeza de enrutamiento de 54 KB basada en SVD y regresión ridge, que consume las representaciones de un encoder de 150M parámetros (Vela 3.1 Pico de vllm-sr, descargado por separado) y estima la ganancia de precisión esperada al usar el modelo de 4B. El repo solo incluye la cabeza y el código que la usa; ninguno de los dos generadores está incluido. Se publica como beta y con licencia Apache 2.0.

La relevancia actual está en la gestión de costes en despliegues locales de IA: según la evaluación del autor con validación cruzada de cinco pliegues sobre 590 pares de resultados, Clutch beta 2 acierta 524 veces frente a 527 del uso fijo de Clanker 4B, con una reducción estimada del tiempo de respuesta del 18,4% de media y solo 2,1% en la mediana. El propio autor señala que no alcanza su objetivo del 20% de mejora en mediana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de enrutamiento (SVD y regresión ridge) sobre encoder de 150M parámetros Vela 3.1 Pico |
| Parametros totales | 54 KB en la cabeza de enrutamiento; el encoder Vela 3.1 Pico de 150M se descarga por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Lee hasta 1.024 caracteres y 256 tokens del prompt |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (cabeza y encoder Vela) |
| Formato de pesos | Cabeza y código en el repo; encoder Vela descargado por separado vía Hugging Face Hub (revisión 8d64b784777d2cf7d5527a0edab769bc323c84c1) |

## Arquitectura y entrenamiento

Clutch beta 2 no es un transformer generativo: combina un encoder de 150M parámetros (Vela 3.1 Pico, sin modificar) con una cabeza pequeña de enrutamiento que aplica SVD y regresión ridge sobre las representaciones del encoder para estimar la ganancia de precisión al usar el modelo grande (Clanker 4B). Si el valor estimado es 0,08 o superior, el router selecciona Clanker; si es inferior, selecciona Clink 2B. El autor advierte que ese valor no es una probabilidad.

El entrenamiento de la cabeza se hizo sobre 590 pares de resultados con validación cruzada de cinco pliegues agrupada por prompt normalizado; la versión final de la cabeza se ajustó con los 590 resultados completos. Además, hay reglas deterministas que saltan la estimación: si el prompt contiene palabras clave de código, si hay herramientas adjuntas (n_tools) o si hay imagen (has_image), la petición va directamente a Clanker. Este último es importante porque el router no ve píxeles de imagen. Con --max-tokens 512 (o max_tokens en Python/JSON) se activa una guarda que, en límites de salida de hasta 1.024 tokens, envía directamente a Clanker las peticiones de razonamiento paso a paso y las de opción múltiple reconocidas.

## Capacidades

- Enrutamiento de peticiones entre dos generadores locales (Clink 2B y Clanker 4B) devolviendo un tier que el cliente conecta al modelo correspondiente.
- Detección de palabras clave de código, conteo de herramientas adjuntas (n_tools) e indicador de imagen (has_image) para saltar directamente a Clanker.
- Guarda por presupuesto corto de salida (--max-tokens 512) que deriva razonamiento paso a paso y preguntas de opción múltiple al modelo grande.
- Operación en modo línea de comandos: sin argumentos, lee un objeto JSON por línea y escribe una decisión por línea; también ofrece la función `route` importable en Python.
- Operación offline tras la primera descarga mediante HF_HUB_OFFLINE=1.
- No es un modelo de chat, no genera texto y no funciona en Ollama ni en llama.cpp según indica el autor.
- No hay soporte de tool calling implementado por el modelo en sí; n_tools es una señal de entrada para la regla de enrutamiento.
- Multilingüe: no disponible; no se documenta el conjunto de idiomas.

## Casos de uso

- Enrutamiento de tráfico local entre dos modelos de generación: la cabeza devuelve un tier y el cliente de inferencia envía la petición a Clink 2B o Clanker 4B según corresponda, reduciendo el coste medio de inferencia sin bajar apenas la precisión (524 aciertos frente a 527 del uso fijo del 4B en la evaluación del autor).
- Reducción de coste en servicios de preguntas y respuestas cortas: el router lee hasta 1.024 caracteres y 256 tokens del prompt y decide si la petición justifica el modelo grande, lo que es adecuado para peticiones fácticas y concisas.
- Filtro previo en asistentes de código: las palabras clave de código se enrutan directamente a Clanker 4B, lo que evita errores de enrutamiento en tareas de programación donde el modelo pequeño suele rendir peor.
- Orquestación con salida acotada: cuando el generador tiene un límite de salida de 512 o 1.024 tokens, la guarda --max-tokens 512 deriva razonamiento paso a paso y preguntas de opción múltiple al modelo grande, evitando truncamientos como los 57 de Clanker y 62 de Clink que el autor observó en su conjunto de desarrollo de 80 prompts.
- Modo servidor en línea sobre stdin/stdout: el CLI en modo JSON por línea permite integrarlo como filtro intermedio en pipelines locales sin levantar una API HTTP.
- Análisis de tráfico con herramientas o imágenes: al declarar n_tools o has_image, el router deriva esas peticiones a Clanker de forma determinista, simplificando la política de enrutamiento en aplicaciones que mezclan texto, herramientas y visión.
- Evaluación interna de políticas de enrutamiento: la salida `tier` y el score estimado permiten registrar decisiones y analizar el reparto entre modelos, útil para afinar umbrales de enrutamiento en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor (590 tareas, validación cruzada de cinco pliegues agrupada por prompt normalizado):

| Política de enrutamiento | Aciertos (de 590) |
|---|---:|
| Siempre Clanker 4B | 527 |
| Clutch beta 2 (sin guarda) | 524 |
| Clutch beta 2 con guarda (--max-tokens 512) | 517 |

Estimación de tiempo de respuesta frente a usar siempre Clanker: 18,4% menor de media, 2,1% menor en mediana (objetivo del autor: 20% de reducción de mediana; no alcanzado). En un conjunto de desarrollo separado de 80 prompts de matemáticas y opción múltiple, beta 1 acertó 13 frente a 20 de Clanker y 10 de Clink; con 512 tokens, 57 respuestas de Clanker y 62 de Clink alcanzaron el límite, y la nueva guarda enrutó los 80 a Clanker sin ganancia de velocidad.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repo de Clutch ocupa 0,0 GB: la cabeza de enrutamiento son 54 KB y no necesita GPU por sí misma.
- Se debe descargar el encoder Vela 3.1 Pico de 150M parámetros, que sí puede ejecutarse en CPU o en cualquier GPU consumer; el autor no publica requisitos de VRAM ni latencia.
- Los generadores enrutados (Clink 2B y Clanker 4B, en GGUF según los enlaces del autor) no forman parte del repo y se conectan en el cliente de inferencia; el autor no detalla sus requisitos de hardware.
- Opciones de despliegue: CLI en Python 3.12 con huggingface-hub 2.7.0 y modo JSON por línea; también importable en Python mediante `route`. El autor indica explícitamente que no funciona en Ollama ni en llama.cpp.
- Latencia y throughput: no disponibles; el autor solo publica mejoras relativas estimadas (18,4% de media y 2,1% de mediana frente a usar siempre Clanker) sin valores absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clutch 150M beta 2 | Cabeza de enrutamiento sobre encoder | 54 KB + encoder 150M | 1.024 caracteres / 256 tokens | Apache 2.0 | Hugging Face, beta |
| Vela 3.1 Pico | Encoder base | 150M | no disponible | Apache 2.0 | Hugging Face, descarga separada |
| Clink 2B v1.0 GGUF | Generador enrutado | 2B | no disponible | no disponible en la información | Hugging Face (GGUF) |
| Clanker 4B v1.0 GGUF | Generador enrutado | 4B | no disponible | no disponible en la información | Hugging Face (GGUF) |

No hay datos de benchmarks comparables de terceros en la información disponible. Los dos generadores enrutados son los modelos de referencia inmediatos que el propio autor usa como alternativa fija.

## Limitaciones y advertencias

- Es una beta y no un modelo de chat: no genera texto y no funciona en Ollama ni en llama.cpp.
- El router solo lee hasta 1.024 caracteres y 256 tokens; los prompts largos o ambiguos pueden enrutarse mal.
- El score de la regresión ridge no es una probabilidad; el umbral es 0,08 y no se calibra como confianza.
- La guarda de --max-tokens 512 no fija el presupuesto del generador; solo comunica al router el límite esperado, y en el conjunto de desarrollo de 80 prompts la guarda lo mandó todo a Clanker sin ganancia de velocidad.
- Los resultados de validación son del propio autor y el conjunto de guarda se usó para informar la regla, por lo que no establece generalización; la mejora de tiempo mediana (2,1%) queda muy lejos del objetivo del 20%.
- El router no ve píxeles de imagen: has_image solo evita que peticiones con imagen se enruten al modelo pequeño, no analiza la imagen.
- Arranques en frío, intercambio de modelos y tráfico real pueden alterar las cifras publicadas; el autor lo advierte explícitamente.
- La primera decisión descarga el encoder Vela y ejecuta código Python personalizado de una revisión concreta (8d64b784777d2cf7d5527a0edab769bc323c84c1); conviene revisar esa revisión antes de usarlo en producción.
- Licencia Apache 2.0 para la cabeza y el encoder, pero las licencias de Clink 2B y Clanker 4B no constan en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponibles en la información publicada.
- Riesgo de alucinación: no aplica directamente al router al no generar texto, pero sí a los generadores que enruta.

## Enlaces

- Hugging Face: https://huggingface.co/Clank-Lab/Clutch-150M-beta2
- Encoder Vela 3.1 Pico: https://huggingface.co/vllm-sr/vela3.1-pico-150m
- Revisión fijada del encoder: https://huggingface.co/vllm-sr/vela3.1-pico-150m/tree/8d64b784777d2cf7d5527a0edab769bc323c84c1
- Clink 2B v1.0 GGUF: https://huggingface.co/Clank-Lab/Clink-2B-v1.0-GGUF
- Clanker 4B v1.0 GGUF: https://huggingface.co/Clank-Lab/Clanker-4B-v1.0-GGUF
