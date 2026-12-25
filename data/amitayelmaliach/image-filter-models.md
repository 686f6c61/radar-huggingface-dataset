# Amitayelmaliach/image-filter-models

## Resumen
Repositorio de modelos ONNX cuantizados en int8 pensados para ejecutarse en local dentro de una aplicación Android privada de filtrado de imágenes. Lo publica el usuario Amitayelmaliach y contiene dos artefactos independientes: un clasificador NSFW derivado de Freepik/nsfw_image_detector (re-exportado a 224x224) y un codificador de imágenes CLIP ViT-B/32 opcional para búsqueda o filtrado semántico.

El primer modelo resuelve la clasificación de contenido sensible en cuatro niveles (neutral, low, medium, high) con una entrada de 224x224 y cuantización dinámica int8. El segundo expone el encoder visual de CLIP con salida de embedding L2-normalizado de 512 dimensiones, que la app combina con embeddings de prompts de texto embebidos en el binario.

Es relevante porque muestra un patrón de despliegue on-device: modelos ligeros, verificados por SHA-256 en tiempo de ejecución y sin llamadas a servidor, orientados a privacidad. El tamaño total del repositorio es de 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (eva02_base_patch14_448 adaptado a 224) para el clasificador NSFW; ViT-B/32 (encoder visual de CLIP) para el segundo modelo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | int8 dinámica (ONNX) |
| Idiomas soportados | no disponibles (clasificación visual; CLIP soporta prompts de texto fuera del archivo) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

Detalles adicionales de los artefactos:

| Archivo | Entrada | Salida | SHA-256 |
|---|---|---|---|
| freepik_nsfw_224_int8.onnx | `pixels` float32 [1,3,224,224], RGB, media CLIP (0.48145466, 0.4578275, 0.40821073), std (0.26862954, 0.26130258, 0.27577711) | `logits` [1,4]: neutral, low, medium, high | 9aeaaa29a8f53fa43d531590566cc9a9445aa49a870c477193fb4dc69d6950b0 |
| clip_vitb32_image_int8.onnx | `pixels` float32 [1,3,224,224], mismo preprocesado | `embedding` float32 [1,512], norma unitaria | 405535d469e83b4c8dd7642c73a51613bc5a79daf187080ee22f0249d616ef00 |

## Arquitectura y entrenamiento
El clasificador NSFW parte de Freepik/nsfw_image_detector (revisión 15b85477e4fd2000db76ae9aae0f89a72f95e2e3), cuyo backbone es timm `eva02_base_patch14_448`. La conversión re-exporta el modelo a entrada 224x224 remuestreando el embedding posicional absoluto de 32x32 a 16x16 parches, aplica opset 17 de ONNX y cuantización dinámica int8. El autor advierte explícitamente que la precisión difiere del modelo original tras el cambio de resolución y la cuantización.

El segundo artefacto es únicamente el encoder de imagen de OpenAI CLIP ViT-B/32 (cargado con open_clip, tag `openai`), con salida L2-normalizada. La cuantización int8 dinámica mantiene una similitud coseno aproximada de 0,995 frente a fp32 según la model card. Los embeddings de los prompts de texto no se incluyen en el archivo: la aplicación los lleva embebidos. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO; el autor solo hereda los pesos originales bajo MIT.

## Capacidades
- Clasificación de imágenes en cuatro niveles NSFW: neutral, low, medium y high.
- Extracción de embeddings visuales de 512 dimensiones, normalizados L2, aptos para búsqueda por similitud coseno.
- Filtrado semántico en el dispositivo combinando el embedding de imagen con embeddings de prompts de texto precalculados (fuera del archivo ONNX).
- Ejecución 100% local y offline, verificada por SHA-256 en cada carga.
- Inferencia cuantizada en int8 con ONNX Runtime en Android.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: son modelos puramente visuales.
- Soporte multilingüe no documentado; el comportamiento lingüístico depende de los prompts CLIP que la app incrusta, no del archivo aquí publicado.

