# banyohavlusu23/Inkling-2-Mini-Opus-Reasoning

## Resumen

Inkling-2-Mini-Opus-Reasoning es un ajuste fino mediante LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario banyohavlusu23 y publicado en Hugging Face bajo licencia Apache 2.0. Su objetivo es reducir de forma drástica la longitud de las trazas de razonamiento del modelo base, manteniendo la calidad de las respuestas. Para ello se entrenó con SFT sobre trazas cortas de razonamiento destiladas de modelos Opus, con el esfuerzo por defecto de la plantilla (0.9).

El modelo conserva la arquitectura del base (image-text-to-text, multimodal con entrada de imagen) y sus 26.070.390.272 parámetros totales. El ajuste LoRA es de rango 32, solo en capas de atención, y se distribuye tanto fusionado en cuantizaciones GGUF como en adaptador PEFT independiente. La propuesta es relevante para despliegues donde el coste en tokens de pensamiento penaliza latencia y presupuesto: el autor reporta 4,4 veces menos tokens de pensamiento en código y 2,7 veces menos en prompts generales.

El repositorio incluye cuatro cuantizaciones GGUF (Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_M), el proyector de imagen mmproj-F16.gguf y el adaptador LoRA, lo que facilita su uso en llama.cpp, Ollama y LM Studio. Está orientado a inglés y mantiene el pipeline image-text-to-text del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con mezcla de expertos en capas FFN (los ficheros de expertos aparecen como `ffn_*_exps`); ajuste fino LoRA rango 32 solo en atención |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens en el ejemplo de llama.cpp (64K); máximo oficial del base no disponible |
| Tipos de cuantizacion | Q2_K_XL (9,9 GB), IQ3_XXS (12,3 GB), Q3_K_XL (14,3 GB), Q4_K_M (17,2 GB); LoRA F16; pesos de atención en F16 tras la fusión |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp), adaptador LoRA GGUF; proyector mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal con entrada de imagen y texto. Los ficheros GGUF exponen tensores de expertos (`ffn_*_exps`), lo que indica una estructura de mezcla de expertos en las capas FFN; el número de parámetros activos no se especifica en la información disponible. El ajuste es un LoRA de rango 32 aplicado únicamente a las capas de atención, entrenado con SFT en la plataforma Tinker de Thinking Machines.

Los datos de entrenamiento suman 10.464 filas y 7,5 millones de tokens, deduplicados, procedentes de tres datasets: Roman1111111/claude-opus-4.6-10000x, lordx64/reasoning-distill-claude-opus-4-7-max y nohurry/Opus-4.6-Reasoning-3000x-filtered. El entrenamiento fue de 1 época (327 pasos), con learning rate 5e-4 con decaimiento lineal, batch 32 y longitud máxima 8.192. La innovación principal es la destilación de trazas de razonamiento cortas de modelos Opus para comprimir el pensamiento sin degradar la corrección en tareas de código.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), configurable mediante el parámetro de esfuerzo de la plantilla (por defecto 0.9).
- Razonamiento conciso: reduce la longitud media de las trazas de pensamiento frente al base.
- Generación de código en Python y resolución de problemas algorítmicos (Fibonacci, two-sum, LCS, criba de Eratóstenes, búsqueda binaria, etc.).
- Matemáticas: resolución de problemas tipo MATH-500.
- Entrada de imagen: pipeline image-text-to-text, con proyector mmproj-F16.gguf para llama.cpp.
- Conversación multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de LoRA en llama.cpp mediante `--lora` y de PEFT en Transformers.
- Capacidades multilingües limitadas al inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en IDE: el modelo genera soluciones algorítmicas con trazas de pensamiento cortas (147 tokens de media frente a 645 del base en las 10 tareas medidas), lo que reduce la latencia percibida en autocompletado y revisión de código.
- Despliegue en portátiles con GPU de 8 GB: la configuración documentada con Q4_K_M, offload selectivo de expertos a CPU y contexto de 64K alcanza 17,7 tok/s en una RTX 4060 laptop, adecuada para asistentes locales.
- Razonamiento matemático en producción: con un 90,0% en MATH-500 y trazas más breves (783 frente a 1.346 tokens), encaja en pipelines donde el coste por token de pensamiento es crítico.
- Atención al cliente con contexto largo: la ventana de hasta 64K tokens permite gestionar conversaciones multi-turno con historial extenso en inglés.
- Procesamiento de documentos con imagen: al conservar el proyector multimodal, puede recibir capturas o escaneos junto a texto para tareas de extracción y respuesta.
- Evaluación y experimentación con LoRA: el adaptador PEFT permite aplicar el ajuste sobre cualquier cuantización de unsloth/Inkling-2-Mini-GGUF o fusionarlo con `llama-export-lora` en cuantizaciones propias (Q8, IQ4).
- Servicio self-hosted con Ollama o LM Studio: la disponibilidad de GGUF en cuatro tamaños facilita el despliegue sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor en Tinker (BF16), temperatura 0.7, hasta 16K tokens nuevos, 1 muestra por problema, esfuerzo 0.9:

