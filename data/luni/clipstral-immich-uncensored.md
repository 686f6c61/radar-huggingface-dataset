# Luni/clipstral-immich-uncensored

## Resumen

Clipstral-immich-uncensored es una exportación en formato ONNX del modelo multimodal de embeddings `mistralai/Mistral-Multimodal-Embed-1B` (conocido como Clipstral), empaquetada específicamente para el cargador OpenCLIP de Immich Machine Learning. Lo desarrolla el usuario Luni y su propósito no es la inferencia generativa, sino servir como motor de búsqueda semántica de imágenes dentro de una instancia autoalojada de Immich, con un ajuste fino del codificador de texto orientado a términos explícitos en inglés y alemán.

El paquete contiene dos torres: una torre visual exportada sin modificaciones desde el modelo base (opset 18 de ONNX) y una torre de texto en la que se han reentrenado las cuatro últimas capas del transformer, la normalización final y la proyección de texto mediante destilación por ranking (divergencia KL contra `ViT-H-14`). El resultado es un embedding L2-normalizado de 1024 dimensiones con una longitud de contexto de texto de 128 tokens.

La relevancia del modelo es acotada y práctica: permite sustituir el modelo CLIP por defecto de Immich por uno con mejor cobertura de vocabulario explícito sin necesidad de parchear la imagen de Immich, aprovechando el mecanismo de lista blanca de nombres de modelo del software. No es un modelo de propósito general ni un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torres de visión y texto) exportado a ONNX, opset 18 |
| Parametros totales | no disponible (modelo base de 1B según nomenclatura) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (torre de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y alemán (según el ajuste de la torre de texto); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`visual/model.onnx`, `textual/model.onnx`) |
| Dimensión de embedding | 1024 (L2-normalizada) |
| Preprocesado de imagen | 448×448, redimensionado `squash`, interpolación `box`, media/desviación CLIP |
| Tamano del paquete | ~4,77 GB (visual 1,63 GB, textual 3,13 GB) |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo parte de `Mistral-Multimodal-Embed-1B`, un encoder multimodal que produce embeddings conjuntos de imagen y texto. En esta exportación, la torre visual se mantiene intacta respecto al modelo base y se convierte a ONNX, mientras que la torre de texto se ajusta mediante destilación por ranking: se minimiza la divergencia KL entre las distribuciones de similitud del modelo ajustado y las de `ViT-H-14` para términos de búsqueda explícitos en inglés y alemán. Para evitar que el ajuste degrade la búsqueda general, se añade un anclaje contra el Clipstral original sobre términos cotidianos en ambos idiomas.

El ajuste se limita a las cuatro últimas capas del transformer de texto, la normalización final y la proyección de texto. Esta decisión de diseño permite que, si más adelante se cambia solo la torre de texto, los embeddings de imagen ya almacenados sigan siendo válidos: basta con sustituir `textual/model.onnx` y reiniciar el servicio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generación de embeddings multimodales imagen-texto de 1024 dimensiones, L2-normalizados, para búsqueda semántica.
- Búsqueda de imágenes por consulta textual en inglés y alemán, con cobertura reforzada de vocabulario explícito.
- Extracción de características visuales mediante la torre de visión del modelo base.
- Integración directa con el cargador OpenCLIP de Immich bajo el nombre de carpeta `ViT-g-14__laion2b-s12b-b42k`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión generativa ni audio; la visión se limita a la codificación en embeddings.

## Casos de uso

- Búsqueda semántica en bibliotecas fotográficas autoalojadas: desplegado en Immich, permite consultar la fototeca con términos en lenguaje natural y recuperar imágenes por similitud en el espacio de embeddings de 1024 dimensiones.
- Recuperación de contenido explícito en archivos personales: el ajuste de la torre de texto mejora la coincidencia con términos explícitos en inglés y alemán, útil para organizar o localizar material en bibliotecas privadas.
- Clasificación y agrupación de imágenes: los embeddings de imagen permiten clustering, deduplicación visual y etiquetado automático dentro de un pipeline propio.
- Motor de búsqueda en aplicaciones de gestión documental con imágenes: integrable vía ONNX Runtime en servicios que necesiten similitud imagen-texto sin depender de APIs externas.
- Filtrado de contenido en flujos de moderación: la capacidad de mapear términos explícitos a imágenes facilita la construcción de filtros de revisión sobre lotes de imágenes.
- Despliegue totalmente offline: al funcionar con `HF_HUB_OFFLINE=1` y pesos locales, encaja en entornos sin acceso a internet o con requisitos de privacidad estrictos.
- Reindexación incremental: al poder sustituir solo la torre de texto, permite iterar sobre el ajuste sin recalcular los embeddings de imagen almacenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ONNX ocupa ~4,77 GB y el modelo base se denomina 1B, por lo que se requiere al menos una GPU con memoria suficiente para cargar ambas torres (orientativamente 6-8 GB en fp32/fp16, dato no confirmado).
- GPU recomendadas: no disponible; Immich ofrece imágenes `release-cuda` y `release` (CPU), por lo que se puede ejecutar en GPU NVIDIA o en CPU.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 8 GB o más de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: Immich Machine Learning (contenedor `ghcr.io/immich-app/immich-machine-learning`), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Dimensión embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clipstral-immich-uncensored | ~1B (base) | 128 tokens | 1024 | Apache 2.0 | Hugging Face (ONNX) |
| ViT-g-14__laion2b-s12b-b42k (por defecto en Immich) | no disponible | no disponible | 1024 | no disponible | Lista blanca de Immich |
| ViT-H-14 (referencia de destilación) | no disponible | no disponible | no disponible | no disponible | Usado como profesor en el ajuste |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en embeddings para búsqueda; no es apto para generación de texto, razonamiento ni tareas conversacionales.
- El ajuste de la torre de texto se limita a inglés y alemán; el comportamiento en otros idiomas no está documentado.
- Contexto de texto muy corto (128 tokens), lo que limita consultas largas o descriptivas.
- El ajuste hacia vocabulario explícito puede introducir sesgos en la recuperación de términos cotidianos, mitigados pero no eliminados por el anclaje contra el modelo original.
- Riesgo de falsos positivos y negativos en la búsqueda semántica inherente a los modelos CLIP; no se documentan métricas de precisión.
- El uso de `HF_HUB_OFFLINE=1` desactiva las descargas automáticas de Hugging Face, por lo que los modelos de reconocimiento facial (`buffalo_l`) y OCR deben estar ya en caché antes de activarlo.
- El paquete se hace pasar por el nombre `ViT-g-14__laion2b-s12b-b42k` para sortear la lista blanca de Immich; cambios futuros en Immich podrían romper esta compatibilidad.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de ajuste, no detallados.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en producción no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luni/clipstral-immich-uncensored
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Immich (repositorio del proyecto): https://github.com/immich-app/immich
- Documentación de Immich Machine Learning: https://immich.app/docs/features/machine-learning
