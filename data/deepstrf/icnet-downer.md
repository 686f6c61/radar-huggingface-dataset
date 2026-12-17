# deepSTRF/icnet-downer

## Resumen

ICNet · Downer 2025 es un modelo de codificación neuronal (encoding model) preentrenado dentro del ecosistema deepSTRF. No es un modelo de lenguaje: es una red neuronal convolucional que predice la respuesta dependiente del tiempo de 561 canales neuronales de la corteza auditiva del mono ardilla (squirrel monkey) a partir de una señal de audio. Lo desarrolla el proyecto deepSTRF y se distribuye como checkpoint listo para usar con la librería homónima (deepSTRF >= 0.1.2).

El modelo resuelve un problema concreto de neurociencia computacional: modelar cómo el sistema auditivo transforma estímulos sonoros en actividad neuronal, con causalidad estricta (la predicción en el instante t depende solo del sonido hasta t). Según la model card, es la mejor de las siete arquitecturas del benchmark de deepSTRF, con mejora estadísticamente significativa frente a todas las demás (test de Wilcoxon de rangos con signo bilateral por neurona, corrección de Holm, alfa 0,05).

Su relevancia es de nicho pero clara: ofrece un baseline reproducible y causal para experimentos de codificación auditiva, con 1.164.721 parámetros, entrada de waveform a 16 kHz y bins de respuesta de 10 ms, bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (CNN con front-end tipo SincNet y bottleneck), causal, con layer norm causal tras cada convolución de encoder y bottleneck |
| Parametros totales | 1.164.721 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 250 ms y bins de respuesta de 10 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería deepSTRF) |

## Arquitectura y entrenamiento

ICNet es una red convolucional de codificación auditiva con front-end de filtros SincNet, encoder de cinco capas y un bottleneck 4x más ancho en cada tier de tamaño. La adaptación de deepSTRF introduce tres cambios respecto a la arquitectura original de Drakopoulos et al. (2025): entrada de waveform a la frecuencia de muestreo del dataset con strides del encoder que reparten los samples por bin de respuesta lo más uniformemente posible entre las cinco capas; layer norm causal tras cada convolución de encoder y bottleneck (la original no la tenía) con kernels dimensionados para un campo receptivo de 250 ms (la original usaba kernels de 64 taps); y anchos fijados por el tier de tamaño del dataset (XL corresponde a los 48 filtros SincNet y 128 canales originales). Este checkpoint es de tier L.

El entrenamiento usa pérdida de log-verosimilitud Poisson negativa (objetivo nativo de ICNet), optimizador AdamW con learning rate 0,0004, weight decay 0,0001 y batch size 16. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora el learning rate se reduce una vez (x 0,2), y 25 épocas más sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. Los datos provienen del dataset Downer 2025 (electrofisiología multicanal de corteza auditiva de mono ardilla, estímulos TIMIT y vocalizaciones de mono), con 703 sonidos de entrenamiento, 78 de validación y 21 de test.

## Capacidades

- Predicción de la respuesta neuronal dependiente del tiempo de 561 canales de corteza auditiva a partir de audio.
- Codificación causal: la predicción en t depende solo del sonido hasta t.
- Procesamiento de waveform a 16 kHz con bins de respuesta de 10 ms.
- Evaluación por área cortical (A1, AL, CL, CPB, ML, R, RPB) mediante correlación corregida por ruido (cc_norm).
- Integración con la librería deepSTRF para carga, datasets y evaluación.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Modelado de codificación auditiva: usar el modelo para predecir respuestas neuronales a nuevos estímulos sonoros y comparar con registros reales, aprovechando su causalidad para analizar procesamiento temporal.
- Benchmark de arquitecturas: servir como referencia (mejor de siete arquitecturas en el benchmark) para evaluar nuevas propuestas de encoding models con la misma métrica cc_norm.
- Estudio por área cortical: analizar el rendimiento por área (A1 con 324 neuronas y cc_norm 0,720; ML con 73 neuronas y 0,618) para investigar diferencias funcionales entre regiones.
- Generación de respuestas sintéticas para aumento de datos: producir respuestas neuronales simuladas sobre estímulos TIMIT o vocalizaciones de mono para preentrenar o validar pipelines de análisis.
- Validación de pipelines de neurociencia: reproducir las puntuaciones de test por neurona (disponibles en neurons.json) para verificar la instalación de deepSTRF y la carga correcta del checkpoint.
- Investigación en procesamiento de voz biológicamente inspirado: extraer representaciones internas del modelo para estudiar cómo se codifica el habla en la corteza auditiva.
- Docencia y reproducibilidad: ejemplo autocontenido de encoding model causal con licencia abierta CC BY 4.0 para cursos de neurociencia computacional.

