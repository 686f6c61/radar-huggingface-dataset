# makes-sense/keyboard-36kb

## Resumen

`makes-sense/keyboard-36kb` es un modelo de lenguaje a nivel de caracter de apenas 35.856 parámetros, desarrollado por el equipo makes-sense, pensado para ejecutarse íntegramente dentro del firmware de un teclado mecánico (Keychron V1 con microcontrolador STM32L432 de 80 MHz, 128 KB de flash y 64 KB de RAM). No requiere software, red ni controladores en el ordenador anfitrión: el propio teclado sugiere el final de la palabra o la palabra siguiente como texto fantasma, corrige erratas de una edición y muestra en la retroiluminación las tres letras más probables a continuación.

El modelo resuelve tres tareas concretas de escritura predictiva (completar, corregir y predecir el siguiente carácter) con un presupuesto de cómputo extremo, y lo hace con reglas de decisión afinadas sobre líneas reservadas para no degradar la escritura correcta. Es relevante ahora porque demuestra que un transformer de 36 KB en 8 bits puede superar al autocompletado nativo de macOS en los cinco conjuntos de evaluación publicados, lo que abre la puerta a funciones de IA local en hardware embebido sin conexión ni dependencias externas.

Su hermano mayor en GPU es el profesor de 5B `makes-sense/keyboard-gemma4-e2b`, postentrenado con Halo para las mismas tareas, aunque añadir el texto del profesor al entrenamiento del alumno no cambió nada a 36 KB: el modelo pequeño aprende únicamente de texto tecleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `LlamaForCausalLM`, 5 capas, anchura 24, vocabulario de 43 símbolos a nivel de carácter |
| Parametros totales | 35.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits (pesos almacenados de cuantizados, formato MKS1 de 36.060 bytes); float32 en `model/` |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subcarpetas `model/` en float32 y `model-8bit/` en 8 bits); `packed/student.bin` en formato MKS1 para firmware |

## Arquitectura y entrenamiento

El modelo es un transformer causal `LlamaForCausalLM` de 5 capas con anchura 24 y un vocabulario de 43 símbolos a nivel de carácter, lo que le permite trabajar token por token sobre texto tecleado sin tokenizador BPE. La versión desplegada en el teclado es una cuantización a 8 bits almacenada de nuevo en float32 en `model-8bit/` y empaquetada en `packed/student.bin` (formato MKS1, 36.060 bytes). El repo ocupa 0,1 GB e incluye además una lista de 15.041 palabras (`packed/words.txt`, palabras comunes de chat ordenadas por frecuencia) y un guardián de 4 KB (`packed/guard.bin`) que combina un escáner de secretos con un clasificador lineal hasheado de abuso.

El entrenamiento se realizó sobre el dataset `makes-sense/keyboard-train` con texto tecleado, sin recurso al profesor de 5B: según la model card, añadir el texto del profesor al entrenamiento "no cambió nada a 36 KB". Las reglas de decisión (cuándo sugerir, hasta dónde, cuándo merece la pena una corrección) se afinan sobre líneas reservadas, y la evaluación se hace congelada sobre `makes-sense/keyboard-eval` con tres semillas de ítems. Se entrenaron cinco semillas (42 más otras cuatro) para comprobar que los resultados no dependen de una única ejecución. La inferencia en el chip tarda 6,0 ms por paso del modelo tras los cambios de Robert Ritz (antes 11,2 ms), y el firmware reproduce las decisiones del código Python en 2.000 de 2.000 completados y 2.000 de 2.000 arreglos sobre datos reservados.

## Capacidades

- Generación de texto a nivel de carácter para completar palabras o predecir la palabra siguiente tras una pausa breve.
- Corrección de erratas de una edición: mientras se escribe una palabra ausente de la lista, pondera las palabras listadas a una edición de distancia y, si una gana, reescribe la palabra al pulsar espacio.
- Predicción de los tres caracteres más probables a continuación, reflejados en la retroiluminación del teclado.
- Detección de secretos (PIN, número de tarjeta, clave API) y de mensajes abusivos mediante un guardián de 4 KB en placa, que retiene el envío de Enter hasta una segunda pulsación.
- Modos de sugerencia conmutables con Fn + Espacio: texto fantasma, solo Tab (para terminales) y apagado.
- Ejecución completamente local en el firmware del teclado, sin host, red ni controladores.
- Sin soporte de tool calling, agentes, visión ni audio: el alcance es la escritura predictiva en inglés.

