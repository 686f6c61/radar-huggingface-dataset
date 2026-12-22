# Klarka/SEAR-CLIP

## Resumen

SEAR-CLIP es un codificador de regiones (region encoder) de la familia SEAR-VLM, presentado en el artículo *SEAR-VLM: Semantic Embedding for Any Region Learned with Structured MLLM Annotations* (arXiv:2612.35003, AAAI 2027) por Klara Janouskova, Zuzana Moravcikova, Nikita Kisel y Jiri Matas. Su propósito es el reconocimiento de regiones de imagen en vocabulario abierto (open-vocabulary region recognition): codifica una imagen una sola vez, agrupa (pooling) los tokens de parche cacheados sobre una máscara o caja de consulta y produce un embedding que se compara con embeddings de texto.

El modelo se construye como un adaptador sobre el backbone congelado `openai/clip-vit-large-patch14-336` (CLIP ViT-L/14 a 336 px). Solo se entrenan la cabeza de pooling (último bloque visual, post-layernorm y proyección visual) y el logit scale: 13,38 M de parámetros aprendidos en 20 tensores. El resto del tower visual y el tower de texto permanecen congelados.

Es relevante porque evita recalcular el codificador visual completo para cada región candidata: al cachear los tokens de parche y aplicar pooling sobre la región consultada, permite clasificación zero-shot de cajas o máscaras arbitrarias contra un vocabulario de texto abierto, con un repositorio ligero (0,1 GB) que solo contiene los pesos aprendidos y no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de pooling sobre CLIP ViT-L/14 a 336 px (vision transformer con patch tokens cacheados) |
| Parametros totales | 13,38 M entrenados (20 tensores) en `sear_weights.safetensors`; el backbone CLIP ViT-L/14 congelado se descarga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no hay ventana de texto definida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el tower de texto proviene de CLIP; no se declaran idiomas) |
| Licencia | MIT para los pesos aprendidos; el modelo base CLIP de OpenAI tiene su propia licencia |
| Formato de pesos | safetensors (`sear_weights.safetensors`), más `config.yaml` y `sear_release.json` |

## Arquitectura y entrenamiento

SEAR-CLIP reutiliza el vision transformer de CLIP ViT-L/14 a 336 px como backbone congelado. La imagen se codifica una vez y los tokens de parche resultantes se cachean; después, para cada región de consulta (caja `x1, y1, x2, y2` en píxeles o máscara booleana del tamaño de la imagen), la cabeza de pooling agrega esos tokens y genera un embedding de región. Ese embedding se compara mediante similitud con embeddings de texto producidos por el tower de texto de CLIP, lo que habilita reconocimiento de regiones en vocabulario abierto sin reentrenar el codificador visual.

Lo entrenado es únicamente la cabeza de pooling (último bloque visual, post-layernorm y proyección visual) junto con el logit scale; el resto del tower visual y el tower de texto quedan congelados. El entrenamiento se realizó sobre las anotaciones estructuradas región-texto del dataset STRAP (`vrg-prague/STRAP`) con la receta `conf/finetune/aaai_s1_qwen_clip_hn.yaml`. El checkpoint liberado es el seleccionado sobre el conjunto de desarrollo, en el paso de entrenamiento 12.194. El repositorio incluye huellas (fingerprints) de los pesos congelados del modelo base para verificar su procedencia al cargar.

## Capacidades

- Clasificación zero-shot de imágenes y, sobre todo, de regiones (cajas o máscaras) contra vocabulario de texto abierto.
- Codificación de imagen única con pooling posterior sobre múltiples regiones consultadas, reutilizando los tokens de parche cacheados.
- Comparación región-texto mediante logits y `argmax` para asignar etiquetas de texto a regiones.
- Reconocimiento denso de regiones (dense region recognition) evaluado en LVIS v1.
- Soporte de máscaras booleanas (`encode_masks`) además de cajas (`encode_boxes`).
- Integración con el pipeline de Hugging Face `zero-shot-image-classification`.
- No dispone de generación de texto, tool calling, capacidades de agente ni modo de razonamiento; es un modelo de representación visión-lenguaje, no un modelo generativo conversacional.

## Casos de uso

