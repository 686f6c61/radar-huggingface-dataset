# enesozelbas/DiME-TGF

## Resumen

DiME-TGF es un modelo de generación de texto a partir de imágenes (image-to-text) especializado en teledetección, concretamente en la descripción automática de cambios entre pares de imágenes bitemporales Sentinel-2 (multiespectral) y Sentinel-1 (radar de apertura sintética, SAR). Lo han desarrollado el MOSAIC Research Lab de la Universidad Técnica de Yildiz (Turquía) y se publica junto al artículo *Change Captioning Meets SAR Imagery: A Multimodal Dataset and Bitemporal Modeling Framework* (IEEE Geoscience and Remote Sensing Letters, vol. 23, 2026).

El modelo recibe un apilado de 12 bandas (B02, B03, B04, B05, B06, B07, B08, B11, B12, B8A, VH, VV) a 480 × 480 píxeles para cada fecha y genera una frase que describe el cambio observado entre la imagen previa y la posterior al evento. La arquitectura combina un codificador ResNet-101 preentrenado en BigEarthNet, un codificador de cambio con Direction–Magnitude Encoding (DiME) y Temporal Gated Fusion (TGF), y un decodificador transformer con búsqueda por haz (beam search).

Con 82,62 millones de parámetros (17,99 M en el codificador de cambio) y 149,34 GFLOPs, es un modelo compacto orientado a investigación en teledetección. Su relevancia radica en que aborda una tarea poco cubierta —la descripción de cambios con datos SAR y multiespectrales combinados— y publica pesos, mapa de palabras y configuración de entrenamiento bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ResNet-101 (preentrenado en BigEarthNet) + codificador de cambio DiME/TGF + decodificador transformer |
| Parametros totales | 82,62 M (17,99 M en el codificador de cambio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de image-to-text, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las descripciones generadas se producen con el vocabulario del mapa de palabras del dataset MOSAIC-SEN12-CC) |
| Licencia | MIT (pesos); el dataset es CC BY 4.0 |
| Formato de pesos | safetensors (351 MB inferencia; 852 MB con estados de Adam para reanudar entrenamiento) |
| Entrada | Apilado de 12 bandas Sentinel-2 + Sentinel-1 (B02, B03, B04, B05, B06, B07, B08, B11, B12, B8A, VH, VV) a 480 × 480 px |
| Coste computacional | 149,34 GFLOPs |
| Decodificacion | Beam search (beam size 5 en la evaluacion publicada) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema codificador-decodificador. Cada fecha del par bitemporal se codifica con un ResNet-101 preentrenado en BigEarthNet sobre el apilado de 12 bandas. La información de cambio entre ambas fechas se modela mediante Direction–Magnitude Encoding (DiME), que codifica dirección y magnitud de la diferencia, y Temporal Gated Fusion (TGF), que fusiona las representaciones temporales con compuertas. Un decodificador transformer genera la frase descriptiva mediante beam search.

El entrenamiento se realizó sobre el dataset MOSAIC-SEN12-CC (dividido en train/val/test; el split TEST tiene 509 pares). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; se trata de un modelo supervisado de image captioning entrenado con pares imagen-frase. Se publican tres ejecuciones (seeds) del artículo; el checkpoint liberado corresponde al seed 1, que obtuvo el mayor S\*m en TEST. El repositorio incluye además un checkpoint con los tres estados del optimizador Adam y los contadores de época para reanudar el entrenamiento.

## Capacidades

- Generación de descripciones de cambio entre pares de imágenes bitemporales Sentinel-2 (multiespectral) y Sentinel-1 (SAR).
- Procesamiento conjunto de datos ópticos multiespectrales y radar (bandas VH y VV).
- Codificación de cambio bitemporal mediante DiME y TGF.
- Generación de texto con beam search a partir de un mapa de palabras específico del dataset.
- Inferencia sin necesidad de descargar el backbone BigEarthNet (según la model card).
- Evaluación integrada sobre el split TEST con métricas BLEU, METEOR, ROUGE-L, CIDEr-D, SPICE y S\*m.
- Reanudación de entrenamiento desde el checkpoint con estados de optimizador.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera del dominio de teledetección, audio ni modo de razonamiento explícito.

## Casos de uso

