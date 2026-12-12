# Animateus/gemma-4-E2B-en-de-fr-es-it-pt-nl-GGUF

## Resumen

Este repositorio contiene una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, realizada por el usuario Animateus para su uso con llama.cpp. Se trata de una variante con el vocabulario recortado: de los 262.144 tokens originales se conservan 119.104, seleccionados por su frecuencia en textos web en alemán, francés, español, italiano, portugués, neerlandés e inglés americano. El objetivo declarado es el motor de sugerencias de texto en dispositivo de TypeSeer.

El modelo base Gemma 4 E2B es un transformer de aproximadamente 3.146 millones de parámetros totales, con cerca de la mitad de sus parámetros concentrados en tablas de embeddings por token. Esta conversión elimina las filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens poco frecuentes, así como las entradas y merges del tokenizer asociados, y renumera los identificadores de token. El resultado pesa 2,61 GB en Q6_K frente a los 3,85 GB de la conversión completa.

Es relevante porque muestra una técnica poco habitual de compresión de vocabulario orientada a despliegue en dispositivo, con mediciones explícitas del coste en calidad para idiomas incluidos y excluidos del recorte. No es una versión oficial de Google y no incluye los codificadores de audio ni de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), conversión GGUF para llama.cpp |
| Parámetros totales | 3.146.102.307 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (único archivo publicado) |
| Idiomas soportados | en, de, fr, es, it, pt, nl (vocabulario recortado para estos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con restricciones de uso adicionales de la familia Gemma |
| Formato de pesos | GGUF (2,61 GB) |

## Arquitectura y entrenamiento

El checkpoint subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 con 3.146 millones de parámetros totales, de los cuales aproximadamente la mitad corresponden a tablas de embeddings con una fila por token. El vocabulario original tiene 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card de esta conversión no los detalla.

La innovación técnica de esta ficha es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para los merges del tokenizer que construyen esos tokens, y todos los tokens de control, de byte y ASCII imprimible. Se eliminaron el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas y merges correspondientes, y se renumeraron los identificadores. La conversión se hizo a bf16 con `convert_hf_to_gguf.py` (build b11115), se recortó y se cuantizó a Q6_K con la misma importance matrix que la conversión completa de Animateus. No se incluyen los codificadores de audio ni de visión.

## Capacidades

- Generación de texto y continuación de texto sin formato: es un checkpoint base, no ajustado a instrucciones.
- Sugerencia de texto y autocompletado en dispositivo, el caso de uso para el que fue recortado.
- Cobertura multilingüe en alemán, francés, español, italiano, portugués, neerlandés e inglés americano con calidad prácticamente intacta respecto al modelo completo.
- Capacidad residual para otros idiomas (por ejemplo, polaco) mediante tokens más cortos o bytes, con degradación notable.
- No soporta tool calling ni function calling de forma nativa, al ser un modelo base.
- No soporta razonamiento multi-paso orientado a agentes ni modo thinking.
- Sin visión ni audio: los codificadores correspondientes no están incluidos en esta conversión.
- Etiquetas think: no aplica, al no ser un modelo instruct.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: es el uso para el que se creó, con 277 MB de pico de memoria y 0,6 s de CPU por cada 120 pulsaciones en las mediciones del autor, adecuado para portátiles y equipos sin GPU dedicada.
- Predicción de siguiente palabra en editores y teclados: la tabla de mediciones muestra entre un 40 % y un 56 % de acierto en la primera palabra según idioma, útil para sugerencias en línea.
- Continuación de texto en aplicaciones de escritura: con un consumo de 2,1 s por 120 pulsaciones, encaja en asistentes de redacción que no requieren latencia estricta.
- Procesamiento local de textos multilingües en Europa: cubre siete idiomas con un único archivo de 2,61 GB, útil para herramientas que deben funcionar sin conexión.
- Prototipado e investigación sobre compresión de vocabulario: sirve como referencia reproducible para estudiar el equilibrio entre tamaño, cobertura léxica y calidad.
- Filtrado y generación de texto en entornos con recursos limitados: al caber en CPU con 277 MB de pico, permite desplegar generación de texto en dispositivos embebidos o contenedores pequeños.
- Evaluación comparativa de cuantizaciones: al existir una versión completa del mismo autor, permite medir el impacto del recorte de vocabulario en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de su prueba de continuación de texto:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| en | sí | 97,6 % | 72,8 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| de | sí | 100,0 % | 88,9 % | 2,25 → 2,25 | 52,0 % → 51,8 % |
| fr | sí | 100,0 % | 95,1 % | 1,95 → 1,96 | 48,2 % → 48,2 % |
| es | sí | 100,0 % | 92,3 % | 2,10 → 2,12 | 47,6 % → 47,3 % |
| it | sí | 100,0 % | 96,7 % | 2,21 → 2,21 | 49,3 % → 49,5 % |
| pt | sí | 100,0 % | 93,6 % | 1,57 → 1,59 | 40,3 % → 40,4 % |
| nl | sí | 100,0 % | 95,0 % | 2,14 → 2,15 | 52,3 % → 52,4 % |
| pl | no | 1,2 % | 16,2 % | 1,75 → 0,61 | 40,4 % → 19,2 % |

Rendimiento medido por el autor para 120 pulsaciones: versión completa 2,4 s, 0,9 s de CPU y 378 MB de pico; versión recortada 2,1 s, 0,6 s de CPU y 277 MB de pico.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 2,61 GB; con overhead de llama.cpp se puede ejecutar en torno a 3-3,5 GB de memoria, aunque las mediciones del autor son en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo; para mayor velocidad, tarjetas de gama media como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más, y también en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), y por extensión cualquier frontend compatible con GGUF como Ollama o servidores basados en llama.cpp; no se mencionan vLLM ni TGI.
- Latencia y throughput: 2,1 s y 0,6 s de CPU por 120 pulsaciones en la prueba del autor, con 277 MB de pico de memoria; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gemma-4-E2B recortado, Q6_K) | 3.146 M | no disponible | 119.104 tokens | Apache 2.0 + restricciones Gemma | GGUF, 2,61 GB |
| Animateus/gemma-4-E2B-GGUF (completo) | 3.146 M | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| google/gemma-4-E2B (original) | 3.146 M | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar obediencia a instrucciones.
- El recorte de vocabulario degrada gravemente idiomas no incluidos: en polaco, solo el 1,2 % de las líneas se tokenizan igual y la primera palabra correcta cae del 40,4 % al 19,2 %.
- Los identificadores de token están renumerados y los identificadores de tokens especiales están remapeados, lo que rompe la compatibilidad con herramientas que asuman el vocabulario original.
- No incluye codificadores de visión ni de audio, por lo que no puede procesar imágenes ni sonido.
- Riesgo de alucinación inherente a un modelo base de 3.146 millones de parámetros; no se han publicado evaluaciones de sesgo.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma: siguen aplicándose los Términos de uso, la Política de usos prohibidos y la Declaración de uso previsto de Google.
- No es una versión oficial de Google y no está afiliada ni respaldada por la compañía.
- Solo se publica una cuantización (Q6_K); no hay variantes Q4 o Q8 en este repositorio.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-en-de-fr-es-it-pt-nl-GGUF
- Conversión completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
