# enesozelbas/DiME-TGF

## Resumen

DiME-TGF (Direction–Magnitude Encoding + Temporal Gated Fusion) es un modelo de generación automática de descripciones de cambios sobre pares de imágenes de teledetección. Lo desarrolla el MOSAIC Research Group de la Universidad Técnica de Yildiz (autor principal: Enes Ozelbas) y se publica junto al artículo *Change Captioning Meets SAR Imagery: A Multimodal Dataset and Bitemporal Modeling Framework* (IEEE Geoscience and Remote Sensing Letters, vol. 23, 2026). El problema que resuelve es el *change captioning* bitemporal: dada una imagen pre-evento y otra post-evento, generar una frase en lenguaje natural que describa qué ha cambiado entre ambas.

El modelo trabaja sobre un *stack* de 12 bandas Sentinel-2 (B02, B03, B04, B05, B06, B07, B08, B11, B12, B8A) más Sentinel-1 SAR (VH, VV) a 480 × 480 píxeles, e incorpora una rama SAR que el resto de la literatura de *change captioning* óptico no suele contemplar. Cuenta con 82,62 M de parámetros totales (17,99 M en el codificador de cambio) y se entrenó sobre el dataset MOSAIC-SEN12-CC. Es relevante ahora porque publica pesos, datos y código de forma abierta (MIT para los pesos, CC BY 4.0 para el dataset), lo que permite reproducir y extender una tarea que hasta ahora carecía de referencias públicas con SAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual ResNet-101 preentrenado en BigEarthNet (uno por fecha) + Direction–Magnitude Encoding (DiME) + Temporal Gated Fusion (TGF) + decodificador transformer con búsqueda por haz |
| Parametros totales | 82,62 M (17,99 M en el codificador de cambio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; entrada 480 × 480 px × 12 bandas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors float; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible en la información proporcionada (las leyendas se generan a partir de un mapa de palabras específico del dataset) |
| Licencia | MIT (pesos); dataset MOSAIC-SEN12-CC bajo CC BY 4.0 |
| Formato de pesos | safetensors (`dime_tgf_seed1_v1.0.safetensors`, 351 MB) y checkpoint de reanudación con estados de Adam (852 MB) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline multimodal bitemporal en cuatro etapas. Cada fecha (pre y post evento) se codifica con una ResNet-101 preentrenada en BigEarthNet, de modo que la extracción de características aprovecha representaciones de teledetección en lugar de ImageNet. Sobre las dos representaciones se aplica la codificación DiME (Direction–Magnitude Encoding), que descompone el cambio entre fechas en componentes de dirección y magnitud, y la fusión temporal TGF (Temporal Gated Fusion), que combina ambas representaciones mediante puertas. Un decodificador transformer genera la frase con búsqueda por haz (beam size 5).

El entrenamiento se realizó sobre MOSAIC-SEN12-CC, un dataset de pares bitemporales Sentinel-1/Sentinel-2 con descripciones de cambio; la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO (esta tarea usa un mapa de palabras y decodificación autoregresiva con pérdida de entropía cruzada, no alineamiento por preferencias). El coste computacional declarado es de 149,34 GFLOPs por inferencia. Se publican tres ejecuciones (seeds) del artículo; los pesos liberados corresponden a la seed 1 y al checkpoint de mejor S\*m en TEST. La inferencia no requiere descargar el backbone de BigEarthNet, ya que está incluido en el checkpoint.

## Capacidades

- Generación de descripciones de cambio bitemporal: dada una pareja pre/post-evento, produce una frase que describe qué ha cambiado entre ambas fechas.
- Entrada multimodal satelital: 12 bandas Sentinel-2 (óptico multiespectral) más 2 canales Sentinel-1 SAR (VH y VV) a 480 × 480 píxeles.
- Codificación explícita del cambio mediante DiME (dirección y magnitud) y fusión temporal con compuertas (TGF).
- Descripción de cambios detectables en escenas Sentinel-2/Sentinel-1, con vocabulario restringido al mapa de palabras del dataset MOSAIC-SEN12-CC.
- Decodificación con búsqueda por haz (beam size 5), configurable mediante el JSON de ajustes incluido.
- Reanudación de entrenamiento y fine-tuning a partir del checkpoint `_resume.safetensors` (incluye los tres estados de Adam y contadores de época).
- No ofrece tool calling, *function calling*, capacidades de agente, visión general fuera de teledetección, audio ni razonamiento multi-paso de texto.

## Casos de uso

- Monitorización de cambios urbanos en fincas y parcelas: se alimenta el modelo con una pareja Sentinel-2/Sentinel-1 pre y post ensanche de vía o construcción, y se obtiene una descripción textual del cambio que puede canalizarse a alertas automáticas o a un informe operativo sin revisión manual previa.
- Detección de cambios en cubierta terrestre con complemento SAR: en zonas con nubes persistentes, los canales VH/VV de Sentinel-1 proporcionan señal no afectada por nubosidad; el modelo fusiona ambos y describe cambios que una rama solo óptica no detectaría.
- Generación de metadatos para catálogos de imágenes: etiquetar automáticamente pares de imágenes en catálogos satelitales con texto buscable, permitiendo recuperación por lenguaje natural de eventos ("se ha inundado la ría", "ha crecido la masa forestal").
- Evaluación de daños post-evento: comparar escenas pre y post inundación, deslizamiento o incendio y producir una descripción breve que alimente protocolos de respuesta; la conjunción óptico + SAR cubre fenómenos en los que la atmósfera no es transparente.
- Sistemas de alerta temprana para cambio de cubierta: integrar el modelo en un pipeline que ingesta pares temporales cada ciclo de adquisición Sentinel y genera leyendas de cambio que disparan umbrales o alertas a un panel de operaciones.
- Audiencia y divulgación de datos de observación de la Tierra: generar descripciones legibles por personas no expertas para acompañar productos satelitales, boletines o portales de datos abiertos.
- Investigación y benchmarking: servir de base de comparación pública para nuevos modelos de *change captioning* con SAR, y reentrenarse con el checkpoint `_resume.safetensors` para adaptar el vocabulario o la escena a otros datasets.

## Benchmarks y rendimiento

Resultados en el split TEST de MOSAIC-SEN12-CC (509 pares, beam size 5, seed 1):

| Métrica | Valor |
|---|---|
| BLEU-1 | 83,81 |
| BLEU-2 | 74,71 |
| BLEU-3 | 67,22 |
| BLEU-4 | 60,38 |
| METEOR | 38,61 |
| ROUGE-L | 74,46 |
| CIDEr-D | 149,69 |
| SPICE | 28,06 |
| S\*m (media de BLEU-4, METEOR, ROUGE-L, CIDEr-D y SPICE) | 70,24 |

La model card indica que el resultado de la seed 1 es el de mayor S\*m en TEST y que la media de las tres ejecuciones del artículo sobre el TEST liberado es 70,00. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint de inferencia en safetensors ocupa 351 MB; con 82,62 M parámetros en float32, el uso de VRAM ronda los 0,4–0,7 GB, y alrededor de 0,3 GB si se carga en fp16. El checkpoint de reanudación (852 MB) es necesario solo para entrenar.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM dedicada sirve para inferencia; una RTX 3060 o superior es holgada. Para entrenamiento y fine-tuning, los 852 MB del checkpoint reanudable (más estados de Adam) implican más VRAM: se recomienda RTX 3090/4090, A6000, A100 o H100 según el tamaño de lote.
- Cabe en GPU de consumo: sí, en cualquier GPU reciente con 2 GB o más (GTX 1650, RTX 3050, RTX 3060, RTX 4070, etc.).
- Despliegue: no hay integraciones publicadas con vLLM, llama.cpp, Ollama o TGI. La ejecución prevista es con el código del repositorio de GitHub (`test/eval.py`) sobre PyTorch; los pesos no están en GGUF ni en formatos de inferencia optimizada.
- Latencia y throughput: no disponibles. El coste computacional declarado es de 149,34 GFLOPs por inferencia, lo que orienta sobre la carga pero no equivale a una medida de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DiME-TGF | 82,62 M | 12 bandas Sentinel-2 + Sentinel-1 (480 × 480) | No aplica (entrada de imagen) | S\*m 70,24 en TEST MOSAIC-SEN12-CC (seed 1); media de 3 seeds 70,00 | MIT (pesos), CC BY 4.0 (dataset) | Hugging Face + GitHub |
| Otros modelos de *change captioning* óptico | No disponible | Pares RGB o multiespectrales sin SAR | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con modelos de la misma categoría, ni de cifras de referencia de otros sistemas de *change captioning*.

## Limitaciones y advertencias

- Restricción de vocabulario: el modelo debe usarse con el mapa de palabras del repositorio (`WORDMAP_MOSAIC-SEN12-CC_5_cap_per_img_5_min_word_freq.json`); la model card advierte explícitamente de que difiere del que genera `tools/create_input_files.py` aunque tenga el mismo nombre.
- Dominio limitado: solo cubre la tarea de descripción de cambios sobre pares Sentinel-1/Sentinel-2 a 480 × 480 píxeles; no es un modelo de propósito general ni de visión arbitraria.
- Sesgos del dataset: no se documentan análisis de sesgos; el vocabulario y los tipos de cambio están condicionados por MOSAIC-SEN12-CC, por lo que la cobertura de eventos y regiones fuera de ese dataset puede degradarse.
- Riesgo de alucinación: como todo modelo generativo de texto sobre imágenes, puede describir cambios no presentes; no hay puntuación de confianza ni detección de cambios integrada.
- Idiomas: no se documentan los idiomas soportados; el mapa de palabras y las leyendas del dataset determinan el idioma de salida, sin que la información disponible lo confirme.
- Licencia para uso comercial: los pesos son MIT (permiten uso comercial con atribución); el dataset MOSAIC-SEN12-CC es CC BY 4.0, por lo que el uso de los datos derivados exige reconocimiento de autoría.
- Estado del repositorio: el modelo tiene 0 descargas y 2 likes en el momento de la consulta; no hay validación independiente publicada.
- Requisitos de integración: no hay despliegue optimizado publicado (sin vLLM, TGI, llama.cpp ni GGUF); el uso en producción exige montar el repositorio de GitHub y gestionar el preprocesado de 12 bandas y el mapa de palabras.
- Falta de datos en la model card: no se detalla la composición del dataset de entrenamiento, el número de tokens ni la estrategia de alineamiento, lo que dificulta un análisis de riesgos detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enesozelbas/DiME-TGF
- Repositorio de código e instrucciones: https://github.com/ChangeCapsInRS/MOSAIC-SEN12-CC
- Dataset en Zenodo (DOI 10.5281/zenodo.25238716): https://zenodo.org/records/25238716
- Artículo en IEEE Geoscience and Remote Sensing Letters (DOI 10.1109/LGRS.2026.3687910): https://doi.org/10.1109/LGRS.2026.3687910
- Grupo de investigación MOSAIC, Universidad Técnica de Yildiz: https://avesis.yildiz.edu.tr/arastirma-grubu/mosaic
