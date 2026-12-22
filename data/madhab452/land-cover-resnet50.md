# madhab452/land-cover-resnet50

## Resumen

`madhab452/land-cover-resnet50` es un conjunto de tres modelos ResNet-50 preentrenados en ImageNet y ajustados finamente para clasificación multi-etiqueta de cobertura terrestre sobre BigEarthNet v2.0 (reBEN), con 19 clases y salida sigmoide por clase. Lo desarrolla el autor madhab452 (grupo 24) dentro de un proyecto de reconocimiento de patrones titulado "Land-Cover Recognition When Optical Imagery Is Unavailable".

La particularidad del paquete es que cubre tres modalidades de entrada con el mismo backbone: `optical.pt` (10 bandas de Sentinel-2), `radar.pt` (2 bandas VV/VH de Sentinel-1 en dB) y `fused.pt` (concatenación de óptico y radar, 12 canales). Esto permite evaluar el rendimiento cuando la imagen óptica no está disponible (nubosidad, noche) y cuantificar la ganancia de la fusión multimodal.

Es relevante para desarrolladores e investigadores en teledetección que necesiten una línea base ligera y reproducible para clasificación multi-etiqueta de uso del suelo, con pesos de 0,3 GB en total, licencia MIT y código público asociado. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional, backbone de 50 capas) |
| Parametros totales | No disponible de forma explícita; ResNet-50 estándar con cabeza de 19 salidas (del orden de 23-25 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de secuencia de texto) |
| Tipos de cuantizacion | No disponible; pesos en PyTorch (`optical.pt`, `radar.pt`, `fused.pt`) |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (tres checkpoints: 10, 2 y 12 canales) |

## Arquitectura y entrenamiento

Backbone ResNet-50 con pesos iniciales de ImageNet, adaptado en la primera capa convolucional al número de canales de cada modalidad (10 para Sentinel-2, 2 para Sentinel-1 en dB, 12 para la entrada fusionada óptico+radar). La cabeza produce 19 logits independientes con activación sigmoide y umbral de decisión 0,5, lo que corresponde a un problema multi-etiqueta (una parcela puede tener varias clases de cobertura simultáneamente).

Entrenamiento realizado en Kaggle (run v21, semilla 42), hasta 15 épocas, optimizador AdamW con tasa de aprendizaje 1e-3, sobre una muestra estratificada del 20 % de BigEarthNet v2.0 (96 007 parches) usando la partición geográfica oficial del dataset. El preprocesado es específico por modalidad: las bandas ópticas se dividen entre 10 000 y se recortan a [0, 1]; las bandas radar en dB se recortan a [-50, 10]; después se aplica normalización por banda con media y desviación estándar calculadas sobre los parches de entrenamiento (fichero `band_stats.json` en el repositorio de código). No se documenta uso de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Clasificación multi-etiqueta de cobertura terrestre en 19 clases sobre parches Sentinel-2, Sentinel-1 o ambos.
- Inferencia con entrada solo óptica (10 bandas), solo radar (2 bandas VV/VH) o fusionada (12 canales).
- Funcionamiento en escenarios sin imagen óptica (nubosidad persistente, adquisiciones nocturnas) gracias al modelo radar.
- Salida por clase con umbral configurable (0,5 por defecto), lo que permite ajustar precisión/recall por etiqueta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generalista fuera del dominio de teledetección Sentinel.

## Casos de uso

