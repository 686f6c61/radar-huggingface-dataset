# deepSTRF/icnet-ac1-wehr

## Resumen

ICNet (salida lineal) aplicado al dataset CRCNS-AC1 (Wehr, A1) es un modelo de codificación neuronal (encoding model) entrenado para predecir la respuesta eléctrica de 25 neuronas de la corteza auditiva primaria (A1) de rata ante sonidos naturales. Lo desarrolla el proyecto deepSTRF y se distribuye como checkpoint listo para usar dentro de la librería `deepSTRF` (>= 0.1.2). El modelo es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Se trata de una red convolucional pequeña (1.073.679 parámetros en el Hub; la model card indica 1.072.857 para la arquitectura) de la familia ICNet, originalmente propuesta por Drakopoulos et al. (2025) para modelar la codificación neural en el mesencéfalo auditivo. Esta variante adapta la arquitectura al dominio de potenciales de membrana con signo (whole-cell), eliminando la activación softplus final y entrenando con pérdida MSE sobre la respuesta promediada por ensayos.

Su relevancia es acotada pero específica: en el benchmark interno de deepSTRF el checkpoint empata estadísticamente con la mejor arquitectura evaluada (StateNet) según una prueba de Wilcoxon de rangos con signo corregida por Holm (alfa 0,05), lo que lo convierte en una referencia reproducible para investigaciones de neurociencia auditiva computacional y para validar pipelines de encoding models.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (CNN con filtros SincNet, capas de encoder y bottleneck, salida lineal) |
| Parametros totales | 1.073.679 (metadatos Hub); 1.072.857 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 250 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de lenguaje) |
| Licencia | CC BY 4.0 (pesos); los datos CRCNS tienen términos propios |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ICNet es una red convolucional causal compuesta por filtros SincNet en la primera capa, seguidas de capas de encoder y un bottleneck. En esta adaptación para deepSTRF se introducen varios cambios respecto a la arquitectura original: salida lineal (`non_negative_output=False`) porque los objetivos son potenciales de membrana con signo; entrada de forma de onda a la frecuencia de muestreo nativa del dataset (96.000 Hz); strides del encoder que reparten los samples por bin de respuesta de la forma más uniforme posible entre las 5 capas de encoder; una layer norm causal tras cada convolución de encoder y bottleneck (ausente en el original); y kernels dimensionados para un campo receptivo de 250 ms (frente a los kernels de 64 taps del original). El ancho de las capas lo fija el tier de tamaño del dataset: el tier XL corresponde a los 48 filtros SincNet y 128 canales del original, con un bottleneck 4 veces más ancho en cada tier.

El entrenamiento usa MSE sobre la respuesta promediada por ensayos, optimizador AdamW con learning rate 0,0004, weight decay 0,0001 y batch size 1. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate una vez (factor 0,2) y tras otras 25 sin mejora se detiene el entrenamiento, conservando los mejores pesos en validación. Los bins de respuesta son de 10 ms y la entrada de waveform es a 96.000 Hz. Los datos provienen de CRCNS-AC1 (Wehr, A1): 25 neuronas de rata A1, whole-cell membrane potential, sonidos naturales. El split es de 33 sonidos de entrenamiento, 4 de validación y 14 de test, por nombre de estímulo.

## Capacidades

- Predicción de la respuesta neuronal (potencial de membrana) de 25 neuronas de A1 de rata ante sonidos naturales, con resolución temporal de 10 ms.
- Modelado causal: la predicción en t depende solo del sonido hasta t.
- Entrada de waveform a 96.000 Hz directamente, sin extracción manual de características.
- Salida lineal con signo (apta para potenciales de membrana, no solo tasas de disparo).
- Evaluación por neurona con correlación corregida por el techo de ruido (cc_norm, Schoppe et al. 2016).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de codificación sensorial, no un modelo de lenguaje.

## Casos de uso

