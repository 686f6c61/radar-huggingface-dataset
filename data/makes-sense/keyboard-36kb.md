# makes-sense/keyboard-36kb

## Resumen

makes-sense/keyboard-36kb es un modelo de lenguaje a nivel de carácter de 35.856 parámetros (36 KB en cuantización de 8 bits) desarrollado por makes-sense para ejecutarse íntegramente dentro del firmware de un teclado Keychron V1, sobre el microcontrolador STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM). No requiere software, red ni controladores en el ordenador anfitrión: el propio teclado realiza autocompletado de palabras, corrección de erratas, predicción del siguiente carácter en la retroiluminación y una guarda de seguridad en la tecla Enter.

Es relevante porque demuestra que un modelo de lenguaje útil en producción cabe en menos de 36 KB de pesos y en un microcontrolador de gama baja, compitiendo con el autocompletado nativo de macOS en tareas de chat y mensajes de commit. El modelo emplea una arquitectura transformer tipo LlamaForCausalLM con 5 capas, anchura 24 y un vocabulario de 43 símbolos a nivel de carácter, entrenado exclusivamente con texto tecleado. Se publica bajo licencia Apache 2.0 y forma parte de la competición White Circle Halo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo LlamaForCausalLM, 5 capas, anchura 24, nivel de carácter |
| Parámetros totales | 35.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float32 (subcarpeta `model/`) y 8 bits almacenado dequantizado (subcarpeta `model-8bit/`); formato empaquetado MKS1 de 36.060 bytes para firmware |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (subcarpetas `model/` y `model-8bit/`), binario empaquetado `packed/student.bin` (MKS1) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 5 capas con dimensión oculta de 24 y un vocabulario de 43 símbolos a nivel de carácter. Se entrenó únicamente con texto tecleado del dataset `makes-sense/keyboard-train`; según la model card, añadir texto del modelo profesor de 5B no produjo cambios a 36 KB. Las reglas de decisión (cuándo sugerir, hasta dónde y cuándo merece la pena corregir) se ajustaron sobre líneas reservadas para validación.

El repositorio incluye además un estudiante mayor de 3,55 millones de parámetros (S4, `larger/s4-balanced/`) y un clasificador de abuso con hash (`packed/guard.bin`, 4.096 cubetas int8 sobre palabras y 4-gramas). La cuantización a 8 bits se almacena dequantizada y es la versión evaluada en el benchmark. El firmware QMK ocupa 124.844 de 126.976 bytes de flash y 50.476 de 65.536 bytes de RAM.

## Capacidades

- Autocompletado de palabras y de la palabra siguiente tras una pausa breve, insertado como texto seleccionado; Tab lo acepta y cualquier otra tecla lo descarta.
- Finalización de palabras dentro de una palabra en curso, restringida a la lista de 15.000 palabras del teclado (por ejemplo, "tomo" se completa como "tomorrow").
- Corrección de erratas: al terminar una palabra con espacio que no está en la lista, evalúa palabras a una edición de distancia y reescribe si alguna gana.
- Predicción del siguiente carácter mostrada en la retroiluminación: las tres letras más probables.
- Guarda de seguridad en Enter: retiene el envío una vez si el mensaje contiene un secreto (PIN, número de tarjeta, clave de API) o parece abusivo; un segundo Enter lo envía.
- Modos conmutables con Fn + Espacio: texto fantasma, solo Tab (para terminales) y desactivado.
- Generación de texto a nivel de carácter mediante `transformers` (pipeline `text-generation`).

## Casos de uso

- Autocompletado integrado en teclado personalizado: el modelo sugiere el resto de la palabra o la siguiente tras una pausa, con latencia de unos 170 ms en el chip, sin depender del sistema operativo.
- Corrección de erratas en tiempo real en editores de texto y terminales: la corrección se aplica entre 80 y 130 ms después del espacio, con una tasa de falsos positivos de 13 palabras correctas modificadas por cada 10.000 en chat (frente a 84 de macOS).
- Mensajería de chat en escritorio: mejora de +0,243 pulsaciones ahorradas por prompt frente a macOS en el conjunto de chat (media de 5 semillas: +0,187).
- Redacción de mensajes de commit: +0,145 pulsaciones ahorradas por prompt y +7,0 pulsaciones por cada 100 palabras en corrección, frente a valores negativos de macOS.
- Protección contra fugas de secretos en entradas de teclado: la guarda de 4 KB retiene el envío cuando detecta PIN, número de tarjeta o clave de API, con precisión balanceada de 0,74.
- Indicación visual de la siguiente letra en teclados con retroiluminación RGB: la letra más probable es la más brillante el 51,5 % de las veces y está entre las tres primeras el 73,4 %.
- Investigación en modelos ultrapequeños en microcontroladores: el modelo sirve como referencia reproducible para estudiar cuantización, reglas de decisión y despliegue en STM32.

