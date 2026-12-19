# Harsha001/Drama-3-ROCmFPX-GGUF

## Resumen

Drama 3 (35B-A3B) — ROCmFPX GGUF es una cuantización comunitaria del modelo de síntesis de voz Drama 3 de Fish Audio, publicada por el usuario Harsha001. El modelo original es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, capaz de generar voz en 83 idiomas con uno o varios hablantes (hasta 16 en una misma escena) y de interpretar indicaciones textuales como `[laughs]`. Esta versión empaqueta el modelo completo, su decodificador de audio y su códec de 44,1 kHz en archivos GGUF con tipos de peso ROCmFPX, pensados para ejecutarse en el fork ROCmFPX de ggml dentro de speech.cpp, con especial atención a GPUs AMD y a equipos Strix Halo.

La relevancia de esta ficha radica en que no es un GGUF estándar: requiere un parche específico (`speechcpp-rocmfpx.patch`) y no funciona en llama.cpp, LM Studio, Ollama ni en speech.cpp sin modificar. Además, el autor publica métricas objetivas de calidad (CER y WER medidos con Qwen3-ASR 1.7B sobre 20 frases en inglés) para cada cuantización, lo que permite elegir el archivo según el compromiso entre tamaño y fidelidad. El archivo recomendado para GPUs AMD es `Q4_0_ROCMFP4` (21,1 GB, CER 1,18%), dentro del ruido estadístico respecto a la referencia F16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el modelo base Drama 3 |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 (referencia, no publicada), Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado como Q6_K), Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST, Q4_0_ROCMI4; Q4_K de ggml estándar solo como línea base |
| Idiomas soportados | 83 idiomas (según el modelo base) |
| Licencia | Fish Audio Community License 1.0 (`license: other`) |
| Formato de pesos | GGUF (tipos ROCmFPX de ggml, con escalas tensoriales `<name>.scale`) |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, desarrollado por Fish Audio para síntesis de voz (pipeline `text-to-speech`). La cuantización conserva la arquitectura MoE y añade dos innovaciones propias del formato ROCmFPX: por un lado, las escalas de bloque ROCmFPX tienen un límite inferior que los pesos de los expertos de Drama 3 alcanzaban con frecuencia, lo que costaba unos 4 bits de precisión en los archivos de octubre; la solución consiste en multiplicar cada matriz de pesos (cada experto de una matriz MoE) por una potencia de dos antes de cuantizarla y guardar la inversa en un tensor `<name>.scale` que speech.cpp vuelve a multiplicar tras el producto de matrices, esquema equivalente a `LLAMA_ROCMFPX_TENSOR_SCALE=1` en el fork de llama.cpp. Por otro lado, las tablas de búsqueda que se leen fila a fila (embeddings de tokens y de códecs) se almacenan como `Q8_0` estándar.

El proceso de conversión parte de `reference/drama3/convert.py` de speech.cpp v0.8.10 fijado a la revisión final `78e5ab7` (29 de octubre de 2026), con los expertos FP8 deconvolucionados como hace fish-speech, generando un GGUF F32 de 143 GB; después se aplica speech.cpp v0.8.10 compilado sobre el ggml de ROCmFPX con el parche del repositorio, que añade los tipos ROCmFPX a las tablas de almacenamiento, el soporte de escalas tensoriales (cuantizador, cargador y productos de matrices) y fija el conversor a la versión final. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en 83 idiomas, con un hablante o una escena de hasta 16 hablantes.
- Interpretación de indicaciones textuales de estilo, como `[laughs]`, integradas en el texto de entrada.
- Generación de audio a 44,1 kHz mediante el códec incluido en cada archivo GGUF.
- Modo de voz fijado con `--voice none` en las pruebas del autor (voz determinista controlada por semilla).
- Ejecución en CPU ARM portable mediante el código CPU de los tipos ROCmFPX, y en GPU AMD mediante kernels dedicados (aún no probados en hardware AMD según el autor).
- No se dispone de información sobre tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio.

## Casos de uso

