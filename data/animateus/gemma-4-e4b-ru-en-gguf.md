# Animateus/gemma-4-E4B-ru-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-ru-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y optimizada para su uso en llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución con un vocabulario drásticamente recortado: de los 262.144 tokens del tokenizador original se conservan 88.101, seleccionados por frecuencia en texto web en ruso e inglés estadounidense (FineWeb y FineWeb-2). El objetivo declarado es el de servir de motor de sugerencias de texto en dispositivo para la aplicación TypeSeer.

El modelo conserva íntegramente las capas y los pesos del checkpoint original de Google; solo se han eliminado filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) correspondientes a tokens poco frecuentes, y se han renumerado los identificadores de token. El resultado es un archivo Q6_K de 4,31 GB frente a los 6,22 GB de la conversión GGUF completa del mismo autor, lo que reduce el uso de memoria y el tiempo de cálculo en CPU.

Es relevante porque demuestra una técnica de compresión poco habitual —poda del vocabulario guiada por frecuencia— aplicada a un modelo de 5.201 millones de parámetros, con mediciones explícitas del coste en calidad para idiomas no contemplados. El precio es una degradación severa del rendimiento fuera del ruso y el inglés, documentada por el propio autor. El modelo es un checkpoint base, no ajustado por instrucciones, y no incluye los codificadores de visión ni de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint base de la familia Gemma 4; detalles de atención y capas no disponibles) |
| Parametros totales | 5.201.208.874 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (único archivo publicado) |
| Idiomas soportados | Ruso e inglés estadounidense (vocabulario optimizado); otros idiomas funcionan con degradación notable |
| Licencia | Apache 2.0, sujeta además a Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base `google/gemma-4-E4B`, convertido a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), podado y posteriormente cuantizado a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E4B-GGUF`. No se ha realizado ningún entrenamiento adicional ni ajuste fino: las capas y los pesos son idénticos al original. La innovación técnica reside exclusivamente en la poda del vocabulario.

La selección de tokens conservados sigue tres criterios: todos los tokens que aparecen al menos tres veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para que el tokenizador construya esos tokens, y todos los tokens de control, de byte y ASCII imprimibles. Se eliminaron las filas restantes de las tablas de embeddings y las entradas correspondientes del tokenizador (incluidas las fusiones cuando existen), con renumeración de identificadores y remapeo de tokens especiales. El autor no documenta la composición del dataset de entrenamiento original de Google, el número de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto por continuación de texto sin formato: es un checkpoint base, no ajustado por instrucciones, por lo que no debe usarse con formato de chat.
- Sugerencia de texto en dispositivo: caso de uso principal declarado, orientado a la aplicación TypeSeer.
- Predicción de siguiente token eficiente en ruso e inglés estadounidense, con vocabulario recortado a esos dos idiomas.
- Funcionamiento en CPU con llama.cpp, sin necesidad de GPU.
- Capacidad multilingüe residual: otros idiomas siguen funcionando mediante tokens más cortos o bytes, pero con calidad muy inferior.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste para instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Visión y audio: no incluidos (los codificadores correspondientes se han omitido en esta conversión).

## Casos de uso

- Sugerencia de texto en dispositivo para teclados y aplicaciones de escritura: el modelo está diseñado específicamente para este escenario; con 120 pulsaciones tarda 3,0 s y consume 418 MB de pico en CPU, lo que lo hace viable en hardware modesto.
- Autocompletado en ruso en entornos sin conexión: la poda preserva el 100 % de los tokens en ruso y el 93,9 % de las sugerencias idénticas al modelo completo, con un ahorro de 1,40 caracteres por posición.
- Autocompletado en inglés estadounidense: mantiene el 97,6 % de tokens idénticos y el 71,9 % de sugerencias idénticas, con 2,38 caracteres ahorrados por posición.
- Procesamiento de texto en local para aplicaciones de escritorio: al ser un GGUF Q6_K de 4,31 GB, puede ejecutarse con llama.cpp en equipos sin GPU dedicada.
- Experimentación con técnicas de poda de vocabulario: sirve como referencia reproducible para estudiar el impacto de reducir el vocabulario en la calidad de generación por idioma.
- Filtrado o generación de texto en pipelines de bajo consumo: su reducción de memoria (418 MB frente a 538 MB del modelo completo) y de tiempo de CPU (0,6 s frente a 1,1 s) lo hacen adecuado para entornos con recursos limitados.
- Evaluación comparativa de degradación multilingüe: útil para medir cuánto pierde un modelo al recortar el vocabulario en idiomas no contemplados, como muestra el caso del polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona únicamente mediciones internas de su prueba de continuación de texto de TypeSeer, comparando el modelo podado con la conversión GGUF completa:

| Idioma | Podado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| Ruso (ru) | Sí | 100,0 % | 93,9 % | 1,39 → 1,40 | 39,5 % → 39,4 % |
| Inglés (en) | Sí | 97,6 % | 71,9 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| Polaco (pl) | No | 0,0 % | 13,8 % | 1,84 → 0,39 | 42,8 % → 15,5 % |

Mediciones de rendimiento con 120 pulsaciones: modelo completo 3,7 s (1,1 s de CPU, pico de 538 MB); modelo podado 3,0 s (0,6 s de CPU, pico de 418 MB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 4,31 GB, por lo que se necesita al menos esa cantidad de memoria (RAM o VRAM) más el espacio de trabajo del contexto.
- GPU recomendadas: no especificadas por el autor; al estar orientado a CPU y llama.cpp, no requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: llama.cpp (probado con la build b11115 para la conversión); también compatible con Ollama y otros frontends basados en GGUF, aunque no se confirma explícitamente.
- Latencia y throughput: 3,0 s para 120 pulsaciones en la prueba del autor, con 0,6 s de CPU y pico de 418 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-ru-en-GGUF | 5.201.208.874 | no disponible | 88.101 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 5.201.208.874 (mismo checkpoint) | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E4B | 5.201.208.874 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors (original) |

La comparativa se limita al mismo checkpoint en distintas presentaciones, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables. El modelo podado ofrece un 31 % menos de tamaño de archivo (4,31 GB frente a 6,22 GB) y un 22 % menos de pico de memoria (418 MB frente a 538 MB) a costa de perder calidad fuera del ruso y el inglés.

## Limitaciones y advertencias

- Degradación severa en idiomas no contemplados: en polaco solo el 13,8 % de las sugerencias coinciden con el modelo completo y la primera palabra correcta cae del 42,8 % al 15,5 %.
- Es un checkpoint base: no está ajustado por instrucciones ni para formato de chat; debe usarse con continuación de texto sin formato.
- No incluye codificadores de visión ni de audio, por lo que carece de capacidades multimodales.
- Riesgo de alucinación inherente a los modelos de lenguaje base, no cuantificado por el autor.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un checkpoint de Google, hereda los sesgos de sus datos de entrenamiento originales.
- Restricciones de licencia: aunque la etiqueta es Apache 2.0, siguen aplicándose los Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google, que no quedan anulados por la redistribución.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por la empresa.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- El vocabulario recortado implica que los identificadores de token no coinciden con los del tokenizador original, lo que puede romper herramientas que asuman el vocabulario estándar de Gemma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-ru-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
