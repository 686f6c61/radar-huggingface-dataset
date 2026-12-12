# Animateus/gemma-4-E2B-de-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-de-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B`, publicada por el usuario Animateus para su uso con llama.cpp. No es una versión oficial de Google: se trata de una redistribución comunitaria con licencia Apache 2.0, sujeta además a los términos de uso de la familia Gemma que Google mantiene. El modelo original es un transformer de unos 2.830 millones de parámetros (2,83 B), de los cuales aproximadamente la mitad corresponden a tablas de embeddings con una fila por token.

La particularidad de esta ficha es que el vocabulario ha sido recortado drásticamente: de los 262.144 tokens del Gemma 4 E2B original se conservan 88.786, seleccionados por frecuencia en corpus web en alemán e inglés americano (FineWeb y FineWeb-2, unos 40 millones de caracteres por idioma). El objetivo declarado es el motor de sugerencias de texto en dispositivo de TypeSeer, de ahí que el resultado sea un modelo de 2,34 GB en Q6_K frente a los 3,85 GB de la conversión GGUF completa.

Es relevante ahora porque ejemplifica una técnica poco habitual de compresión de vocabulario aplicada a un modelo base pequeño, con métricas publicadas de impacto por idioma. No incluye codificadores de audio ni de visión, y no está ajustado con instrucciones (es un checkpoint base), por lo que su uso previsto es la continuación de texto sin formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base sin ajuste por instrucciones |
| Parametros totales | 2.827.884.579 (2,83 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Aleman e ingles americano (vocabulario recortado); otros idiomas funcionan con peor rendimiento |
| Licencia | Apache 2.0, con restricciones adicionales de los terminos de uso de Gemma |
| Formato de pesos | GGUF (`gemma-4-E2B-de-en.Q6_K.gguf`, 2,34 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Gemma 4 con 2,83 B de parámetros, de los cuales una fracción muy elevada corresponde a las tablas `token_embd` y `per_layer_token_embd` (una fila por token del vocabulario original de 262.144 entradas). Esta conversión no reentrena ni modifica pesos de las capas: parte del checkpoint `google/gemma-4-E2B`, se convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), se recorta el vocabulario y se cuantiza a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`.

El recorte del vocabulario conserva 88.786 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las fusiones del tokenizer que construyen esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminan las filas restantes de las tablas de embeddings y las entradas y fusiones correspondientes del tokenizer, con renumeración de ids y remapeo de los ids de tokens especiales. Los codificadores de audio y visión no están incluidos. No se documentan detalles sobre el dataset de preentrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO; al ser un checkpoint base, no se aplicó ajuste por instrucciones.

## Capacidades

- Generación y continuación de texto sin formato (modelo base, no conversacional).
- Predicción de siguiente token optimizada para autocompletado y sugerencias de teclado en alemán e inglés americano.
- Manejo correcto de otros idiomas a nivel de bytes: las palabras ausentes del vocabulario se deletrean con tokens más cortos o bytes, aunque con calidad notablemente inferior.
- No soporta tool calling ni function calling de forma nativa (checkpoint base sin ajuste).
- No está orientado a agentes ni a razonamiento multi-paso.
- Sin capacidades de visión ni audio en esta conversión (los codificadores no se incluyen).
- Sin modo de razonamiento explícito ni etiquetas think documentadas.
- Capacidad multilingüe limitada al vocabulario recortado; el rendimiento fuera de alemán e inglés cae de forma medible.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado de teclado): es el caso de uso original para el que se creó, con 120 pulsaciones procesadas en 1,9 s, 0,5 s de CPU y 258 MB de pico de memoria en el benchmark del autor.
- Aplicaciones móviles o de escritorio con recursos limitados: el fichero Q6_K de 2,34 GB y el bajo consumo de CPU permiten ejecutarlo en equipos sin GPU dedicada mediante llama.cpp.
- Continuación de texto en alemán e inglés americano: adecuado para completar frases, párrafos o campos de formulario donde no se requiere formato de chat.
- Generación de texto auxiliar en editores: el modelo puede ofrecer continuaciones de una o varias palabras con latencia baja en CPU, integrándose en plugins de escritorio.
- Prototipado rápido de pipelines de NLP en local: sirve como base ligera para experimentar con llama.cpp sin depender de servicios en la nube.
- Filtrado y clasificación de texto aproximada en alemán e inglés: al ser un modelo base, puede utilizarse para puntuar continuaciones o detectar texto anómalo en esos idiomas.
- No es adecuado para atención al cliente multi-turno, agentes con tool calling ni generación de código en producción, ya que es un checkpoint base sin ajuste por instrucciones.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la conversión GGUF completa `Animateus/gemma-4-E2B-GGUF`, no benchmarks estándar (MMLU, HumanEval, GSM8K). "Mismos tokens" es el porcentaje de líneas de test que se dividen exactamente en los mismos tokens; "caracteres ahorrados" son caracteres ahorrados por posición en la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0).

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | sí | 100,0 % | 88,5 % | 2,25 → 2,26 | 52,0 % → 52,1 % |
| en | sí | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 13,6 % | 1,75 → 0,40 | 40,4 % → 14,5 % |

Rendimiento medido con 120 pulsaciones: versión completa 2,3 s, 0,9 s de CPU, 373 MB de pico; versión recortada 1,9 s, 0,5 s de CPU, 258 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q6_K ocupa 2,34 GB; con overhead de contexto y caché KV, se puede ejecutar con unos 3-4 GB de memoria en GPU, aunque el autor reporta ejecución en CPU con 258 MB de pico en su prueba de 120 pulsaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, etc.); en GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamaño y no aprovecharía la capacidad.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más, y también en CPU.
- Opciones de despliegue: llama.cpp (soporte nativo, `llama-cli`, `llama-server`), Ollama y otros frontends compatibles con GGUF. vLLM y TGI no soportan GGUF de forma directa en todos los casos.
- Latencia y throughput: 120 pulsaciones en 1,9 s con 0,5 s de CPU en la prueba del autor; no se publican cifras de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-de-en-GGUF` (este) | 2,83 B | No disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K (2,34 GB) | Vocabulario recortado a de/en |
| `Animateus/gemma-4-E2B-GGUF` | 2,83 B | No disponible | Apache 2.0 + restricciones Gemma | GGUF (3,85 GB) | Vocabulario completo, referencia del autor |
| `google/gemma-4-E2B` | 2,83 B | No disponible | Apache 2.0 + restricciones Gemma | Safetensors | Checkpoint base original |
| Alternativas de ~2-3 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El vocabulario recortado degrada gravemente idiomas distintos del alemán y el inglés americano: en polaco, la primera palabra correcta cae del 40,4 % al 14,5 % y los caracteres ahorrados de 1,75 a 0,40.
- Es un checkpoint base: no responde a instrucciones ni a formato de chat; debe usarse con continuación de texto sin formato.
- No incluye codificadores de visión ni audio, por lo que no puede procesar imágenes ni sonido.
- Riesgo de alucinación inherente a un modelo base pequeño; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 convive con los términos de uso, la política de uso prohibido y la declaración de uso previsto de Gemma, que siguen aplicándose a estos pesos independientemente de quién los redistribuya.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- La longitud de contexto no está documentada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-de-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Conversión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
