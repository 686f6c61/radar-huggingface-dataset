# Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX

## Resumen

Qwen3.8-27B-Uncensored-ROCmFPX es una cuantización en formato GGUF del modelo Qwen3.8-27B-Uncensored, un modelo denso de 27.320.697.856 parámetros (aproximadamente 27,3 B) derivado de Qwen3.8-27B y sometido a un proceso de "abliteration" (eliminación de rechazos) por parte de OrcaRouter. La versión aquí descrita ha sido cuantizada por el usuario Harsha001 con los tipos de peso ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (Vulkan y HIP/ROCm) que añade formatos de baja precisión pensados para hardware como Strix Halo.

El modelo es multimodal de entrada (pipeline image-text-to-text), con soporte declarado para inglés y chino, licencia Apache-2.0 y un tamaño de repositorio de 81,9 GB repartido entre varios archivos GGUF de distinta precisión (desde 14,6 GB en 4 bits hasta 28,2 GB en 8 bits). Su relevancia radica en ofrecer una alternativa ejecutable en hardware AMD de consumo o semi-profesional con un modelo de razonamiento de 27 B, aunque con advertencias importantes: los archivos requieren un fork específico de llama.cpp, no han sido probados en hardware AMD real y la alineación de seguridad ha sido eliminada por los autores del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecución proporcionado (contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX), Q4_0_ROCMFP4_STRIX_O8, Q4_0_ROCMFP4_FAST; también se menciona Q3_0_ROCMFPX medido pero no publicado |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX); proyector de visión en GGUF F16 (mmproj) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer denso de razonamiento de la familia Qwen, del que no se proporcionan detalles de arquitectura interna (número de capas, cabezas de atención, dimensión oculta) ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) en la información disponible. Lo que sí se documenta es que la variante Uncensored de OrcaRouter es un build "abliterated", es decir, con la alineación de rechazo eliminada mediante técnicas de modificación de pesos.

La innovación técnica de esta ficha concreta está en la cuantización. Se generó un GGUF BF16 de referencia y un proyector de visión F16 con el script `convert_hf_to_gguf.py` del fork ROCmFPX, se calculó una matriz de importancia (imatrix) sobre el archivo BF16 usando el texto de calibración `calibration_datav3` en fragmentos de 512 tokens, y se cuantizó con `llama-quantize --imatrix` un archivo por tipo. La variante `_O8` añade `--output-tensor-type q8_0_rocmfpx` para mantener la capa de salida en 8 bits. La calidad se midió decodificando cada cuantización a F16 con el código CPU del fork y evaluando en la misma GPU NVIDIA que la referencia BF16, de modo que las cifras reflejan solo los pesos. La cabeza de decodificación especulativa MTP del modelo original no se incluye en estos archivos.

## Capacidades

- Generación de texto conversacional y razonamiento: el modelo "piensa antes de responder" mediante un bloque de etiquetas think activado por defecto.
- Procesamiento de imágenes: el pipeline es image-text-to-text y se incluye el proyector de visión `mmproj-Qwen3.8-27B-Uncensored-F16.gguf` para entrada de imagen con `--mmproj` (no probado con estos archivos).
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Respuestas sin filtros de rechazo: al estar abliterated, responde a peticiones que el modelo original rechazaría.
- No se documenta soporte de tool calling, function calling, modo agente ni multi-step reasoning en la información disponible.
- No se documenta soporte de audio ni otras modalidades distintas de texto e imagen.

## Casos de uso

- Inferencia local en GPUs AMD con ROCm o Vulkan: el archivo `Q4_0_ROCMFP4_STRIX_O8.gguf` (15,6 GB) está pensado para ejecutarse en una GPU de 32 GB o en un Strix Halo mediante `llama-server` del fork ROCmFPX, aprovechando los kernels de baja precisión para acelerar la generación.
- Servidor de chat multimodal con imagen: usando el proyector de visión F16 y `llama-server` con `--mmproj`, se puede desplegar un endpoint compatible con la API de chat que acepte imágenes y texto en inglés o chino.
- Evaluación de cuantizaciones de baja precisión: los datos de PPL, KLD y coincidencia de top-1 publicados permiten usar este repositorio como referencia para comparar el impacto de ROCmFP4 frente a Q4_K_M estándar en un modelo de 27 B.
- Razonamiento con contexto medio (hasta 32.768 tokens): el ejemplo de ejecución fija `-c 32768`, adecuado para tareas de análisis de documentos o conversaciones largas en inglés o chino.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar cómo la eliminación de rechazos afecta al comportamiento del modelo, siempre con las salvaguardas legales y éticas correspondientes.
- Prototipado en hardware de memoria unificada: el archivo de 14,6 GB (`Q4_0_ROCMFP4_FAST`) permite cargar el modelo en equipos con 16-32 GB de memoria compartida, aunque con mayor divergencia respecto a BF16 (KLD 0,0440).

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de calidad de cuantización sobre WikiText-2 (40 fragmentos de 512 tokens), comparadas con la referencia BF16 (perplejidad 5,9336):

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 28,2 GB | 5,9587 | 0,0033 | 97,49% |
| Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX) | 22,5 GB | 5,9435 | 0,0043 | 96,90% |
| Q4_0_ROCMFP4_STRIX_O8 | 15,6 GB | 5,9958 | 0,0334 | 91,80% |
| Q4_0_ROCMFP4_FAST | 14,6 GB | 6,0810 | 0,0440 | 89,43% |
| Q4_K_M estándar (llama.cpp) | 16,8 GB | 5,9486 | 0,0138 | 94,89% |

