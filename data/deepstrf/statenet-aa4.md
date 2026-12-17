# deepSTRF/statenet-aa4

## Resumen

StateNet (GRU) · CRCNS-AA4 es un modelo de codificación neuronal (encoding model) preentrenado con la librería deepSTRF. Lo desarrolla el proyecto deepSTRF y está ajustado al conjunto de datos CRCNS-AA4, que recoge respuestas de 1344 neuronas del palio auditivo del pinzón cebra ante el repertorio vocal completo de la especie, canciones y ruido. El modelo predice la respuesta dependiente del tiempo de cada neurona a partir del sonido, de forma causal: la predicción en el instante t depende únicamente del audio hasta t.

Con 172.184 parámetros, es un modelo pequeño de la categoría de tamaño M dentro del benchmark de deepSTRF, donde resulta la mejor de las siete arquitecturas evaluadas (mejor de forma significativa frente a todas las demás según un test de Wilcoxon de rangos con signo corregido por Holm, con alfa 0,05). Su relevancia radica en que ofrece una línea base reproducible y causal para modelar la respuesta neural auditiva, con pesos publicados y métricas por neurona verificables.

No es un modelo de lenguaje: no genera texto ni mantiene conversaciones. Su entrada es un espectrograma y su salida es una predicción de tasa de disparo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU), red recurrente con codificador espectral localmente conectado |
| Parametros totales | 172.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por ventana de espectrograma; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de audio, no multilingüe) |
| Licencia | CC BY 4.0 (pesos); los datos CRCNS tienen términos propios de uso científico |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una red recurrente basada en celdas GRU que procesa espectrogramas de audio y produce una predicción causal de la respuesta neural. El codificador espectral es localmente conectado, con kernel y stride determinados por el número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), lo que reproduce las configuraciones publicadas en el artículo original. La anchura (canales ocultos C) se fija según el nivel de tamaño del conjunto de datos: S 7, M 10, L 14 y XL 20; la configuración original usaba 7-10. La salida es identidad (sin no linealidad de salida), con el sesgo de salida inicializado en la media de respuesta del entrenamiento. La escala de entrada usada durante el entrenamiento (división por una desviación estándar global) está plegada en la primera capa, de modo que el modelo acepta directamente la salida del cargador de datos.

El entrenamiento usa error cuadrático medio sobre la respuesta promediada por ensayos, optimizador AdamW con tasa de aprendizaje 0,001, decaimiento de peso 0,0001 y tamaño de lote 16. Se aplica parada temprana sobre la correlación cruda de validación: tras 25 épocas sin mejora la tasa de aprendizaje se reduce una vez (×0,2) y tras otras 25 épocas sin mejora termina la ejecución, conservando los mejores pesos en validación. Las respuestas se discretizan en bins de 5 ms. El modelo requiere deepSTRF >= 0.1.2 y se entrenó con la librería de desarrollo de otoño de 2026.

## Capacidades

- Predicción causal de respuestas neuronales auditivas a partir de audio (espectrogramas).
- Modelado de población: produce una salida por neurona, alineada con la población de 1344 neuronas del conjunto CRCNS-AA4.
- Evaluación cuantitativa por neurona mediante correlación corregida por ruido (cc_norm) y SNR de Sahani-Linden.
- Inferencia en modo evaluación reproducible con `from_pretrained` y el cargador de datos de deepSTRF.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No es un modelo multilingüe ni conversacional.

## Casos de uso

- Modelado de la respuesta auditiva en neurociencia: el modelo predice la tasa de disparo de cada neurona ante estímulos sonoros nuevos, lo que permite comparar hipótesis sobre mecanismos de codificación temporal en el palio auditivo del pinzón cebra.
- Línea base en benchmarks de encoding models: al ser la mejor arquitectura del benchmark de deepSTRF sobre CRCNS-AA4, sirve como referencia frente a la que medir arquitecturas alternativas (por ejemplo, modelos feedforward o transformers).
- Análisis de selectividad a estímulos vocales: evaluando las predicciones sobre canciones, llamadas y ruido se pueden estudiar diferencias de respuesta entre categorías de estímulo.
- Estudios de causalidad temporal: al ser un modelo causal, permite analizar cuánta información del pasado reciente del sonido es necesaria para explicar la respuesta en cada instante.
- Validación de pipelines de neurociencia computacional: el checkpoint y el código de carga reproducible facilitan comprobar que una implementación reproduce las métricas publicadas (cc_norm mediana de 0,832 en test).
- Docencia y prototipado en neurociencia: con 172.184 parámetros y pesos abiertos, es adecuado para experimentos académicos de bajo coste computacional en CPU o GPU modesta.
- Integración en estudios comparativos entre datasets: el split documenta solapamientos con CRCNS-AA2, lo que permite analizar generalización entre conjuntos de datos.