- Anotación automática de regiones en datasets de visión: dado un conjunto de etiquetas de texto (por ejemplo, nombres de clases de un catálogo), SEAR-CLIP asigna etiquetas a cajas o máscaras propuestas por un detector, acelerando el etiquetado al no requerir reentrenamiento por cada vocabulario nuevo.
- Reconocimiento denso de objetos en vocabulario abierto: sobre una imagen ya codificada, se consultan múltiples regiones y se clasifican contra un vocabulario textual amplio, útil en tareas de segmentación abierta donde las clases no se conocen de antemano.
- Búsqueda y recuperación regional: indexar embeddings de regiones de un catálogo de imágenes y recuperar la región que mejor coincide con una consulta textual, aprovechando que la imagen se codifica una sola vez.
- Filtrado y curación de datos de entrenamiento: clasificar regiones candidatas de un pipeline de generación de anotaciones (por ejemplo, salidas de un MLLM) contra un vocabulario controlado para validar o descartar propuestas.
- Análisis de imágenes médicas o industriales con vocabulario abierto: clasificar regiones de interés (lesiones, defectos) contra descripciones textuales sin reentrenar el backbone, siempre que las clases se expresen como texto.
- Sistemas de inspección visual con etiquetas cambiantes: al soportar vocabulario abierto vía texto, permite actualizar el conjunto de clases sin reentrenar, reduciendo el coste de mantenimiento en producción.
- Evaluación comparativa de codificadores de región: usar el checkpoint como referencia en benchmarks de reconocimiento de regiones (LVIS v1) dentro de pipelines de investigación.

## Benchmarks y rendimiento

El único dato publicado en la información disponible es la evaluación de reconocimiento de regiones:

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imágenes, 1.203 clases, `eval/aaai_lvis`) | Micro top-1 region recognition (GT masks, readout `region_pool`) | 41,51 |

El checkpoint completo de entrenamiento obtiene 41,51 en las mismas condiciones. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares; el artículo remite a resultados completos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 0,1 GB (solo pesos aprendidos); el backbone CLIP ViT-L/14 a 336 px congelado se descarga aparte y domina el consumo de memoria.
- GPU recomendadas: no se especifican. El ejemplo de uso emplea `device="cuda"`; por el tamaño del backbone CLIP ViT-L/14, se espera que quepa en GPU de consumo con VRAM suficiente, aunque no se aportan cifras concretas.
- Cabe en GPU de consumo: no disponible (no se indica VRAM mínima).
- Opciones de despliegue: carga mediante `SEAR.from_pretrained("hf://Klarka/SEAR-CLIP", device="cuda")` desde un checkout del repositorio SEAR-VLM con sus dependencias; evaluación mediante `scripts/eval/dense_bench.py` y descarga con `hf download Klarka/SEAR-CLIP`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la información disponible. Como referencia estructural, el modelo se apoya en `openai/clip-vit-large-patch14-336` (CLIP ViT-L/14 a 336 px), pero no se ofrecen cifras de parámetros totales, contexto ni rendimiento de alternativas para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- El repositorio no incluye el modelo base: al cargar, se descarga `openai/clip-vit-large-patch14-336` desde su fuente upstream y se aplica su propia licencia, distinta de la MIT de los pesos aprendidos.
- Solo se entrenó la cabeza de pooling y el logit scale (13,38 M de parámetros); las capacidades quedan limitadas por el backbone CLIP congelado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se declaran idiomas soportados ni sesgos conocidos; el comportamiento multilingüe depende del tower de texto de CLIP y no está documentado aquí.
- Riesgo de alucinación en el sentido de asignación errónea de etiquetas de texto a regiones: el modelo puntúa regiones contra un vocabulario abierto y puede asignar clases incorrectas cuando la región no corresponde a ninguna del vocabulario.
- El rendimiento publicado se limita a un único benchmark (LVIS v1, subconjunto de 5.000 imágenes, micro top-1 de 41,51); no hay datos de otros dominios ni de robustez.
- Requiere ejecutar desde el repositorio SEAR-VLM con sus dependencias y verificar las huellas de los pesos base; no es un checkpoint autónomo de `transformers`.
- No se dispone de información sobre cuantización, latencia ni throughput para planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Klarka/SEAR-CLIP
- Artículo (arXiv): https://arxiv.org/abs/2612.35003
- Código: https://github.com/klarajanouskova/SEAR-VLM
- Página del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14-336
