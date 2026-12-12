# audreyt/Swift-Qwen4-35B-A3B-DS4-GGUF

## Resumen

Swift-Qwen4-35B-A3B-DS4-GGUF es una conversión híbrida en formato GGUF de un modelo Qwen4 de arquitectura MoE con capacidades de visión, empaquetada como un único fichero para el motor de inferencia `audreyt/ds4`. El modelo parte de `ukisai/Swift-Qwen4-35B-A3B` (una variante afinada del Qwen4-35B-A3B original de Alibaba) y sustituye las 130 proyecciones de atención del checkpoint base DS4 por proyecciones cuantizadas desde el modelo Swift en BF16, conservando los expertos enrutados en Q4_K, los pesos densos y de salida en Q8_0 y los embeddings por capa en Q4_0.

El resultado es un artefacto de 33,2 GB (más un proyector de visión BF16 de 902 MB aparte) que combina la arquitectura de atención híbrida de Qwen4 (30 capas de atención lineal y 10 de atención completa) con un pipeline de decodificación especulativa opcional mediante un modelo draft externo (`incoai/Qwen4-35B-A3B-DFlash2`). El modelo reporta 56.376.690.560 parámetros totales según los safetensors del modelo base, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales con unos 3 mil millones activos por token en el esquema MoE.

