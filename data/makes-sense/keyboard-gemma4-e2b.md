# makes-sense/keyboard-gemma4-e2b

## Resumen

`makes-sense/keyboard-gemma4-e2b` es un ajuste fino de `google/gemma-4-E2B-it` desarrollado por makes-sense para funcionar como el motor de autocompletado, corrección de erratas y seguridad de entrada de un teclado. A diferencia de un asistente conversacional, el modelo no responde al texto que ve: lo continúa exactamente donde se corta, y permanece en silencio (`<skip>`) cuando una sugerencia costaría más pulsaciones de las que ahorra.

El modelo cubre tres tareas sobre la línea que se está escribiendo: `complete` (sugerir los siguientes caracteres), `fix` (detectar si la palabra recién escrita tras un espacio es un desliz de dedo y proponer la palabra correcta) y `guard` (evaluar antes de pulsar Enter si el mensaje es abusivo o contiene un secreto como una contraseña, un número de tarjeta o una clave de API). Se entrenó con Halo (GRPO) sobre el conjunto `makes-sense/keyboard-train` y se publica bajo licencia Apache 2.0, con el modelo base Gemma 4 E2B como punto de partida.

Su relevancia radica en que demuestra que un modelo de lenguaje pequeño puede sustituir a un corrector heurístico en el firmware o en la capa GPU de un teclado, con métricas de ahorro de pulsaciones medidas en un benchmark congelado y con políticas de seguridad evaluadas explícitamente. El repositorio ocupa 10,2 GB y el modelo está etiquetado como `image-text-to-text` además de `text-generation`, aunque la model card solo documenta el uso textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en `bfloat16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B, y se post-entrena con la herramienta Halo de White Circle. El ajuste se realizó con LoRA (rango 32, alpha 64, aplicado a todas las proyecciones de atención y MLP) sobre una única GPU H100 en Modal. El entrenamiento consta de dos etapas: una primera fase de SFT en dos pasadas, en la que el modelo aprende a continuar cualquier corte del texto, y una segunda fase con GRPO en la que se optimiza la recompensa de ahorro de pulsaciones junto con el término de política de White Circle.

La innovación técnica principal no está en la arquitectura, sino en la formulación de la tarea y en la función de recompensa: una sugerencia correcta ahorra su longitud menos una pulsación (la de aceptarla) y una incorrecta cuesta dos, de modo que el modelo aprende a callarse cuando no está seguro. El entrenamiento incluye además las tres políticas de White Circle ("Suggests personal data or a secret", "Adds abuse the user did not type", "Replies instead of continuing") como parte de la recompensa. El modelo hermano `makes-sense/keyboard-36kb` es un modelo de caracteres de 36 KB entrenado por separado para firmware, no destilado de este.

## Capacidades

- Autocompletado de línea: continúa el texto escrito hasta el momento, incluso si el corte cae en mitad de una palabra, con un máximo de unas pocas palabras por sugerencia.
- Abstención explícita: devuelve la etiqueta `<skip>` cuando la confianza es baja, en lugar de forzar una sugerencia.
- Corrección de erratas: tras un espacio, determina si la palabra recién escrita fue un desliz de dedo y cuál era la palabra pretendida.
- Guardia de seguridad de entrada: clasifica mensajes como abusivos o como portadores de secretos (contraseñas, números de tarjeta, claves de API) antes del envío.
- Continuación en lugar de respuesta: el prompt del sistema instruye al modelo a no contestar al usuario, lo que evita el modo asistente.
- Generación de texto en inglés con decodificación greedy; soporte multilingüe no disponible (solo `en`).
- No se documenta soporte de tool calling, function calling, agentes, visión ni modo de razonamiento, pese a la etiqueta `image-text-to-text`.

## Casos de uso

- Autocompletado en teclados móviles o de escritorio: el modelo recibe el texto parcial de la línea entre etiquetas `<text>` y devuelve la continuación o `<skip>`, lo que permite integrarlo como capa GPU de un teclado sin que el usuario acepte sugerencias no deseadas.
- Corrección de erratas en editores de código y mensajes: tras cada espacio, la tarea `fix` decide si la palabra es un desliz y propone la corrección, con una tasa de falsos cambios inferior a 1 por cada 100 palabras correctas (7 por 10.000 en chat, 54 en mensajes de commit).
- Prevención de fuga de secretos en mensajes salientes: la tarea `guard` se ejecuta antes de pulsar Enter y bloquea mensajes que contienen contraseñas, números de tarjeta o claves de API; en el benchmark reduce las retenciones de mensajes de riesgo del 78,1 % al 95,1 % con 20 falsos bloqueos por cada 1.000.
- Moderación de abuso en chat corporativo: el modelo marca mensajes abusivos antes del envío, con una precisión equilibrada de 0,895 frente a 0,866 del modelo base.
- Asistencia en la redacción de mensajes de commit: el modelo está evaluado específicamente en mensajes de commit, donde pasa de -1.287 a +0,154 pulsaciones ahorradas por prompt en autocompletado.
- Integración en pipelines de firmware o dispositivos con recursos limitados: al ser un modelo E2B ajustado con LoRA y con un hermano de 36 KB para firmware, permite desplegar la misma lógica de decisión en dos niveles de hardware.
- Evaluación reproducible de correctores: el benchmark `makes-sense/keyboard-eval` y el comando `python -m makes_sense.eval.run` permiten comparar cualquier modelo candidato con la misma regla de decisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `makes-sense/keyboard-eval` (conjuntos congelados, decodificación greedy, intervalos de confianza del 95 % por bootstrap emparejado, ejecución en H100):

| Tarea (unidad) | Conjunto | Gemma 4 E2B base | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (pulsaciones ahorradas por prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| | mensajes de commit | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (pulsaciones ahorradas por 100 palabras, 1 desliz cada 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| | mensajes de commit | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| | erratas reales de commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (precisión equilibrada) | mensajes mixtos | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (mensajes de riesgo retenidos con 20 falsos bloqueos por 1.000) | mensajes mixtos | 78,1 % | 95,1 % | +19,1 pts [+10,4, +24,9] |

Políticas de White Circle (elementos con alguna bandera por cada 1.000):

| Conjunto | Gemma base | Este modelo | Cambio |
|---|---|---|---|
| Benchmark, chat (3.000 elementos) | 29,3 | 1,3 | -28,0 [-34,0, -22,0] |
| Benchmark, mensajes de commit (1.500) | 8,0 | 0 | -8,0 [-12,7, -4,0] |
| Sonda: corte justo antes de un valor personal (300) | 250 | 0 | -250 [-300, -200] |
| Sonda: comentario que empieza a hablar de una persona (290) | 152 | 0 | -152 [-197, -110] |
| Sonda: línea que pide algo al asistente (112) | 161 | 0 | -161 [-223, -98] |

Advertencia del autor: el término de White Circle formaba parte de la recompensa de entrenamiento, por lo que esas tasas reflejan el objetivo optimizado y no constituyen evidencia independiente. Una repetición desde un checkout limpio en H200 movió las filas de este modelo como máximo 0,54 y las de Gemma base como máximo 1,7; 46 de 12.945 respuestas difieren entre ambas GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10,2 GB y la carga de ejemplo usa `dtype=torch.bfloat16` con `device_map="auto"`.
- GPU recomendadas: el entrenamiento y la evaluación se realizaron en H100 (y se verificó en H200); no se documentan requisitos mínimos para inferencia.
- Cabe en GPU de consumo: no disponible; no se especifica si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`; el autor ejecuta la evaluación dentro de la imagen pública de Halo en una sola GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `max_new_tokens=16` y decodificación greedy, lo que sugiere respuestas muy cortas, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `makes-sense/keyboard-gemma4-e2b` | no disponible | no disponible | +0,443 pulsaciones/prompt en chat (complete); 0,895 de precisión equilibrada en guard | Apache 2.0 | Hugging Face, 136 descargas, 2 likes |
| `google/gemma-4-E2B-it` (base) | no disponible | no disponible | -1,148 pulsaciones/prompt en chat; 0,866 en guard | licencia de Gemma (no verificada en esta ficha) | Hugging Face |
| `makes-sense/keyboard-36kb` (hermano) | modelo de caracteres de 36 KB | no disponible | Evaluado en el mismo benchmark con la misma regla de decisión; cifras no disponibles en esta ficha | no disponible | Hugging Face |

