# Huyt/smartcity-cctv-demo-models

## Resumen

`Huyt/smartcity-cctv-demo-models` no es un modelo entrenado por su autor, sino un repositorio agregador que reúne copias sin modificar de tres checkpoints públicos orientados a visión por computador para un caso de uso de ciudad inteligente (CCTV). El repositorio lo mantiene el usuario Huyt y su propósito es facilitar el despliegue de una demo completa desde un único punto de descarga, con sumas de verificación SHA256 que coinciden con las fuentes originales.

El paquete combina un detector de objetos YOLO (`yolo26m.pt`, 44 MB) para localizar personas y vehículos, y dos modelos de re-identificación de vehículos en formato ONNX (`vehicle_reid_siglip2_naflex_512d.onnx`, 378 MB, y `vehicle_vit_clip_reid.onnx`, 345 MB). El repositorio ocupa 0,8 GB en total y usa un esquema de licencias mixto por archivo, no una licencia única.

Su relevancia es práctica: permite montar pipelines de videovigilancia con detección y seguimiento de vehículos sin ensamblar manualmente tres repositorios distintos, aunque la licencia AGPL-3.0 del checkpoint YOLO condiciona su uso en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio agregador: YOLO para deteccion; SigLIP2 y ViT-CLIP para re-identificacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos ONNX y PyTorch en precision original) |
| Idiomas soportados | No disponible (modelos de vision; sin capacidades de texto) |
| Licencia | Mixta por archivo: AGPL-3.0 (`yolo26m.pt`), Apache-2.0 (`vehicle_reid_siglip2_naflex_512d.onnx`), MIT (`vehicle_vit_clip_reid.onnx`) |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: aloja copias literales de tres checkpoints de terceros. `yolo26m.pt` procede de los assets de Ultralytics (release v8.4.0) y actúa como detector de objetos para personas y vehículos. Los dos modelos ONNX realizan re-identificación de vehículos generando embeddings de 512 dimensiones: `vehicle_reid_siglip2_naflex_512d.onnx` se basa en SigLIP2 con variante NaFlex, y `vehicle_vit_clip_reid.onnx` se exporta desde el proyecto CLIP-ReID (ViT + CLIP).

No hay datos sobre número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones propias, porque el autor no entrenó ni modificó los pesos. La única garantía técnica documentada es la integridad: los checksums SHA256 coinciden con las fuentes originales.

## Capacidades

- Detección de objetos en imágenes y fotogramas de vídeo (personas y vehículos) mediante `yolo26m.pt`.
- Re-identificación de vehículos: extracción de embeddings de 512 dimensiones para comparar y recuperar vehículos entre cámaras.
- Dos alternativas de re-identificación comparables (SigLIP2-NaFlex y ViT-CLIP-ReID) para evaluar cuál rinde mejor en el caso de uso.
- Ejecución en formato ONNX, apta para inferencia optimizada con ONNX Runtime.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agentes ni soporte multilingüe.
- No dispone de visión generativa, audio ni modo de razonamiento extendido.

## Casos de uso

- Detección de vehículos y personas en cámaras de tráfico: `yolo26m.pt` localiza y clasifica objetos en cada fotograma, base para conteo y análisis de flujo.
- Seguimiento de vehículos entre cámaras: tras detectar un vehículo con YOLO, se recorta y se pasa por uno de los modelos de re-identificación para obtener un embedding de 512 dimensiones y emparejarlo con detecciones de otras cámaras.
- Búsqueda de vehículos por similitud: indexar los embeddings de re-identificación en una base vectorial para recuperar vehículos parecidos a una consulta dada.
- Control de accesos y aforos: combinar detección de personas con reglas de zona horaria para estimar ocupación en recintos.
- Análisis de infracciones o incidentes: usar las detecciones para filtrar fotogramas relevantes y revisar manualmente solo los eventos candidatos.
- Evaluación comparativa de modelos de re-identificación: el repositorio incluye dos checkpoints para medir cuál ofrece mejor recuperación en el dominio concreto del despliegue.
- Prototipado de demo de ciudad inteligente: descarga única con verificación de integridad para montar el entorno en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia por tamaño de archivo, `yolo26m.pt` (44 MB) cabe holgadamente en cualquier GPU consumer; los ONNX de re-identificación (345-378 MB) requieren más memoria pero siguen siendo manejables en GPU de gama media.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: no confirmada explícitamente, pero los tamaños de los checkpoints son compatibles con GPUs consumer habituales.
- Opciones de despliegue: los modelos ONNX pueden ejecutarse con ONNX Runtime; `yolo26m.pt` con el stack de Ultralytics. No se documentan opciones como vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Huyt/smartcity-cctv-demo-models` (agregador) | Deteccion + re-ID | No disponible | No aplica | Mixta por archivo | Hugging Face |
| `occurra/vehicle_reid_siglip2_naflex_512d` | Re-ID vehiculos | No disponible | No aplica | Apache-2.0 | Hugging Face |
| `occurra/vehicle_vit_clip_reid` | Re-ID vehiculos | No disponible | No aplica | MIT | Hugging Face |
| Ultralytics YOLO (assets v8.4.0) | Deteccion de objetos | No disponible | No aplica | AGPL-3.0 | GitHub |

El repositorio agregador no aporta capacidades nuevas frente a sus fuentes; su valor es la conveniencia de descarga y la verificación de integridad. Los datos de rendimiento de los modelos originales no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo entrenado por el autor; cualquier cita o atribución debe dirigirse a los autores originales.
- Licencia AGPL-3.0 en `yolo26m.pt`: impone obligaciones sobre el software que lo usa, incluido software ofrecido por red. Revisar antes de uso comercial o en producto.
- Los archivos `.pt` son pickles de Python y pueden ejecutar código al cargarse; cargarlos solo tras verificar el checksum SHA256.
- No hay licencia única: cada archivo mantiene la suya (AGPL-3.0, Apache-2.0, MIT), lo que complica la gestión de cumplimiento en un producto.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión/recall de los modelos.
- No hay información sobre rendimiento en condiciones reales de CCTV (iluminación, oclusión, resolución), por lo que el comportamiento en producción es desconocido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validación por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Huyt/smartcity-cctv-demo-models
- Licencias por archivo: https://huggingface.co/Huyt/smartcity-cctv-demo-models#files-and-licences
- Ultralytics assets v8.4.0: https://github.com/ultralytics/assets/releases/tag/v8.4.0
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- `occurra/vehicle_reid_siglip2_naflex_512d`: https://huggingface.co/occurra/vehicle_reid_siglip2_naflex_512d
- `occurra/vehicle_vit_clip_reid`: https://huggingface.co/occurra/vehicle_vit_clip_reid
- Proyecto CLIP-ReID: https://github.com/Syliz517/CLIP-ReID
