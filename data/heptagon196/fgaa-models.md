# heptagon196/fgaa-models

## Resumen

`heptagon196/fgaa-models` es el repositorio oficial de modelos ONNX de visión por computador del proyecto FGA-Advanced (FGAA), desarrollado por el usuario Heptagon196. Agrupa una familia de extractores de características de imagen diseñados para extracción de embeddings con aprendizaje métrico (ArcFace/SupCon), orientados a la identificación de iconos visuales de Fate/Grand Order (FGO) en Windows x64 y Android `arm64-v8a` con inferencia exclusiva en CPU.

La versión recomendada es `v3.0.0` (`fgaa-icon-embed-shvit-s1-v3.0.onnx`), un modelo de 7,35 MiB en FP32 ONNX (opset 17) basado en una variante truncada de SHViT-S1 con pooling de visibilidad dual y una cabeza auxiliar de detección de insignia de apoyo. Genera un embedding L2-normalizado de 128 dimensiones y una probabilidad auxiliar por imagen a partir de entradas de 128x128 píxeles. El repositorio conserva además versiones archivadas basadas en MobileNetV3-Small y MobileNetV4-Conv-Small.

Su relevancia radica en ser un pipeline de extremo a extremo muy ligero (milisegundos por lote en CPU ARM de gama alta) con reconocimiento de entidades nuevas sin reentrenamiento, mediante índices vectoriales actualizados de forma automática cada 6 horas a partir de datos de la comunidad. El repositorio solo distribuye pesos y documentación, sin incluir material gráfico del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SHViT-S1 truncada (`shvit_s1_s32`: convoluciones progresivas en capas superficiales + 4 capas de atención global de una sola cabeza, con reparameterize aplicado en exportación; Conv=48, Softmax=4) + pooling `vis_pool_dual` + cabeza auxiliar `spatial16_ds` |
| Parámetros totales | No disponible como cifra global; la cabeza auxiliar `spatial16_ds` tiene 4.873 parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija 128x128, batch dinámico N) |
| Tipos de cuantización | No disponible (pesos publicados en FP32 ONNX, opset 17; los índices vectoriales del ecosistema usan FP16) |
| Idiomas soportados | zh (etiqueta de idioma del repositorio); funcionamiento independiente del idioma, opera sobre imágenes |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

El modelo `v3.0.0` parte de una SHViT-S1 (CVPR 2024) en versión truncada y fusionada (`shvit_s1_s32`), con convoluciones progresivas en las capas iniciales, cuatro bloques de atención global de una cabeza y fusión multi-rama mediante `reparameterize` antes de la exportación. Sobre el extractor se aplica `vis_pool_dual`, un pooling de doble zancada con ponderación por visibilidad que fusiona los mapas `s16` y `s32` para producir un vector de 128 dimensiones normalizado en L2. En paralelo, una cabeza auxiliar compacta (`spatial16_ds`, 4.873 parámetros, con gradiente desacoplado) predice la probabilidad de que la tarjeta muestre la insignia de apoyo (`+助战` / `+SUPPORT`).

El entrenamiento se realizó con 10.652 iconos oficiales de los catálogos de Atlas Academy y Chaldea, complementados con un simulador de interfaz de FGO multirregional para generar variantes realistas, sin datos de dispositivos reales, vídeo ni fugas de evaluación. La receta combina ArcFace con subcentros jerárquicos, SupCon, separación por fronteras de entidades homónimas, refuerzo positivo de estados degradados por visibilidad y repulsión OOD bilateral (la documentación reporta `cos(BLK, WHT) = 0.0786`). El modelo no requiere reentrenamiento para incorporar nuevos personajes o tarjetas: basta con construir nuevos índices vectoriales FP16 a partir de los datos actualizados.

## Capacidades

- Extracción de características de imagen: embedding de 128 dimensiones L2-normalizado (`embedding`, forma `[N, 128]`) para búsqueda y recuperación por similitud coseno.
- Detección auxiliar de insignia de apoyo: salida `is_support_prob` en [0, 1] por imagen, con detección entre servidores de los textos `+助战`, `+SUPPORT`, `+助戰` y `+서포트`.
- Reconocimiento de múltiples vistas de una misma entidad mediante índices por partición con recortes normalizados (5 particiones, 17.698 vectores en la distribución `avatar-vision-v3`).
- Distinción de entidades homónimas con múltiples formas (por ejemplo, variantes de un mismo personaje).
- Tolerancia a oclusión y estados degradados: resiste franjas de Buff/Debuff, tarjetas oscurecidas, marcas de prohibición, cadenas, avisos de aturdimiento y transiciones en negro.
- Rechazo OOD: filtra iconos de experiencia, Fou, huecos vacíos, tarjetas de instrucción y fotogramas de transición.
- Capacidad multilingüe: está restringida a la detección de insignias en cuatro escrituras de la palabra "apoyo"; no procesa lenguaje natural.
- Sin soporte de tool calling, agentes, razonamiento textual, visión generalista ni generación de texto.