- Narración de audiolibros y contenido largo: el modelo genera voz en 83 idiomas y admite indicaciones como `[laughs]` dentro del texto, lo que permite producir narraciones expresivas con un solo archivo GGUF de 21,1 GB (`Q4_0_ROCMFP4`) en equipos con GPU AMD o Strix Halo.
- Doblaje y escenas con varios hablantes: al soportar hasta 16 hablantes en una misma escena, resulta adecuado para diálogos de ficción, podcasts dramatizados o vídeos con reparto múltiple, manteniendo consistencia de voz por hablante dentro de la escena.
- Asistentes de voz locales en hardware de consumo: la cuantización Q4_0_ROCMFP4 (21,1 GB) cabe en equipos Strix Halo de 128 GB y permite ejecutar TTS sin depender de servicios en la nube, algo relevante para aplicaciones con requisitos de privacidad.
- Generación de voz para prototipos de investigación: la licencia permite uso gratuito en investigación y no comercial, y el autor publica métricas de CER/WER por archivo, lo que facilita seleccionar la cuantización adecuada en experimentos de evaluación de TTS.
- Evaluación de cuantizaciones ROCmFPX: el repositorio incluye la línea base Q4_K de ggml estándar (CER 2,26%) frente a Q4_0_ROCMFP4 (CER 1,18%), lo que lo convierte en un banco de pruebas para medir el impacto de los tipos ROCmFPX y las escalas tensoriales en un modelo MoE real.
- Integración en pipelines de accesibilidad: la generación de voz a 44,1 kHz con códec incluido permite convertir texto en audio para lectores de pantalla o interfaces habladas en local, siempre que se respete la restricción de la licencia sobre servicios alojados.
- Síntesis de voz en entornos con GPU AMD: el formato está diseñado específicamente para el fork ROCmFPX de ggml y para kernels AMD, por lo que es una opción para despliegues sobre ROCm donde no hay soporte equivalente en llama.cpp u Ollama.

## Benchmarks y rendimiento

Las métricas publicadas por el autor miden la calidad de la síntesis con 20 frases en inglés (unos 110 s de audio) a semillas 1 y 2, transcritas con Qwen3-ASR 1.7B; CER y WER son la media de ambas semillas (menor es mejor). La referencia es el archivo F16. El mismo archivo varía aproximadamente un punto entre semillas, por lo que diferencias de un punto o menos son ruido.

| Archivo | Tamaño | CER | WER | CER por semilla | Velocidad en CPU de prueba |
|---|---:|---:|---:|---|---:|
| F16 (referencia, no publicado) | 71,6 GB | 1,44% | 1,66% | 1,90 / 0,98 | 0,10x tiempo real |
| `Drama-35B-A3B-v3-Q8_0_ROCMFPX.gguf` | 37,4 GB | 1,94% | 1,85% | 2,89 / 0,98 | 0,39x tiempo real |
| `Drama-35B-A3B-v3-Q6_K_ROCMFPX.gguf` | 29,8 GB | 1,31% | 1,48% | 1,64 / 0,98 | 0,02x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMFP4.gguf` | 21,1 GB | 1,18% | 1,29% | 0,98 / 1,38 | 0,20x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMFP4_FAST.gguf` | 20,1 GB | 1,84% | 2,03% | 1,71 / 1,97 | 0,10x tiempo real |
| `Drama-35B-A3B-v3-Q4_0_ROCMI4.gguf` | 20,1 GB | 1,50% | 1,66% | 0,98 / 2,03 | 0,10x tiempo real |
| Q4_K (ggml estándar, solo línea base) | 20,8 GB | 2,26% | 2,58% | 3,54 / 0,98 | 0,49x tiempo real |