## Benchmarks y rendimiento

Evaluación sobre sonidos de test no vistos. Métrica: mediana sobre neuronas de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido). Neuronas puntuadas: correlación de test finita y SNR de Sahani-Linden > 0,01 (puerta del benchmark para este dataset).

| Neuronas | n | Este checkpoint (semilla 0) | Benchmark (media ± sd sobre semillas) |
|---|---|---|---|
| Todas las neuronas | 1007 | 0,832 | 0,833 ± 0,003 (5 semillas) |

Las puntuaciones de test por neurona están en `neurons.json`. El modelo es la mejor de las siete arquitecturas del benchmark de deepSTRF, significativamente mejor que cada una de las demás (test de Wilcoxon de rangos con signo bilateral entre neuronas, corregido por Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 172.184 parámetros en safetensors, los pesos ocupan menos de 1 MB en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente. No hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en hardware integrado.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas numéricas publicadas frente a modelos concretos fuera del benchmark de deepSTRF. Dentro de ese benchmark, StateNet es la mejor de las siete arquitecturas evaluadas sobre CRCNS-AA4. Como referencias conceptuales de la misma categoría (encoding models auditivos), se pueden citar:

| Modelo | Parámetros | Contexto | Rendimiento en CRCNS-AA4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) · CRCNS-AA4 | 172.184 | no disponible | cc_norm mediana 0,832 (test, semilla 0) | CC BY 4.0 | Pesos en Hugging Face |
| Otras seis arquitecturas del benchmark deepSTRF | no disponible | no disponible | Inferiores a StateNet (significativamente) | no disponible | no disponible |
| Arquitectura original de Rançon et al. (2025) | 7-10 canales ocultos (configuración original) | no disponible | no disponible | no disponible | Artículo publicado |

No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Limitaciones y advertencias

- Solo debe evaluarse sobre los sonidos de test o sobre sonidos nunca vistos: el split contiene 376 sonidos de entrenamiento, 50 de validación y 113 de test, y únicamente los de test están reservados.
- Solapamiento conocido: 6 sonidos de test son también sonidos de CRCNS-AA2 (listados en `split.json`, campo `cross_dataset_test_copies`); un modelo entrenado con ambos conjuntos los habría visto.
- Los datos CRCNS no se redistribuyen con el modelo y tienen términos propios (uso científico, sin redistribución, atribución a los contribuyentes y a CRCNS.org, cita de los artículos originales). Verificar el cumplimiento antes de cualquier uso.
- El modelo está ajustado a una única especie (pinzón cebra) y a un único conjunto de datos (CRCNS-AA4); no hay evidencia de generalización a otras especies, regiones cerebrales o condiciones de registro.
- Es un modelo causal por diseño; no captura dependencias futuras del estímulo, lo que puede limitar su ajuste si la respuesta neural depende de información posterior.
- No es un modelo de propósito general: no genera texto, no responde preguntas y no debe usarse fuera de tareas de predicción de respuestas neuronales.
- Riesgo de alucinación no aplicable en el sentido habitual; sí existe riesgo de extrapolación incorrecta si se aplica a estímulos o poblaciones fuera de la distribución de entrenamiento.
- La reproducibilidad depende de la versión de deepSTRF (>= 0.1.2) y del cargador de datos con los parámetros indicados (smooth=True, dt_ms=5, animales "all", estímulos song, call y mlnoise).

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-aa4
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AA4.html
- Artículo de la arquitectura original: Rançon U., Masquelier T., Cottereau B.R. (2025). Temporal recurrence as a general mechanism to explain neural responses in the auditory system. Communications Biology 8:1456. https://doi.org/10.1038/s42003-025-08858-3
- Dataset CRCNS-AA4: http://dx.doi.org/10.6080/K00C4T06
- Artículo del dataset: Elie J.E., Theunissen F.E. (2019). Simultaneous extracellular recordings of avian auditory neurons in zebra finches presented with all the repertoire of vocalizations used by this species for vocal communication. CRCNS.org.
- Artículo relacionado: Elie J.E., Theunissen F.E. (2015). Meaning in the avian auditory cortex: neural representation of communication calls. Eur J Neurosci. https://doi.org/10.1111/ejn.12812
- Términos de CRCNS: https://crcns.org/terms
