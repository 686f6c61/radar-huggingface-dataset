# Harsha001/LFM3-VL-2B-ROCmFPX

## Resumen

LFM3-VL-2B-ROCmFPX es una cuantización GGUF no oficial de LFM3-VL-2B, el modelo de visión-lenguaje de 2B parámetros de Liquid AI orientado a inferencia en dispositivo (edge). El repositorio lo mantiene el usuario Harsha001 y aplica los tipos de peso de baja precisión ROCmFPX sobre un fork de llama.cpp pensado para GPUs AMD (Vulkan y HIP/ROCm), con especial atención a los APUs Strix Halo (gfx1151).

El modelo base es un image-text-to-text que acepta imágenes y texto y genera texto; esta versión cuantizada reduce el peso de los ficheros desde aproximadamente 1,85 GB (Q8_0 estándar) hasta 1,06 GB en la variante de 4 bits para Strix Halo. Se distribuye con un proyector de visión separado (`mmproj`) que debe cargarse con `--mmproj` para procesar imágenes.

Su relevancia radica en que permite ejecutar un modelo multimodal de 2B en hardware AMD de gama integrada y en GPUs de consumo, algo relevante para despliegues locales. No obstante, el autor advierte de que los ficheros ROCmFPX se han verificado en CPU y no se han probado todavía en hardware AMD, y de que los ficheros del repositorio se eliminarán en las próximas semanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-VL-2B; arquitectura LFM3 de Liquid AI, detalles no disponibles en la información proporcionada) |
| Parametros totales | 1.728.801.742 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX`), ROCmFPX 6-bit (`Q6_0_ROCMFPX`, recomendado), ROCmFP4-FAST 4-bit para Strix Halo con atención y capa de salida en 8-bit; comparativas stock Q8_0, Q6_K y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (librería `gguf`), con proyector de visión `mmproj` en F16 y Q8_0 |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base en la información proporcionada. Se sabe que LFM3-VL-2B es un modelo de visión-lenguaje de 2B parámetros de Liquid AI con pipeline `image-text-to-text`, que procesa imágenes mediante un proyector multimodal separado cargado con `--mmproj`. El soporte de LFM3 en el fork ROCmFPX proviene del pull request #31252 de llama.cpp.

El proceso de cuantización documentado por el autor consta de tres pasos: conversión a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork (más el proyector de visión en F16 y Q8_0); generación de una matriz de importancia (imatrix) desde el fichero BF16 sobre texto de calibración general (`calibration_datav3`) en fragmentos de 512 tokens; y cuantización con `llama-quantize --imatrix` para cada fichero. El fichero de 6 bits se generó con `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que almacena una escala potencia de dos por tensor de pesos, y con `--token-embedding-type q6_K`.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Comprensión de documentos, gráficos y pantallas, según la descripción del modelo base en la model card.
- Conversación multiturno (tag `conversational`).
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento o matemáticas: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Descripción de imágenes en local: cargando el fichero de 6 bits junto con `mmproj-LFM3-VL-2B-Q8_0.gguf` mediante `llama-server` o `llama-mtmd-cli`, el modelo puede describir fotografías; el autor verificó la descripción correcta de la portada de un periódico con el fichero de 8 bits.
- Procesamiento de documentos y gráficos en dispositivos de borde: el modelo base está orientado por Liquid AI a la comprensión de documentos, gráficos y pantallas en dispositivo, lo que encaja con despliegues sin conexión a la nube.
- Asistencia visual en equipos con APU AMD Strix Halo: la variante de 4 bits ROCmFP4-FAST está construida específicamente para los kernels FP4 rápidos del fork en Strix Halo, con atención y capa de salida en 8 bits, para escenarios donde prima la velocidad y el tamaño sobre la fidelidad.
- Integración en pipelines de servidor local: `llama-server` con `--jinja` y los parámetros recomendados por Liquid AI (temperatura 0,1, top-k 50, repetition penalty 1,1) permite exponer el modelo como endpoint compatible con la API de chat.
- Prototipado y evaluación en CPU: todos los ficheros pasaron una prueba de respuesta corta en modo greedy y las métricas de divergencia KL se midieron en CPU sobre WikiText-2, por lo que sirven para validar calidad antes de desplegar en GPU AMD.
- Experimentación con cuantización de baja precisión: el repositorio incluye comparativas frente a cuantizaciones stock (Q8_0, Q6_K, Q4_K_M) con divergencia KL y coincidencia de token top, útil para investigar el impacto de ROCmFPX frente a llama.cpp estándar.

## Benchmarks y rendimiento

Las métricas publicadas son de divergencia KL frente a BF16 y porcentaje de coincidencia del token top, medidas sobre 40 fragmentos de 512 tokens de WikiText-2 (split de test) contra el GGUF BF16, en CPU:

