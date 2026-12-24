# kefallrain/booru-consensus-bundles

## Resumen

`booru-consensus-bundles` es un repositorio de datos de calibración del motor de etiquetado de imágenes anime `booru-consensus`, desarrollado por el usuario kefallrain. No contiene pesos de red neuronal propios: agrupa parámetros de calibración por modelo, pesos de fusión entre modelos (`CrossModelConsensusNet`), perfiles de umbral de decisión, parámetros de un `RatingStacker` bayesiano y un grafo de ontología Danbooru 2026. Resuelve el problema de combinar varios taggers públicos (WD14, PixAI, AnimeTimm, Haruka, Kagami y otros) en una única predicción multi-etiqueta coherente y calibrada.

El repositorio se publica el 20 de diciembre de 2026 y su actualización más reciente es del 24 de diciembre de 2026. Su relevancia inmediata está en que ofrece una alternativa reproducible para reducir etiquetas contradictorias en pipelines de etiquetado de anime: frente a un 34,88 % de etiquetas contradictorias con el baseline WD14 SwinV2 v3, el bundle de 6 modelos baja al 4,68 % y sube el F1 de 0,6549 a 0,7424.

Los bundles ocupan entre 30 y 36 MB cada uno y se distribuyen bajo licencia Apache 2.0, aunque los modelos ONNX upstream que requieren conservan sus licencias originales (Apache 2.0, GPL 3.0 y Meta DINOv3 License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; conjunto de parámetros de calibración, red de fusión `CrossModelConsensusNet`, `RatingStacker` bayesiano y grafo de ontología para un ensemble de taggers ONNX |
| Parametros totales | No disponible (no se publican pesos de red propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada determinada por cada backbone upstream, incluidos backbones de 1008 px) |
| Tipos de cuantizacion | No disponible en el repositorio; depende de los ONNX upstream (algunos se ofrecen en fp32, fp16 e int8, como `Mexes/pixai-tagger-v1.0-onnx-fp32-fp16-int8`) |
| Idiomas soportados | No disponible (etiquetas Danbooru en inglés) |
| Licencia | Apache 2.0 para los datos del repositorio; los modelos upstream tienen licencias propias Apache 2.0, GPL 3.0 y Meta DINOv3 License |
| Formato de pesos | Datos de calibración y `manifest.json` con SHA-256; grafo de ontología e implicaciones en NPZ (`ontology.npz`); requisito de modelos ONNX upstream externos |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo, sino que calibra y fusiona taggers públicos de imágenes anime. Cada bundle contiene parámetros de calibración de logits por modelo, pesos de fusión jerárquica junto a la red `CrossModelConsensusNet`, tres perfiles de umbral de decisión (`balanced_f1`, `high_precision_lora`, `high_recall_search`), parámetros de un `RatingStacker` bayesiano para observaciones parciales, el grafo de implicación y exclusión de la ontología Danbooru 2026 en `ontology.npz` y un manifiesto SHA-256 verificado en la carga.

La calibración se ajustó exclusivamente con ilustraciones anime SFW (categorías `general` y `sensitive`), manteniendo soporte de las cuatro clases de rating mediante backoff bayesiano condicional. Los bundles disponibles son `v2_balanced6` (6 modelos, 31 MB, recomendado por defecto), `v2_full13` (13 modelos, 36 MB, máxima cobertura y recall en GPU), `v2_fast4` (4 modelos, 30 MB, orientado a CPU o poca VRAM y sin backbones de 1008 px) y `ontology` (4 MB, grafo y NPZ de co-ocurrencia independientes). El bundle `v2_balanced6` incluye `wd14_swinv2_v3`, `pixai_v10_fp16`, `animetimm_eva02_large`, `haruka_tagger`, `dtq_l16` y `wd_eva02_2026_canary`; `v2_full13` añade `animetimm_caformer_b36`, `kagami_24k`, `wd14_eva02_large`, `wd14_vit_large_v3`, `wd14_convnext_v3`, `cl_tagger_1_02` y `pixai_v09`.

La versión 0.3.0 de `booru-consensus` añade de forma opcional un modelo auxiliar de estilo artístico (`kaloscope3_v1_artist_web.onnx`, 169 MB, licencia Meta DINOv3), que devuelve el artista más parecido entre 44 129 candidatos, sus cinco vecinos más próximos y un embedding de 256 dimensiones.

## Capacidades

- Clasificación multi-etiqueta de imágenes anime mediante un ensemble de hasta 13 taggers ONNX públicos.
- Calibración de logits por modelo y fusión jerárquica entre modelos con `CrossModelConsensusNet`.
- Tres perfiles operativos de umbral: `balanced_f1`, `high_precision_lora` y `high_recall_search`.
- Predicción de rating con cuatro clases soportadas mediante `RatingStacker` bayesiano de observaciones parciales.
- Aplicación de implicaciones y exclusiones de la ontología Danbooru 2026 para reducir etiquetas contradictorias.
- Verificación de integridad de los datos mediante manifiesto SHA-256 en la carga.
- Ejecución en GPU o en CPU según el bundle elegido (`v2_fast4` está pensado para CPU o poca VRAM).
- Identificación opcional de estilo artístico en la versión 0.3.0 con el modelo auxiliar externo: artista de coincidencia, cinco artistas vecinos y embedding de estilo de 256 dimensiones.
- No ofrece generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni entrada de audio.

## Casos de uso

- Etiquetado masivo de bases de datos de ilustraciones anime: usar `v2_balanced6` como configuración por defecto para procesar colecciones completas con un equilibrio razonable entre precisión y velocidad, evitando las etiquetas contradictorias que produce un tagger único.
- Curación de datasets de entrenamiento para modelos de difusión: aplicar el perfil `high_precision_lora` para generar etiquetas limpias y precisas destinadas a LoRA o fine-tuning, donde los falsos positivos penalizan más que los falsos negativos.
- Motores de búsqueda visual con foco en recall: emplear el perfil `high_recall_search` en sistemas de indexación y recuperación donde interesa no perder etiquetas relevantes aunque aumente el ruido.
- Despliegue en entornos sin GPU: usar `v2_fast4`, formado por 4 modelos y sin backbones de 1008 px, para etiquetar en CPU o en GPUs con poca VRAM manteniendo un F1 de 0,6938 en un conjunto separado de 1 200 imágenes.
- Filtrado y moderación de contenido basada en rating: aprovechar el `RatingStacker` bayesiano con las cuatro clases de rating para clasificar imágenes por nivel de contenido, aunque la calibración se haya ajustado solo con datos SFW.
- Exploración y análisis de estilo artístico: con la versión 0.3.0 y el modelo auxiliar de estilo, comparar imágenes mediante embeddings de 256 dimensiones, localizar al artista más probable entre 44 129 candidatos y recuperar sus cinco vecinos más cercanos.
- Normalización de taxonomías Danbooru en pipelines existentes: incorporar el bundle `ontology` (4 MB) de forma aislada para aplicar reglas de implicación y exclusión y NPZ de co-ocurrencia sin necesidad de ejecutar el ensemble completo.

## Benchmarks y rendimiento

Evaluación publicada sobre 3 225 imágenes SFW no vistas procedentes de 1 094 clústeres de artistas no vistos, sin solapamiento de artistas con los datos de calibración:

| Bundle | Modelos | Core F1 | Core Char F1 | Etiquetas contradictorias |
|---|---:|---:|---:|---:|
| WD14 SwinV2 v3 (baseline) | 1 | 0,6549 | 0,8767 | 34,88 % |
| `v2_balanced6` | 6 | 0,7424 | 0,9621 | 4,68 % |
| `v2_full13` | 13 | 0,7431 | 0,9635 | 4,59 % |

El bundle `v2_fast4` obtiene 0,6938 de F1 en un conjunto separado de 1 200 imágenes. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio en sí ocupa 0,1 GB y los bundles individuales entre 30 y 36 MB; la VRAM real la determinan los modelos ONNX upstream que se cachean por separado.
- `v2_fast4` está explícitamente orientado a ejecución en CPU o con poca VRAM y excluye backbones de 1008 px, lo que reduce el pico de memoria frente al resto.
- `v2_full13` incluye 13 backbones ONNX, entre ellos modelos EVA02-Large y ConvNeXt, y está recomendado para GPU por su mayor cobertura y recall.
- No se publican cifras concretas de VRAM, GPU recomendadas (A100, H100, RTX 4090 u otras), latencia ni throughput en la información disponible.
- No se indican opciones de servidor de inferencia como vLLM, llama.cpp, Ollama o TGI; el despliegue documentado es mediante el paquete `booru-consensus` con el comando `python -m anime_tagger tag --bundle ...`.

## Comparativa con modelos similares

| Modelo o bundle | Modelos en el ensemble | Tamaño publicado | Core F1 | Etiquetas contradictorias | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| WD14 SwinV2 v3 (baseline) | 1 | No disponible | 0,6549 | 34,88 % | Apache 2.0 | Hugging Face (`SmilingWolf/wd-swinv2-tagger-v3`) |
| `v2_balanced6` | 6 | 31 MB de datos de calibración | 0,7424 | 4,68 % | Apache 2.0 (datos); upstream mixta | Hugging Face (`kefallrain/booru-consensus-bundles`) |
| `v2_full13` | 13 | 36 MB de datos de calibración | 0,7431 | 4,59 % | Apache 2.0 (datos); upstream mixta | Hugging Face (`kefallrain/booru-consensus-bundles`) |
| `v2_fast4` | 4 | 30 MB de datos de calibración | 0,6938 (conjunto de 1 200 imágenes) | No disponible | Apache 2.0 (datos); upstream mixta | Hugging Face (`kefallrain/booru-consensus-bundles`) |

No se dispone de comparativas con otros ensembles de taggers en la información proporcionada.

## Limitaciones y advertencias

- No contiene pesos ONNX ni imágenes: ejecutar un bundle exige descargar y cachear los modelos upstream por separado desde Hugging Face y respetar sus licencias.
- Parte de los modelos upstream son GPL 3.0 (`animetimm/caformer_b36.dbv4-full`, `animetimm/eva02_large_patch14_448.dbv4-full`), lo que puede afectar a la distribución de productos derivados; el modelo auxiliar de estilo usa la Meta DINOv3 License.
- La calibración se ajustó solo con ilustraciones SFW (`general` y `sensitive`); el soporte de las cuatro clases de rating depende de un backoff bayesiano condicional y no de datos NSFW de entrenamiento.
- El grafo de ontología corresponde a la versión Danbooru 2026 y puede quedar desactualizado frente a cambios futuros de la taxonomía.
- Los benchmarks se limitan a imágenes SFW de anime y a dominios artísticos similares a los de calibración por artista, sin que se reporten métricas en dominios fuera de distribución.
- El repositorio acaba de publicarse y registra 0 descargas y 0 me gusta, por lo que no hay evidencia de uso en producción ni de soporte comunitario.
- El modelo auxiliar de estilo pertenece a otro autor y otro repositorio (`Mooshie/kaloscope-web`), con su propia licencia y sus propios límites de precisión.
- No se documentan sesgos específicos ni tasas de alucinación para una tarea de clasificación multi-etiqueta de este tipo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/booru-consensus-bundles
- Repositorio GitHub: https://github.com/lepetitprince716-prog/booru-consensus
- Notas de la versión 0.3.0: https://github.com/lepetitprince716-prog/booru-consensus/releases/tag/v0.3.0
- Modelo auxiliar de estilo: `Mooshie/kaloscope-web kaloscope3_v1_artist_web.onnx labels_v3.json LICENSE.md` en Hugging Face
- Modelos upstream citados: `SmilingWolf/wd-swinv2-tagger-v3`, `SmilingWolf/wd-eva02-large-tagger-v3`, `SmilingWolf/wd-vit-large-tagger-v3`, `SmilingWolf/wd-convnext-tagger-v3`, `KaraKaraWitch/haruka-tagger`, `Mexes/pixai-tagger-v1.0-onnx-fp32-fp16-int8`, `deepghs/pixai-tagger-v0.9-onnx`, `Redstonexs/kagami-24k`, `cella110n/cl_tagger`, `ashen-sensored/wd-eva02-tagger-2026-canary`, `Misaka41Z/wd-eva02-tagger-2026-canary-onnx`, `animetimm/caformer_b36.dbv4-full`, `animetimm/eva02_large_patch14_448.dbv4-full`, `realphongha/danbooru-tag-query`
