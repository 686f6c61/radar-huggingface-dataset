# baai-brain/braintoken-1221-mouse

## Resumen

BrainToken Mouse es un tokenizador neuronal de 717 millones de parámetros desarrollado por BAAI-Brain (grupo de investigación inspirado en el cerebro de BAAI) para codificar registros cerebrales de ratón en el formato BrainMU 1.0 como tokens discretos. No es un modelo de lenguaje: su función es transformar señales neurofisiológicas continuas (EEG de un solo canal, conteos de spikes agrupados en bins y datos de calcium imaging) en representaciones discretizadas mediante cuantización vectorial, y reconstruirlas de vuelta a la señal física.

La relevancia de este modelo radica en que unifica tres modalidades de registro neuronal bajo un mismo vocabulario de ocho codebooks de 4.096 entradas cada uno (262.144 vectores en total), lo que permite tratar datos cerebrales heterogéneos con un pipeline común de extracción de características y análisis downstream. Con una arquitectura transformer de 24 capas y dimensión oculta de 1.024, el modelo está pensado para investigación en neurociencia computacional, no para tareas de generación de texto.

La ficha se basa exclusivamente en la información publicada en la model card y los metadatos del Hub; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con cuantizador vectorial (VQ); 24 capas en encoder y 24 en decoder, hidden size 1.024, 16 cabezas de atención por capa |
| Parametros totales | 717.169.940 (717M); desglose: encoder y capas de entrada 322.745.024, proyecciones pre/post-cuantización 10.862.528, ocho codebooks 262.144, decoder y capas de salida 383.300.244 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la card indica que los patches de calcium admiten hasta 512 células × 60 frames, los de spikes 8 sitios × 4 bins y los de EEG 8 muestras por canal |
| Tipos de cuantizacion | Cuantización vectorial con 8 codebooks de 4.096 vectores cada uno (8 índices por token); los pesos se almacenan en FP32 (EMA de los pesos) |
| Idiomas soportados | No aplica (modelo de señales neuronales, no de texto); metadatos de idioma no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (2,87 GB, FP32, EMA de pesos); librería `braintoken`, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tokenizador neuronal con encoder, cuantizador y decoder. Cada patch de entrada se define según la modalidad: un patch de calcium agrupa ocho células en un instante temporal (con cambios de fluorescencia ΔF/F, eventos inferidos o ambos, alineados por célula); un patch de spikes cubre ocho sitios durante cuatro bins; y un patch de EEG cubre ocho muestras de un canal. El encoder, un transformer de 24 capas con hidden size 1.024 y 16 cabezas de atención, contextualiza cada patch. Una proyección aprendida reduce la representación a 64 valores, que el cuantizador divide en ocho grupos y empareja cada grupo con el vector más cercano de su codebook correspondiente (4.096 vectores por codebook). Los ocho índices resultantes forman un único token. El decoder reconstruye la señal a partir de los tokens y sus posiciones.

Los pesos publicados corresponden a la media móvil exponencial (EMA) de los parámetros en FP32. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, si hubo fases de ajuste fino o refuerzo, ni innovaciones como decodificación especulativa. El modelo se distribuye a través de la librería `braintoken`, con carga directa desde el Hub mediante `bt.load("mouse")`.

## Capacidades

- Tokenización y reconstrucción de señales de calcium imaging (ΔF/F, eventos inferidos o combinación) con patches de hasta 512 células × 60 frames.
- Tokenización y reconstrucción de conteos de spikes agrupados en bins (patches de 8 sitios × 4 bins).
- Tokenización y reconstrucción de EEG de un solo canal (patches de 8 muestras).
- Extracción de características (`pipeline_tag: feature-extraction`) para análisis downstream de registros neuronales.
- Representación discreta compartida entre las tres modalidades mediante ocho codebooks comunes.
- Conversión de tokens decodificados a valores físicos mediante `window.to_physical(decoded)`.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, visión, audio ni capacidades de agente.

## Casos de uso

- Análisis de calcium imaging en investigación: el modelo codifica series ΔF/F de hasta 512 células y 60 frames en tokens discretos, lo que permite aplicar técnicas de análisis de secuencias (clustering, modelos de lenguaje sobre tokens neuronales) a datos de imagen de calcio.
- Compresión y almacenamiento de registros neuronales: la cuantización en tokens de 8 índices reduce el volumen de datos de EEG, spikes y calcium imaging, facilitando el archivado y la transmisión de registros largos.
- Extracción de características para clasificación de estados cerebrales: las representaciones del encoder pueden alimentar clasificadores downstream (por ejemplo, detección de estados de sueño o actividad) sin entrenar desde cero sobre señales crudas.
- Búsqueda y recuperación de patrones neuronales: al disponer de un vocabulario discreto común, se pueden indexar segmentos de registro y buscar patrones similares entre experimentos o modalidades.
- Reconstrucción y denoising de señales: el ciclo encode-decode permite reconstruir la señal original (`x_hat` con la misma forma que la entrada), útil para evaluar pérdida de información y como base para filtrado.
- Estandarización de pipelines multimodal: un mismo modelo procesa EEG, spikes y calcium imaging, lo que simplifica la integración de datos heterogéneos en un flujo único de preprocesado.
- Investigación en representaciones inspiradas en el cerebro: el modelo sirve como banco de pruebas para estudiar tokenización discreta de señales biológicas y comparar codebooks entre modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 2,87 GB en FP32, por lo que se necesita al menos ~3 GB de VRAM para cargar el modelo, más memoria para activaciones y los tensores de entrada (hasta 512 × 60 valores en calcium imaging).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM debería poder cargar los pesos en FP32.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4-6 GB o más (por ejemplo, RTX 3050, RTX 3060, RTX 4060), aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: la librería oficial `braintoken` (PyTorch) con carga desde el Hub mediante `bt.load("mouse")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. BrainToken Mouse pertenece a una colección propia (`baai-brain/braintoken-1221`) cuyos otros modelos no están descritos en los datos disponibles, y no se ofrecen alternativas de tokenización neuronal para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para registros cerebrales de ratón en el formato BrainMU 1.0; no es un modelo de lenguaje ni de propósito general.
- Los límites de entrada están acotados por modalidad (calcium: hasta 512 células × 60 frames; spikes: 8 sitios × 4 bins; EEG: 8 muestras por canal), lo que restringe el tamaño de los registros procesables por ventana.
- No se documentan sesgos, tasas de alucinación ni evaluación de fidelidad de reconstrucción en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una herramienta de investigación; su uso en aplicaciones clínicas o de diagnóstico no está validado en la documentación.
- El modelo se publica con solo 2 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada.
- Los pesos se almacenan en FP32 (2,87 GB); no se ofrecen versiones cuantizadas (GGUF, int8, etc.) en la información disponible.
- No hay datos de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/baai-brain/braintoken-1221-mouse
- GitHub del proyecto: https://github.com/BAAI-Brain-Inspired-Group/braintoken
- Colección de modelos BrainToken: https://huggingface.co/collections/baai-brain/braintoken-1221-6b267adf9fb1ac3abf066658
- Documentación de la API Python: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/usage.md
- Guía de entradas: https://github.com/BAAI-Brain-Inspired-Group/braintoken/blob/main/docs/inputs.md
- Sección de arquitectura: https://github.com/BAAI-Brain-Inspired-Group/braintoken#architecture
- Notebooks de ejemplos: https://github.com/BAAI-Brain-Inspired-Group/braintoken#notebooks
- Citación: https://github.com/BAAI-Brain-Inspired-Group/braintoken#citation