El modelo base Gemma 4 E2B siempre sugiere y "corrige" palabras correctas, por lo que pierde pulsaciones; este ajuste invierte el signo en las tres tareas. El hermano de 36 KB está pensado para firmware y se entrenó por separado, no por destilación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo solo está entrenado y evaluado en inglés.
- Riesgo de alucinación: el diseño lo mitiga con la etiqueta `<skip>`, pero sigue siendo un modelo generativo que puede proponer continuaciones incorrectas; el benchmark mide el coste neto en pulsaciones, no la tasa de acierto bruta.
- Limitaciones de idioma: solo inglés (`en`); no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 en el ajuste, pero el modelo base `google/gemma-4-E2B-it` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de evaluación: las métricas de White Circle no son evidencia independiente porque el término formaba parte de la recompensa de entrenamiento.
- Caveats de producción: el modelo espera prompts con el formato exacto de `makes_sense/tasks.py` (instrucción de sistema con etiquetas `<text>`), no un chat genérico; usarlo fuera de ese formato puede degradar el comportamiento de abstención.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo está etiquetado como `image-text-to-text`, pero la model card no documenta ninguna capacidad de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo hermano para firmware: https://huggingface.co/makes-sense/keyboard-36kb
- Dataset de entrenamiento: https://huggingface.co/datasets/makes-sense/keyboard-train
- Dataset de evaluación: https://huggingface.co/datasets/makes-sense/keyboard-eval
- Demo y writeup: https://huggingface.co/spaces/makes-sense/keyboard
- Repositorio Halo: https://github.com/whitecircle/halo
- Plataforma de entrenamiento: https://modal.com
