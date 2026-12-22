# Klarka/SEAR-EVA-CLIP-LoRA

## Resumen

SEAR-EVA-CLIP-LoRA es un adaptador LoRA para el codificador de regiones del sistema SEAR-VLM (Semantic Embedding for Any Region Learned with Structured MLLM Annotations), un modelo vision-language orientado al reconocimiento de regiones en imagenes con vocabulario abierto. Lo desarrolla Klara Janouskova y colaboradores (Moravcikova, Kisel y Matas), y se publica junto al paper arXiv:2612.35003 (AAAI 2027). El adaptador se aplica sobre el backbone EVA02-CLIP-B/16 a 224 px de resolucion, congelado durante el entrenamiento.

El modelo resuelve un problema concreto: dado un recorte o mascara de una imagen, generar un embedding de region comparable con embeddings de texto para clasificar esa region sin entrenamiento especifico de clases (zero-shot region recognition). Para ello codifica la imagen una sola vez y agrupa (pool) los tokens de patch sobre la mascara o caja consultada. El repositorio contiene unicamente los pesos aprendidos (8,57 M de parametros en 114 tensores), no el backbone base, que se descarga de su fuente original al construir el modelo.

Su relevancia actual radica en que propone una alternativa ligera (LoRA rank 16, alpha 32) para adaptar un backbone CLIP congelado a tareas de reconocimiento de regiones open-vocabulary, con una receta reproducible y evaluacion publicada en el subconjunto de validacion de LVIS v1 (5.000 imagenes, 1.203 clases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre EVA02-CLIP-B/16 (transformer vision-language con torre de texto congelada) |
| Parametros totales | 8,57 M de parametros entrenados (114 tensores); el backbone base no esta incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo vision-language; la torre de texto es la del CLIP base) |
| Licencia | MIT (pesos aprendidos); el backbone base conserva su propia licencia (EVA-CLIP, BAAI-Vision) |
| Formato de pesos | safetensors (`sear_weights.safetensors`), acompanado de `config.yaml` y `sear_release.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador de tipo LoRA (rango 16, alpha 32) insertado en los primeros 11 bloques de vision del backbone EVA02-CLIP-B/16, junto con una cabeza de pooling (ultimo bloque de vision, normalizacion final y cabeza de proyeccion) y el logit scale. La torre de texto permanece congelada. La inferencia codifica la imagen una vez y hace pooling de los tokens de patch cacheados sobre una mascara booleana o una caja (x1, y1, x2, y2 en pixeles) para producir un embedding de region que se compara con embeddings de texto.

El entrenamiento se realizo sobre las anotaciones estructuradas region-texto del dataset STRAP (vrg-prague/STRAP), con la receta `conf/finetune/aaai_s1_qwen_eva02_loraall_hn.yaml` del repositorio SEAR-VLM. El checkpoint publicado es el seleccionado sobre el conjunto de desarrollo, en el paso 13.169. El repositorio incluye huellas (fingerprints) de los pesos congelados del backbone para verificar su integridad al cargar el modelo.

## Capacidades

- Reconocimiento de regiones open-vocabulary: clasifica cualquier region de la imagen (mascara o caja) frente a un conjunto arbitrario de etiquetas de texto, sin entrenamiento por clase.
- Zero-shot image classification a nivel de region (pipeline declarado: `zero-shot-image-classification`).
- Codificacion de imagen unica con pooling de tokens de patch sobre mascaras booleanas (`encode_masks`) o cajas (`encode_boxes`).
- Comparacion directa region-texto mediante `model.logits(regions, texts)`.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades de agente; es un modelo de embedding vision-language.
- Soporte multilingue: no disponible (depende de la torre de texto CLIP base).

## Casos de uso

- Anotacion asistida de datasets: dado un conjunto de cajas o mascaras candidatas, el modelo genera embeddings de region que se comparan con etiquetas de texto para preetiquetar objetos y acelerar el etiquetado manual en pipelines de vision por computador.
- Deteccion open-vocabulary en produccion: combinado con un detector de propuestas (por ejemplo, segmentacion de instancias), se pueden clasificar regiones frente a vocabularios definidos en tiempo de despliegue sin reentrenar.
- Busqueda visual por region: indexar los embeddings de region de una base de imagenes y recuperar recortes que coincidan con una consulta textual, util en catalogos de producto o archivos fotograficos.
- Control de calidad en lineas de inspeccion: verificar si una region concreta de una imagen industrial coincide con la clase esperada usando etiquetas textuales, aprovechando el caracter zero-shot para anadir clases sin reentrenar.
- Analisis de imagenes medicas o cientificas con vocabulario abierto: clasificar recortes anotados por expertos frente a descripciones textuales, siempre que el dominio sea razonablemente cercano al de CLIP.
- Evaluacion comparativa de metodos de reconocimiento de regiones: el checkpoint sirve como referencia reproducible con el benchmark LVIS region-recognition (subconjunto de 5.000 imagenes, 1.203 clases) incluido en el repositorio.
- Integracion en pipelines de investigacion sobre VLM: como modulo de embedding de region dentro de sistemas mayores que combinen MLLM con anotaciones estructuradas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val, subconjunto de 5.000 imagenes (1.203 clases), GT masks, readout region_pool | Micro top-1 region recognition | 35,89 |

El checkpoint publicado iguala al checkpoint completo de entrenamiento (35,89) bajo las mismas condiciones de evaluacion. No se han publicado en la informacion disponible resultados comparativos con otros modelos para este benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone EVA02-CLIP-B/16 a 224 px es un modelo de vision de tamano base, por lo que cabe holgadamente en GPUs consumer, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; la model card solo muestra un ejemplo con `device="cuda"`. Por el tamano del backbone (EVA02-CLIP-B/16) es esperable que funcione en GPUs consumer tipo RTX 3090/4090, pero es una inferencia no confirmada por el autor.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: la libreria `sear-vlm` del repositorio de GitHub (carga via `SEAR.from_pretrained("hf://Klarka/SEAR-EVA-CLIP-LoRA", device="cuda")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos alternativos. Como referencia estructural, el modelo se apoya en EVA02-CLIP-B/16 (timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k) como backbone congelado, pero no hay datos de rendimiento de otros adaptadores o modelos de region-embedding en la informacion proporcionada.