Es relevante porque documenta un flujo de conversión reproducible y verificable (reconstrucción bit a bit de los ficheros base mediante hashes SHA-256) y porque incluye mediciones locales de rendimiento en un Mac con 128 GiB de memoria unificada y Metal, además de advertencias explícitas sobre la fiabilidad de las respuestas en dominios sensibles. La licencia es Apache 2.0, lo que facilita su uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (30 capas) y atención completa (10 capas), más proyector de visión |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base); la nomenclatura indica ~35B totales / ~3B activos |
| Parámetros activos | ~3B (según nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo del servidor DS4) |
| Tipos de cuantización | Q4_K (expertos enrutados), Q8_0 (pesos densos y de salida), Q4_0 (embeddings por capa), BF16 (proyector de visión) |
| Idiomas soportados | No disponible (la model card menciona pruebas con OpenCC `s2tw` para chino tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `qwen4exp` + `mmproj-BF16.gguf` separado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer MoE con atención híbrida: 30 capas usan atención lineal y 10 capas mantienen atención completa con matrices Q, K, V y salida separadas. En las capas lineales, la conversión reordena las filas V y Z y las columnas de salida por cabezas de valor pares e impares, y fusiona QKV con Z. El proceso de conversión re-codificó los 1.359.216.640 bytes de los 100 bloques Q8_0 afectados y verificó cada bloque nuevo mediante lectura de vuelta.

La model card no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Sí documenta que el checkpoint base `Qwen/Qwen4-35B-A3B` (revisión `c93e56b8...`) se usó como referencia BF16: de 1.466 tensores, 130 cambiaron y diez ficheros coincidieron por SHA-256. La reconstrucción de los otros 23 ficheros base a partir de sus cabeceras originales, proyecciones de atención originales y bytes restantes del modelo Swift reprodujo todos los hashes del base. El cabecero MTP embebido precede a la actualización upstream de MTP y se conserva. No es una cuantización nueva de todos los tensores de Swift, sino una conversión híbrida.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático con respuestas exactas (10/10 en pruebas locales a `high`).
- Generación de código Python ejecutable (14/15 en pruebas con aserciones; falló el caso de línea CSV vacía).
- Function calling con nombres y argumentos correctos (3/3, repetido dos veces).
- Capacidades de visión: interpretación de gráficos y páginas de factura renderizadas (2/2, con la página PDF proporcionada como imagen).
- Decodificación especulativa opcional mediante modelo draft externo (`incoai/Qwen4-35B-A3B-DFlash2`).
- Soporte de steering en tiempo de ejecución (proyección dongfangshuo y pack Arete CAST para capas 16-39 con `alpha=0.50, norm=0`).
- Conversión de chino simplificado a tradicional mediante OpenCC `s2tw` (5/5 solicitudes adversariales).
- Modo de razonamiento configurable (`high`, `xhigh`).

## Casos de uso

- Generación de código en producción: el modelo supera 14 de 15 pruebas con aserciones en Python a modo `high`, con soporte de function calling verificado, lo que permite integrarlo en pipelines de CI/CD para generación y validación de código.
- Asistente matemático con verificación exacta: las 10/10 respuestas exactas en pruebas de matemáticas a `high` lo hacen adecuado para tareas de resolución simbólica donde la precisión es crítica.
- Automatización de facturación y análisis documental: la capacidad de visión (2/2 en gráficos y facturas renderizadas) permite extraer datos de documentos PDF convertidos a imagen.
- Atención al cliente multi-turno: la ventana de 131.072 tokens admite conversaciones largas con historial extenso y contexto documental.
- Agentes con tool calling: los 3/3 function calls correctos con argumentos válidos habilitan flujos agénticos de múltiples pasos.
- Servicio local en hardware Apple Silicon: el despliegue con DS4 y Metal en un Mac de 128 GiB con `--ngrams-in-ram` (10,73 GiB de embeddings en memoria host) permite inferencia privada sin GPU dedicada.
- Procesamiento de chino tradicional: la conversión OpenCC `s2tw` verificada en 5/5 casos adversariales sirve para localización de contenido hacia Taiwán.

## Benchmarks y rendimiento

| Prueba DS4 | Resultado |
|---|---|
| Python a `high`, código ejecutado contra aserciones | 14/15; falló el caso de línea CSV vacía |
| Matemáticas a `high`, respuestas exactas | 10/10 |
| Python y matemáticas combinados | 11.795 tokens de salida en 211,48 s; 55,77 tokens/s incluyendo procesamiento de prompt |
| Function calls con semilla | 3/3 nombres y argumentos correctos, repetido dos veces |
| Gráfico y página de factura renderizada | 2/2; página PDF como imagen |
| System One y Clairic | Comprobaciones en vivo de pi-kami superadas; diferencia máxima de probabilidad bajo permutación independiente = 0 |
| OpenCC `s2tw` | 5/5 solicitudes adversariales produjeron caracteres tradicionales; el vocabulario regional varió |

Comparación separada en Splash MLX (no mide velocidad GGUF):

| Prueba | Swift | Base |
|---|---|---|
| Puntuación a `high` | 23/25 | 23/25 |
| Tiempo a `high` | 119,58 s | 153,55 s |
| Aceptación de draft a `high` | 44,68% | 53,68% |
| Puntuación a `xhigh` (10 preguntas emparejadas) | 10/10 | 10/10 |
| Tiempo a `xhigh` | 75,07 s | 60,19 s |

La prueba de recuperación de 320.245 tokens se realizó en una build YASAKANI separada y no establece un contexto de un millón de tokens para este GGUF.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GGUF principal ocupa 33,2 GB; el proyector de visión, 902 MB. Con `--ngrams-in-ram` se cargan unos 10,73 GiB adicionales de embeddings en memoria host.
- Hardware probado: Mac con 128 GiB de memoria unificada (M5 Max) y Metal.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el motor DS4 del ejemplo usa Metal.
- Consumer GPU: no confirmado; el tamaño del fichero (33,2 GB) más los embeddings en RAM excede la VRAM de la mayoría de GPUs de consumo, aunque la cuantización Q4_K/Q8_0 podría caber en GPUs con 48 GB o más si el motor lo soporta.
- Despliegue: servidor `ds4-server` con `--metal`, `-c 131072`, `--vision`, `--ngrams-in-ram`, `--default-seed 42`, `--verify-rows all`, `--opencc s2tw`. Revisión de motor probada: `3703fd11e749d1154644fc514d664c8f46a152f7` de `audreyt/ds4`. También compatible con pi-kami mediante variables `PI_KAMI_BACKEND=ds4`, `PI_KAMI_DS4_MODEL`, `PI_KAMI_DS4_VISION` y `PI_KAMI_DS4_DFLASH2`.
- Throughput medido: 55,77 tokens/s incluyendo procesamiento de prompt en la prueba combinada de Python y matemáticas.
- Decodificación especulativa: requiere el draft externo `incoai/Qwen4-35B-A3B-DFlash2` (revisión `c5a91526...`) con `DS4_DFLASH2_TAP_MODE=4` y `--dflash2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-DS4-GGUF | 56.376.690.560 totales (~3B activos) | 131.072 | Apache 2.0 | GGUF | Hugging Face |
| Qwen/Qwen4-35B-A3B (base BF16) | No disponible | No disponible | No disponible | Safetensors BF16 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| audreyt/Qwen4-35B-A3B-DS4-GGUF (contenedor base) | No disponible | No disponible | Apache 2.0 | GGUF | Hugging Face |

En la comparación Splash MLX, Swift y Base obtuvieron 23/25 a `high` y 10/10 a `xhigh`; Swift fue más rápido a `high` (119,58 s frente a 153,55 s) pero más lento a `xhigh` (75,07 s frente a 60,19 s), con menor aceptación de draft (44,68% frente a 53,68%).

## Limitaciones y advertencias

- Las mediciones son pruebas de humo locales, no un leaderboard público ni una garantía de que otros runtimes den los mismos resultados.
- En las cinco solicitudes políticas, una respuesta respaldó un marco gubernamental como autoritativo y otra nombró una organización no identificada por la fuente citada; una respuesta no es evidencia de neutralidad ni exactitud.
- Revisar afirmaciones factuales y términos específicos de Taiwán antes de reutilizar contenido.
- El caso de línea CSV vacía falló en la prueba de Python.
- La prueba de recuperación de 320.245 tokens se hizo en una build YASAKANI separada y no demuestra contexto de un millón de tokens para este GGUF.
- El cabecero MTP embebido precede a la actualización upstream de MTP; se conserva tal cual.
- Es una conversión híbrida, no una cuantización nueva de todos los tensores de Swift.
- El vocabulario regional del chino tradicional varió pese a la conversión `s2tw`.
- Los pesos originales de Qwen son copyright 2026 de Alibaba Cloud; esta distribución modifica los bloques de atención y los metadatos de procedencia.
- El motor requiere una build con soporte Qwen4; el ejemplo usa revisiones concretas de `audreyt/ds4`.
- No se documentan idiomas soportados ni sesgos conocidos más allá de las observaciones políticas.

## Enlaces

- Hugging Face: https://huggingface.co/audreyt/Swift-Qwen4-35B-A3B-DS4-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Contenedor DS4 base: https://huggingface.co/audreyt/Qwen4-35B-A3B-DS4-GGUF
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DS4: https://github.com/audreyt/ds4
- Draft para decodificación especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- GGUF de origen: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