Se midieron además, sin publicar como archivo: Q4_0_ROCMFP4_STRIX sin O8 (15,0 GB, KLD 0,0432), FAST con salida en 8 bits (15,6 GB, KLD 0,0341), STRIX con atención y salida en 8 bits (19,2 GB, KLD 0,0243) y Q3_0_ROCMFPX (15,2 GB, KLD 0,0645). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 14,6 GB (Q4_0_ROCMFP4_FAST) y 28,2 GB (Q8_0_ROCMFPX), más el proyector de visión F16 si se usa entrada de imagen y el espacio de KV cache para el contexto elegido (32.768 tokens en el ejemplo).
- GPU recomendadas: el autor cita GPUs AMD con 32 GB o Strix Halo (gfx1151) y RX 7900 (gfx1100) como objetivos de compilación HIP; las métricas de calidad se obtuvieron en una GPU NVIDIA con kernels estándar de llama.cpp.
- Cabe en GPU de consumo: sí, en el rango de 16-24 GB para los archivos de 4 bits (15,6 GB y 14,6 GB), siempre que se use el fork ROCmFPX y no llama.cpp estándar.
- Opciones de despliegue: exclusivamente el fork `HarshaVardhan3002/ROCmFPX` de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), usando `llama-server` con `-ngl 999 -fa on --jinja`. Stock llama.cpp, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles; los archivos no han sido probados en hardware AMD real.
- Ajustes de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20`, tomados del `generation_config.json` original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-ROCmFPX (Q4 STRIX O8) | 27,3 B | 32.768 en ejemplo | PPL 5,9958, KLD 0,0334 | Apache-2.0 | GGUF ROCmFPX (requiere fork) |
| Mismo modelo en Q4_K_M estándar | 27,3 B | No disponible | PPL 5,9486, KLD 0,0138 | Apache-2.0 | GGUF estándar llama.cpp |
| Mismo modelo en Q8_0 ROCmFPX | 27,3 B | 32.768 en ejemplo | PPL 5,9587, KLD 0,0033 | Apache-2.0 | GGUF ROCmFPX (28,2 GB) |
| OrcaSAQ2 GGUF de orcarouter | 27,3 B | No disponible | No disponible | Apache-2.0 | GGUF (mismo base model) |

No se dispone de datos comparativos con otros modelos de 27 B de otras familias (por ejemplo, modelos de 24-32 B de Meta, Mistral o Google) en la información proporcionada.

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada por los autores del modelo base: el modelo responderá a peticiones que el original rechaza. La responsabilidad del uso y del contenido generado recae en el usuario.
- Los archivos no han sido probados en hardware AMD real; el rendimiento y la corrección numérica en GPUs AMD pueden diferir ligeramente de las métricas publicadas, que se obtuvieron en NVIDIA con decodificación CPU del fork.
- Dependencia fuerte de un fork no oficial de llama.cpp: stock llama.cpp, LM Studio y Ollama pueden no cargar los archivos.
- Los archivos ROCmFPX de 4 bits están más lejos de BF16 que un Q4_K_M estándar (KLD 0,0334-0,0440 frente a 0,0138); si no se necesita velocidad en AMD, el autor recomienda Q4_K_M.
- El proyector de visión F16 no se ha probado con estos archivos y la cabeza de decodificación especulativa MTP del original no está incluida.
- Idiomas limitados a inglés y chino; no se declara soporte de español.
- El repositorio tiene 81,9 GB, aunque cada archivo individual es manejable.
- La model card anuncia una actualización futura a "Qwen 4 27B Uncensored" cuando esté disponible, lo que puede dejar esta versión obsoleta.
- Riesgo de alucinación: no se documenta; al ser un modelo de razonamiento abliterated, conviene validar las salidas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Qwen3.8-27B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Fork ROCmFPX (autor del modelo): https://github.com/HarshaVardhan3002/ROCmFPX
- Proyecto ROCmFPX (enlace citado en la model card): https://github.com/charlie12345/ROCmFPX
- Repositorio relacionado del mismo autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