| Benchmark | Base | Opus-Reasoning | Tokens de pensamiento base (media) | Tokens de pensamiento LoRA (media) |
|---|---:|---:|---:|---:|
| MATH-500 (500) | 97,2% | 90,0% | 1.346 | 783 |
| HumanEval+ (164) | 94,5% | 81,7% | 1.563 | 409 |

Longitud de pensamiento en 10 tareas de Python (2 muestras cada una, código verificado con asserts):

| Tarea | Pensamiento base | Opus-Reasoning | Tests superados (base / LoRA) |
|---|---:|---:|---|
| Fibonacci O(log n) | 1.238 | 184 | 2/2 / 2/2 |
| Emparejamiento de paréntesis | 1.192 | 58 | 2/2 / 2/2 |
| Aplanar lista anidada | 1.018 | 85 | 2/2 / 2/2 |
| Two-sum | 656 | 433 | 2/2 / 2/2 |
| Subsecuencia común más larga | 516 | 115 | 2/2 / 2/2 |
| Fusión de intervalos | 457 | 122 | 2/2 / 2/2 |
| Criba de Eratóstenes | 442 | 107 | 2/2 / 2/2 |
| Comprobación de palíndromo | 362 | 56 | 2/2 / 2/2 |
| Romano a entero | 347 | 110 | 2/2 / 2/2 |
| Búsqueda binaria | 222 | 198 | 2/2 / 2/2 |
| Media | 645 | 147 | 20/20 / 20/20 |

## Requisitos de hardware

- VRAM/RAM combinadas: Q2_K_XL (9,9 GB) en 16 GB; IQ3_XXS (12,3 GB) en 16 GB justo; Q3_K_XL (14,3 GB) y Q4_K_M (17,2 GB) en 24 GB.
- Configuración medida: RTX 4060 laptop de 8 GB con 32 GB de RAM, Q4_K_M, contexto 64K, `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -ub 128 -np 1` y expertos de capas 0-5 y 15-23 en CPU; resultado de 17,7 tok/s frente a 4,6 tok/s con `--fit`.
- GPU recomendadas: RTX 4060 y superiores para cuantizaciones pequeñas con offload; A100/H100 para BF16 o cuantizaciones altas sin offload (no se documentan cifras de throughput en estas GPU).
- Cabe en GPU de consumo: sí, con Q2_K_XL o IQ3_XXS en 16 GB, y Q3_K_XL o Q4_K_M en 24 GB.
- Opciones de despliegue: llama.cpp (b12622 o superior), llama-server, Ollama, LM Studio, Transformers + PEFT.
- Latencia/throughput: 17,7 tok/s en RTX 4060 laptop a 64K de contexto con la configuración indicada; no hay más datos disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Inkling-2-Mini (base) | 26,07B | no disponible | 97,2% | 94,5% | apache-2.0 | Hugging Face |
| Inkling-2-Mini-Opus-Reasoning | 26,07B | hasta 64K en ejemplo | 90,0% | 81,7% | apache-2.0 | Hugging Face (GGUF, LoRA) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa es con el modelo base: el ajuste reduce tokens de pensamiento a costa de una caída en precisión de benchmark (7,2 puntos en MATH-500 y 12,8 en HumanEval+). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión en benchmarks: 90,0% frente a 97,2% en MATH-500 y 81,7% frente a 94,5% en HumanEval+, por lo que no es adecuado cuando prima la exactitud máxima sobre la latencia.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos; al ser un ajuste sobre trazas destiladas de otro modelo, puede heredar sesgos del base y de los datasets de destilación.
- El ajuste LoRA solo toca capas de atención; no se modifican los expertos FFN, por lo que el comportamiento fuera de las tareas evaluadas puede diferir del esperado.
- Los benchmarks reportados son del propio autor, con 1 muestra por problema y sin validación independiente.
- Uso comercial permitido por Apache 2.0, pero conviene revisar las licencias de los datasets de entrenamiento (MIT/Apache 2.0 según el autor) y las condiciones del modelo base.
- El contexto máximo real del modelo base no se especifica; el valor de 64K procede de un ejemplo de despliegue, no de una especificación oficial.
- El repositorio tiene pocas descargas y likes (1.954 y 4 en el momento de la consulta), lo que reduce la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Inkling-2-Mini-Opus-Reasoning
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Plataforma de entrenamiento Tinker: https://thinkingmachines.ai/tinker/
- Dataset Roman1111111/claude-opus-4.6-10000x: https://huggingface.co/datasets/Roman1111111/claude-opus-4.6-10000x
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
