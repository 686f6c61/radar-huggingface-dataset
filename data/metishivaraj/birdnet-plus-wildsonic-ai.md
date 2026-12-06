# MetiShivaraj/birdnet-plus-wildsonic-ai

## Resumen

BirdNET+ V3.0 es un modelo de clasificación bioacústica de audio desarrollado por el BirdNET Team (Lasseck, Eibl, Klinck y Kahl), fruto de la colaboración entre el Cornell Lab of Ornithology y la Universidad de Tecnología de Chemnitz. Resuelve la identificación automática de especies de aves a partir de grabaciones de audio de campo, un problema central en monitorización ecológica, estudios de biodiversidad y ciencia ciudadana a gran escala. La versión publicada aquí no es el lanzamiento original, sino una conversión del modelo oficial a formato ONNX de 32 bits.

El repositorio de MetiShivaraj toma los pesos originales de 16 bits publicados en Zenodo (DOI 10.5281/zenodo.24362980) y los almacena como números de 32 bits para que WildSonic pueda ejecutarlos sobre GPU mediante WebGPU. Según el autor, los pesos y valores son idénticos y solo cambia el formato numérico, con una desviación máxima de 0,000003 en las puntuaciones y coincidencia total en la clase predicha sobre 16 ventanas de prueba en una GPU NVIDIA.

El modelo procesa ventanas de audio mono de 3 segundos a 32 kHz (96.000 muestras) y devuelve 11.725 puntuaciones de especie más un vector de embeddings de 1.280 dimensiones por ventana. Es relevante para quienes necesitan ejecutar BirdNET+ en navegador o en GPU de consumo vía WebGPU sin depender del runtime original, aunque con las cautelas propias de una conversión no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de audio (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible (pesos ONNX de 142.466.922 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 3 segundos (96.000 muestras a 32 kHz) |
| Tipos de cuantizacion | float32 (conversión desde float16 original); no se documentan otras |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`birdnet_plus_fp32.onnx`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo (número de capas, tipo de bloques, mecanismo de atención). Se sabe que es un clasificador de audio que recibe espectrogramas o audio crudo de 3 segundos a 32 kHz y produce dos salidas: un vector de 11.725 puntuaciones alineadas con el orden de `labels.tsv`, y un embedding de 1.280 dimensiones por ventana. La existencia de embeddings sugiere que el modelo puede emplearse también como extractor de características para tareas posteriores (búsqueda de similitud, clustering de cantos, etc.).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si hubo ajuste fino con RLHF o DPO (poco probable en un modelo de clasificación). La conversión documentada consiste únicamente en el cambio de formato numérico de float16 a float32 mediante el script `to_fp32.py`, sin reentrenamiento ni modificación de pesos. La validación reportada por el autor compara las salidas en GPU (WebGPU) frente a CPU en 16 ventanas, con una diferencia máxima de 0,000003 y coincidencia en la clase top-1.

## Capacidades

- Clasificación de especies de aves a partir de audio: 11.725 clases en la salida `predictions`.
- Extracción de embeddings de audio: vector de 1.280 dimensiones por ventana de 3 segundos, útil para similitud, clustering y recuperación.
- Procesamiento de audio mono a 32 kHz con ventanas fijas de 3 segundos y batch first.
- Ejecución en GPU mediante WebGPU a través de WildSonic, y en CPU mediante runtime ONNX estándar.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni razonamiento multi-paso; es un modelo puramente discriminativo de audio.
- Capacidades multilingües: no aplica (no procesa texto).

## Casos de uso

- Monitorización de biodiversidad en campo: desplegar el modelo sobre grabaciones continuas de sensores acústicos para inventariar especies presentes por franja horaria y estación, aprovechando la ventana de 3 segundos y el batch first para procesar lotes de audio.
- Ciencia ciudadana y apps de identificación: integrar el ONNX en una aplicación web con WebGPU (vía WildSonic) para que el usuario grabe o suba un audio y obtenga la especie probable sin enviar datos a un servidor.
- Análisis de paisajes sonoros: procesar horas de grabación y agregar las 11.725 puntuaciones por ventana para estimar índices de diversidad acústica y detectar cambios temporales.
- Búsqueda y agrupación de cantos: usar los embeddings de 1.280 dimensiones para clustering no supervisado, detección de cantos atípicos o recuperación por similitud en archivos de bioacústica.
- Investigación en ecología del comportamiento: extraer características de audio para correlacionar cantos con variables ambientales, fenología o presencia de depredadores.
- Filtrado previo en pipelines de anotación manual: priorizar automáticamente los segmentos con alta confianza de especie para que los anotadores humanos revisen solo los casos ambiguos, reduciendo coste de etiquetado.
- Educación y divulgación: demos interactivas en navegador que clasifiquen cantos en tiempo real sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación reportado es la comparación GPU frente a CPU en 16 ventanas de prueba: diferencia máxima de 0,000003 en las puntuaciones y coincidencia de la clase top-1 en todas ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX ocupa 142.466.922 bytes (unos 136 MiB); en float32 la VRAM necesaria es del orden de 0,15-0,3 GB, holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte WebGPU (NVIDIA, AMD, Intel) para la ruta WildSonic; también funciona en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo de los últimos años, e incluso en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), WildSonic con WebGPU en navegador, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BirdNET+ V3.0 (este repo, ONNX fp32) | no disponible (136 MiB) | ventana de 3 s a 32 kHz | 11.725 clases + embeddings 1.280 | Apache-2.0 | Hugging Face (conversión no oficial) |
| BirdNET+ V3.0 original | no disponible | ventana de 3 s a 32 kHz | mismas salidas | Apache-2.0 | Zenodo (DOI 10.5281/zenodo.24362980) |
| BirdNET clásico (versiones previas) | no disponible | ventanas de 3 s | conjunto de clases menor | no disponible en esta información | GitHub del BirdNET Team |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor indica explícitamente que no es el lanzamiento original y que no está respaldado por el BirdNET Team, el Cornell Lab of Ornithology ni la Universidad de Tecnología de Chemnitz.
- Solo se ha validado en 16 ventanas de prueba; la robustez de la conversión fp32 frente a fp16 en dominios acústicos diversos no está documentada.
- El modelo está entrenado para aves; las 11.725 clases pueden incluir otras categorías, pero no se detalla su composición. No debe asumirse cobertura de anfibios, insectos o mamíferos sin verificar `labels.tsv`.
- Riesgo de falsos positivos y confusión entre especies de canto similar; no se documentan umbrales de confianza recomendados ni calibración.
- Entrada rígida: audio mono a 32 kHz y ventanas exactas de 3 segundos; requiere remuestreo y troceado previos.
- Licencia Apache-2.0 permite uso comercial, pero al ser una conversión de pesos ajenos conviene revisar el NOTICE y los términos del release original en Zenodo.
- Sin información sobre sesgos por región geográfica, hábitat o calidad de grabación; el rendimiento puede degradarse con ruido urbano o grabaciones de baja relación señal-ruido.
- No se documentan límites de idioma porque no procesa texto, pero la cobertura de especies puede estar sesgada hacia regiones con más datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MetiShivaraj/birdnet-plus-wildsonic-ai
- Repositorio del BirdNET Team (V3.0-dev): https://github.com/birdnet-team/birdnet-V3.0-dev
- Pesos originales en Zenodo: https://doi.org/10.5281/zenodo.24362980
- Referencia bibliográfica citada: Lasseck, Eibl, Klinck y Kahl (2026)
