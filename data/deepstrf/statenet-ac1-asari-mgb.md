# deepSTRF/statenet-ac1-asari-mgb

## Resumen

StateNet (GRU) es un modelo de codificación neuronal (*encoding model*) preentrenado con la librería deepSTRF y ajustado sobre el conjunto de datos CRCNS-AC1 (Asari, MGB): registros de spikes en cell-attached del cuerpo geniculado medial (MGB) de rata, estimulada con sonidos naturales, con 13 neuronas. El modelo predice la respuesta dependiente del tiempo de cada neurona a partir del sonido de entrada, y es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Desarrollado por el proyecto deepSTRF, el modelo emplea una arquitectura StateNet basada en unidades recurrentes GRU con un codificador espectral localmente conectado, con un total de 44.799 parámetros (tier de tamaño S). En el benchmark interno de deepSTRF es la mejor de las siete arquitecturas evaluadas, con una mejora estadísticamente significativa frente a todas las demás (test de Wilcoxon signed-rank bilateral por neurona, corrección de Holm, alpha 0,05).

Su relevancia radica en que ofrece un modelo de referencia reproducible y ligero para neurociencia auditiva computacional: permite predecir respuestas neuronales a estímulos sonoros con un coste computacional mínimo y una ventana causal, lo que lo hace útil tanto para investigación como para validar pipelines de análisis de datos neurofisiológicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU) con codificador espectral localmente conectado |
| Parametros totales | 44.799 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre la serie temporal de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio auditivo, no de lenguaje) |
| Licencia | CC BY 4.0 (pesos); datos CRCNS con términos propios (uso científico) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una arquitectura recurrente basada en GRU diseñada para modelar respuestas neuronales en el sistema auditivo. En esta implementación de deepSTRF, el modelo incorpora un codificador espectral localmente conectado cuyo kernel y stride se fijan a partir del número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), reproduciendo las configuraciones publicadas. La anchura (canales ocultos C) se determina por el tier de tamaño del dataset: S = 7, M = 10, L = 14, XL = 20 (la versión original usaba 7-10). La salida es identidad (sin no linealidad de salida), con el sesgo de salida inicializado en la respuesta media de entrenamiento. La escala de entrada usada durante el entrenamiento (división por una desviación estándar global) está plegada en la primera capa.

El entrenamiento se realizó con pérdida MSE sobre la respuesta promediada por ensayos, optimizador AdamW (learning rate 0,001, weight decay 0,0001, batch size 1) y early stopping sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate una vez (×0,2), y 25 épocas adicionales sin mejora terminan el entrenamiento, conservando los pesos mejores en validación. Los bins de respuesta son de 10 ms y la entrada es un espectrograma. El modelo requiere deepSTRF >= 0.1.2. La arquitectura original procede de Rançon, Masquelier y Cottereau (2025), *Temporal recurrence as a general mechanism to explain neural responses in the auditory system*, Communications Biology 8:1456.

## Capacidades

- Predicción causal de respuestas neuronales dependientes del tiempo a partir de sonidos naturales (una predicción en t depende solo del sonido hasta t).
- Modelado de 13 neuronas del MGB de rata del dataset CRCNS-AC1 (Asari, MGB).
- Inferencia sobre espectrogramas con bins de respuesta de 10 ms.
- Integración con la librería deepSTRF mediante `StateNet.from_pretrained` y el loader `CRCNSAC1Dataset`.
- Evaluación reproducible con los ficheros `split.json`, `neurons.json` y `metadata.json` del repositorio.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes: es un modelo de codificación neuronal de dominio específico.

## Casos de uso

- Investigación en neurociencia auditiva computacional: usar el modelo para predecir la respuesta de neuronas del MGB a nuevos estímulos sonoros y comparar con registros experimentales, aprovechando su naturaleza causal para analizar la dependencia temporal de la respuesta.
- Validación de pipelines de análisis: servir como referencia reproducible (semilla 0, split documentado) para verificar que una instalación de deepSTRF >= 0.1.2 reproduce las puntuaciones por neurona del benchmark.
- Estudio de mecanismos de recurrencia temporal: emplear la arquitectura GRU para investigar cómo la recurrencia explica respuestas neuronales en el sistema auditivo, siguiendo el marco del paper original de Rançon et al. (2025).
- Benchmarking de arquitecturas de encoding: comparar nuevas arquitecturas de deepSTRF frente a StateNet, que es la mejor de las siete arquitecturas del benchmark (Wilcoxon con corrección de Holm, alpha 0,05).
- Análisis de selectividad espectral: inspeccionar las predicciones del codificador espectral localmente conectado para estudiar cómo distintas bandas de frecuencia contribuyen a la respuesta neuronal.
- Docencia y formación: utilizar el modelo como ejemplo ligero (44.799 parámetros) y bien documentado de encoding model causal en cursos de neurociencia computacional o machine learning aplicado a señales fisiológicas.