## Casos de uso

- Automatización de la pantalla de apoyo y de los tres huecos de tarjetas de equipamiento: el modelo procesa recortes con la vista `ce_strip` del índice y recupera la tarjeta correspondiente por similitud coseno, lo que permite automatizar la selección de apoyo sin OCR.
- Rejillas de personajes y tarjetas en la interfaz: el embedding de 128 dimensiones y el filtro OOD permiten clasificar por lotes una rejilla de iconos y descartar iconos de experiencia, huecos o tarjetas de instrucción, con un coste de 7,43 ms para lote de 5 en CPU ARM de gama alta.
- Selección de cartas en combate: la vista `servant_command` cubre tarjetas grandes y el abanico de cinco tarjetas pequeñas; se usa para deducir qué personaje controlará cada carta y detectar insignias de apoyo mientras las tarjetas están oscurecidas o marcadas.
- Reconocimiento de las tres imágenes grandes de personaje en el pie de la pantalla de habilidades: los recortes `servant_status` (`full` y `upper`) mantienen la identificación con varias filas de Buff/Debuff superpuestas.
- Detección de asistencia en pantallas multirregión: la salida `is_support_prob` tiene un AUROC de 0,99992 sobre 125 tarjetas grandes de vídeo de servidores cruzados, lo que la hace adecuada para marcar la unidad de apoyo en partidas de distintos servidores.
- Indización y búsqueda visual sin reentrenamiento: los nuevos personajes o tarjetas se añaden generando embeddings con el modelo y actualizando un índice FP16; el proyecto publica incrementales cada 6 horas.
- Integración embebida en Android y Windows: al ser un ONNX de 7,35 MiB ejecutable en CPU, se adecúa para aplicaciones de escritorio y móvil sin GPU ni dependencias pesadas mediante ONNX Runtime.
- Identificación de entidades homónimas: los subcentros ArcFace permiten distinguir formas de un mismo personaje (por ejemplo, versiones individuales frente a de área) dentro de las particiones de personajes y tarjetas.

## Benchmarks y rendimiento

Resultados publicados en la documentación del repositorio para `v3.0.0` (FP32) frente a la versión anterior `v2.1-prod-v2`:

| Evaluación | v2.1-prod-v2 | v3.0.0 (FP32) |
|---|---|---|
| Latencia Snapdragon 8 Gen 3 ARM64 CPU, ORT 1.29.0 4 hilos, b1/b5/b25 | 2,14 / 7,97 / 38,01 ms | 1,94 / 7,43 / 41,75 ms |
| Personajes de apoyo / tarjetas de equipamiento en dispositivo real (EF, suite offline principal) | 72/74 · 136/139 | 73/74 (98,65 %) · 138/139 (99,28 %) |
| 41 tarjetas de equipamiento destacadas / 158 en reserva / 64 personajes en reserva | 164 · 632 · 522 | 164/164 · 632/632 · 522/522 (100 %) |
| 125 tarjetas grandes de vídeo entre servidores (3 vistas + `entityId` único) | 455/504 (0 errores) | 476/504 (94,4 %, 0 errores) |
| 125 tarjetas grandes entre servidores, AUROC de `+SUPPORT` | 0,8923 | 0,99992 (servidor japonés 1,00000, taiwanés 1,00000) |
| 125 vídeos entre servidores, abanico de 5 tarjetas (5 vistas + recorte ampliado, E2E) | 83/180 (3 errores) | 145/180 (80,6 %, 21/36 manos completas, 0 errores) |
| Falsos positivos OOD puros (servant/CE/status/aux, total 298) | 4 / 117 / 22 / 1 | 0 / 1 / 13 / 0 |
| 913 capturas nuevas de dispositivo real en servidor chino (apoyo de personaje / equipamiento estable / abanico de 5 / tarjeta grande global) | 88/90 · 141/142 · 5/25 (0/5 completas) · 97,8 % | 90/90 (100 %) · 142/142 (100 %) · 25/25 (5/5 completas, 0 errores) · 99,63 % |