| Fichero | Tamaño | Pesos | KL vs BF16 (menor es mejor) | Mismo token top que BF16 |
|---|---:|---|---:|---:|
| `LFM3-VL-2B-Q8_0_ROCMFPX.gguf` | 1,80 GB | ROCmFPX 8-bit con escalas por tensor | 0,0032* | 96,4%* |
| `LFM3-VL-2B-Q6_K_ROCMFPX.gguf` (recomendado) | 1,43 GB | ROCmFPX 6-bit con escalas por tensor | 0,0162 | 93,3% |
| `LFM3-VL-2B-Q4_0_ROCMFP4_STRIX_O8.gguf` | 1,06 GB | ROCmFP4-FAST 4-bit para Strix Halo, atención y salida 8-bit | 0,209* | 76,5%* |
| stock Q8_0 (comparación, no subido) | 1,85 GB | llama.cpp Q8_0 | 0,0032 | 96,9% |
| stock Q6_K (comparación, no subido) | 1,43 GB | llama.cpp Q6_K | 0,0167 | 92,5% |
| stock Q4_K_M (comparación, no subido) | 1,10 GB | llama.cpp Q4_K_M | 0,1248 | 80,7% |

Los valores marcados con asterisco provienen de la ejecución de octubre de 2026 con recetas casi idénticas; los ficheros nuevos de 8 y 4 bits pasaron una prueba corta de respuesta y sus propias métricas sustituirán a estas. El fichero ROCmFPX de 6 bits supera al Q6_K stock al mismo tamaño. El fichero de 4 bits para Strix Halo diverge más del BF16 que el Q4_K_M stock (0,125) en este modelo.

Proyectores de visión:

| Fichero | Tamaño |
|---|---:|
| `mmproj-LFM3-VL-2B-Q8_0.gguf` (recomendado) | 0,20 GB |
| `mmproj-LFM3-VL-2B-F16.gguf` | 0,38 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,06 GB (4 bits Strix) y 1,80 GB (8 bits) para los pesos, más 0,20 GB del proyector Q8_0; el tamaño total del repositorio es de 7,8 GB porque incluye todos los ficheros.
- GPU recomendadas: el fork ROCmFPX soporta Vulkan y HIP/ROCm; el autor compila con `-DAMDGPU_TARGETS=gfx1151` para Strix Halo y `gfx1100` para RX 7900. La variante de 4 bits está diseñada para los kernels FP4 rápidos en Strix Halo.
- GPU de consumo: por el tamaño de los ficheros (1,06-1,80 GB), caben en GPUs de consumo con varios GB de VRAM, aunque no se han publicado pruebas en hardware AMD ni en GPUs concretas.
- Opciones de despliegue: llama.cpp fork `HarshaVardhan3002/ROCmFPX` con `llama-server` o `llama-mtmd-cli`; los ficheros ROCmFPX requieren ese fork y pueden no cargarse en llama.cpp estándar, LM Studio, Ollama u otras builds ROCmFPX.
- Latencia y throughput: no disponibles. Los ficheros se verificaron en CPU y no se han probado en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-ROCmFPX (este) | 1,73B | no disponible | GGUF ROCmFPX | lfm1.0 | Hugging Face, requiere fork ROCmFPX |
| LiquidAI/LFM3-VL-2B (base) | 2B (según nombre) | no disponible | no disponible | lfm1.0 | Hugging Face, release oficial |
| Cuantizaciones stock Q6_K / Q4_K_M del mismo modelo | 1,73B | no disponible | GGUF estándar | lfm1.0 | No subidas en este repo; ejecutables en llama.cpp estándar |

Frente al modelo base, esta versión ofrece tamaños reducidos y tipos de peso de baja precisión para AMD, a cambio de una divergencia KL medible y de la dependencia de un fork. Frente a las cuantizaciones stock, el fichero ROCmFPX de 6 bits obtiene mejor KL (0,0162 frente a 0,0167) y menor coincidencia de token top (93,3% frente a 92,5%) al mismo tamaño; el de 4 bits para Strix Halo diverge más (0,209 frente a 0,1248 de Q4_K_M) pero está optimizado para velocidad en ese hardware.

## Limitaciones y advertencias

- Los ficheros ROCmFPX se han comprobado en CPU y no se han probado en hardware AMD; el rendimiento real en GPU es desconocido.
- Requieren el fork `HarshaVardhan3002/ROCmFPX`; llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- El fichero de 4 bits para Strix Halo diverge notablemente más del BF16 que el Q4_K_M stock (KL 0,209 frente a 0,1248); el autor recomienda los ficheros de 6 u 8 bits cuando importa la calidad.
- Las métricas de los ficheros de 8 y 4 bits provienen de una ejecución anterior con recetas casi idénticas y están pendientes de actualización.
- Las imágenes solo se probaron con el fichero de 8 bits y el proyector Q8_0; no se probaron imágenes con los ficheros de 6 y 4 bits.
- El repositorio no es una release oficial de Liquid AI; todo el crédito del modelo corresponde a sus autores.
- Aviso del autor (13 de diciembre de 2026): los ficheros del repositorio se eliminarán en una o dos semanas; el README y el repositorio permanecerán como documentación.
- Licencia LFM Open License v1.0: el uso comercial está permitido para empresas con ingresos anuales inferiores a 10 millones de dólares; por encima no está cubierto. Hay que leer `LICENSE` antes de usar los ficheros.
- LFM3-Omni y LFM3-Audio requieren trabajo adicional en llama.cpp upstream y no están soportados todavía en el fork.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/LFM3-VL-2B-ROCmFPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Pull request de llama.cpp con soporte LFM3: https://github.com/ggml-org/llama.cpp/pull/31252 (referencia #31252 citada en la model card)
- Otro modelo del mismo autor mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
