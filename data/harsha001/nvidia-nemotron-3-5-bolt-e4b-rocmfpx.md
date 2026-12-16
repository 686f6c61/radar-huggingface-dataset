# Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX es una cuantización en formato GGUF del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un modelo de lenguaje de NVIDIA obtenido mediante post-entrenamiento a partir de Google Gemma 4 E4B. La versión aquí descrita no es un lanzamiento oficial de NVIDIA, sino una conversión comunitaria publicada por el usuario Harsha001 orientada a GPUs AMD (Vulkan y HIP/ROCm), en particular a plataformas Strix Halo con iGPU `gfx1151`.

El modelo base cuenta con 7.518.069.290 parámetros en BF16 y está especializado en generación de texto conversacional. Esta cuantización emplea los tipos de peso de baja precisión ROCmFPX, un fork de llama.cpp que añade formatos como `Q6_0_ROCMFPX` y `Q4_0_ROCMFP4`, con el objetivo de reducir el consumo de memoria en GPUs AMD manteniendo la fidelidad respecto al modelo original.

Su relevancia radica en que ofrece una alternativa práctica para desplegar un modelo de ~7.500 millones de parámetros en hardware AMD de gama consumer y en sistemas con memoria unificada, algo históricamente complicado por la falta de kernels optimizados. No obstante, requiere un fork específico de llama.cpp y, según el propio autor, los archivos no han sido probados todavía en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base derivado de Gemma 4 E4B; detalles específicos no disponibles) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en el ejemplo de ejecución (`-c 32768`); contexto máximo oficial no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_K_ROCMFPX (en realidad `Q6_0_ROCMFPX`, 6 bits), Q4_0_ROCMFP4_STRIX (4 bits, receta para Strix Halo `gfx1151`), Q4_0_ROCMFP4_FAST (4 bits, orientado a velocidad); `Q3_0_ROCMFPX` existe pero no se publica |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (con tipos de peso ROCmFPX propietarios del fork) |

## Arquitectura y entrenamiento

