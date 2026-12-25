# Aciv/UI-Detector

## Resumen

UI Detector es un modelo de deteccion de objetos especializado en identificar bloques y regiones en capturas de pantalla de paginas web. Lo desarrolla el usuario Aciv y se distribuye bajo licencia MIT en Hugging Face. El modelo devuelve cajas delimitadoras en las coordenadas originales de la imagen y conserva detecciones anidadas, como tarjetas dentro de una rejilla de productos, algo que los detectores genericos suelen perder.

Tecnicamente es una variante de RF-DETR con un backbone DINOv2-S con atencion por ventanas y un decoder RF-DETR, con aproximadamente 30,9 millones de parametros. La contribucion principal es Rescore-DETR, que anade una cabeza de puntuacion que refina las confidencias usando la geometria de las cajas cercanas y los cambios en las predicciones a lo largo de las capas del decoder. El paquete incluye dos checkpoints: `rescore-detr.pt` (recomendado, con cabeza Rescore activada) y `rf-detr.pt` (linea base sin ella, para comparacion).

Es relevante para tareas de analisis de interfaz, extraccion de estructura de paginas, automatizacion de pruebas visuales y pipelines de scraping donde se necesita segmentar capturas web en bloques semanticos (`block`, `region`) con detecciones jerarquicas fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-S con atencion por ventanas + decoder RF-DETR (Rescore-DETR en el checkpoint recomendado) |
| Parametros totales | ~30,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las clases son `block` y `region`) |
| Licencia | MIT (el codigo modificado de RF-DETR se distribuye bajo Apache 2.0) |
| Formato de pesos | `.pt` (PyTorch) en formato `ui_detector_v1` |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR y sustituye el backbone por un DINOv2-S con atencion por ventanas. El decoder emite hasta 512 queries sobre 13 grupos y clasifica cada deteccion en una de dos clases: `block` o `region`. La entrada se procesa a resolucion nativa de la captura, con anchos fijos por tramos (`≤390` → 390 px, `≤960` → 556 px, `>960` → 720 px) y altura rellenada hasta la rejilla de parches (12/16 para Rescore-DETR, 16/16 para RF-DETR).

La innovacion tecnica es Rescore-DETR: una cabeza adicional de puntuacion que, a partir de la geometria de las cajas vecinas y de la evolucion de las predicciones entre capas del decoder, recalibra las confidencias. Esto favorece la deteccion de elementos anidados (por ejemplo, una tarjeta dentro de una rejilla de producto) sin eliminarlos por solapamiento. No se dispone de informacion publicada sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de objetos de interfaz en capturas de pantalla web, con dos clases: `block` y `region`.
- Retorno de cajas delimitadoras en coordenadas de la imagen original (`boxes_xyxy`), puntuaciones (`scores`) y etiquetas (`labels`).
- Conserva detecciones anidadas (tarjetas dentro de rejillas, subbloques dentro de regiones).
- Inferencia desde checkpoint local con `Predictor.from_checkpoint` o directamente desde el Hub con `Predictor.from_hub`.
- Interfaz de linea de comandos (`ui-detector`) con inferencia por lotes y umbral de puntuacion configurable.
- Dispositivo configurable (`device="auto"`).

## Casos de uso

- Extraccion de estructura de pagina para scraping: segmentar capturas de paginas web en bloques y regiones para localizar listados, cabeceras, pies y rejillas de producto antes de aplicar OCR o extraccion de datos.
- Analisis de rejillas de producto en comercio electronico: el modelo preserva tarjetas anidadas dentro de la rejilla, lo que permite contar productos y extraer sus bloques individuales en capturas tipo Taobao (el ejemplo de la model card).
- Automatizacion de pruebas visuales de interfaz: detectar regiones y bloques en capturas de regresion para comprobar que la estructura visual no se ha roto entre versiones.
- Generacion de anotaciones preliminares para datasets de layout web: usar las detecciones como propuesta inicial que un revisor humano valida, acelerando el etiquetado de bloques y regiones.
- Clasificacion y priorizacion de elementos en pipelines de QA de accesibilidad: localizar bloques interactivos y regiones principales para dirigir revisiones de contraste, tamano de fuente o foco.
- Analisis de capturas de paginas con diferentes anchos de pantalla: las escalas fijas de ancho (390, 556 y 720 px) permiten procesar capturas de movil, tableta y escritorio sin reescalar manualmente.
- Segmentacion de documentos web para archivado o indexacion: regiones y bloques detectados sirven como base para dividir capturas largas en fragmentos con sentido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~30,9 millones de parametros y pesos en precision completa el modelo ronda los 120 MB, por lo que cabe con holgura en GPU de consumo.
- GPU recomendadas: no indicadas por el autor; con un modelo de este tamano y entradas de hasta 720 px de ancho, cualquier GPU moderna con 4-8 GB de VRAM es suficiente.
- GPU de consumo: cabe en GPU de consumo actuales (RTX 3060, RTX 4070, RTX 4090, entre otras), siempre que haya al menos unos pocos GB de VRAM libres.
- Opciones de despliegue: el autor distribuye un paquete de inferencia en PyTorch (`detector.Predictor` y CLI `ui-detector`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de vision como este.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han incluido modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparacion |
|---|---|---|---|---|---|
| UI Detector (Rescore-DETR) | ~30,9 M | no aplica | MIT (codigo RF-DETR bajo Apache 2.0) | Hugging Face + GitHub | Modelo de referencia |
| RF-DETR (linea base incluida como `rf-detr.pt`) | ~30,9 M | no aplica | Apache 2.0 (upstream) | Incluido en el repo | Misma arquitectura sin cabeza Rescore; pensado para comparacion |
| Otros detectores de UI | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado unicamente en capturas de pantalla web; no se ha validado para interfaces de aplicaciones nativas, video ni imagenes fuera del dominio web.
- Solo detecta dos clases (`block` y `region`); no identifica tipos de elemento mas finos como botones, formularios o enlaces.
- Sin informacion publicada sobre sesgos: al entrenarse presumiblemente con capturas web, puede verse afectado por sesgos de idioma o de estilo de interfaz no documentados.
- Riesgo de alucinacion (falsos positivos o cajas mal delimitadas): el umbral de puntuacion (`score_threshold`) es un parametro critico y el modelo no se ha evaluado publicamente con metricas como mAP, por lo que la calidad no se puede verificar a partir de la informacion disponible.
- Licencia MIT para el modelo y el paquete, pero el codigo modificado de RF-DETR incluido se rige por Apache 2.0; conviene revisar ambas condiciones antes de uso comercial en produccion.
- No se especifican cuantizaciones ni formatos alternativos tipo ONNX; el uso en produccion requiere el paquete Python del repositorio o PyTorch.
- El modelo es reciente (publicado el 25-12-2026) y sin descargas ni likes en el Hub, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Aciv/UI-Detector
- Repositorio del proyecto: https://github.com/Aciv/UI-Detector
- Ejemplos: https://github.com/Aciv/UI-Detector/tree/main/example
- Licencia MIT: https://github.com/Aciv/UI-Detector/blob/main/LICENSE
- Licencia RF-DETR (Apache 2.0): https://github.com/Aciv/UI-Detector/blob/main/detector/vendor/LICENSE.rfdetr
- Fuentes upstream: https://github.com/Aciv/UI-Detector/blob/main/detector/vendor/sources.json