| Modelo | Parametros entrenados | Contexto / entrada | Rendimiento LVIS region | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-EVA-CLIP-LoRA | 8,57 M (LoRA + cabeza) | Imagen 224 px, pooling por mascara/caja | 35,89 micro top-1 | MIT (adaptador) | Hugging Face |
| EVA02-CLIP-B/16 (base) | Backbone congelado, no incluido | Imagen 224 px | no disponible | Licencia EVA-CLIP (BAAI-Vision) | timm / Hugging Face |
| Alternativas de region-embedding | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye el backbone base: es obligatorio descargar `timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k` (revision `1db484c6a022ce66497420e0f60800aeffae5fe3`) y respetar su licencia propia, distinta de la MIT del adaptador.
- La licencia MIT cubre solo los pesos aprendidos; el uso comercial del conjunto debe verificar la licencia de EVA-CLIP (BAAI-Vision).
- El modelo es un codificador de regiones, no un generador: no soporta generacion de texto, razonamiento multi-paso, tool calling ni agentes.
- El rendimiento zero-shot depende de la calidad de las etiquetas textuales y de la cercania del dominio a los datos de entrenamiento (STRAP); no hay datos publicados sobre sesgos ni sobre robustez fuera de dominio.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: al ser un modelo de similitud embedding-texto, puede asignar etiquetas plausibles pero incorrectas en regiones ambiguas; se recomienda umbral de confianza y validacion en produccion.
- Solo se publica un resultado de evaluacion (LVIS v1 val, subconjunto de 5.000 imagenes, 1.203 clases, con mascaras ground truth y readout region_pool); no hay datos de evaluacion con cajas ni con mascaras predichas.
- Idiomas soportados no disponibles: el comportamiento multilingue depende de la torre de texto del CLIP base congelada.
- El proyecto es muy reciente (repositorio creado en diciembre de 2026) y con muy pocas descargas (2) y likes (0); la madurez y el soporte de la libreria `sear-vlm` no estan contrastados.
- La carga del modelo requiere un checkout del repositorio SEAR-VLM con sus dependencias y verifica las huellas del backbone; no es un despliegue directo con librerias estandar como transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-EVA-CLIP-LoRA
- Paper (arXiv): https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Backbone base: https://huggingface.co/timm/eva02_base_patch16_clip_224.merged2b_s8b_b131k
