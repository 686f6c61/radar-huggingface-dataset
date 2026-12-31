# MedMLX/merlin-text

## Resumen

Merlin text encoder es el codificador de texto del modelo multimodal Merlin, desarrollado por Louis Blankemeier, Ashwin Kumar y colegas en la Universidad de Stanford, y convertido a MLX para Apple Silicon por MedMLX. El sistema original se entrenó para emparejar cada tomografía computarizada (CT) con su informe radiológico dentro de un espacio latente compartido de 512 valores; este repositorio contiene únicamente el codificador de texto en FP32 junto con las proyecciones de imagen y texto necesarias para el cálculo de similitudes.

El modelo resuelve el problema de la recuperación y alineamiento semántico entre informes radiológicos en texto libre y características visuales extraídas de volúmenes CT 3D. Al proyectar ambos dominios a un mismo espacio, permite puntuar términos clínicos concretos (por ejemplo, "cirrhosis", "normal liver" o "ascites") frente a un escaneo determinado y comparar resultados dentro de la misma muestra.

Su relevancia actual radica en que facilita la investigación en radiología asistida por IA sobre hardware de consumo Apple Silicon, sin necesidad de GPU dedicada, mediante la librería MLX. Se distribuye con licencia MIT, pesa 0.5 GB en FP32 y depende de la arquitectura Longformer con una ventana de atención de hasta 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (encoder transformer con atención de ventana deslizante) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | FP32 (sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (tokenizer bajo Apache 2.0) |
| Formato de pesos | safetensors (MLX), tokenizer en tokenizer.json |
| Dimension de embedding | 512 valores en el espacio compartido imagen-texto |
| Tarea (pipeline) | feature-extraction |
| Biblioteca | mlx |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

El encoder de texto es un Longformer base con tokenizador BPE byte-level heredado de `allenai/longformer-base-4096` (Apache 2.0), cuya ventana de atención y vocabulario coinciden con los del tokenizador Clinical-Longformer que carga el modelo original. El checkpoint procede de `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI, que combina un ResNet 3D para imagen y este Longformer clínico para texto. La conversión a MLX selecciona el subgrafo `encode_text` y las dos proyecciones contrastivas (imagen y texto), adaptando el layout de tensores para Apple Silicon.

El entrenamiento original sigue un esquema contrastivo tipo CLIP para alinear representaciones de CT e informes radiológicos. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO. La innovación técnica principal es el alineamiento cross-modal en un espacio de 512 dimensiones que permite consultar un escaneo con texto libre en lenguaje clínico.

## Capacidades

- Extracción de embeddings de texto clínico (informes radiológicos, términos diagnósticos) en un espacio compartido con características de imagen CT.
- Cálculo de similitud coseno entre textos y un escaneo concreto para recuperación semántica y ranking de hallazgos.
- Procesamiento de textos largos de hasta 1.024 tokens, adecuado para informes radiológicos completos.
- Integración con el pipeline de características de imagen de Merlin (`merlin-mlx`) para obtener el embedding de imagen y cruzarlo con el de texto.
- Uso como base para clasificación zero-shot de hallazgos mediante prompting con etiquetas textuales.
- Funcionamiento en Apple Silicon mediante MLX, sin GPU dedicada.
- No dispone de generación de texto, tool calling, capacidades de agente, visión directa ni audio.

## Casos de uso

- Recuperación de informes por similitud: dado un volumen CT, puntuar una lista de términos clínicos ("cirrhosis", "normal liver", "ascites") y ordenar por similitud coseno para priorizar hallazgos candidatos.
- Búsqueda cross-modal en bases de datos de radiología: indexar embeddings de informes y consultar con características de imagen, o viceversa, para localizar estudios análogos en cohorts de investigación.
- Anotación asistida de datasets: puntuar automáticamente etiquetas textuales frente a cada escaneo para pre-anotar hallazgos y reducir el trabajo manual del radiólogo en estudios de cohorte.
- Clasificación zero-shot de patologías hepáticas: usar el espacio compartido para comprobar qué término diagnóstico (por ejemplo, "cirrhosis" frente a "normal liver") obtiene mayor similitud con un CT, como señal débil de cribado en investigación.
- Validación de calidad de informes: comparar un informe generado o transcrito con las características de imagen del estudio para detectar discrepancias semánticas antes de su publicación.
- Investigación reproducible sin GPU: ejecutar la extracción de embeddings y las comparativas en un Mac con Apple Silicon para prototipado y experimentos docentes en radiología computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente similitudes coseno ilustrativas para un estudio concreto (HCC_063 del dataset HCC-TACE-Seg):

| Texto | Similitud coseno con el escaneo |
|---|---:|
| cirrhosis | 0.49 |
| normal liver | 0.33 |
| ascites | 0.32 |

Estos valores comparan textos frente al mismo escaneo; no son probabilidades ni métricas agregadas de benchmark.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0.5 GB en FP32 (507 MB de tensores del encoder más las proyecciones), por lo que la inferencia requiere menos de 1 GB de memoria en modelo y buffers, más el espacio del volumen CT procesado por el pipeline de imagen.
- GPU recomendadas: no hay requisitos de GPU CUDA; el modelo está diseñado para ejecutarse en Apple Silicon mediante MLX (series M1/M2/M3/M4).
- Consumer GPU: sí cabe holgadamente en GPUs de consumo en el rango de 4-8 GB de VRAM, aunque el soporte nativo es MLX y no CUDA.
- Opciones de despliegue: paquete `merlin-mlx` (versión ≥ 0.2.2) con `medmlx[mcp]` para la CLI, o la API Python `merlin_mlx.run` y `merlin_mlx.text.run`. No se anuncian integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-text | no disponible (0.5 GB FP32) | 1.024 tokens | Feature extraction imagen-texto CT | MIT (tokenizer Apache 2.0) | Hugging Face, MLX |
| stanfordmimi/Merlin (original) | no disponible | 1.024 tokens (encoder de texto) | Modelo multimodal CT-texto completo | MIT | Hugging Face, PyTorch |
| Clinical-Longformer | no disponible | 4.096 tokens | Encoder de texto clínico | Apache 2.0 | Hugging Face, PyTorch |

El modelo conviene compararse con el checkpoint original de Stanford (del que deriva, que incluye además el codificador de imagen y el código de entrenamiento) y con encoders de texto clínico genéricos como Clinical-Longformer, que no alinean imagen y texto. No se han publicado comparativas cuantitativas con otros modelos en la información disponible.

## Limitaciones y advertencias

- No es un generador de texto: solo produce embeddings; no responde preguntas ni redacta informes.
- La similitud coseno no es una probabilidad ni un diagnóstico; debe compararse siempre dentro del mismo escaneo y como señal relativa.
- El modelo está orientado a investigación; no se autoriza ni se documenta su uso clínico en producción con pacientes.
- El contexto máximo es de 1.024 tokens, insuficiente para informes muy extensos o anexos.
- No se han publicado datos sobre sesgos del encoder de texto ni sobre el idioma de los informes para los que se calibró.
- La cuantización no está soportada oficialmente: solo se ofrecen pesos FP32 en MLX.
- La licencia MIT cubre los pesos de MedMLX y el checkpoint de Stanford; el tokenizador de `allenai/longformer-base-4096` queda bajo Apache 2.0, con las obligaciones de atribución correspondientes.
- Riesgo de alucinación no aplica a la extracción de embeddings, aunque la interpretación de las similitudes puede inducir conclusiones erróneas si se usan fuera de contexto.
- El uso requiere hardware Apple Silicon para el camino MLX; no hay pesos GGUF ni compatibilidad oficial con CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/merlin-text
- Archivos del modelo: https://huggingface.co/MedMLX/merlin-text/tree/main
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Inicio con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx
- Paper de MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper de Merlin en Nature (2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Código original de Stanford: https://github.com/StanfordMIMI/Merlin
- Tokenizador de longformer-base-4096: https://huggingface.co/allenai/longformer-base-4096/tree/301e6a42cb0d9976a6d6a26a079fef81c18aa895
- Licencia del modelo (MIT): https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE
- Licencia del tokenizer (Apache 2.0): https://huggingface.co/MedMLX/merlin-text/blob/main/LICENSE-APACHE
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
- Modelo de imagen Merlin: https://huggingface.co/MedMLX/merlin
