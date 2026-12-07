# elsobhano/SignSeek

## Resumen

SignSeek es un codificador (*encoder*) de representaciones basado en pose para la recuperación de entradas en diccionarios de lengua de signos (*sign dictionary retrieval*). Lo desarrolla Sobhan Asasi, Ozge Mercanoglu Sincan y Richard Bowden, del Centre for Vision, Speech and Signal Processing (CVSSP) de la Universidad de Surrey, y se presenta en el congreso WACV 2027. El modelo resuelve un problema concreto: dada una grabación de una seña aislada, generar un *embedding* de 128 dimensiones que pueda compararse por similitud coseno contra las entradas de un diccionario, funcionando entre distintos signantes y distintos corpus.

La relevancia del modelo está en su capacidad de generalización cruzada: se preentrena con 266.000 muestras y aproximadamente 5.700 glosas en varias lenguas de signos, y alcanza estado del arte en recuperación entre corpus (ASL Citizen, WLASL y NMFs-CSL) sin ajuste fino posterior, además de generalizar en modo *zero-shot* a lengua de signos británica. No es un modelo generativo de lenguaje: es un extractor de características que trabaja exclusivamente sobre esqueletos de pose (keypoints), no sobre píxeles.

Arquitectónicamente combina codificadores de grafo articulatorio para cara, cuerpo y manos, una fusión temporal basada en Conformer, *attentive pooling* y una proyección final de dos capas. Los pesos se distribuyen en formato safetensors en bf16 y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores de grafo articulatorio (cara, cuerpo y codificador de mano compartido) + fusion temporal Conformer + attentive pooling + proyeccion de 2 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 256 fotogramas de entrada (ventana temporal, no contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ase (lengua de signos americana), csl (lengua de signos china), bfi (lengua de signos britanica) |
| Licencia | MIT |
| Formato de pesos | safetensors (`signseek_agcn_rtm.safetensors`, bf16) |
| Entrada | Keypoints RTMPose COCO-WholeBody (133 articulaciones, x/y + confianza) |
| Salida | Embedding de clip de 128 dimensiones (normalizado L2) |
| Tarea | Feature extraction / recuperacion de senas aisladas |

## Arquitectura y entrenamiento

SignSeek procesa secuencias de keypoints de pose en lugar de vídeo RGB. La entrada son 133 articulaciones en formato COCO-WholeBody (coordenadas x/y más un valor de confianza) con un máximo de 256 fotogramas por clip. La red se organiza en tres codificadores de grafo articulatorio especializados: uno para la cara, uno para el cuerpo y un codificador de mano compartido entre ambas manos. Las representaciones resultantes se fusionan temporalmente mediante un bloque Conformer, se agregan con *attentive pooling* y se proyectan a un espacio de 128 dimensiones mediante una proyección de dos capas. El embedding se normaliza en L2 y se compara mediante similitud coseno.

El preentrenamiento utiliza 266.000 muestras que cubren aproximadamente 5.700 glosas en varias lenguas de signos, con un objetivo de aprendizaje contrastivo (el modelo está etiquetado como *contrastive-learning*). La información disponible no detalla el número exacto de tokens ni la composición pormenorizada del dataset, ni si se aplicaron etapas de ajuste adicionales. La innovación principal es la combinación de codificadores específicos por región articulatoria con fusión temporal Conformer, que permite transferencia entre corpus y signantes sin ajuste fino.

## Capacidades

- Extracción de embeddings de 128 dimensiones para señas aisladas a partir de secuencias de keypoints.
- Recuperación en diccionario de señas mediante similitud coseno entre el embedding de consulta y las entradas indexadas.
- Generalización entre corpus y entre signantes: estado del arte en recuperación cruzada en ASL Citizen, WLASL y NMFs-CSL sin ajuste fino.
- Generalización zero-shot a lengua de signos británica (bfi).
- Uso como extractor de características congelado para tareas posteriores de lengua de signos.
- Soporte multilingüe limitado a las tres lenguas de signos indicadas (ase, csl, bfi).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No procesa visión directa (píxeles): requiere keypoints precalculados con RTMPose.

## Casos de uso

- Búsqueda en diccionarios de lengua de signos: el usuario graba una seña aislada, se extraen los keypoints con RTMPose y el embedding resultante se compara contra el índice del diccionario para devolver las entradas candidatas ordenadas por similitud coseno. Es el caso de uso central del modelo.
- Indexación automática de corpus de señas: procesar un archivo de vídeos de señas aisladas para generar un índice de embeddings de 128 dimensiones que permita búsqueda por similitud a gran escala, aprovechando la capacidad de transferencia entre corpus.
- Herramientas de aprendizaje de lengua de signos: un estudiante ejecuta una seña y el sistema recupera las entradas del diccionario más próximas para comparar y corregir, gracias a la invariancia frente al signante.
- Anotación asistida de glosas: usar el modelo como extractor congelado para preetiquetar segmentos de señas aisladas en nuevos corpus, reduciendo el trabajo manual de anotación.
- Extracción de características para investigación: emplear los embeddings como entrada para clasificadores o modelos posteriores en tareas de reconocimiento de señas, sin necesidad de reentrenar el codificador.
- Evaluación de similitud entre variantes dialectales: comparar señas de distintas lenguas o variantes (por ejemplo, ase frente a bfi) mediante la distancia coseno entre embeddings para estudiar solapamientos y diferencias.
- Recuperación zero-shot en una lengua no vista durante el preentrenamiento parcial: el modelo permite consultar diccionarios de lengua de signos británica sin ajuste específico, útil para prototipos multilingües.

## Benchmarks y rendimiento

El autor indica estado del arte en recuperación cruzada entre corpus en ASL Citizen, WLASL y NMFs-CSL, y generalización zero-shot a lengua de signos británica, pero no se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un codificador sobre secuencias de keypoints de hasta 256 fotogramas, el consumo es muy inferior al de un modelo de lenguaje de tamaño comparable. Los pesos se publican en bf16.
- GPU recomendadas: cualquier GPU con soporte bf16; una RTX 4090 o superior ofrece margen amplio. Para lotes grandes, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con soporte bf16 (serie RTX 30/40, entre otras). El dato exacto de VRAM no está disponible.
- Opciones de despliegue: el código oficial está en el repositorio de GitHub del proyecto (PyTorch); los pesos se descargan automáticamente desde Hugging Face en el primer uso. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrada | Salida | Idiomas de signos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SignSeek | Keypoints RTMPose COCO-WholeBody, hasta 256 fotogramas | Embedding de 128 dimensiones | ase, csl, bfi | MIT | Pesos en Hugging Face, código en GitHub |
| Alternativas de recuperación de señas basadas en pose | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (recuperación de señas aisladas basada en pose) para establecer una comparación cuantitativa de parámetros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- Dependencia estricta del estimador de pose: solo acepta keypoints RTMPose COCO-WholeBody. Otros estimadores o disposiciones de keypoints no funcionan sin reentrenamiento.
- Solo utiliza pose: no emplea pistas de apariencia, como detalles de movimiento de labios más allá de los keypoints faciales, lo que puede limitar la discriminación entre señas visualmente similares.
- Cobertura lingüística limitada a ase, csl y bfi; el rendimiento en otras lenguas de signos no está documentado.
- Diseñado para señas aisladas, no para traducción continua de lengua de signos.
- Riesgo de error en la recuperación cuando la calidad de los keypoints es baja (oclusiones, encuadres deficientes), ya que la calidad de la entrada condiciona directamente el embedding.
- No es un modelo generativo: no produce texto ni respuestas; no debe evaluarse con métricas de lenguaje.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los corpus de preentrenamiento y de RTMPose, que pueden tener sus propias restricciones.
- El repositorio registra 0 descargas en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elsobhano/SignSeek
- Paper (arXiv): https://arxiv.org/abs/2609.03695
- Página del proyecto: https://cogvis-cvssp.github.io/papers/signseek/
- Código (GitHub): https://github.com/elsobhano/SignSeek
