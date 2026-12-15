# gatilin/llava-onevision-2.5-4b-vision-encoder

## Resumen

`gatilin/llava-onevision-2.5-4b-vision-encoder` es una extracción no oficial del codificador visual y el módulo merger del checkpoint `lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct`, publicada por el usuario `gatilin` bajo licencia Apache 2.0. El repositorio contiene únicamente los 297 tensores originales `model.visual.*` (incluido el vision merger), sin el modelo de lenguaje ni el códec de vídeo asociados al checkpoint completo.

Se trata de un componente reutilizable de aproximadamente 411,6 millones de parámetros en formato safetensors (0,8 GB de tamaño de repositorio), pensado para integrarse en pipelines multimodales propios que necesiten únicamente la parte de codificación de imagen. La extracción se realizó sobre la revisión `eb4e96e7a4203b8283120d34cdc27bea6abee2b7` del modelo base y su interés radica en permitir el despliegue aislado del encoder visual sin cargar el LLM completo.

Al no ser una release oficial y contar con validación muy limitada (una única prueba de humo en CPU con una imagen COCO128 redimensionada a 48×48), debe tratarse como un artefacto experimental para investigación y prototipado, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual + vision merger (componente extraído de LLaVA-OneVision-2.5-4B-Instruct); arquitectura interna no detallada en la información disponible |
| Parametros totales | 411.639.296 (~411,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un encoder visual aislado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (297 tensores `model.visual.*`, incluido el merger) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino la porción visual del checkpoint LLaVA-OneVision-2.5-4B-Instruct: 297 tensores bajo el prefijo `model.visual.*`, que incluyen el codificador de imagen y el vision merger. No se incluye el modelo de lenguaje ni el códec de vídeo del checkpoint original. La interfaz `forward` espera parches de imagen preprocesados junto con coordenadas de rejilla (grid coordinates), por lo que el preprocesado debe replicarse desde el procesador upstream.

La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF, DPO, etc.) para esta extracción; esa información correspondería al checkpoint original `lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct`, no incluida en la información proporcionada. La extracción se verificó emparejando metadatos de shards de ModelScope con los SHA-256 y tamaños oficiales de Hugging Face, y comprobando la lectura de los rangos extraídos; los shards completos del origen no se descargaron ni hashearon de forma independiente. El SHA-256 del archivo extraído es `c3f615382e59070d4dc99d7dcd84a004872e8525d541b6ea3b724138b5af8856`.

## Capacidades

- Codificación de imágenes en representaciones vectoriales (salida de ejemplo `[1, 2560]` en la prueba de humo).
- Fusión de características visuales mediante el vision merger incluido en la extracción.
- Procesamiento de parches de imagen con coordenadas de rejilla, orientado a pipelines multimodales personalizados.
- Integración con PyTorch, Transformers y safetensors mediante el cargador `load_component('.')` del módulo `component`.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües propias, al carecer del modelo de lenguaje.
- No soporta vídeo en esta extracción (el códec de vídeo no está incluido).

## Casos de uso

- Prototipado de pipelines de visión personalizados: usar el encoder aislado para alimentar un LLM propio con embeddings visuales de 2560 dimensiones, evitando cargar el checkpoint completo de 4B.
- Investigación en representaciones visuales: extraer características de imagen para estudios de alineación visión-lenguaje o análisis de embeddings sin el coste del modelo completo.
- Integración en sistemas de recuperación multimodal: generar embeddings de imagen para búsqueda o indexación, combinándolos con un modelo de texto independiente.
- Desarrollo de módulos de captioning o VQA propios: acoplar este encoder a un decoder de lenguaje seleccionado por el equipo, controlando cada componente por separado.
- Experimentación con preprocesado y rejillas de parches: validar variantes de procesado de imagen (resoluciones, grids) contra el merger incluido antes de escalar al modelo completo.
- Ahorro de memoria en entornos limitados: desplegar solo los ~411,6 M de parámetros del componente visual (0,8 GB en safetensors) en lugar del checkpoint LLaVA-OneVision-2.5-4B-Instruct completo.
- Validación de reproducibilidad de extracciones: comparar el comportamiento del componente extraído frente al checkpoint oficial en tareas de codificación de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es una prueba de humo en CPU FP32 que cargó los 297 tensores y procesó una imagen COCO128 redimensionada a 48×48 con parches normalizados manualmente, obteniendo una salida finita de forma `[1, 2560]`. La propia model card advierte de que esta prueba no establece paridad con el procesador oficial, soporte de códec ni calidad extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en FP32 para los pesos (411,6 M de parámetros); en FP16/BF16 rondaría los 0,4 GB, más el espacio de activaciones según la resolución de imagen.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precisión reducida; no se requieren A100 ni H100 para este componente aislado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también se validó en CPU FP32.
- Opciones de despliegue: carga directa con PyTorch, Transformers y safetensors mediante `load_component('.')`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; solo se conoce la ejecución de una prueba de humo en CPU con imagen de 48×48 sin métricas de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `gatilin/llava-onevision-2.5-4b-vision-encoder` | ~411,6 M (solo encoder visual) | no aplica | Apache 2.0 | Hugging Face (extracción no oficial) | 297 tensores `model.visual.*`, sin LLM ni códec de vídeo |
| `lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct` | ~4 B (modelo completo) | no disponible | Apache 2.0 | Hugging Face (oficial) | Checkpoint completo con LLM, encoder y códec de vídeo |
| Otros encoders visuales aislados | no disponible | no aplica | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación relevante es frente al checkpoint oficial del que se extrae: este repositorio reduce el tamaño de ~4 B a ~411,6 M de parámetros al eliminar el modelo de lenguaje y el códec de vídeo, a cambio de perder las capacidades generativas y de vídeo del original.

## Limitaciones y advertencias

- Extracción no oficial: no es una release de `lmms-lab-encoder`; su mantenimiento y actualizaciones no están garantizados.
- Componente incompleto: no incluye modelo de lenguaje ni códec de vídeo, por lo que no puede usarse como asistente multimodal autónomo.
- Validación mínima: solo se verificó una prueba de humo en CPU con una imagen de 48×48; no hay evidencia de paridad con el procesador oficial ni de calidad extremo a extremo.
- Interfaz de entrada específica: el `forward` requiere parches preprocesados y coordenadas de rejilla; un preprocesado incorrecto produce resultados inválidos sin aviso.
- Carga especial: el cargador inicializa el modelo completo antes de asignar pesos porque los buffers rotatorios no persistentes requieren inicialización; no es un `from_pretrained` estándar.
- Riesgo de sesgo y alucinación: no evaluado en esta extracción; los sesgos del checkpoint original no están documentados en la información disponible.
- Licencia: Apache 2.0 según el upstream, pero la extracción no cuenta con respaldo oficial del autor original; conviene revisar la model card del checkpoint fuente antes de uso comercial.
- Sin datos de idiomas, cuantizaciones ni benchmarks publicados para este artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/llava-onevision-2.5-4b-vision-encoder
- Modelo base (checkpoint oficial): https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Revisión de origen de la extracción: `eb4e96e7a4203b8283120d34cdc27bea6abee2b7` (en el repositorio del modelo base)
- Archivos de validación citados en la model card: `validation.json`, `preflight.json`, `extraction.json` (en el repositorio de la extracción)