- Investigación en neurociencia auditiva: predecir la respuesta de neuronas de A1 a sonidos nuevos y comparar con registros experimentales para estudiar la linealidad de los campos receptivos corticales.
- Validación de pipelines de encoding models: usar el checkpoint como referencia reproducible (seed 0) frente a arquitecturas alternativas en el benchmark de deepSTRF.
- Análisis de selectividad a estímulos: evaluar qué sonidos naturales producen mayores respuestas predichas en neuronas concretas usando `neurons.json` para mapear índices a neuronas.
- Generación de hipótesis experimentales: estimar respuestas esperadas antes de diseñar nuevos experimentos de registro electrofisiológico.
- Benchmarking de arquitecturas: comparar nuevas arquitecturas contra ICNet en el mismo split (33/4/14) y la misma métrica cc_norm.
- Docencia y reproducción científica: el script de quick start permite reproducir las puntuaciones por neurona del benchmark con la librería deepSTRF >= 0.1.2.

## Benchmarks y rendimiento

Evaluación en sonidos de test held-out. Mediana sobre neuronas de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido). Neuronas puntuadas: todas las que tienen correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 24 | 0.367 | 0.387 ± 0.029 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. En el benchmark de deepSTRF el modelo empata estadísticamente con la mejor arquitectura (StateNet) según una prueba de Wilcoxon de rangos con signo bilateral entre neuronas, corregida por Holm con alfa 0,05.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~1,07 M de parámetros el modelo ocupa unos pocos MB en fp32 (aproximadamente 4,3 MB solo en pesos), más el coste de activaciones para entradas de waveform a 96 kHz.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU de gama media es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con varios GB de VRAM; también es viable en CPU para inferencia.
- Opciones de despliegue: la librería `deepSTRF` (>= 0.1.2) con `ICNet.from_pretrained` y PyTorch; no se documentan exportaciones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / campo receptivo | Rendimiento (cc_norm, mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet (este checkpoint) | 1.073.679 | 250 ms | 0.367 (seed 0) | CC BY 4.0 | Hugging Face (deepSTRF/icnet-ac1-wehr) |
| StateNet | no disponible | no disponible | 0.387 ± 0.029 (media sobre 5 seeds) | no disponible | benchmark deepSTRF |
| Otras arquitecturas del benchmark deepSTRF | no disponible | no disponible | empatadas estadísticamente con ICNet (Wilcoxon corregida por Holm, alfa 0,05) | no disponible | benchmark deepSTRF |

No se dispone de datos detallados de parámetros ni licencias de las arquitecturas comparadas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para el dataset CRCNS-AC1 (Wehr, A1): 25 neuronas de rata A1 con potencial de membrana whole-cell. No generaliza a otras especies, regiones cerebrales ni modalidades sin reentrenamiento.
- Solo los sonidos de test están held-out: debe evaluarse únicamente en los 14 sonidos de test o en sonidos nunca vistos. No se conocen solapamientos entre test y entrenamiento según la auditoría de contenido realizada.
- La métrica de rendimiento es la mediana sobre 24 neuronas con correlación finita; el rendimiento por neurona puede variar considerablemente.
- Los datos CRCNS no se redistribuyen con el modelo y tienen sus propios términos (uso científico únicamente, sin redistribución, citando a los contribuyentes y a CRCNS.org y los artículos originales).
- Los pesos se publican bajo CC BY 4.0, pero el uso de los datos subyacentes está restringido por los términos de CRCNS.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; el riesgo principal es la extrapolación fuera de la distribución de sonidos y condiciones de registro del dataset.
- Requiere `deepSTRF >= 0.1.2`; el modelo se entrenó con la librería de desarrollo de otoño de 2026 y se validó con 0.1.2.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-ac1-wehr
- Documentación de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AC1.html
- Paper de la arquitectura original: Drakopoulos F., Pellatt L., Sabesan S., Xia Y., Fragner T., Lesica N.A. (2025). Modelling neural coding in the auditory midbrain with high resolution and accuracy. Nature Machine Intelligence 7:1478-1493. https://doi.org/10.1038/s42256-025-01104-9
- Dataset CRCNS-AC1: http://dx.doi.org/10.6080/K0KW5CXR
- Términos de CRCNS: https://crcns.org/terms
- Paper del dataset: Machens C.K., Wehr M.S., Zador A.M. (2004). Linearity of cortical receptive fields measured with natural sounds. J Neurosci 24(5): 1089-1100. https://doi.org/10.1523/JNEUROSCI.4445-03.2004