La velocidad se mide en segundos de audio por segundo de cómputo en la CPU ARM de 20 núcleos de la máquina de prueba (NVIDIA DGX Spark), donde los tipos ROCmFPX usan su código CPU portable; el tipo de 6 bits carece de ruta ARM rápida y resulta muy lento allí. En GPUs AMD los tipos usan kernels dedicados, pero el autor indica que los archivos aún no se han probado en hardware AMD. Todos los archivos publicados quedan dentro del ruido respecto a F16, y el recomendado para GPUs AMD es `Q4_0_ROCMFP4`.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 20,1 GB (`Q4_0_ROCMFP4_FAST` y `Q4_0_ROCMI4`) y 37,4 GB (`Q8_0_ROCMFPX`), según el tamaño de cada archivo GGUF. La referencia F16 ocupa 71,6 GB y no se publica; el F32 de conversión ocupa 143 GB.
- GPU recomendadas: el formato está orientado a GPUs AMD con ROCm y a equipos Strix Halo; el autor no ha probado los archivos en hardware AMD, por lo que no hay recomendaciones de modelo concreto verificadas.
- GPU de consumo: los archivos de 20-21 GB podrían caber en GPUs con 24 GB o más, pero no hay datos de ejecución en hardware AMD ni en GPUs de consumo en la información disponible.
- Despliegue: exclusivamente speech.cpp compilado contra el fork ROCmFPX de ggml con el parche `speechcpp-rocmfpx.patch` (versión v0.8.10 o posterior); llama.cpp, LM Studio, Ollama y speech.cpp estándar no pueden ejecutar estos archivos.
- Latencia y throughput: en la CPU ARM de 20 núcleos de la máquina de prueba, entre 0,02x y 0,49x tiempo real según el archivo (ver tabla de benchmarks). No hay mediciones en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 ROCmFPX Q4_0_ROCMFP4 (esta ficha) | 35B totales / 3B activos | No disponible | CER 1,18%, WER 1,29% (20 frases EN) | Fish Audio Community License 1.0 | GGUF ROCmFPX en Hugging Face |
| Drama 3 ROCmFPX Q8_0_ROCMFPX | 35B totales / 3B activos | No disponible | CER 1,94%, WER 1,85% | Fish Audio Community License 1.0 | GGUF ROCmFPX en Hugging Face |
| Drama 3 F16 (referencia del autor) | 35B totales / 3B activos | No disponible | CER 1,44%, WER 1,66% | Fish Audio Community License 1.0 | No publicado |
| Q4_K ggml estándar (línea base) | 35B totales / 3B activos | No disponible | CER 2,26%, WER 2,58% | Fish Audio Community License 1.0 | Solo como línea base de comparación |

No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere speech.cpp con el fork ROCmFPX de ggml y el parche `speechcpp-rocmfpx.patch`; no funciona en llama.cpp, LM Studio, Ollama ni speech.cpp estándar. El parche antiguo no reconoce los tensores de escala, por lo que hay que usar el nuevo.
- Los archivos no se han probado en hardware AMD; las únicas mediciones de velocidad son en CPU ARM (DGX Spark), donde el tipo de 6 bits es extremadamente lento (0,02x tiempo real).
- La licencia Fish Audio Community License 1.0 permite uso gratuito en investigación y no comercial, uso comercial solo por debajo de 500.000 USD de ingresos anuales, y prohíbe servicios alojados de voz o clonación de voz sin acuerdo separado.
- No se debe imitar la voz de una persona real sin su consentimiento.
- Los archivos no están hechos, patrocinados ni respaldados por Fish Audio.
- El archivo etiquetado como `Q6_K_ROCMFPX` usa en realidad el tipo ROCmFPX `Q6_0_ROCMFPX`, no un `Q6_K` estándar de llama.cpp, y necesita el mismo fork.
- Riesgo de alucinación y sesgos: no hay información específica sobre sesgos del modelo base ni tasas de alucinación en la documentación disponible.
- La calidad se midió solo con 20 frases en inglés y un único sistema de transcripción (Qwen3-ASR 1.7B); no hay evaluación en los otros 82 idiomas declarados.
- Las diferencias de CER/WER de un punto o menos entre archivos son ruido estadístico (variación entre semillas de aproximadamente un punto).
- El repositorio ocupa 255,6 GB en total, aunque cada archivo individual es de 20-37 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF
- Modelo base Drama 3: https://huggingface.co/fishaudio/drama-3
- ROCmFPX (repositorio): https://github.com/HV3002/ROCmFPX
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Qwen3-ASR 1.7B (sistema de transcripción usado en las mediciones): https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Licencia: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF/blob/main/LICENSE
- Otro modelo del autor mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
