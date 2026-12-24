# hola-go/FaceLotus-models

## Resumen

FaceLotus-models es un repositorio de pesos de recuperación de imágenes (image retrieval) publicados por el usuario hola-go para el proyecto FaceLotus. Contiene dos backbones de visión fine-tuneados con arquitectura de doble cabeza contrastiva: DINOv3 ViT-B/16, optimizado para forma global, geometría y proporciones, y SigLIP 2 Base, optimizado para textura superficial y detalles visuales finos. Ambos se emplean de forma combinada mediante un ensamblado con pesos ajustados en validación.

El repositorio no incluye un modelo generativo ni de lenguaje: se trata de codificadores visuales que producen embeddings de 256 dimensiones normalizados en L2, junto con índices de galería precalculados en formato `.npz`. Su relevancia es acotada y de nicho: no tiene descargas ni likes en el momento de la consulta, se creó el 20 de diciembre de 2026 y se actualizó el 21 de diciembre de 2026. El tamaño total del repositorio es de 2,7 GB.

La licencia es mixta: la parte derivada de DINOv3 queda sujeta a la Meta DINOv3 License y la parte derivada de SigLIP 2 se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) para DINOv3 y ViT-Base/patch16 para SigLIP 2, con cabezas de proyección MLP duales (`face_head`, `body_head`) |
| Parametros totales | No disponible de forma explícita; ambos backbones son de escala base (ViT-B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión sin capacidades de texto) |
| Licencia | Mixta: Meta DINOv3 License (derivado de DINOv3) y Apache-2.0 (derivado de SigLIP 2) |
| Formato de pesos | safetensors; índices de galería en `.npz` y pesos de ensamblado en JSON |

## Arquitectura y entrenamiento

El repositorio combina dos rutas de codificación visual independientes. La primera se basa en `facebook/dinov3-vitb16-pretrain-lvd1689m`, un ViT-B/16 con parches de 16x16 preentrenado por Meta con el enfoque de auto-supervisión DINOv3; sobre él se han añadido dos cabezas MLP de proyección (`face_head` y `body_head`) y se ha ajustado para representar forma global, geometría y proporciones. La segunda se basa en `google/siglip2-base-patch16-224`, un codificador visual ViT-Base con parches de 16x16 y resolución de entrada de 224x224 preentrenado con el objetivo contrastivo SigLIP 2, ajustado aquí para capturar textura superficial y detalles finos.

Las dos rutas producen embeddings de 256 dimensiones normalizados en L2. El repositorio incluye índices de galería precalculados (`body_index_dinov3_v2.npz` y `body_index_siglip2_v2.npz`) y un fichero `ensemble_weights.json` con los pesos de combinación de ambos índices, ajustados sobre un conjunto de validación. No se detalla en la información disponible el número de tokens ni la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de recuperación contrastiva). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de embeddings visuales de 256 dimensiones, normalizados en L2, a partir de imágenes.
- Recuperación de imágenes por similitud vectorial (image retrieval) mediante búsqueda en índices precalculados.
- Representación dual: una rama especializada en forma, geometría y proporciones (DINOv3) y otra en textura y detalle fino (SigLIP 2).
- Combinación por ensamblado de ambas ramas mediante pesos ajustados en validación.
- Dos cabezas de proyección por backbone (`face_head` y `body_head`), lo que permite representar rostro y cuerpo por separado.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar las imágenes del catálogo con los embeddings de 256 dimensiones y recuperar los artículos más similares a una imagen de consulta, aprovechando la rama SigLIP 2 para texturas y detalles finos.
- Recuperación de imágenes por forma y silueta: usar la rama DINOv3 para localizar objetos con geometría y proporciones parecidas aunque cambien el color o la textura.
- Búsqueda de personas por cuerpo completo: emplear `body_head` sobre los índices `body_index_dinov3_v2.npz` y `body_index_siglip2_v2.npz` combinados con `ensemble_weights.json` para recuperar imágenes de cuerpo entero similares.
- Organización y deduplicación de galerías de imágenes: calcular embeddings de un conjunto de imágenes y agrupar por similitud vectorial para detectar duplicados o near-duplicates.
- Sistemas de recomendación visual: generar embeddings de los elementos de un catálogo y recomendar elementos cercanos en el espacio vectorial al último elemento visto por el usuario.
- Filtrado previo en pipelines de visión: usar los embeddings como etapa de recuperación de candidatos antes de un modelo más costoso (por ejemplo, un detector o un clasificador específico), reduciendo el número de imágenes a procesar.
- Integración en la aplicación FaceLotus: los pesos se descargan automáticamente mediante `setup.bat` (`scripts/install_assets.py`) del repositorio FaceLotus, por lo que el caso de uso principal documentado es el funcionamiento interno de ese proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,7 GB en total, incluyendo dos backbones ViT-Base, cabezas MLP e índices `.npz`; cada backbone ViT-Base en precisión completa ronda el orden de cientos de MB, aunque no se documenta la huella exacta por componente.
- GPU recomendadas: no disponibles. Al tratarse de ViT-Base con entrada de 224x224 en SigLIP 2, es esperable que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible (no confirmado en la documentación).
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El uso previsto es la carga de los pesos safetensors desde el repositorio FaceLotus y la búsqueda sobre los índices `.npz` precalculados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FaceLotus-models (este) | No disponible (dos ViT-Base + cabezas MLP) | Imagen 224x224 (SigLIP 2); ViT-B/16 (DINOv3) | Image retrieval contrastivo, embeddings de 256-D | Mixta: DINOv3 License + Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| facebook/dinov3-vitb16-pretrain-lvd1689m | ViT-B/16 (escala base) | Parches 16x16 | Backbone visual auto-supervisado | Meta DINOv3 License | Hugging Face (modelo base) |
| google/siglip2-base-patch16-224 | ViT-Base, patch 16 | Imagen 224x224 | Codificador visión-lenguaje contrastivo | Apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre FaceLotus-models y estos modelos base, ni de alternativas específicas de recuperación facial o de cuerpo con métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Licencia mixta: la rama DINOv3 está sujeta a la Meta DINOv3 License, con las restricciones que dicha licencia imponga para uso comercial; es necesario revisar el fichero `LICENSE` del repositorio antes de任何 uso en producción.
- El repositorio no documenta el dataset de ajuste, por lo que no se pueden evaluar sesgos demográficos, de iluminación, de pose ni de resolución en la recuperación.
- Riesgo de falsos positivos en recuperación de rostros y cuerpos: no se han publicado métricas de precisión, recall ni curvas de recuperación que permitan estimar la tasa de error.
- Los índices de galería precalculados (`body_index_dinov3_v2.npz`, `body_index_siglip2_v2.npz`) están asociados a un conjunto concreto de imágenes; no son reutilizables directamente para otras galerías sin recalcular los embeddings.
- Los pesos de ensamblado (`ensemble_weights.json`) están ajustados sobre un conjunto de validación no descrito; su generalización a otros dominios no está verificada.
- No hay información sobre cuantización, por lo que no se puede confirmar el comportamiento en precisión reducida.
- El modelo no procesa texto ni lenguaje natural; no es adecuado para tareas de generación, razonamiento o diálogo.
- El repositorio tiene 0 descargas y 0 likes y se publicó el 20 de diciembre de 2026, por lo que no existe validación externa de la comunidad.
- No se documenta el pipeline de Hugging Face asociado, lo que dificulta su uso directo con `transformers` sin código adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hola-go/FaceLotus-models
- Modelo base DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Modelo base SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-224
- Fichero de licencia del repositorio: https://huggingface.co/hola-go/FaceLotus-models/blob/main/LICENSE