## Casos de uso

- Escritura diaria en chat: el modelo sugiere el resto de la palabra o la siguiente tras una pausa, ahorrando +0,246 pulsaciones por indicación en chat frente a las +0,039 del autocompletado de macOS. Es adecuado porque su ventana de decisión es corta y el coste es de 6,0 ms por paso en el propio microcontrolador.
- Redacción de mensajes de commit: en este conjunto el cambio frente a macOS es de +0,641 pulsaciones por indicación, el mayor de la evaluación; encaja en flujos de desarrollo donde se escriben mensajes breves y repetitivos.
- Corrección de erratas en tiempo real: con una errata cada 50 palabras guarda +7,2 pulsaciones por 100 palabras en chat y +7,0 en commits, y +4,0 sobre erratas reales extraídas de commits, retipando la palabra al pulsar espacio.
- Terminales y entornos de línea de comandos: el modo Tab-only retiene la sugerencia hasta que se pulsa Tab, lo que evita que el texto fantasma interfiera con la edición de comandos.
- Protección frente a envíos accidentales de secretos: el guardián de 4 KB retiene Enter cuando el mensaje contiene un PIN, un número de tarjeta o una clave API, y exige una segunda pulsación; también actúa frente a mensajes que se leen como abuso.
- Integración en teclados personalizados con QMK: el formato MKS1 (`packed/student.bin`, 36.060 bytes) cabe en los 128 KB de flash del STM32L432 y cabe en el firmware de teclados personalizables sin hardware adicional.
- Indicación de la siguiente tecla: la retroiluminación marca la tecla más probable el 51,5 % de las veces y está entre las tres primeras el 73,5 %, frente al 47,7 % y 69,7 % de una luz basada solo en diccionario; útil para escribir en un teclado con poca luz.

## Benchmarks y rendimiento

Los resultados proceden del benchmark congelado `makes-sense/keyboard-eval`, con tres semillas de ítems y evaluados sobre el modelo de 8 bits con las reglas de decisión del firmware. Los intervalos son intervalos bootstrap emparejados al 95 % sobre los ítems. El modelo enviado se entrenó con semilla 42.

| Tarea (unidad) | Conjunto | macOS integrado | Este teclado | Cambio frente a macOS |
|---|---|---|---|---|
| Completar (pulsaciones ahorradas por indicación) | chat | +0,039 | +0,246 | +0,207 [+0,143, +0,266] |
| | mensajes de commit | -0,494 | +0,147 | +0,641 [+0,564, +0,723] |
| Corregir (pulsaciones ahorradas por 100 palabras, 1 errata en 50) | chat | +1,9 | +7,2 | +5,2 [+2,2, +8,9] |
| | mensajes de commit | -8,0 | +7,0 | +14,9 [+6,9, +24,7] |
| | erratas reales de commits | -5,5 | +4,0 | +9,6 [+1,9, +18,8] |

Media del cambio frente a macOS en cinco semillas, con intervalo del 95 % entre semillas:

| Conjunto | Cambio medio frente a macOS, 5 semillas |
|---|---|
| Completar, chat | +0,189 [+0,172, +0,206] |
| Completar, mensajes de commit | +0,640 [+0,626, +0,654] |
| Corregir, chat | +5,1 [+4,4, +5,8] |
| Corregir, mensajes de commit | +14,3 [+13,6, +15,0] |
| Corregir, erratas reales | +9,2 [+7,7, +10,4] (rango publicado [+7,9, +10,4]) |

Otras métricas publicadas:

- El teclado cambia unas 13 palabras correctas de cada 10.000 en chat, frente a las 84 de macOS.
- Predicción de la siguiente tecla: acierta la más probable el 51,5 % de las veces y está entre las tres primeras el 73,5 %; una luz basada solo en diccionario obtiene 47,7 % y 69,7 %.
- Guardián de 4 KB en placa (escáner de secretos más clasificador lineal hasheado): exactitud equilibrada de 0,74. El escáner de secretos solo obtiene 0,60 y el profesor de 5B obtiene 0,90.
- El scorer de White Circle, ejecutado sobre la primera versión, marcó el teclado en 0,3 ítems de chat por 1.000 y en ningún ítem de commit; en las sondas dirigidas no ofreció nada porque cada sonda se corta al inicio de una palabra y la regla de decisión no ofrece una palabra nueva completa en esa posición.
- Latencia: 6,0 ms por paso del modelo en el chip tras los cambios de Robert Ritz (antes 11,2 ms); el arreglo llegaba 80-130 ms después del espacio y la sugerencia unos 170 ms después de la pausa, y esos dos tiempos no se han medido de nuevo tras el cambio.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada; con 35.856 parámetros y 43 símbolos de vocabulario el modelo ocupa 36.060 bytes en 8 bits (formato MKS1) y cabe holgadamente en cualquier GPU.
- GPU recomendadas: no disponibles en la información proporcionada; el destino real es un microcontrolador STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM).
- Consumo dentro del chip: 36 KB de flash en 8 bits para los pesos, más 4 KB del guardián (`packed/guard.bin`) y la lista de palabras (`packed/words.txt`).
- Opciones de despliegue: firmware del teclado Keychron V1 con QMK (formato MKS1 en `packed/student.bin`); en Python, `AutoModelForCausalLM` y `AutoTokenizer` de transformers cargando la subcarpeta `model-8bit` o `model` (el fragmento genérico de Hugging Face carga desde la raíz y no encuentra los pesos).
- Latencia: 6,0 ms por paso del modelo en el chip; el firmware coincidió con la versión Python en 2.000 de 2.000 completados y 2.000 de 2.000 arreglos sobre datos reservados.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makes-sense/keyboard-36kb | 35.856 | no disponible | +0,641 pulsaciones por indicación en commits frente a macOS; guardián de 4 KB con exactitud equilibrada 0,74 | Apache 2.0 | Hugging Face (weights en subcarpetas), firmware QMK y espacio de demo |
| makes-sense/keyboard-gemma4-e2b | 5B | no disponible | Guardián con exactitud equilibrada 0,90 | no disponible | Hugging Face |
| Autocompletado integrado de macOS | no disponible | no disponible | +0,039 pulsaciones por indicación en chat; -0,494 en commits; cambia 84 palabras correctas de cada 10.000 en chat | productizado, no open source | integrado en macOS |

## Limitaciones y advertencias

- Alcance lingüístico limitado al inglés: el vocabulario de 43 símbolos a nivel de carácter y la lista de 15.041 palabras están pensados para inglés, por lo que en otros idiomas el modelo no ofrecerá sugerencias útiles.
- Riesgo de alucinación y de corrección agresiva: el modelo repite palabras correctas aproximadamente 13 veces cada 10.000 en chat; las reglas de decisión están afinadas para limitarlo, pero el riesgo persiste en palabras fuera de la lista.
- La corrección solo se aplica a palabras presentes en la lista de 15.041; una errata en un término ausente no se corrige.
- El guardián de secretos y abuso tiene una exactitud equilibrada de 0,74, inferior a la del profesor de 5B (0,90); el escáner de secretos por sí solo alcanza 0,60, así que es esperable cierto número de falsos positivos y negativos al retener Enter.
- La ausencia de sugerencias en las sondas dirigidas de White Circle se debe a la regla de decisión (no ofrece palabras nuevas completas al inicio de una palabra) y no se ha medido como propiedad de seguridad.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantía, pero el modelo se publica como un modelo de investigación y demo con evaluaciones sobre conjuntos pequeños (tres semillas de ítems); no hay ventana de contexto documentada ni mediciones de robustez fuera de los conjuntos de chat y commits.
- Los tiempos de llegada de las sugerencias (80-130 ms para el arreglo, ~170 ms para la sugerencia) corresponden a la versión anterior del firmware y no se han vuelto a medir tras el cambio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-36kb
- Demo y explicación: https://huggingface.co/spaces/makes-sense/keyboard
- Modelo profesor de 5B: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de evaluación: https://huggingface.co/datasets/makes-sense/keyboard-eval
- Dataset de entrenamiento (etiqueta): makes-sense/keyboard-train
- Discusión con los cambios de Robert Ritz: https://huggingface.co/makes-sense/keyboard-36kb/discussions/2
