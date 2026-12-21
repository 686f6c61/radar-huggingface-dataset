# kefallrain/booru-consensus-bundles

## Resumen

`booru-consensus-bundles` es un repositorio de paquetes de calibración ("calibration bundles") para el motor de etiquetado de imágenes anime [`booru-consensus`](https://github.com/lepetitprince716-prog/booru-consensus), publicado por el usuario kefallrain en Hugging Face. No contiene pesos de red neuronal ni imágenes: cada bundle incluye parámetros de calibración por modelo, una red de consenso entre modelos (`CrossModelConsensusNet`) ya ajustada, perfiles de umbral de decisión y la ontología de Danbooru 2026, todo en formato compacto (30-36 MB por bundle).

El problema que resuelve es la agregación y calibración de múltiples taggers ONNX de estilo Danbooru (como los de SmilingWolf o deepghs). Cada tagger individual produce logits con sesgos y errores propios; estos bundles aprenden a combinarlos mediante consenso bayesiano jerárquico, mejorando de forma notable el F1, el mAP y la calibración de probabilidades frente a usar un solo modelo.

Es relevante porque el etiquetado automático de ilustraciones anime es una tarea habitual en pipelines de entrenamiento de modelos generativos, búsqueda por etiquetas y moderación, y el enfoque de consenso multi-modelo con calibración publicada supera al baseline WD14 SwinV2 v3 en todas las métricas reportadas, manteniendo un coste de almacenamiento mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble/calibración sobre taggers ONNX (SwinV2, EVA02, ViT-Large, ConvNeXt, CaFormer, CL, etc.); red de fusión `CrossModelConsensusNet` |
| Parametros totales | no disponible (los pesos upstream no están en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (tarea de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (los modelos upstream ofrecen variantes fp32/fp16/int8 según el tagger) |
| Idiomas soportados | no disponible (vocabulario de etiquetas Danbooru en inglés) |
| Licencia | Apache-2.0 (para los bundles; los modelos upstream tienen licencias propias: Apache-2.0, GPL-3.0 y Meta DINOv3 License) |
| Formato de pesos | ONNX (modelos upstream), NPZ y JSON (parámetros de calibración, ontología y manifest) |

Bundles disponibles:

| Bundle | Modelos | Tamano | Vocabulario union | Uso recomendado |
|---|---:|---:|---:|---|
| `v2_balanced6` | 6 | 31 MB | 104.735 | Mejor equilibrio precisión/velocidad (por defecto) |
| `v2_full13` | 13 | 36 MB | 114.447 | Máxima cobertura y recall en GPU |
| `v2_fast4` | 4 | 30 MB | 101.725 | CPU o poca VRAM (sin backbone de 1008 px) |
| `ontology/` | n/a | 4 MB | n/a | Ontología Danbooru 2026 y co-ocurrencias standalone |

## Arquitectura y entrenamiento

Cada bundle es autocontenido y agrupa varios componentes: parámetros de calibración logit por modelo upstream, una red de consenso entre modelos (`CrossModelConsensusNet`) con pesos de fusión jerárquica ya ajustados, tres perfiles de umbral de decisión (`balanced_f1`, `high_precision_lora`, `high_recall_search`), parámetros bayesianos de observación parcial para el clasificador de rating (`RatingStacker`) y un grafo de implicaciones/exclusiones de la ontología Danbooru 2026 embebido en `ontology.npz`. La integridad se verifica al cargar mediante un manifest SHA-256 (`manifest.json`).

Los bundles se ajustaron exclusivamente sobre ilustraciones anime SFW (categorías `general` y `sensitive`), aunque se conserva soporte de rating de 4 clases mediante backoff bayesiano condicional. La evaluación bloqueada se realizó sobre 3.225 imágenes SFW no vistas de 1.094 clústeres de artistas sin solapamiento con los datos de calibración. No se publican detalles sobre el número de imágenes de calibración ni el procedimiento de optimización exacto.

## Capacidades

- Etiquetado multi-etiqueta de ilustraciones anime con vocabulario Danbooru (más de 100.000 etiquetas por vocabulario unión).
- Clasificación de rating en 4 clases con backoff bayesiano condicional, incluso entrenando solo con datos SFW.
- Consenso entre hasta 13 taggers ONNX heterogéneos (SwinV2, EVA02, ViT-Large, ConvNeXt, CaFormer, CL tagger, taggers de PixAI, etc.).
- Calibración de probabilidades: Brier y ECE muy reducidos frente al baseline, útil para umbrales de confianza en producción.
- Tres perfiles de decisión seleccionables: `balanced_f1` (equilibrio), `high_precision_lora` (alta precisión, orientado a etiquetado de LoRA/datasets) y `high_recall_search` (alto recall, orientado a búsqueda).
- Aplicación de la ontología Danbooru 2026 (implicaciones y exclusiones de etiquetas) para post-procesado coherente del conjunto de etiquetas.
- Verificación de integridad de los bundles mediante manifest SHA-256.

## Casos de uso

- Etiquetado masivo de datasets para entrenar LoRA: el perfil `high_precision_lora` alcanza un 80,37 % de precisión en el split de desarrollo, ideal para generar captions fiables de imágenes de entrenamiento con mínimo ruido.
- Indexación y búsqueda por etiquetas en grandes colecciones de ilustraciones: el perfil `high_recall_search` maximiza el recall, y la ontología embebida evita etiquetas redundantes o contradictorias.
- Moderación y filtrado SFW: el `RatingStacker` bayesiano clasifica el rating de la imagen y los bundles están calibrados solo con datos SFW, adecuados para pipelines que deben excluir contenido explícito.
- Etiquetado en CPU o hardware modesto: el bundle `v2_fast4` (30 MB, sin backbone de 1008 px) permite ejecutar el sistema sin GPU dedicada.
- Etiquetado de personajes: el Character F1 de 0,9592 (unión) del bundle `v2_balanced6` lo hace muy adecuado para organizar colecciones por personaje.
- Detección de artistas o metadatos: la evaluación por clústeres de artistas sugiere utilidad para atribución aproximada y análisis de estilo por autor.
- Enriquecimiento de metadatos en galerías o bots de Discord/booru locales, integrando el CLI `anime_tagger tag` en scripts existentes.

## Benchmarks y rendimiento

Evaluación bloqueada sobre 3.225 imágenes SFW no vistas de 1.094 clústeres de artistas (sin solapamiento con la calibración):

| Bundle | Modelos | Union F1 | Core F1 (8.106) | Union mAP | Core mAP | Union Char F1 | Core Char F1 | Rating Macro F1 | Rating Brier ↓ | Rating ECE ↓ | SCR % ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WD14 SwinV2 v3 (baseline) | 1 | 0,6413 | 0,6549 | 0,3201 | 0,4588 | 0,5145 | 0,8767 | 0,8090 | 0,2632 | 0,0326 | 34,88 % |
| `v2_balanced6` | 6 | 0,7365 | 0,7424 | 0,6929 | 0,6729 | 0,9592 | 0,9621 | 0,9344 | 0,0810 | 0,0060 | 4,68 % |
| `v2_full13` | 13 | 0,7368 | 0,7431 | 0,6958 | 0,6816 | 0,9603 | 0,9635 | 0,9377 | 0,0815 | 0,0121 | 4,59 % |

Adicionalmente, en el split de desarrollo de 1.200 imágenes con artistas no vistos, `v2_fast4` alcanza 0,6938 de Union F1, 0,9398 de Character F1, 80,37 % de precisión bajo `high_precision_lora` y 7,92 % de SCR.

## Requisitos de hardware

- El repositorio en sí ocupa solo 0,1 GB; cada bundle pesa 30-36 MB y la ontología 4 MB.
- Los pesos upstream de los taggers ONNX deben descargarse y cachearse aparte desde Hugging Face; su VRAM depende del tagger concreto (no disponible en la ficha). Como referencia general, taggers tipo ViT-Large o EVA02-Large a 448 px suelen requerir del orden de unos pocos GB de VRAM, mientras que variantes fp16/int8 reducen el consumo.
- El bundle `v2_fast4` está pensado para inferencia en CPU o GPUs de bajo consumo, al prescindir del backbone de 1008 px.
- Los bundles `v2_full13` y, en menor medida, `v2_balanced6` se recomiendan para GPU, especialmente `v2_full13` para máxima cobertura.
- Despliegue mediante la librería `booru-consensus` y su CLI (`python -m anime_tagger tag`); no se mencionan integraciones con vLLM, Ollama o TGI (no aplicables, al no ser un modelo de lenguaje).
- Latencia y throughput exactos: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos/tamano | Union F1 | Rating Macro F1 | Licencia |
|---|---|---|---:|---:|---|
| `booru-consensus-bundles` (`v2_balanced6`) | Ensemble calibrado de 6 taggers | 31 MB (bundles) + pesos upstream | 0,7365 | 0,9344 | Apache-2.0 (bundles) |
| `booru-consensus-bundles` (`v2_full13`) | Ensemble calibrado de 13 taggers | 36 MB (bundles) + pesos upstream | 0,7368 | 0,9377 | Apache-2.0 (bundles) |
| WD14 SwinV2 v3 (`SmilingWolf/wd-swinv2-tagger-v3`) | Tagger individual | 1 modelo ONNX | 0,6413 | 0,8090 | Apache-2.0 |

El enfoque de consenso calibrado supera al tagger individual en todas las métricas reportadas (F1, mAP, Character F1, rating y calibración), a cambio de requerir ejecutar varios modelos upstream simultáneamente, lo que aumenta el coste computacional y la complejidad de despliegue.

## Limitaciones y advertencias

- Los bundles están calibrados exclusivamente con imágenes SFW (`general` y `sensitive`); su rendimiento sobre contenido explícito no está garantizado, aunque se mantiene soporte de 4 clases de rating vía backoff bayesiano.
- Para usar un bundle es obligatorio descargar los modelos upstream desde Hugging Face bajo sus licencias originales: dos de ellos son GPL-3.0 (`animetimm/caformer_b36.dbv4-full` y `animetimm/eva02_large_patch14_448.dbv4-full`) y otro usa la Meta DINOv3 License (`realphongha/danbooru-tag-query`). Si tu bundle los incluye, estas licencias pueden imponer restricciones adicionales al uso comercial o a la redistribución, pese a que los propios bundles son Apache-2.0.
- El vocabulario de etiquetas es el de Danbooru 2026 (en inglés); no hay soporte de idiomas de usuario.
- La evaluación se limita a imágenes SFW y a artistas sin solapamiento con la calibración; el rendimiento en dominios fuera de distribución (estilos muy novedosos, fotos reales, arte no anime) no está documentado.
- Riesgo de falsas etiquetas en imágenes ambiguas o de baja calidad: los perfiles `high_precision_lora` mitigan esto a costa de recall, pero no lo eliminan.
- La calibración reportada (ECE 0,0060-0,0121) corresponde al conjunto de evaluación bloqueado; la calibración real en producción puede degradarse con distribuciones distintas.
- El repositorio es muy reciente (creado en diciembre de 2026) con 0 descargas y 0 likes registrados: no existe historial comunitario que valide los resultados publicados.
- La integridad depende del manifest SHA-256; cualquier modificación manual de los bundles invalidará la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/booru-consensus-bundles
- Repositorio del motor booru-consensus: https://github.com/lepetitprince716-prog/booru-consensus
- Modelos upstream citados (ejemplos): https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3, https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3, https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3, https://huggingface.co/SmilingWolf/wd-convnext-tagger-v3, https://huggingface.co/animetimm/caformer_b36.dbv4-full, https://huggingface.co/animetimm/eva02_large_patch14_448.dbv4-full, https://huggingface.co/deepghs/pixai-tagger-v0.9-onnx, https://huggingface.co/cella110n/cl_tagger, https://huggingface.co/realphongha/danbooru-tag-query