## Benchmarks y rendimiento

Mediana por neurona de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido). Neuronas evaluadas: todas las que tienen correlación de test finita. Evaluación sobre sonidos de test no vistos.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 13 | 0,468 | 0,453 ± 0,035 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. El split consta de 18 sonidos de entrenamiento, 2 de validación y 6 de test (`split.json`, por nombre de estímulo); solo los sonidos de test están reservados. No se conocen solapamientos entre test y entrenamiento (auditoría de contenido de cada sonido de test frente a los de entrenamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 44.799 parámetros el modelo ocupa del orden de decenas de KB en fp32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 4090) o CPU es suficiente para la inferencia.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: librería deepSTRF >= 0.1.2 con PyTorch (`StateNet.from_pretrained`), carga de pesos safetensors desde el Hub de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a modelos alternativos concretos en la información proporcionada. El benchmark de deepSTRF indica que StateNet es la mejor de las siete arquitecturas evaluadas (significativamente mejor que cada una de las otras, test de Wilcoxon signed-rank bilateral por neurona con corrección de Holm, alpha 0,05), pero no se detallan los nombres ni las puntuaciones de las otras seis arquitecturas.

| Modelo | Parametros | Contexto | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) · CRCNS-AC1 (Asari, MGB) | 44.799 | no disponible | 0,468 (seed 0); 0,453 ± 0,035 (5 seeds) | CC BY 4.0 | Hugging Face (deepSTRF/statenet-ac1-asari-mgb) |
| Otras arquitecturas del benchmark deepSTRF | no disponible | no disponible | inferiores a StateNet (significativo, Holm alpha 0,05) | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo predice respuestas de 13 neuronas del MGB de rata del dataset CRCNS-AC1; no es un modelo de lenguaje ni de propósito general.
- Dependencia de los datos CRCNS: los datos no se redistribuyen con el modelo y sus términos (CRCNS terms) restringen su uso a fines científicos, sin redistribución, con obligación de nombrar a los contribuyentes y a CRCNS.org y citar los papers originales.
- Licencia de los pesos: CC BY 4.0 permite uso comercial de los pesos, pero el uso de los datos subyacentes está restringido por los términos de CRCNS; conviene revisar la compatibilidad antes de cualquier aplicación productiva.
- Evaluación limitada: solo hay 6 sonidos de test y 13 neuronas; las métricas tienen alta incertidumbre (sd de 0,035 sobre 5 seeds en el benchmark).
- Riesgo de generalización fuera de dominio: el modelo está ajustado a sonidos naturales del experimento Asari/MGB; su comportamiento con otros estímulos, especies o regiones cerebrales no está documentado.
- Causalidad estricta: por diseño, la predicción en t no usa información futura; si la aplicación requiere modelos no causales, este checkpoint no es adecuado.
- Requiere deepSTRF >= 0.1.2 y el loader específico `CRCNSAC1Dataset` con los parámetros documentados (dt_ms=10.0, smooth=True, asari_level="segment", audio_fs=96000) para reproducir las puntuaciones.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-ac1-asari-mgb
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset CRCNS-AC1 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AC1.html
- Dataset CRCNS-AC1 (Asari, MGB): http://dx.doi.org/10.6080/K0KW5CXR
- Términos de CRCNS: https://crcns.org/terms
- Paper de la arquitectura original: Rançon U., Masquelier T., Cottereau B.R. (2025). Temporal recurrence as a general mechanism to explain neural responses in the auditory system. Communications Biology 8:1456. https://doi.org/10.1038/s42003-025-08858-3
- Paper del dataset: Asari H., Zador A.M. (2009). Long-lasting context dependence constrains neural encoding models in rodent auditory cortex. J Neurophysiol 102(5): 2638-2656. https://doi.org/10.1152/jn.00577.2009
- Referencia de la métrica cc_norm: Schoppe et al. (2016), citada en la model card.