## Casos de uso
- Moderación de contenido NSFW en una app Android: el clasificador de 4 clases devuelve logits sobre imágenes 224x224 y permite bloquear o etiquetar antes de mostrar contenido al usuario.
- Filtrado perimetral en UGC de red social privada: la app descarga `freepik_nsfw_224_int8.onnx` la primera vez que el usuario activa el filtro y verifica el SHA-256 antes de usarlo, garantizando integridad del binario.
- Búsqueda visual por similitud: el segundo modelo genera embeddings de 512 dimensiones que se comparan por producto escalar con los embeddings de prompts embebidos en la app.
- Clasificación semántica de fotos por temas: incorporando prompts de texto tipo "paisaje", "retrato" o "documento", el encoder CLIP permite etiquetar galerías sin subir imágenes a la nube.
- Filtro opcional activado por el usuario: el diseño de dos artefactos separa la capacidad obligatoria (NSFW) de la opcional (búsqueda semántica), reduciendo el tamaño de descarga inicial.
- Prototipado de pipelines de visión en entornos sin GPU: los dos ONNX int8 se ejecutan en CPU con ONNX Runtime, útil para validar preprocesados, umbrales y etiquetas antes de pasar a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU: ambos modelos son ViT con entrada 224x224 y cuantización int8 dinámica; el repositorio completo ocupa 0,2 GB, por lo que el consumo de RAM/almacenamiento es reducido y cabe sin dificultad en dispositivos Android.
- GPU recomendadas para entornos de desarrollo o pruebas masivas: cualquier GPU con soporte de ONNX Runtime (por ejemplo, NVIDIA RTX 4090, A100 o H100) acelera el procesamiento por lotes; no hay cifras oficiales de latencia.
- Compatibilidad con GPU de consumo: sí, los modelos caben holgadamente en RTX 3060 o superiores y en GPUs integradas modernas con soporte de inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (Mobile, CPU, CUDA o DirectML), conversión adicional a Core ML, TFLite o ejecución vía llama.cpp no aplica (no son LLM). También son compatibles ORT Web para navegador.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modelo CLIP cuantizado mantiene coseno ~0,995 respecto a fp32.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amitayelmaliach/image-filter-models (NSFW) | eva02_base re-exportado a 224 + int8 | 224x224 RGB | 4 logits | MIT | Hugging Face, ONNX |
| Freepik/nsfw_image_detector | eva02_base_patch14_448 | 448x448 | 4 logits | MIT | Hugging Face |
| Amitayelmaliach/image-filter-models (CLIP) | CLIP ViT-B/32 encoder + int8 | 224x224 RGB | Embedding 512 L2 | MIT | Hugging Face, ONNX |
| openai/clip-vit-base-patch32 | CLIP ViT-B/32 fp32 | 224x224 RGB | Embedding 768* | MIT | Hugging Face |

*La dimensión del embedding en el original CLIP ViT-B/32 es 512 tras proyección; la model card reporta [1,512] tras la conversión.

## Limitaciones y advertencias
- El clasificador re-exportado tiene precisión distinta del original Freepik: cambia la resolución de 448 a 224 y aplica cuantización int8 dinámica, lo que puede aumentar falsos positivos y negativos.
- No hay cifras de evaluación (exactitud, F1, AUC) publicadas para las versiones convertidas.
- La cuantización dinámica introduce deriva numérica; el autor reporta coseno ~0,995 para CLIP, no un valor exacto.
- El segundo modelo no incluye el encoder de texto; los prompts deben proporcionarse ya embebidos y gestionados por la aplicación cliente.
- No se especifican sesgos conocidos del clasificador NSFW heredado; estos deben evaluarse con un conjunto propio antes de producción.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de clasificación errónea en imágenes ambiguas o artísticas.
- Licencia MIT permite uso comercial, pero mantiene los avisos de copyright de Freepik, OpenAI y los autores de open_clip (Ilharco et al.).
- La verificación SHA-256 es responsabilidad del consumidor: la model card indica que la app la realiza, pero el archivo no la impone.
- El repositorio no documenta idiomas, idiomas de prompts soportados ni compatibilidad con versiones concretas de ONNX Runtime Mobile.

## Enlaces
- Hugging Face: https://huggingface.co/Amitayelmaliach/image-filter-models
- Modelo base NSFW: https://huggingface.co/Freepik/nsfw_image_detector
- Repositorio CLIP: https://github.com/openai/CLIP
- Repositorio open_clip: https://github.com/mlfoundations/open_clip
- Modelo base CLIP ViT-B/32: https://huggingface.co/openai/clip-vit-base-patch32
