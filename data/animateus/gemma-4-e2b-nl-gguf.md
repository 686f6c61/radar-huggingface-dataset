# Animateus/gemma-4-E2B-nl-GGUF

## Resumen

`Animateus/gemma-4-E2B-nl-GGUF` es una adaptación comunitaria del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus en formato GGUF para su uso con llama.cpp. No es una versión oficial de Google: se trata de una conversión a Q6_K con un vocabulario drásticamente recortado (de 262.144 a 50.342 tokens) orientado al neerlandés, pensada para el motor de sugerencias de texto en dispositivo de TypeSeer.

El modelo conserva la arquitectura y los pesos del Gemma 4 E2B original (2.424 millones de parámetros totales según los safetensors del checkpoint base), pero elimina las filas de las tablas de embeddings correspondientes a tokens que no aparecen con frecuencia suficiente en neerlandés. El resultado es un archivo de 2,01 GB frente a los 3,85 GB de la conversión GGUF completa, con una huella de memoria en CPU de 238 MB de pico durante una prueba de 120 pulsaciones de tecla.

Es relevante porque demuestra una técnica poco habitual: el recorte de vocabulario guiado por frecuencia lingüística sobre un modelo base, con mediciones explícitas de la degradación en otros idiomas. Es un artefacto muy especializado (autocompletado en neerlandés en local), no un modelo de propósito general, y así debe evaluarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, checkpoint base de Google); sin encoders de audio ni visión en este GGUF |
| Parámetros totales | 2.424.376.355 (checkpoint base en safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único archivo publicado |
| Idiomas soportados | Neerlandés (objetivo del recorte); otros idiomas funcionan con peor predicción al tokenizarse en subtokens o bytes |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) que Google mantiene |
| Formato de pesos | GGUF (`gemma-4-E2B-nl.Q6_K.gguf`, 2,01 GB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B, un transformer de Google con 262.144 tokens de vocabulario y aproximadamente la mitad de sus parámetros concentrados en tablas con una fila por token (`token_embd` y `per_layer_token_embd`). Esta versión no reentrena nada: parte de la conversión a bf16 con `convert_hf_to_gguf.py` (build b11115) de llama.cpp, recorta las filas de embeddings y las entradas y merges del tokenizador, renumera los ids de token y remapea los ids especiales, y finalmente cuantiza a Q6_K con la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`.

El criterio de recorte es explícito: se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que los merges del tokenizador construyan esos tokens, y todos los tokens de control, de byte y ASCII imprimible. Se eliminan el resto de filas y sus entradas correspondientes. Las capas y los pesos restantes son idénticos al original. El recorte se realizó con scripts propios de TypeSeer. No hay información sobre datos de entrenamiento, RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no ajustado a instrucciones).
- Autocompletado y sugerencia de texto en neerlandés en dispositivo, que es el caso de uso declarado.
- Tokenización eficiente en neerlandés: el 100,0 % de las líneas de prueba se dividen exactamente en los mismos tokens que el modelo completo.
- Capacidad multilingüe residual: el inglés sigue funcionando, pero con peor predicción (53,0 % de tokens idénticos y 62,0 % de sugerencias idénticas respecto al modelo completo).
- No incluye tool calling, function calling, modo de razonamiento, visión ni audio: los encoders de audio y visión fueron descartados en la conversión.
- No es adecuado para uso conversacional con formato de chat; el autor indica explícitamente que se le debe pasar texto en bruto.

## Casos de uso

- Autocompletado en aplicaciones de escritura en neerlandés: es el propósito original (TypeSeer). El modelo predice la continuación de una línea de texto con 2,18 caracteres ahorrados por posición en la prueba de continuación del autor, con temperatura 0.
- Teclados predictivos y barras de sugerencias en móvil o escritorio: el pico de 238 MB de memoria y 0,5 s de CPU en 120 pulsaciones lo hacen viable en hardware modesto sin GPU.
- Correctores y asistentes de redacción en neerlandés para oficinas o entornos educativos: al ejecutarse en local con llama.cpp, no requiere enviar texto del usuario a un servidor.
- Prototipado de funciones de texto predictivo en neerlandés dentro de un producto: el formato GGUF permite integrarlo con `llama-cli`, `llama-server` o bindings de llama.cpp sin infraestructura adicional.
- Evaluación comparativa de técnicas de recorte de vocabulario: sirve como referencia reproducible para medir el coste en calidad de reducir el vocabulario de un modelo base multilingüe.
- Filtrado o generación de texto auxiliar en pipelines de procesamiento de neerlandés donde el coste por token importa más que la calidad absoluta: el archivo es un 48 % más pequeño que la conversión completa (2,01 GB frente a 3,85 GB).
- Investigación sobre tokenización y eficiencia en modelos pequeños: el par de mediciones neerlandés/inglés documenta el compromiso entre tamaño y cobertura léxica.

## Benchmarks y rendimiento

El autor publica mediciones propias de continuación de texto (longitud media, temperatura 0) comparando con `Animateus/gemma-4-E2B-GGUF` completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | sí | 100,0 % | 94,3 % | 2,14 → 2,18 | 52,3 % → 52,9 % |
| en | no | 53,0 % | 62,0 % | 2,36 → 2,27 | 56,0 % → 54,4 % |

Rendimiento medido en 120 pulsaciones de tecla: modelo completo 2,2 s de pared y 0,9 s de CPU con 373 MB de pico; modelo recortado 2,4 s de pared y 0,5 s de CPU con 238 MB de pico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo está pensado para CPU. En GPU, el archivo Q6_K de 2,01 GB requiere aproximadamente 2,5-3 GB de VRAM contando overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede alojarlo; también funciona en CPU sin GPU.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB (GTX 1650, RTX 3050 en adelante). El escenario declarado es ejecución en CPU con 238 MB de pico.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF (Ollama, LM Studio) siempre que acepte el archivo y el vocabulario recortado.
- Latencia y throughput: 2,4 s de pared y 0,5 s de CPU para 120 pulsaciones en la prueba del autor; no hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Animateus/gemma-4-E2B-nl-GGUF` (este) | 2,42 B | no disponible | 50.342 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,01 GB |
| `Animateus/gemma-4-E2B-GGUF` | 2,42 B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF completo, 3,85 GB |
| `google/gemma-4-E2B` | 2,42 B | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | Safetensors, checkpoint base |

La comparación relevante es interna a la familia: este modelo sacrifica cobertura léxica multilingüe a cambio de un 48 % menos de tamaño y un 36 % menos de memoria pico en CPU, con una pérdida de calidad medible en inglés y prácticamente nula en neerlandés. No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la predicción en idiomas distintos del neerlandés: en inglés solo el 53,0 % de las líneas se tokenizan igual y la primera palabra correcta cae del 56,0 % al 54,4 %.
- Es un modelo base sin ajuste a instrucciones: no responde a formato de chat ni a instrucciones; hay que alimentarlo con texto en bruto para continuar.
- No incluye visión ni audio, aunque el checkpoint base los soporte.
- Riesgo de alucinación y de continuaciones incoherentes inherente a un modelo base pequeño; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 convive con las restricciones de uso de Gemma de Google (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicando a estos pesos independientemente de quién los redistribuya.
- No es una versión oficial de Google y no está afiliado ni respaldado por la compañía; "Gemma" es una marca de Google LLC.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día: no hay validación externa de su funcionamiento.
- La longitud de contexto no está documentada en la información disponible.
- El recorte se hizo con scripts propios de TypeSeer no publicados en detalle; la reproducibilidad del proceso depende de esa descripción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Conversión GGUF completa de referencia: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