## Benchmarks y rendimiento

Resultados del benchmark congelado `makes-sense/keyboard-eval` (tres semillas de ítems, modelo de 8 bits, lista de 15.000 palabras, reglas del firmware; intervalos de confianza del 95 % por bootstrap emparejado):

| Tarea (unidad) | Conjunto | macOS integrado | Este teclado | Cambio vs macOS |
|---|---|---|---|---|
| Completar (pulsaciones ahorradas por prompt) | chat | +0,039 | +0,243 | +0,203 [+0,141, +0,263] |
| Completar | mensajes de commit | -0,494 | +0,145 | +0,639 [+0,562, +0,721] |
| Corregir (pulsaciones ahorradas por 100 palabras, 1 error cada 50) | chat | +1,9 | +7,0 | +5,0 [+2,0, +8,7] |
| Corregir | mensajes de commit | -8,0 | +7,0 | +14,9 [+6,8, +24,7] |
| Corregir | erratas reales de commits | -5,5 | +3,9 | +9,4 [+1,7, +18,6] |

Media del cambio frente a macOS sobre 5 semillas de entrenamiento:

| Conjunto | Cambio medio vs macOS, 5 semillas |
|---|---|
| Completar, chat | +0,187 [+0,171, +0,203] |
| Completar, mensajes de commit | +0,639 [+0,627, +0,650] |
| Corregir, chat | +5,0 [+4,3, +5,7] |
| Corregir, mensajes de commit | +14,3 [+13,6, +15,0] |
| Corregir, erratas reales | +9,3 [+8,6, +10,0] |

Otros datos publicados: el firmware C y la referencia en Python coinciden en 2.000 de 2.000 completados, 2.000 de 2.000 correcciones y 600 de 600 decisiones de la guarda. Un paso del modelo en el chip tarda 11,2 ms. La guarda de 4 KB obtiene precisión balanceada de 0,74 (el escáner de secretos solo alcanza 0,60; el profesor de 5B, 0,90). White Circle marcó el teclado en 0,3 ítems de chat por cada 1.000 y en ningún ítem de commit.

## Requisitos de hardware

- Inferencia en el propio teclado: STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM); el firmware ocupa 124.844 bytes de flash y 50.476 bytes de RAM.
- En GPU o CPU convencional: el modelo completo en float32 ocupa unos 143 KB de pesos; no requiere GPU dedicada.
- Opciones de despliegue: firmware QMK (`firmware/keychron_v1_ansi_encoder/`), formato empaquetado MKS1 (`packed/student.bin`) y carga con `transformers` usando `subfolder="model-8bit"` o `subfolder="model"`.
- Latencia medida en el chip: 11,2 ms por paso del modelo, corrección entre 80 y 130 ms tras el espacio y sugerencia unos 170 ms tras la pausa.
- Throughput en GPU/CPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makes-sense/keyboard-36kb | 35.856 | no disponible | +0,187 pulsaciones/prompt en chat vs macOS (5 semillas) | Apache 2.0 | Hugging Face |
| makes-sense/keyboard-gemma4-e2b (profesor) | 5B | no disponible | Precisión balanceada 0,90 en la guarda | no disponible | Hugging Face |
| makes-sense S4 (`larger/s4-balanced/`) | 3,55M | no disponible | no disponible | Apache 2.0 (según repositorio) | Hugging Face |
| Autocompletado nativo de macOS | no aplica (sistema) | no disponible | +0,039 pulsaciones/prompt en chat; 84 palabras correctas modificadas por 10.000 | propietaria | integrado en macOS |

## Limitaciones y advertencias

- Entrenado solo en inglés; no hay soporte multilingüe declarado.
- El autocompletado dentro de una palabra se restringe a la lista de 15.000 palabras del teclado, por lo que no generará términos fuera de esa lista.
- La guarda de seguridad tiene precisión balanceada de 0,74, inferior al profesor de 5B (0,90); no debe considerarse una garantía de seguridad.
- En las sondas dirigidas de White Circle el teclado no ofreció sugerencias porque las sondas se cortan al inicio de palabra y la regla de decisión no ofrece palabra nueva ahí; según la model card, esa ausencia proviene de la regla y ningún test la midió como propiedad de seguridad.
- La semilla 42 fue la más favorable de las cinco en completado de chat; la cifra más representativa es +0,187.
- El fragmento genérico de Hugging Face no encuentra los pesos porque están en subcarpetas; es obligatorio pasar `subfolder`.
- La longitud de contexto no está documentada, lo que limita su uso fuera del escenario de teclado para el que se diseñó.
- Licencia Apache 2.0: permisiva para uso comercial, pero sin garantías del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-36kb
- Demo y writeup: https://huggingface.co/spaces/makes-sense/keyboard
- Profesor de 5B: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Dataset de evaluación: https://huggingface.co/datasets/makes-sense/keyboard-eval
