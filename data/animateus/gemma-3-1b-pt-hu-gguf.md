# Animateus/gemma-3-1b-pt-hu-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-hu-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt`, publicada por el usuario Animateus (no por Google) y optimizada específicamente para el húngaro mediante una poda agresiva del vocabulario. El modelo original de Google tiene 262 144 tokens en su tabla de embeddings; esta versión conserva solo 45 340, eliminando las filas de `token_embd` correspondientes a tokens que no aparecen al menos tres veces en unos 40 millones de caracteres de texto web en húngaro (FineWeb y FineWeb-2). El resultado es un fichero Q6_K de 0,74 GB frente a los 1,01 GB de la conversión completa equivalente.

El modelo está pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, un caso de uso de autocompletado de baja latencia y huella de memoria reducida. No es una versión instruction-tuned: es un checkpoint base que debe alimentarse con texto sin formato para continuar, no con instrucciones en formato chat. La poda del vocabulario preserva los tokens de control, byte y ASCII imprimible, y renumera los ids de token, por lo que el tokenizador resultante es distinto del original.

La relevancia de esta ficha es doble: por un lado documenta una técnica de compresión poco habitual (poda de vocabulario guiada por frecuencia lingüística) aplicada a un modelo pequeño; por otro, sirve de ejemplo de las penalizaciones que esa poda impone fuera del idioma objetivo, con degradación medible en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, checkpoint base) |
| Parametros totales | 750 127 744 (dato real de safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); unico fichero publicado |
| Idiomas soportados | Húngaro (objetivo, vocabulario podado); inglés y otros idiomas funcionan con peor rendimiento |
| Licencia | Gemma Terms of Use (gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-1b-pt`, un transformer decoder-only de la familia Gemma 3 con 750 millones de parámetros. Aproximadamente un tercio de esos parámetros corresponden a la tabla de embeddings del vocabulario original de 262 144 tokens. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint `-pt` (pre-trained), no incorpora ajuste por instrucciones.

La modificación respecto al original consiste en una poda del vocabulario: se conservan los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens con el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de `token_embd` y las entradas correspondientes del tokenizador (y sus merges), renumerando los ids y remapeando los ids de tokens especiales. El proceso se hizo con los scripts propios de TypeSeer: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115), poda y cuantización a Q6_K con la misma importance matrix que la conversión completa de Animateus. El resto de capas y pesos no se modifica.

## Capacidades

- Generación de texto por continuación de texto sin formato (modelo base, no instruido).
- Autocompletado y sugerencias de texto en húngaro, caso de uso declarado por el autor.
- Tokenización eficiente en húngaro: el 100 % de las líneas de prueba en húngaro se dividen exactamente en los mismos tokens que con el vocabulario completo.
- Soporte de otros idiomas con degradación: en inglés solo el 9,6 % de las líneas mantiene la misma tokenización.
- Inferencia en CPU y en dispositivo mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento; al ser un checkpoint base, estas capacidades no están disponibles.

## Casos de uso

- Autocompletado en dispositivo para húngaro: el modelo está diseñado para el motor de TypeSeer, con 236 MB de pico de memoria y 0,3 s de CPU en una prueba de 120 pulsaciones, lo que lo hace viable en portátiles y equipos sin GPU dedicada.
- Sugerencias de texto en editores ligeros: la ventana de contexto y la latencia medidas encajan con la predicción de la siguiente palabra o frase en herramientas de escritura.
- Prototipado de modelos Gemma 3 pequeños en llama.cpp: sirve como checkpoint de referencia para probar pipelines de cuantización y poda de vocabulario.
- Investigación sobre compresión de vocabularios: permite reproducir el efecto de la poda guiada por frecuencia comparando con la conversión completa de Animateus.
- Generación de texto en húngaro en entornos con restricciones de almacenamiento: el fichero de 0,74 GB frente a 1,01 GB reduce el espacio en disco y el ancho de banda de descarga.
- Aplicaciones educativas o de demostración de modelos base: al no estar instruido, es adecuado para experimentos de continuación de texto y análisis de distribuciones de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de su prueba de continuación de texto (longitud media, temperatura 0) comparando la versión podada con la conversión completa:

| Idioma | Podado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| hu | sí | 100,0 % | 81,0 % | 0,67 → 0,70 | 24,7 % → 24,9 % |
| en | no | 9,6 % | 50,6 % | 2,26 → 2,08 | 55,3 % → 51,7 % |

Medición de latencia y memoria en una prueba de 120 pulsaciones: versión completa 2,0 s y 335 MB de pico; versión podada 1,8 s, 0,6 s de CPU y 236 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un fichero Q6_K de 0,74 GB, cabe holgadamente en GPUs de consumo; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible; el modelo está orientado a CPU y a inferencia en dispositivo.
- Cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060 en adelante) y en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el autor documenta `llama-cli -hf Animateus/gemma-3-1b-pt-hu-GGUF:Q6_K`.
- Latencia y throughput: 1,8 s y 0,3 s de CPU para 120 pulsaciones en la prueba del autor; no hay datos de tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-hu-GGUF | 750 M (vocabulario podado a 45 340 tokens) | no disponible | Gemma | GGUF Q6_K | Optimizado para húngaro, 0,74 GB |
| Animateus/gemma-3-1b-pt-GGUF | 750 M (vocabulario completo, 262 144 tokens) | no disponible | Gemma | GGUF | Referencia completa, 1,01 GB |
| google/gemma-3-1b-pt | 750 M | no disponible | Gemma | safetensors | Checkpoint original de Google, sin cuantizar |

No se dispone de datos de rendimiento comparativo con otros modelos de 1B en la información proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint base, no sigue instrucciones ni mantiene formato de chat; usarlo con prompts conversacionales produce resultados deficientes.
- La poda del vocabulario degrada notablemente el rendimiento fuera del húngaro: en inglés solo el 9,6 % de las líneas conserva la tokenización y la primera palabra correcta cae del 55,3 % al 51,7 %.
- El tokenizador y los ids de token son distintos del modelo original de Google; no es intercambiable con herramientas que asuman el vocabulario estándar de Gemma 3.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- El uso está sujeto a los Gemma Terms of Use, incluida la sección 3.2 y la Gemma Prohibited Use Policy; es necesario revisar las restricciones antes de un uso comercial.
- Riesgo de alucinación inherente a un modelo base de 750 M parámetros; no se han publicado evaluaciones de sesgo ni de seguridad.
- No se dispone de información sobre la longitud de contexto soportada en esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-hu-GGUF
- Conversión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