No se han publicado resultados de benchmarks estándar de visión como ImageNet, MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings de dominio específico.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el repositorio se diseñó para Windows x64 y Android `arm64-v8a` sin GPU.
- Pesos en FP32 de 7,35 MiB (7.709.457 bytes); la memoria de trabajo para el lote b25 es del orden de decenas de megabytes, aunque la documentación no desglosa el pico de memoria.
- GPU recomendadas: no disponible; no se publican pruebas en GPU. Al ser un ONNX estándar, podría ejecutarse en cualquier GPU compatible con ONNX Runtime, pero no hay datos de rendimiento.
- Latencia medida: 1,94 ms (lote 1), 7,43 ms (lote 5) y 41,75 ms (lote 25) en Snapdragon 8 Gen 3 con ONNX Runtime 1.29.0, 4 hilos.
- Despliegue: ONNX Runtime (versión de referencia 1.29.0); el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Entrada: tensor `input` float32 `[N, 3, 128, 128]`, con composición de alfa sobre negro, redimensionado bicúbico directo a 128x128, normalización a [0, 1] y estándar ImageNet (media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225]).

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FGAA v3.0.0 | SHViT-S1 truncada + pooling dual | 128x128 | Embedding 128D + probabilidad de apoyo | 7,35 MiB (FP32) | Apache-2.0 | Hugging Face |
| FGAA v2.2-exp6b | MobileNetV4-Conv-Small + pooling dual | 160x160 | Embedding + probabilidad de apoyo (doble salida) | 5,36 MiB | Apache-2.0 | Hugging Face (archivo) |
| FGAA v2.1.0 | MobileNetV3-Small + BNNeck + `spatial8` | 128x128 | Embedding + probabilidad de apoyo | 6,36 MiB | Apache-2.0 | Hugging Face (archivo) |
| FGAA v2.0.0 / v1.0.0 | MobileNetV3-Small + BNNeck | 128x128 | Embedding (salida única) | 6,32 MiB | Apache-2.0 | Hugging Face (archivo) |

No se dispone de comparación con otros modelos de recuperación de iconos o con backbones de embeddings visuales generalistas en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para iconos y tarjetas de FGO; fuera de ese dominio sus embeddings y la salida de probabilidad no son fiables.
- Riesgo de alucinación: la búsqueda vectorial siempre devuelve vecinos cercanos; sin umbrales de similitud ni filtros OOD en el índice, puede confundir entidades parecidas o iconos desconocidos. La documentación reporta 13 falsos positivos OOD en la categoría de estado en 298 casos totales.
- Requiere el índice vectorial correspondiente (`avatar-vision-v3`, 17.698 vectores, 5 particiones) para el reconocimiento efectivo; los pesos solos no identifican entidades.
- Incompatibilidad de versión: `v2.2-exp6b` usa 160x160 y no se puede insertar directamente en el pipeline de 128 píxeles; `v2.0.0` y `v1.0.0` tienen salida única y esquema v2.
- El modelo no procesa lenguaje natural ni texto general; las únicas etiquetas legibles son las insignias de apoyo en cuatro idiomas.
- Restricciones de licencia: Apache-2.0, con declaración explícita de que el repositorio no distribuye arte gráfico ni datos del juego; los derechos de las imágenes de origen pertenecen a sus respectivos titulares y son una responsabilidad independiente de quien use el modelo.
- La documentación advierte de que las cifras de precisión provienen de evaluación offline en CPU y pruebas ciegas con capturas reales, pero la validación de extremo a extremo en APK Android se remite a la documentación del repositorio principal.
- Estado del repositorio: 0 descargas y 0 likes, con creación el 24 de diciembre de 2026 y última actualización el 26 de diciembre de 2026; el tamaño reportado del repositorio es 0,0 GB, incoherente con el tamaño de los pesos descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heptagon196/fgaa-models
- Repositorio principal del proyecto: https://github.com/Heptagon196/FGAA
- Repositorio de datos e índices vectoriales: https://github.com/Heptagon196/FGAA-vision-data
- Origen de datos de juego: https://github.com/chaldea-center/chaldea-data
- Atlas Academy: https://atlasacademy.io/
- Paper de SHViT (CVPR 2024): no disponible en la información proporcionada