- Cartografía de cobertura terrestre a escala regional: aplicar `optical.pt` sobre mosaicos Sentinel-2 para generar mapas multi-etiqueta de 19 clases, aprovechando la partición geográfica oficial de BigEarthNet para validar la generalización.
- Monitorización en zonas con nubosidad crónica: usar `radar.pt` sobre Sentinel-1 (VV/VH) para mantener la clasificación cuando no hay óptico disponible, que es precisamente el escenario que motiva el proyecto.
- Fusión multimodal en producción: emplear `fused.pt` (12 canales) cuando ambas fuentes estén disponibles, para mejorar la separación de clases confundibles respecto a cada modalidad por separado.
- Línea base para investigación: comparar arquitecturas más pesadas (ViT, Swin, modelos fundacionales de teledetección) contra este ResNet-50 con el mismo split y protocolo de evaluación.
- Detección de cambios entre fechas: clasificar parches de dos adquisiciones y comparar las etiquetas activas para señalar transiciones de cobertura (por ejemplo, agrícola a urbano).
- Docencia y prototipado: el tamaño reducido (0,3 GB en total) y la licencia MIT permiten usarlo en aulas y cuadernos de Kaggle sin restricciones de uso comercial.
- Filtrado previo en pipelines de datos: etiquetar automáticamente grandes volúmenes de parches Sentinel para priorizar qué escenas requieren inspección humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las métricas están en el repositorio de código (`artifacts/v21/`), pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en FP32 para un lote pequeño (backbone ResNet-50 con 12 canales de entrada y entrada típica de 120x120 parches de BigEarthNet); no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 quedan muy sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt`); exportación a ONNX o TorchScript sería necesaria para servir con Triton o similar, no documentada por el autor. No hay GGUF ni soporte de llama.cpp/Ollama/vLLM, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; para ResNet-50 a 120x120 en GPU consumer se espera del orden de milisegundos por parche, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| madhab452/land-cover-resnet50 | ResNet-50 (~23-25 M) | Parches Sentinel-1/2 (2, 10 o 12 canales) | No publicado en la ficha | MIT | Hugging Face (0 descargas) |
| ResNet-50 ImageNet estándar | ~25 M | RGB 3 canales | No aplica a 19 clases | BSD/Apache según implementación | Amplia |
| Modelos BigEarthNet v2.0 (reBEN) de referencia | No disponible | Sentinel-1/2 | No disponible en esta búsqueda | CDLA-Permissive-1.0 (dataset) | Publicaciones de Clasen et al., 2025 |
| Modelos fundacionales de teledetección (p. ej. SSL4EO, SatMAE) | No disponible | Multiespectral | No disponible en esta búsqueda | Variable | Repositorios públicos |

No se dispone de comparativas cuantitativas publicadas en la información proporcionada; la comparación con alternativas queda limitada a características estructurales.

## Limitaciones y advertencias

- Entrenado sobre solo el 20 % de BigEarthNet v2.0 (96 007 parches), por lo que el rendimiento puede ser inferior al de modelos entrenados con el dataset completo.
- No se publican métricas en la model card; las cifras están en el repositorio de código y deben verificarse antes de usar en producción.
- Modelo de dominio estrecho: solo cubre las 19 clases de BigEarthNet v2.0 y parches Sentinel-1/2; no generaliza a otras resoluciones, sensores o taxonomías sin reentrenamiento.
- El preprocesado (escalado, recorte y normalización por banda con `band_stats.json`) es obligatorio y específico; usarlo con otras estadísticas degrada la salida.
- El umbral 0,5 es fijo por defecto; en clases desbalanceadas puede requerir calibración por etiqueta.
- Licencia MIT en los pesos, pero el dataset BigEarthNet v2.0 tiene su propia licencia CDLA-Permissive-1.0 que debe respetarse.
- Los pesos se declaran "for research and teaching"; no hay validación externa ni soporte del autor documentado.
- Riesgo de sesgo geográfico y temporal heredado de la partición oficial de BigEarthNet (predominantemente europea).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madhab452/land-cover-resnet50
- Código, notebook y resultados: https://github.com/madhab452/land-cover-recognition
- DOI del proyecto: https://doi.org/10.5281/zenodo.25492135
- Dataset BigEarthNet v2.0 (reBEN): https://huggingface.co/datasets/hackelle/BigEarthNetV2-LMDB
- Referencia del dataset: Clasen et al., 2025, reBEN (BigEarthNet v2.0), licencia CDLA-Permissive-1.0
