# makes-sense/keyboard-36kb

## Resumen

makes-sense/keyboard-36kb es un modelo de lenguaje a nivel de caracter de 35.856 parámetros (36 KB en cuantización de 8 bits) desarrollado por makes-sense, diseñado para ejecutarse íntegramente dentro del firmware de un teclado Keychron V1, sobre su microcontrolador STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM). No requiere software, red ni controladores en el ordenador anfitrión: el propio teclado realiza cuatro tareas de asistencia a la escritura de forma autónoma.

El modelo resuelve tres problemas clásicos de la escritura en teclado físico: autocompletado de palabras (sugerencia de continuación tras una pausa breve, aceptable con Tab), corrección de erratas (cuando un espacio cierra una palabra que no está en el diccionario, se pondera la palabra listada a una edición de distancia y se reescribe si gana), e iluminación predictiva de las tres letras más probables a continuación. Una cuarta función es una guarda de seguridad de 4 KB (escáner de secretos más clasificador lineal hasheado) que retiene Enter una vez ante mensajes que contienen un PIN, número de tarjeta o clave de API.

Su relevancia radica en demostrar que un transformer minúsculo puede superar a sistemas comerciales de autocompletado integrados (como el de macOS) en ahorro de pulsaciones, con latencias de 11,2 ms por paso en el chip y sin salir del dispositivo. Es el estudiante destilado de un profesor de 5B parámetros (makes-sense/keyboard-gemma4-e2b), aunque el autor indica que añadir el texto del profesor al entrenamiento no cambió nada a 36 KB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`), 5 capas, anchura 24, vocabulario de 43 símbolos a nivel de carácter |
| Parametros totales | 35.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (carpeta `model/`) y 8 bits almacenado dequantizado (carpeta `model-8bit/`); formato empaquetado MKS1 de 36.060 bytes para firmware |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); binario empaquetado MKS1 para el firmware |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 5 capas y anchura 24, con vocabulario de 43 símbolos a nivel de carácter (no de subpalabras). Se entrenó sobre el dataset `makes-sense/keyboard-train` y se evalúa sobre `makes-sense/keyboard-eval`. El modelo aprende únicamente de texto tecleado: según el autor, añadir el texto del profesor de 5B al entrenamiento no produjo cambios a 36 KB. Las reglas de decisión (cuándo sugerir, hasta dónde, cuándo merece la pena una corrección) se ajustan sobre líneas reservadas.

El pipeline incluye cuantización a 8 bits y empaquetado en formato MKS1 para que el firmware QMK lo lea directamente. El firmware del Keychron V1 ANSI con encoder ocupa 124.844 de 126.976 bytes de flash y 50.476 de 65.536 bytes de RAM. El repositorio incluye además un estudiante mayor de 3,55M de parámetros (S4) para hardware con más espacio, once variantes experimentales y cinco ejecuciones de semillas para verificar robustez. La verificación cruzada entre el firmware en C y la referencia en Python coincide en 2.000 de 2.000 completados, 2.000 de 2.000 correcciones y 600 de 600 decisiones de guarda.

## Capacidades

- Autocompletado de palabras a nivel de carácter: tras una pausa breve sugiere el resto de la palabra o la siguiente, mostrada como texto fantasma seleccionable con Tab.
- Corrección de erratas: ante una palabra no listada, pondera las palabras del diccionario a una edición de distancia y reescribe si una gana.
- Iluminación predictiva: la retroiluminación resalta las tres letras más probables a continuación.
- Guarda de seguridad: retiene Enter una vez ante mensajes con secretos (PIN, tarjeta, clave de API) o que se leen como abuso; un segundo Enter envía.
- Modos conmutables con Fn + Space: texto fantasma, solo Tab (para terminales) y desactivado.
- Generación de texto a nivel de carácter vía `transformers` con `AutoModelForCausalLM`.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado integrado en teclado físico: el modelo se ejecuta en el propio microcontrolador del teclado y sugiere el resto de la palabra tras una pausa, sin software en el ordenador anfitrión; adecuado por su huella de 36 KB y latencia de ~170 ms.
- Corrección de erratas en escritura rápida: al cerrar una palabra con espacio, el modelo detecta si no está en el diccionario de 15.000 palabras y propone la corrección a una edición de distancia; útil en chats y mensajes de commit, donde el benchmark muestra +7,0 y +14,9 pulsaciones ahorradas por cada 100 palabras frente a macOS.
- Redacción de mensajes de commit: el benchmark específico de mensajes de commit muestra un cambio de +0,639 pulsaciones ahorradas por prompt frente a macOS, lo que lo hace adecuado para desarrolladores que escriben commits frecuentes.
- Prevención de envío accidental de secretos: la guarda de 4 KB retiene Enter ante mensajes con PIN, tarjeta o clave de API, con precisión balanceada de 0,74; útil en entornos donde se pegan credenciales por error.
- Indicación visual de la siguiente letra: la retroiluminación resalta las tres letras más probables (acierta la más probable el 51,5% de las veces y entre las tres el 73,4%), útil para usuarios que escriben a ciegas o con dificultades motoras.
- Investigación en modelos ultrapequeños en dispositivos: el repositorio incluye variantes, semillas y un estudiante S4 de 3,55M de parámetros, lo que lo convierte en banco de pruebas para estudiar destilación, cuantización y despliegue en microcontroladores.
- Modo terminal: con el modo solo Tab, la sugerencia espera a que el usuario pulse Tab para escribirse, lo que evita interferencias en terminales y editores.

## Benchmarks y rendimiento

Resultados del benchmark congelado en `makes-sense/keyboard-eval`, sobre el modelo de 8 bits y la lista de 15.000 palabras, con las reglas de decisión del firmware. Intervalos de confianza del 95% por bootstrap emparejado.

| Tarea (unidad) | Conjunto | macOS integrado | Este teclado | Cambio vs macOS |
|---|---|---|---|---|
| Completar (pulsaciones ahorradas por prompt) | chat | +0,039 | +0,243 | +0,203 [+0,141, +0,263] |
| | mensajes de commit | -0,494 | +0,145 | +0,639 [+0,562, +0,721] |
| Corregir (pulsaciones ahorradas por 100 palabras, 1 error en 50) | chat | +1,9 | +7,0 | +5,0 [+2,0, +8,7] |
| | mensajes de commit | -8,0 | +7,0 | +14,9 [+6,8, +24,7] |
| | erratas reales de commits | -5,5 | +3,9 | +9,4 [+1,7, +18,6] |

El teclado cambia unas 13 palabras correctas de cada 10.000 en chat, frente a 84 de macOS. La media sobre cinco semillas confirma la robustez: +0,187 [+0,171, +0,203] en completar chat, +0,639 [+0,627, +0,650] en completar commits, +5,0 [+4,3, +5,7] en corregir chat, +14,3 [+13,6, +15,0] en corregir commits y +9,3 [+8,6, +10,0] en erratas reales.

Otros datos: la siguiente tecla es la más brillante el 51,5% de las veces y está entre las tres el 73,4% (un diccionario solo logra 47,7% y 69,7%). La guarda de 4 KB alcanza precisión balanceada de 0,74 (el escáner de secretos solo, 0,60; el profesor de 5B, 0,90). En el chip, un paso del modelo tarda 11,2 ms; una corrección llega 80-130 ms tras el espacio y una sugerencia unos 170 ms tras la pausa. El scorer de White Circle marcó el teclado en 0,3 ítems de chat por cada 1.000 y en ningún ítem de commit.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el modelo completo ocupa 36 KB en 8 bits y cabe en la RAM de un microcontrolador.
- Hardware de destino: STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM) dentro de un Keychron V1 ANSI con encoder; el firmware usa 124.844 de 126.976 bytes de flash y 50.476 de 65.536 bytes de RAM.
- GPU: no requiere GPU; cualquier CPU puede ejecutar la referencia en Python con `transformers`.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU.
- Opciones de despliegue: firmware QMK compilado para el teclado, `transformers` en Python (carpeta `model-8bit`), y binario empaquetado MKS1 para el firmware. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,2 ms por paso en el chip; corrección a 80-130 ms tras el espacio y sugerencia a ~170 ms tras la pausa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makes-sense/keyboard-36kb | 35.856 | no disponible | Carácter, en dispositivo | Apache 2.0 | Hugging Face |
| makes-sense/keyboard-gemma4-e2b (profesor) | 5B | no disponible | Carácter, GPU | no disponible | Hugging Face |
| makes-sense keyboard S4-balanced | 3,55M | no disponible | Carácter, hardware con más espacio | Apache 2.0 (repo) | Hugging Face |
| Autocompletado integrado de macOS | no disponible | no disponible | Sistema | Propietaria | Integrado en macOS |

No se dispone de comparativas con modelos de la misma categoría fuera del ecosistema makes-sense; los datos de macOS proceden del propio benchmark del autor.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Vocabulario de 43 símbolos a nivel de carácter: no maneja subpalabras ni tokens BPE, lo que limita su generalidad.
- El autocompletado en chat cambia unas 13 palabras correctas de cada 10.000; puede introducir sustituciones no deseadas.
- La guarda de seguridad tiene precisión balanceada de 0,74, inferior al profesor de 5B (0,90); no es un filtro de seguridad robusto.
- El scorer de White Circle marcó el teclado en 0,3 ítems de chat por 1.000; el autor advierte que el silencio en las pruebas dirigidas proviene de la regla de decisión y que ninguna prueba lo midió como propiedad de seguridad.
- El resultado de la semilla 42 fue el más afortunado de las cinco en completar chat; la cifra más justa es +0,187.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para el firmware de un teclado concreto; su uso fuera de ese contexto requiere validación propia.
- No dispone de tool calling, agentes, visión ni modo de razonamiento; no es adecuado para tareas de propósito general.
- Riesgo de alucinación a nivel de carácter: las sugerencias se limitan a palabras de la lista de 15.000, lo que acota pero no elimina los errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-36kb
- Demo y writeup: https://huggingface.co/spaces/makes-sense/keyboard
- Profesor de 5B: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Dataset de evaluación: https://huggingface.co/datasets/makes-sense/keyboard-eval