El modelo base, `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, es un modelo de lenguaje de NVIDIA post-entrenado a partir de Google Gemma 4 E4B, según indica la model card del autor de la cuantización. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La contribución de esta ficha es el proceso de cuantización. Los archivos se generaron en cuatro pasos: conversión del BF16 a GGUF mediante el script `convert_hf_to_gguf.py` del fork ROCmFPX; cálculo de una importance matrix (imatrix) sobre el texto de calibración `calibration_datav3` en fragmentos de 512 tokens; cuantización con `llama-quantize --imatrix` ejecutada por tipo de cuantización; y evaluación de calidad decodificando cada cuantización a F16 con el código CPU del fork y comparándola contra el BF16 de referencia en una GPU NVIDIA con kernels estándar. Los pesos del modelo son lo suficientemente grandes como para no requerir escalas por tensor en los bloques ROCmFPX.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a preguntas de carácter general, evaluados cualitativamente por el autor ("responden correctamente a una pregunta simple de chat").
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidad multimodal (visión) disponible en el modelo base, pero no incluida en estos GGUF: para imágenes se debe usar el proyector `mmproj-*.gguf` de `unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF` con la opción `--mmproj`, aunque el autor indica que no está probado con estos archivos.
- Soporte de plantilla de chat mediante `--jinja` en `llama-server`.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD o memoria unificada: el archivo `Q6_K_ROCMFPX` (6,21 GB) permite ejecutar un modelo de ~7.500 millones de parámetros en Strix Halo o GPUs AMD de gama alta con Vulkan/HIP, manteniendo una fidelidad cercana al BF16 (KLD 0,0348, mismo token top 93,10 %).
- Prototipado de aplicaciones de chat con API compatible con OpenAI: `llama-server` expone un endpoint HTTP con plantilla Jinja y ventana de hasta 32.768 tokens, adecuado para integrar el modelo en aplicaciones web o scripts de automatización.
- Evaluación de cuantizaciones de baja precisión en investigación: los datos medidos de KLD y "same top" por archivo permiten estudiar el compromiso entre tamaño y calidad en modelos pequeños, donde el salto de 6 a 4 bits es especialmente costoso.
- Despliegue en entornos con restricciones de memoria: el archivo `Q4_0_ROCMFP4_FAST` (4,05 GB) permite caber en GPUs consumer de 8 GB o en iGPUs con memoria compartida, a costa de una degradación notable (KLD 0,2783, mismo token top 80,25 %).
- Experimentación con kernels ROCmFPX en GPUs AMD: el repositorio sirve como banco de pruebas para validar el fork de llama.cpp en hardware `gfx1151` (Strix Halo) o `gfx1100` (RX 7900), aunque el autor advierte de que no se ha probado aún en AMD.
- Generación de texto en pipelines de CI o servidores sin GPU NVIDIA: al ser GGUF y funcionar con Vulkan, puede desplegarse en máquinas con GPUs AMD o incluso en CPU mediante el mismo fork, siempre que se compile con los tipos ROCmFPX.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 (WikiText-2 test, 40 fragmentos de 512 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Archivo | Tamano | KLD | Same top | Notas |
|---|---:|---:|---:|---|
| `Q8_0_ROCMFPX` | 7,80 GB | 0,0209 | 95,12 % | 8 bits |
| `Q6_K_ROCMFPX` | 6,21 GB | 0,0348 | 93,10 % | Recomendado; 6 bits, casi tan fiel como 8 bits |
| `Q4_0_ROCMFP4_STRIX` | 5,06 GB | 0,2557 | 81,17 % | Mejor 4 bits; receta para Strix Halo (`gfx1151`) |
| `Q4_0_ROCMFP4_FAST` | 4,05 GB | 0,2783 | 80,25 % | 4 bits orientado a velocidad (una escala por bloque) |
| `Q3_0_ROCMFPX` | 4,21 GB | 0,3582 | no disponible | No publicado: más grande que el 4 bits FAST y menos fiel |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,05 GB (`Q4_0_ROCMFP4_FAST`) y 7,80 GB (`Q8_0_ROCMFPX`) solo para pesos; hay que añadir la caché KV para el contexto elegido (el ejemplo usa 32.768 tokens).
- GPUs recomendadas: AMD con soporte Vulkan o HIP/ROCm, en particular Strix Halo (`gfx1151`) y RX 7900 (`gfx1100`), según las instrucciones de compilación del autor.
- Cabe en GPU consumer: sí, en GPUs AMD de 8 GB o más con el archivo de 4 bits; el de 6 bits requiere unos 8 GB o más de memoria disponible.
- Opciones de despliegue: exclusivamente el fork `HarshaVardhan3002/ROCmFPX` (commit `b130d4995` o posterior), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles. El autor advierte de que los archivos no se han probado en hardware AMD; las métricas de calidad se obtuvieron decodificando en CPU a F16, por lo que no reflejan rendimiento en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX (esta ficha) | 7.518.069.290 | hasta 32.768 en ejemplo | GGUF ROCmFPX | OpenMDW-1.1 | Requiere fork de llama.cpp; orientado a AMD |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 7.518.069.290 | no disponible | BF16 (safetensors) | OpenMDW-1.1 | Modelo base oficial de NVIDIA |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | 7.518.069.290 | no disponible | GGUF estándar | OpenMDW-1.1 | Incluye proyector de visión `mmproj`; compatible con llama.cpp estándar |

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA; todos los créditos del modelo corresponden a sus autores.
- Los archivos no han sido probados en hardware AMD real, según el propio autor.
- Requieren un fork específico de llama.cpp (commit `b130d4995` o posterior); llama.cpp estándar, LM Studio, Ollama y otras builds pueden no cargarlos.
- El archivo etiquetado como `Q6_K_ROCMFPX` no es un `Q6_K` estándar de llama.cpp, sino el tipo `Q6_0_ROCMFPX`; el nombre se eligió para que Hugging Face lo liste como cuantización de 6 bits.
- En modelos pequeños como este, la cuantización a 4 bits degrada notablemente la calidad (KLD 0,2557-0,2783 frente a 0,0348 en 6 bits); solo deben usarse cuando la memoria sea escasa.
- Las métricas de calidad se midieron decodificando en CPU a F16; los kernels de GPU AMD calculan las mismas operaciones en distinto orden, por lo que los resultados pueden variar ligeramente.
- Los GGUF son solo de texto; la visión requiere el proyector `mmproj` de otro repositorio y no está probada su compatibilidad.
- La licencia OpenMDW-1.1 es "other" en el Hub; deben consultarse los términos del modelo base para uso comercial y usos previstos.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- GGUF alternativo con proyector de visión: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Fork ROCmFPX usado: https://github.com/HarshaVardhan3002/ROCmFPX
- Proyecto ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