- Monitorización de cambios urbanos: el modelo puede generar automáticamente una frase que describa la aparición de nuevas construcciones o infraestructuras entre dos fechas Sentinel-2/Sentinel-1, útil en planificación territorial y control de licencias.
- Detección y descripción de eventos de inundación: al combinar bandas SAR (VH, VV) con ópticas, el modelo puede describir cambios en superficies de agua entre la imagen previa y la posterior, apoyando sistemas de alerta temprana.
- Seguimiento de deforestación y cambios de cobertura: la entrada multiespectral (incluidas B08, B11, B12 y B8A) permite describir pérdidas de vegetación o cambios de uso del suelo en informes periódicos.
- Evaluación de daños tras desastres naturales: el par bitemporal pre/post evento y la descripción generada pueden alimentar informes rápidos para equipos de respuesta, aprovechando que el SAR funciona con independencia de la nubosidad.
- Investigación en change captioning: el modelo y el dataset MOSAIC-SEN12-CC sirven como línea base reproducible (con métricas y seeds publicados) para comparar nuevos métodos de descripción de cambios.
- Análisis de cambios en zonas agrícolas: la combinación de bandas ópticas y radar permite describir cambios en parcelas entre campañas, integrable en pipelines de teledetección agrícola.
- Generación de anotaciones para bases de datos de teledetección: el modelo puede preetiquetar pares de imágenes con descripciones de cambio para acelerar la construcción de nuevos datasets.

## Benchmarks y rendimiento

Resultados publicados en el split TEST (509 pares, beam size 5):

| Metrica | Valor |
|---|---|
| BLEU-1 | 83,81 |
| BLEU-2 | 74,71 |
| BLEU-3 | 67,22 |
| BLEU-4 | 60,38 |
| METEOR | 38,61 |
| ROUGE-L | 74,46 |
| CIDEr-D | 149,69 |
| SPICE | 28,06 |
| S\*m | 70,24 |

S\*m es la media de BLEU-4, METEOR, ROUGE-L, CIDEr-D y SPICE. El valor 70,24 corresponde a la ejecución del artículo (seed 1) con mayor S\*m en TEST; la media sobre las tres ejecuciones del artículo en el split TEST liberado es 70,00. No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos de inferencia ocupan 351 MB en safetensors, por lo que el modelo cabe con holgura en GPUs de consumo, aunque el coste real depende del tamaño de lote y de las activaciones a 480 × 480 px con 12 bandas.
- GPU recomendadas: no se especifican en la model card. Por tamaño (82,62 M de parámetros, 149,34 GFLOPs) es viable en GPUs de consumo como RTX 3060/4070/4090; para entrenamiento o evaluación por lotes se recomiendan GPUs de datacenter (A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de los pesos; no hay cifras oficiales de VRAM mínima.
- Opciones de despliegue: el modelo se ejecuta con el código del repositorio GitHub del proyecto (`test/eval.py`, `train/train.py`) y la librería PyTorch. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito adicional: usar exclusivamente el mapa de palabras incluido en el repositorio (`WORDMAP_MOSAIC-SEN12-CC_5_cap_per_img_5_min_word_freq.json`), que difiere del generado por `tools/create_input_files.py`.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de change captioning en teledetección. Como referencia de categoría, los modelos de captioning remoto generales (por ejemplo, basados en arquitecturas encoder-decoder sobre imágenes RGB) no operan sobre apilados SAR + multiespectrales de 12 bandas ni sobre pares bitemporales, por lo que no son directamente comparables. No disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera descripciones de cambio sobre pares Sentinel-2 + Sentinel-1 a 480 × 480 px; no es un modelo de propósito general.
- Dependencia estricta del mapa de palabras: la model card advierte que debe usarse el mapa incluido en el repositorio, que difiere del generado por el script del dataset aunque comparta nombre; usar el equivocado produce resultados incorrectos.
- Idioma de salida: no se especifica; las frases generadas dependen del vocabulario del dataset MOSAIC-SEN12-CC (presumiblemente inglés, aunque no se confirma en la información disponible).
- Riesgo de alucinación: como todo modelo generativo de captioning, puede describir cambios inexistentes o imprecisos; no se documentan tasas de error ni análisis de sesgos.
- Sesgos: no se documentan sesgos conocidos; el rendimiento está condicionado a la distribución del dataset MOSAIC-SEN12-CC (509 pares en TEST).
- Restricciones de licencia: pesos bajo MIT, lo que permite uso comercial; el dataset es CC BY 4.0 y requiere atribución. Verificar la licencia de los datos fuente Sentinel-1/Sentinel-2 (Copernicus) para usos derivados.
- Caveat de producción: el proyecto está orientado a investigación; no hay soporte documentado para servidores de inferencia estándar (vLLM, TGI), ni métricas de latencia, ni garantías de mantenimiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo recién publicado (creado en diciembre de 2026) sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enesozelbas/DiME-TGF
- Repositorio GitHub (código, preparación del dataset e instrucciones): https://github.com/ChangeCapsInRS/MOSAIC-SEN12-CC
- Artículo (DOI): https://doi.org/10.1109/LGRS.2026.3687910
- Dataset en Zenodo (anunciado como "coming soon", DOI): https://doi.org/10.5281/zenodo.25238716
- MOSAIC Research Lab, Yildiz Technical University: https://avesis.yildiz.edu.tr/arastirma-grubu/mosaic
