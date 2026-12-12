# bassatbassat/pe-core-b16-person-text-retrieval-a2

## Resumen

PE-Core-B/16 fine-tuned for text-to-person retrieval (Run A2) es un adaptador LoRA sobre el modelo Perception Encoder Core B/16 de Meta, publicado por el usuario bassatbassat en Hugging Face. Su propósito es la recuperación de personas a partir de descripciones textuales: dado un texto en lenguaje natural, el modelo localiza imágenes o frames de vídeo que contienen a la persona descrita. Se apoya en la librería open_clip y en el checkpoint base timm/PE-Core-B-16.

El modelo resuelve un problema específico dentro del campo de la recuperación multimodal: alinear representaciones de texto con representaciones visuales de personas, incorporando señales de identidad. Para ello se entrena con una pérdida InfoNCE con conciencia de identidad más una pérdida SDM, aplicando LoRA de rango 8 sobre las atenciones de visión y de texto, incluida la proyección QKV fusionada del codificador textual.

Es relevante como ejemplo de ajuste fino ligero sobre un encoder de percepción ya preentrenado, orientado a investigación en re-identificación de personas y búsqueda textual. La licencia es exclusivamente de investigación y el autor advierte explícitamente contra su uso en vigilancia o identificación de individuos reales sin consentimiento. El repositorio ocupa 1,8 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perception Encoder Core B/16 (ViT-B/16) con adaptadores LoRA de rango 8 en atención de visión y de texto |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-only (other) |
| Formato de pesos | best.pt (checkpoint PyTorch cargado via open_clip y utilidades propias) |

## Arquitectura y entrenamiento

El modelo parte de Perception Encoder Core B/16, un encoder de visión y texto basado en transformer con parcheado 16×16. Sobre él se aplica LoRA de rango 8 en las capas de atención de visión y de texto, incluyendo la proyección QKV fusionada (`in_proj`) del codificador textual, que según el autor fue omitida en ejecuciones anteriores. La escala de logits (`logit_scale`) se mantiene congelada durante el ajuste.

El entrenamiento utiliza únicamente las particiones de train de RSTPReid y TVPReid (esta última con los subconjuntos `prid`, `ilids` y `duke` empaquetados a 8 fps, máximo 64 frames y ventana deslizante de 8/4). La función de pérdida combina ITC con peso 1,0 y SDM con peso 1,0, con InfoNCE sensible a la identidad. La entrada es de 224×224 con letterbox durante el entrenamiento; en evaluación se prefieren recortes estirados o nativos. La selección del checkpoint se hace por Rank-1 de validación con paciencia de 3 épocas; la mejor época fue la 11.

## Capacidades

- Recuperación texto-a-imagen de personas: dada una descripción textual, devuelve las imágenes o frames más afines.
- Recuperación texto-a-vídeo de personas: soporta secuencias empaquetadas a 8 fps con ventanas deslizantes.
- Representaciones multimodales alineadas: genera embeddings de texto y de imagen comparables mediante similitud coseno.
- Discriminación por identidad: el entrenamiento con InfoNCE sensible a identidad y SDM está orientado a distinguir individuos distintos.
- Integración con open_clip: carga mediante `create_model_from_pretrained` y tokenizador estándar.
- Sin soporte documentado de tool calling, agentes, generación de texto libre, matemáticas ni audio.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: indexar un catálogo de vídeo y recuperar frames que coincidan con una descripción textual, usando los embeddings del encoder para búsqueda por similitud.
- Evaluación de sistemas de re-identificación: servir como baseline ajustado sobre RSTPReid y TVPReid para comparar métricas Rank-1 y mAP en investigación académica.
- Análisis forense con consentimiento: localizar a un individuo concreto en material autorizado mediante descripciones textuales, siempre dentro de un marco legal y ético.
- Anotación asistida de datasets: preetiquetar frames de vídeo con descripciones de personas para acelerar el etiquetado humano en proyectos de investigación.
- Estudio de adaptación LoRA en encoders de percepción: analizar el impacto del rango 8 y de la inclusión de la proyección QKV textual en el rendimiento de recuperación.
- Prototipos de búsqueda multimodal en entornos controlados: construir demos de búsqueda texto-a-persona sobre colecciones privadas con fines de investigación.
- Benchmarking de despliegue: usar los microbenchmarks publicados (`train_gpu_metrics.json`, `*_deploy_microbench.json`) para medir ms/frame, latencia de consulta textual y VRAM pico en inferencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rank-1 (validacion, mejor epoca 11) | 46,75 |
| mAP (validacion, mejor epoca 11) | 46,31 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas de validación sobre identidades retenidas de las fuentes de entrenamiento. No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio incluye `train_gpu_metrics.json` y microbenchmarks de despliegue con VRAM pico, pero los valores no se detallan en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del encoder base (ViT-B/16) es plausible su ejecución en GPUs consumer, aunque no se confirma en la documentación.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: open_clip con carga del checkpoint `best.pt`; scripts propios de evaluación (`scripts/eval_finetuned.py`) con la variable de entorno `SHAWAF_PE_B16_FT`.
- Latencia y throughput: no disponibles; se remite a los ficheros de microbenchmarks del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-B/16 fine-tuned (Run A2) | no disponible (LoRA r8 sobre ViT-B/16) | no disponible | Rank-1 46,75 / mAP 46,31 en validación propia | research-only | Hugging Face |
| Perception Encoder Core B/16 (base) | no disponible | no disponible | no disponible en esta ficha | según Meta | timm / Hugging Face |
| Alternativas de recuperación texto-persona | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia exclusivamente de investigación: no permite uso comercial sin autorización expresa.
- Uso prohibido por el autor para vigilancia o identificación de personas reales sin consentimiento.
- Los datasets RSTPReid y TVPReid son de investigación y sus términos se heredan.
- Riesgo de sesgos derivados de los datasets de entrenamiento (demografía, iluminación, resolución, cámaras).
- Posible degradación fuera de dominio: el ajuste se limita a las particiones de train indicadas.
- Riesgo de falsos positivos y negativos en la recuperación por identidad; las métricas de validación (Rank-1 46,75) indican margen de mejora considerable.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- El formato de pesos es un checkpoint `.pt` propietario, no safetensors ni GGUF, lo que limita su integración directa en algunos runners.
- El repositorio no registra descargas ni validación comunitaria; la reproducibilidad depende del código externo `shawaf_vlm`.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2
- Modelo base en timm: https://huggingface.co/timm/PE-Core-B-16
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- Dataset RSTPReid: no disponible
- Dataset TVPReid: no disponible
- Paper de Perception Encoder (Meta): no disponible en la búsqueda web realizada
- Demo o espacio interactivo: no disponible
