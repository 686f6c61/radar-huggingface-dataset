# Harsha001/Carbon-X-ROCmFPX

## Resumen

Carbon-X-ROCmFPX es la cuantización de Carbon-X, un modelo de lenguaje de 14.800 millones de parámetros (14,8B) desarrollado por Hugging Face Bio para la comprensión y generación de secuencias de ADN, publicada por el usuario Harsha001 en formato GGUF con los tipos de peso propietarios ROCmFPX de baja precisión, orientados a GPU AMD (Vulkan y HIP/ROCm). El modelo base resuelve una tarea poco común: aceptar ADN crudo en un mensaje de chat y responder en inglés sobre efectos de variantes, regiones reguladoras, grupos de organismos o predicción de bases siguientes.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco extendida (ROCmFP4/ROCmFPX) con mediciones explícitas de divergencia KL frente al modelo BF16 tanto en texto como en ADN. Por otro lado, el repositorio está **archivado**: los ficheros se eliminaron el 31 de diciembre de 2026 y ya no se pueden descargar, aunque la página permanece como documentación. Las cifras de descarga acumulada al retirarse fueron 5.236 (4.065 en el recuento de la API de Hugging Face).

El contexto de entrenamiento (nativo) soportado por los ajustes recomendados es de 40.960 tokens, y el tokenizador híbrido distingue tramos de A/C/G/T y los corta automáticamente en tokens de 6 bases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (modelo base de Hugging Face Bio; el fork ROCmFPX de llama.cpp menciona soporte de tokenizador híbrido de ADN) |
| Parámetros totales | 14,8B (según descripción del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el comando de ejecución recomendado, `-c 40960`) |
| Tipos de cuantización | ROCmFPX `Q8_0_ROCMFPX` (8 bits), `Q6_0_ROCMFPX` (6 bits, listado como `Q6_K`), `Q4_0_ROCMFP4_STRIX` (4 bits, receta para Strix Halo `gfx1151`), `Q4_0_ROCMFP4_FAST` (4 bits, una escala por bloque); tensores de embedding y salida en `Q8_0` estándar. `Q3_0_ROCMFPX` fue calculado pero no publicado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos de peso exclusivos de ROCmFPX; no cargan en llama.cpp estándar, LM Studio ni Ollama) |

Tamaño de los ficheros publicados:

| Fichero | Tamaño | KLD texto | Same top texto | KLD ADN | Same top ADN |
|---|---:|---:|---:|---:|---:|
| `Carbon-X-Q8_0_ROCMFPX.gguf` | 15,3 GB | 0,0032 | 97,24 % | 0,0238 | 79,54 % |
| `Carbon-X-Q6_K_ROCMFPX.gguf` | 12,2 GB | 0,0084 | 95,57 % | 0,0290 | 78,72 % |
| `Carbon-X-Q4_0_ROCMFP4_STRIX.gguf` | 8,7 GB | 0,0721 | 88,78 % | 0,0968 | 71,85 % |
| `Carbon-X-Q4_0_ROCMFP4_FAST.gguf` | 8,7 GB | 0,0734 | 88,68 % | 0,0963 | 72,01 % |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Carbon-X (tipo de transformer, número de capas, cabezas de atención ni composición del dataset). Sí se sabe que fue post-entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking: false`), y que el tokenizador es híbrido: llama.cpp upstream (PR #30825) etiqueta las secuencias de bases A/C/G/T en el prompt y las divide en tokens de 6 bases, de forma que el propio modelo consume ADN como entrada. En 9 cadenas de prueba (ejemplos de la model card, bases en minúscula, longitudes no múltiplos de 6, códigos `N` y de ambigüedad, bloques separados por espacios, palabras cortas como "CAT", el formato de chat y 1.000 bases de ADN humano), el tokenizador del fork produjo exactamente los mismos ids que el tokenizador Python de Hugging Face Bio.

El proceso de cuantización es reproducible y está documentado: conversión a BF16 con `convert_hf_to_gguf.py` del fork, generación de una importance matrix sobre texto de calibración general (`calibration_datav3`) en bloques de 512 tokens, y cuantización con `llama-quantize --imatrix` para cada tipo, usando `--token-embedding-type q8_0 --output-tensor-type q8_0` en los ficheros de 4 bits. Cuando esos tensores se bajaron a 4 bits, el fichero reducía 0,6 GB pero el ADN empeoraba claramente (KLD de ADN 0,129, same top 63,0 %), por lo que no se publicaron. Como referencia, un `Q4_K_M` estándar construido de la misma forma (9,6 GB) midió KLD de texto 0,0334 y KLD de ADN 0,0486, aproximadamente la mitad de pérdida que los ficheros de 4 bits ROCmFPX.

## Capacidades

- Generación de texto en inglés con entrada de secuencias de ADN crudo dentro del mensaje de chat.
- Predicción de efectos de variantes (por ejemplo, cambios de una base en una ventana genómica).
- Identificación de regiones reguladoras y grupos de organismos.
- Predicción de bases siguientes en una secuencia.
- Tokenización híbrida automática de tramos de ADN en tokens de 6 bases, con el fork ROCmFPX de llama.cpp.
- Tarjeta y plantilla de chat compatibles con `--jinja`; el modelo funciona con razonamiento desactivado (flags de "thinking" desactivados mediante `--chat-template-kwargs`).
- Ajustes de muestreo recomendados: temperatura 0,6, top-p 0,95, top-k 20, min-p 0.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Anotación asistida de variantes: introducir una ventana genómica con una variante concreta y obtener una descripción en lenguaje natural del cambio de base y su efecto local, como muestra el ejemplo de la model card ("...CCTGAGGAG..." a "...CCTGTGGAG...").
- Triage de variantes en pipelines bioinformáticos: usar el modelo como paso de pre-clasificación sobre resultados de llamada de variantes, solo en entornos con el fork ROCmFPX compilado.
- Etiquetado de regiones reguladoras: clasificar tramos de ADN candidatos procedentes de picos de ChIP-seq o de predicciones de elementos no codificantes.
- Predicción de continuación de secuencia: generar bases siguientes en fragmentos de ADN para experimentos de diseño o para comprobar coherencia de secuencias.
- Exploración educativa de genómica: chat interactivo en el que el usuario pega ADN y recibe explicaciones en inglés, útil para prototipos y demostraciones.
- Investigación sobre cuantización de baja precisión: los ficheros y sus métricas de KLD permiten estudiar la degradación de un modelo especializado en ADN al pasar de 8 a 6 y 4 bits.
- Evaluación de despliegue en GPU AMD: medir el comportamiento de los tipos ROCmFP4/ROCmFPX en hardware AMD con Vulkan o HIP/ROCm frente a cuantizaciones estándar.
- Base para comparar tokenizadores: validar que el tokenizador híbrido de ADN del fork reproduce los ids del tokenizador Python de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que las métricas reportadas muestran cuánto cambia la predicción de cada fichero respecto a BF16, no la precisión en tareas. Las cifras publicadas son de divergencia:

| Referencia BF16 | Perplejidad |
|---|---:|
| WikiText-2 (40 bloques de 512 tokens) | 9,2710 |
| ADN humano (42 segmentos de 3.072 bases, cromosomas 1 a 22, GRCh38 vía Ensembl, bloques de 512 tokens) | 1.446,4 |

| Fichero | KLD texto | Same top texto | KLD ADN | Same top ADN |
|---|---:|---:|---:|---:|
| `Q8_0_ROCMFPX` | 0,0032 | 97,24 % | 0,0238 | 79,54 % |
| `Q6_K_ROCMFPX` | 0,0084 | 95,57 % | 0,0290 | 78,72 % |
| `Q4_0_ROCMFP4_STRIX` | 0,0721 | 88,78 % | 0,0968 | 71,85 % |
| `Q4_0_ROCMFP4_FAST` | 0,0734 | 88,68 % | 0,0963 | 72,01 % |
| `Q4_K_M` estándar (comparación, 9,6 GB) | 0,0334 | no disponible | 0,0486 | no disponible |
| `Q3_0_ROCMFPX` (no publicado, 8,5 GB) | 0,134 | no disponible | 0,169 | no disponible |

## Requisitos de hardware

- VRAM estimada: coherente con el tamaño de cada fichero más la caché KV para 40.960 tokens; los tamaños de fichero van de 8,7 GB (4 bits) a 15,3 GB (8 bits). No se publican cifras de VRAM de inferencia verificadas.
- La model card indica que **los ficheros no se habían probado en hardware AMD** en el momento de la publicación, pese a estar orientados a GPU AMD.
- Se mencionan objetivos de compilación `gfx1151` (Strix Halo) y `gfx1100` (RX 7900), compilando con `-DGGML_HIP=ON -DAMDGPU_TARGETS=...` o con `-DGGML_VULKAN=ON`.
- No hay datos de si el modelo cabe en GPU de consumo: los ficheros de 4 bits (8,7 GB) son los únicos con posibilidad de encajar en tarjetas de 12-16 GB para contextos reducidos; el de 8 bits (15,3 GB) no cabría en 16 GB con contexto amplio.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (`llama-server` con `-ngl 999 -c 40960 --jinja`). **No** cargan en llama.cpp estándar, LM Studio ni Ollama; para esos entornos, la alternativa es `HuggingFaceBio/Carbon-X-GGUF`.
- Latencia y throughput: no disponibles para este modelo; la model card solo menciona, para otro modelo distinto (DeepSeek-V4.1-Flash-1214, 128 GB Strix Halo), unos 21 tokens por segundo medidos por la comunidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harsha001/Carbon-X-ROCmFPX | 14,8B (base) | 40.960 | GGUF ROCmFPX (solo fork) | Apache 2.0 | Archivado, descargas retiradas el 31-12-2026 |
| HuggingFaceBio/Carbon-X | 14,8B | no disponible | BF16 (Hugging Face) | Apache 2.0 (según derivado) | Activo |
| HuggingFaceBio/Carbon-X-GGUF | 14,8B | no disponible | GGUF estándar (`Q4_K_M` 9,6 GB) | Apache 2.0 | Activo |
| ROCmFPX `Q4_K_M` de referencia | 14,8B | 40.960 | GGUF estándar | Apache 2.0 | Comparación interna de la model card |

No se dispone de modelos comparables de la misma categoría (modelos de lenguaje para ADN) con datos verificados en la información proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Los ficheros fueron eliminados el 31 de diciembre de 2026; el repositorio no es utilizable salvo que se conserve una copia local.
- No es una publicación oficial de Hugging Face Bio y no está afiliada a sus autores originales.
- Los ficheros solo cargan con el fork ROCmFPX de llama.cpp; los tipos de peso no existen en llama.cpp estándar, LM Studio ni Ollama.
- No se habían probado en GPU AMD en el momento de la publicación.
- El modelo solo admite inglés como idioma de salida.
- La precisión de tareas no se midió: las métricas publicadas son de divergencia respecto a BF16, no de exactitud.
- En ADN la perplejidad BF16 es alta (1.446,4) y el modelo rara vez está seguro del token siguiente; el "same top" es bajo incluso en 8 bits, por lo que conviene mirar KLD y no ese porcentaje.
- Los ficheros de 4 bits tienen aproximadamente el doble de pérdida que un `Q4_K_M` estándar; la model card recomienda `Q6_0_ROCMFPX` y, si se necesita 4 bits sin ROCmFPX, `carbon-x-q4_k_m.gguf`.
- La cuantización `Q3_0_ROCMFPX` no se publicó por alejarse demasiado del BF16 (KLD de texto 0,134 y de ADN 0,169).
- Los recuentos de parámetros proceden del modelo base y no están verificados para este repositorio; no se deben inferir tamaños de peso o VRAM de ellos.
- Riesgo de alucinación: no cuantificado en la información disponible; en un dominio como la genómica clínica, cualquier salida debe validarse con herramientas de referencia.
- Licencia Apache 2.0 en el repositorio derivado; conviene verificar la licencia efectiva del modelo base y las restricciones del fork ROCmFPX antes de un uso en producción.

## Enlaces

- Repositorio (archivado): https://huggingface.co/Harsha001/Carbon-X-ROCmFPX
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- GGUF oficial del modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X-GGUF
- Fork ROCmFPX (primero citado): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX (usado para cuantizar): https://github.com/HV3002/ROCmFPX
- PR de llama.cpp upstream para el tokenizador híbrido de ADN: https://github.com/ggml-org/llama.cpp/pull/30825
- Modelo mencionado en la model card (no relacionado): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
