# Nanthasit/sakthai-vision-7b

## Resumen
SakThai Vision 7B es un empaquetado en formato GGUF de LLaVA-1.5-7B, el modelo vision-language de la familia LLaVA construido sobre Llama 2. Lo publica el usuario Nanthasit bajo el paraguas de la colección SakThai Model Family, pero no se trata de un fine-tune propio: el autor lo indica de forma explícita en la model card y corrige una descripción anterior errónea que lo presentaba como un fine-tune de Qwen2-VL-2B-Instruct.

El valor del repositorio está en la conversión a llama.cpp para inferencia local en CPU o GPU de consumo, con dos ficheros: el modelo de lenguaje cuantizado en Q4_K_M (4,1 GB) y un codificador de visión multimodal (mmproj) en FP16 de 624 MB. Incluye una versión corregida del mmproj (`mmproj-model-f16-fixed.gguf`) que añade la clave `clip.projector_type=mlp` necesaria para compilar en versiones recientes de llama.cpp; la original falla en builds de 2025 en adelante.

Con 6.738.939.904 parámetros y un pipeline `image-text-to-text`, el modelo responde preguntas sobre imágenes sin conexión. Es relevante ahora porque permite desplegar un VLM de 7B completamente offline en hardware modesto, aunque no ha sido evaluado en esta build y sus resultados de referencia son los del LLaVA-1.5 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language tipo LLaVA-1.5 (encoder de visión CLIP ViT-L/14-336 + proyector MLP de 2 capas + LLM Llama 2 7B) |
| Parametros totales | 6.738.939.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el LLaVA-1.5-7B base usa 4096 tokens) |
| Tipos de cuantizacion | Q4_K_M para el LLM (llava-1.5-7b-hf-q4_k_m.gguf, 4,1 GB); FP16 para el mmproj (624 MB) |
| Idiomas soportados | en, th, zh (metadatos del Hub); la model card solo declara en como idioma entrenado y advierte de que no se ha probado en tailandés |
| Licencia | Llama 2 Community License |
| Formato de pesos | GGUF (v2/v3; carga mediante llama-mtmd-cli, no compatible con transformers) |

## Arquitectura y entrenamiento
SakThai Vision 7B no es un modelo entrenado desde cero: es una conversión a GGUF de `llava-hf/llava-1.5-7b-hf`. La arquitectura sigue el diseño LLaVA-1.5: un encoder de visión CLIP ViT-L/14 a resolución 336 px, un proyector MLP de dos capas con activación GELU que traduce los tokens visuales al espacio del LLM, y un backbone Llama 2 de 7B parámetros. En los ficheros del repo, el proyector corresponde a `mm.0` / GELU / `mm.2`, que es la estructura esperada para LLaVA-1.5.

El trabajo del autor se limita al empaquetado y la corrección del mmproj. El `mmproj-model-f16.gguf` original es un GGUF v2 con la clave legacy `clip.has_llava_projector` y sin `clip.projector_type`, lo que provoca el error "unknown projector type" en builds modernos de llama.cpp (por ejemplo, la build 13499 de diciembre de 2026). La versión `mmproj-model-f16-fixed.gguf` inserta `clip.projector_type = "mlp"` en los metadatos y mantiene los 377 tensores con payload byte a byte idéntico (sha256 `4ad1d6ba97d53c055776f3dbb05bc15e611e6af3b1a86a79b2ee2248c24f52c3`). No se aportan datos sobre el dataset de entrenamiento original del LLaVA-1.5 (tokens, composición, RLHF/DPO), ya que pertenecen al proyecto LLaVA y no se reproducen en esta ficha.

## Capacidades
- Descripcion y respuesta a preguntas sobre imagenes en modo conversacional (`image-text-to-text`).
- Inferencia 100 % offline con llama.cpp y `llama-mtmd-cli`, sin dependencia de APIs externas.
- Plantilla de chat Vicuna (`--chat-template vicuna`), compatible con el formato de dialogo de LLaVA-1.5.
- Ejecucion en CPU y en GPU de consumo mediante cuantizacion Q4_K_M.
- Soporte multilingue declarado en ingles; los metadatos incluyen tailandés y chino, pero el autor no ha validado tailandés.
- Compatibilidad de endpoints del Hub marcada en los tags, aunque el propio autor reporta que la inferencia serverless de Hugging Face no soportaba el repo en julio de 2026.
- Tool calling / function calling: no disponible en la informacion proporcionada (el autor indica que no se ha probado en tareas de tool-calling de SakThai).
- Capacidades de agente y razonamiento multi-paso: no disponibles o no documentadas para esta build.

