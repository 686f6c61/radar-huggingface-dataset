# deepSTRF/statenet-ns1

## Resumen

StateNet (GRU) · NS1 es un modelo de codificación neuronal auditiva (encoding model) entrenado con la librería deepSTRF y ajustado al dataset NS1, que registra respuestas de 119 neuronas de la corteza auditiva primaria (A1) de hurón ante sonidos naturales. El modelo predice la respuesta de cada neurona a lo largo del tiempo a partir del espectrograma del estímulo sonoro, y es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Se trata de un modelo muy pequeño (38.843 parámetros, tier S) basado en una arquitectura recurrente de tipo GRU con un encoder espectral localmente conectado. Su relevancia radica en que, dentro del benchmark de deepSTRF, es la mejor de las siete arquitecturas evaluadas (significativamente mejor que todas las demás según un test de Wilcoxon de dos colas corregido por Holm, alfa 0,05), con una correlación mediana corregida por ruido de 0,813 en los sonidos de test reservados.

No es un modelo de lenguaje: no genera texto ni mantiene conversaciones. Es una herramienta de neurociencia computacional para modelar la respuesta neuronal auditiva, publicada bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU) con encoder espectral localmente conectado |
| Parametros totales | 38.843 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre series temporales; ventana definida por la arquitectura recurrente y el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una red recurrente basada en celdas GRU. La entrada es un espectrograma procesado por un encoder espectral localmente conectado cuyo kernel y stride se fijan según el número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), reproduciendo las configuraciones publicadas originalmente. La anchura (canales ocultos C) se establece por el tier de tamaño del dataset: S = 7, M = 10, L = 14, XL = 20; este checkpoint usa el tier S (C = 7). La salida es identidad (sin no linealidad de salida), con el sesgo de salida inicializado en la respuesta media de entrenamiento. La arquitectura original proviene de Rançon, Masquelier y Cottereau (2025), publicada en Communications Biology.

El entrenamiento usa error cuadrático medio sobre la respuesta promediada por ensayos, optimizador AdamW con learning rate 0,001, weight decay 0,0001 y batch size 1. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate (×0,2) y tras otras 25 sin mejora se detiene el entrenamiento, conservando los mejores pesos en validación. Las respuestas se binean a 5 ms y la entrada es un espectrograma; el escalado usado durante el entrenamiento (división por una desviación estándar global) está plegado en la primera capa, de modo que el modelo acepta directamente la salida del loader. Requiere deepSTRF >= 0.1.2.

## Capacidades

- Predicción de la respuesta neuronal dependiente del tiempo para cada una de las 119 neuronas del dataset NS1 a partir del sonido.
- Modelado causal: la predicción en el instante t solo depende del sonido hasta t, lo que permite aplicaciones en tiempo real.
- Codificación de estímulos auditivos naturales mediante espectrogramas.
- Evaluación con métricas de neurociencia (correlación corregida por ruido cc_norm, Schoppe et al. 2016).
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Modelado de la corteza auditiva primaria: el modelo predice la respuesta de 119 neuronas de A1 de hurón ante sonidos naturales, útil para estudiar qué características del estímulo explican la actividad neuronal y para comparar hipótesis de codificación.
- Análisis de campos receptivos temporales: al ser causal y recurrente, permite analizar cómo la respuesta en t integra información del pasado reciente del sonido, relevante para investigar mecanismos de integración temporal en el sistema auditivo.
- Benchmark de arquitecturas de encoding: sirve como referencia (mejor modelo del benchmark deepSTRF) contra el que comparar nuevas arquitecturas de codificación neuronal auditiva.
- Evaluación de modelos predictivos en neurociencia: con la métrica cc_norm y el split de test reservado, permite validar de forma reproducible modelos de respuesta neuronal sin fuga de datos (14 sonidos de entrenamiento, 3 de validación y 3 de test).
- Investigación en prótesis auditivas y estimulación: los modelos causales de respuesta neuronal auditiva pueden informar el diseño de estrategias de estimulación y codificación de sonido en implantes cocleares, aunque este checkpoint concreto está ajustado a datos de hurón y no a humanos.
- Docencia y reproducción de experimentos: al ser un modelo de 38.843 parámetros con código de carga en la model card, es adecuado para reproducir resultados publicados y para formación en neurociencia computacional con coste computacional mínimo.