## Benchmarks y rendimiento

Mediana por neurona de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido), sobre sonidos de test no vistos.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd, 5 seeds) |
|---|---|---|---|
| Todas | 561 | 0,683 | 0,675 ± 0,005 |
| Área A1 | 324 | 0,720 | 0,714 ± 0,006 |
| Área AL | 5 | 0,520 | 0,555 ± 0,021 |
| Área CL | 1 | 0,366 | 0,361 ± 0,008 |
| Área CPB | 61 | 0,697 | 0,704 ± 0,013 |
| Área ML | 73 | 0,618 | 0,604 ± 0,018 |
| Área R | 37 | 0,482 | 0,481 ± 0,027 |
| Área RPB | 60 | 0,512 | 0,515 ± 0,017 |

## Requisitos de hardware

- VRAM estimada: muy baja; con 1,16 millones de parámetros el modelo ocupa unos pocos MB en fp32 (aproximadamente 4,7 MB de pesos), más activaciones mínimas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU para inferencia.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU dedicada.
- Opciones de despliegue: librería deepSTRF (PyTorch) con `ICNet.from_pretrained`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / campo receptivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| ICNet · Downer 2025 (este) | 1.164.721 | 250 ms, bins de 10 ms | CC BY 4.0 | Hugging Face, deepSTRF |
| Otras seis arquitecturas del benchmark deepSTRF | no disponible | no disponible | no disponible | benchmark deepSTRF |
| ICNet original (Drakopoulos et al. 2025) | no disponible | kernels de 64 taps | no disponible | paper Nature Machine Intelligence |

No se dispone de cifras individuales de las otras arquitecturas del benchmark en la información proporcionada; la model card solo indica que este checkpoint es significativamente mejor que las otras seis.

## Limitaciones y advertencias

- Solo debe evaluarse en los 21 sonidos de test de `split.json` o en sonidos nunca vistos; el resto fue usado en entrenamiento.
- El dataset es de una sola especie (mono ardilla) y de un único experimento (Downer 2025); la generalización a otras especies, sujetos o condiciones no está garantizada.
- Algunas áreas tienen muy pocas neuronas (AL: 5; CL: 1), por lo que sus métricas tienen alta incertidumbre.
- Riesgo de sobreajuste al dataset concreto y a la distribución de estímulos TIMIT y vocalizaciones de mono.
- No es un modelo de lenguaje: no genera texto ni soporta instrucciones.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar deepSTRF, el paper de la arquitectura y el dataset Downer 2025 (los autores del dataset piden citarlo explícitamente).
- Requiere deepSTRF >= 0.1.2; versiones anteriores pueden no reproducir las puntuaciones.
- No se documentan sesgos ni alucinaciones en el sentido habitual de modelos generativos, pero las predicciones son aproximaciones estadísticas de la actividad neuronal, no medidas reales.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-downer
- Documentación de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Downer2025.html
- Dataset Downer 2025 (Zenodo): https://doi.org/10.5281/zenodo.16175377
- Paper de la arquitectura original: https://doi.org/10.1038/s42256-025-01104-9
- Paper Deep neural networks explain spiking activity in auditory cortex: https://doi.org/10.1371/journal.pcbi.1013334
- Paper Temporally precise population coding of dynamic sounds by auditory cortex: https://doi.org/10.1152/jn.00709.2020