## Casos de uso
- Descripcion automatica de imagenes en local: el modelo genera descripciones textuales de fotografias mediante `llama-mtmd-cli` con `--image`, util para catalogar archivos sin subir datos a la nube.
- Asistencia a personas con discapacidad visual: preguntas y respuestas sobre escenas capturadas con camara en tiempo cuasi-real sobre CPU o GPU de consumo, con cuantizacion Q4_K_M de 4,1 GB.
- Etiquetado preliminar de datasets de vision: pre-anotacion de imagenes con descripciones que luego se revisan manualmente, aprovechando la ejecucion offline para cumplir requisitos de privacidad.
- Prototipado de asistentes multimodales en entornos sin red: el empaquetado GGUF permite arrancar demos en portatiles o entornos air-gapped con solo dos ficheros.
- Extraccion de informacion visual en documentos sencillos: lectura de elementos graficos claros o composiciones de color (el autor verifico barras rojas/verdes/azules y un circulo amarillo sobre fondo azul), adecuado para pruebas de concepto.
- Educacion y experimentacion en VLM: como base para comparar tecnicas de cuantizacion, proyectores multimodales y despliegue con llama.cpp en asignaturas de IA.
- Verificacion de pipelines de conversion GGUF: los dos mmproj (original y corregido) sirven para reproducir el error "unknown projector type" y validar la correccion en builds recientes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que esta build GGUF no ha sido evaluada y remite al proyecto LLaVA para los resultados del modelo original. Tampoco se ofrecen cifras de latencia o throughput.

## Requisitos de hardware
- VRAM estimada: aproximadamente 5 GB en total sumando el LLM Q4_K_M (4,1 GB) y el mmproj FP16 (624 MB), mas overhead de contexto KV. El autor ejecuto `llama-mtmd-cli` en Google Colab (build 13806, 2026-12-29) con resultados coherentes en tres imagenes de prueba.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 sobrecualificada). A100/H100 no son necesarias para Q4_K_M y solo aportarian margen para cuantizaciones mayores.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores con Q4_K_M; en GPUs de 6 GB conviene reducir el contexto. Tambien puede ejecutarse en CPU pura gracias a Q4_K_M y al soporte CPU-inference de llama.cpp.
- Opciones de despliegue: llama.cpp con `llama-mtmd-cli` (requiere la plantilla `vicuna`), backend `mtmd` de llama.cpp. No es compatible con `transformers`; para ese caso debe usarse `llava-hf/llava-1.5-7b-hf`. No hay soporte documentado de vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SakThai Vision 7B (este) | 6,74 B | GGUF Q4_K_M + mmproj FP16 | no disponible (LLaVA-1.5 base: 4096) | Llama 2 Community | Empaquetado offline para llama.cpp; build no evaluada |
| LLaVA-1.5-7B (`llava-hf/llava-1.5-7b-hf`) | 6,74 B | safetensors | 4096 | Llama 2 Community | Almacen original; soporta `transformers`; es la referencia para resultados |
| LLaVA-1.5-13B | 13 B | safetensors / GGUF | 4096 | Llama 2 Community | Mayor capacidad, requiere ~9,5 GB en Q4_K_M; mas exigente en hardware |
| Qwen2-VL-2B-Instruct | 2,2 B | safetensors | 32768 (framework Qwen2-VL) | Apache 2.0 | Mucho mas pequeno, contexto mas largo y licencia permisiva; menos parametros |

El modelo se sitúa en la misma clase que el LLaVA-1.5-7B original, del que depende; la diferencia practica es el empaquetado GGUF y la correccion del proyecto multimodal. La comparativa de rendimiento numerico no esta disponible porque esta build carece de evaluacion publicada.

## Limitaciones y advertencias
- Alucinacion visual: puede describir objetos que no aparecen en la imagen; el propio autor recomienda verificar cualquier dato importante.
- Texto denso y pequeno: la lectura de documentos densos o texto pequeno es un punto debil conocido de LLaVA-1.5.
- Idiomas: el modelo base es principalmente ingles; no se ha probado en tailandés ni en chino pese a aparecer en los metadatos.
- Licencia: restringida a Llama 2 Community License; para uso comercial hay que cumplir los terminos de Meta, incluidos requisitos de atribucion y limite de 700 millones de usuarios activos mensuales.
- Compatibilidad: los ficheros no cargan con `transformers`; la inferencia serverless de Hugging Face no soportaba el repo en julio de 2026.
- mmproj defectuoso: usar `mmproj-model-f16.gguf` (el original) falla en llama.cpp 2025+; hay que emplear `mmproj-model-f16-fixed.gguf`.
- Provisionalidad del repositorio: la model card fue corregida para retirar afirmaciones erroneas (fine-tune de Qwen2-VL-2B y cuatro puntuaciones "verificadas" sin soporte documental), por lo que conviene fijar revisiones concretas en produccion.
- Sin evaluacion: esta build GGUF no cuenta con benchmarks publicados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-vision-7b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Proyecto LLaVA: https://llava-vl.github.io/
- Licencia Llama 2: https://github.com/meta-llama/llama/blob/main/LICENSE
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