## Benchmarks y rendimiento

Resultados en sonidos de test reservados (mediana sobre neuronas de la correlación corregida por ruido cc_norm; neuronas puntuadas: todas las que tienen correlación de test finita):

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 119 | 0,813 | 0,817 ± 0,007 (5 seeds) |

En el benchmark deepSTRF, StateNet es la mejor de las siete arquitecturas evaluadas, significativamente mejor que todas las demás (test de Wilcoxon de dos colas entre neuronas contra cada arquitectura, corregido por Holm, alfa 0,05). Las puntuaciones por neurona están en `neurons.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 38.843 parámetros el modelo ocupa del orden de decenas de kilobytes en float32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU (incluidas RTX 4090, A100, H100) o CPU es suficiente. No hay requisitos específicos publicados.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con PyTorch, cargando con `StateNet.from_pretrained("deepSTRF/statenet-ns1")`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la información proporcionada. La model card indica que StateNet es la mejor de las siete arquitecturas del benchmark deepSTRF, pero no detalla los nombres ni las métricas de las otras seis arquitecturas. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Rendimiento (cc_norm test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepSTRF/statenet-ns1 | 38.843 | no disponible | 0,813 (mediana, 119 neuronas) | CC BY 4.0 | Hugging Face |
| Otras arquitecturas del benchmark deepSTRF | no disponible | no disponible | inferiores (significativamente) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está ajustado a un único dataset (NS1, A1 de hurón, 119 neuronas, sonidos naturales) y no se ha validado en otras especies, áreas corticales ni condiciones experimentales.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero las predicciones fuera de la distribución de estímulos de entrenamiento (sonidos no naturales, otros niveles de ruido) pueden ser poco fiables.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas. El contexto temporal está limitado por la arquitectura recurrente y por el bineado de 5 ms usado en el entrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar deepSTRF, el artículo de la arquitectura original y los artículos del dataset NS1.
- Caveats para producción: el modelo solo debe evaluarse en los sonidos de test reservados o en sonidos nunca vistos (el split contiene 14 sonidos de entrenamiento, 3 de validación y 3 de test; solo los de test están reservados). La carga requiere deepSTRF >= 0.1.2 y el loader específico del dataset NS1; el escalado de entrada está plegado en la primera capa, por lo que alimentar el modelo con entradas no procesadas por el loader puede dar resultados incorrectos.
- El checkpoint corresponde a la seed 0; el rendimiento del benchmark se reporta como media ± sd sobre 5 seeds (0,817 ± 0,007), por lo que existe una variabilidad pequeña entre semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepSTRF/statenet-ns1
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset NS1 en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_NS1.html
- Dataset NS1 (OSF): https://osf.io/ayw2p/
- Artículo de la arquitectura original: Rançon U., Masquelier T., Cottereau B.R. (2025). Temporal recurrence as a general mechanism to explain neural responses in the auditory system. Communications Biology 8:1456. https://doi.org/10.1038/s42003-025-08858-3
- Artículo del dataset NS1: Harper N.S., Schoppe O., Willmore B.D.B., Cui Z.F., Schnupp J.W.H., King A.J. (2016). Network receptive field modeling reveals extensive integration and multi-feature selectivity in auditory cortical neurons. PLoS Comput Biol. https://doi.org/10.1371/journal.pcbi.1005113
- Artículo relacionado: Rahman M., Willmore B.D.B., King A.J., Harper N.S. (2019). A dynamic network model of temporal receptive fields in primary auditory cortex. PLoS Comput Biol. https://doi.org/10.1371/journal.pcbi.1006618
