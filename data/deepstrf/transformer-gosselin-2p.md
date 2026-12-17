# deepSTRF/transformer-gosselin-2p

## Resumen

`deepSTRF/transformer-gosselin-2p` es un modelo de codificación neuronal (encoding model) preentrenado que predice la respuesta dependiente del tiempo de 4.217 neuronas de la corteza auditiva de ratón a partir de un estímulo sonoro. Lo publica el proyecto deepSTRF y se ha ajustado sobre el conjunto de datos Gosselin 2025 (corteza auditiva, imagen de calcio de dos fotones con respuestas deconvolucionadas). No es un modelo generativo de lenguaje: es un modelo científico de predicción de respuestas neuronales, causal (la predicción en el instante t depende solo del sonido hasta t).

La arquitectura es un transformer con atención ventaneada sobre los últimos 250 ms, un token por frame, embedding posicional aprendido y mean pooling sobre tokens, con una salida monótona de doble exponencial por neurona. Con 341.235 parámetros (tier L, anchura de embedding 64, 4 cabezas, 2 capas), es un modelo muy pequeño que se ejecuta en CPU sin dificultad. Su relevancia radica en que, según la model card, es la mejor de las siete arquitecturas del benchmark de deepSTRF en este conjunto de datos, con mejora estadísticamente significativa frente a todas las demás (test de Wilcoxon de rangos con signo bilateral, corrección de Holm, alfa 0,05).

Se distribuye en formato safetensors bajo licencia CC BY 4.0 y requiere la librería `deepSTRF >= 0.1.2` para cargarse y para reproducir el pipeline de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención ventaneada (250 ms), 4 cabezas, 2 capas, embedding 64 (tier L), salida ParametricDoubleExponential por neurona |
| Parametros totales | 341.235 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atención de 250 ms (un token por frame; resolución de 5 ms) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de codificación auditiva, no de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura original de Rançon, Masquelier y Cottereau (2025), adaptada en deepSTRF: en cada paso temporal se aplica atención solo sobre los últimos 250 ms, con un token por frame, embedding posicional aprendido y mean pooling sobre los tokens (`Transformer(attention="windowed")`). La anchura de embedding depende del tier de tamaño (S 32, M 48, L 64, XL 96); este checkpoint es tier L, con 4 cabezas, 2 capas y anchura feed-forward de 2/3 del embedding. La salida por neurona es una doble exponencial monótona parametrizada (`ParametricDoubleExponential`).

El entrenamiento minimiza el error cuadrático medio sobre la respuesta promediada por ensayos, con AdamW (lr 0,001, weight decay 0,0001, batch size 16). El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate una vez (x 0,2) y tras otras 25 sin mejora se detiene, conservando los mejores pesos en validación. La entrada es un espectrograma con bins de respuesta de 5 ms; el escalado de entrada usado en entrenamiento (división por una desviación estándar global) está plegado en la primera capa, de modo que el modelo acepta directamente la salida del cargador de datos. El conjunto de datos tiene 4.217 neuronas y el split es de 230 sonidos de entrenamiento, 25 de validación y 52 de test, por nombre de estímulo.

## Capacidades

- Predicción causal de la respuesta neuronal (tasa de disparo deconvolucionada) a partir de un espectrograma de audio, con resolución temporal de 5 ms.
- Predicción simultánea de la población de 4.217 neuronas de la corteza auditiva del conjunto Gosselin 2025.
- Salida paramétrica monótona de doble exponencial por neurona, adecuada para modelar dinámicas de respuesta auditiva.
- Evaluación con métricas de neurociencia: correlación corregida por ruido (`cc_norm`, Schoppe et al. 2016) y SNR de Sahani-Linden.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, visión ni audio generativo; el audio es la entrada, no la salida.

## Casos de uso

- Modelado de la corteza auditiva: predecir la respuesta de poblaciones neuronales a estímulos sonoros nuevos para estudiar representaciones auditivas y comparar mecanismos de procesamiento.
- Benchmark de arquitecturas de codificación neuronal: usar este checkpoint como referencia (mejor arquitectura del benchmark deepSTRF en este dataset) frente a la que comparar modelos nuevos.
- Análisis de codificación sensorial: cuantificar qué características del sonido explican la respuesta neuronal mediante la correlación corregida por ruido por neurona (`neurons.json`).
- Evaluación reproducible en neurociencia computacional: el pipeline de la model card permite cargar el split y las neuronas exactas y reproducir las puntuaciones de test del benchmark.
- Selección de subpoblaciones neuronales: filtrar neuronas por SNR o por correlación de test para estudiar subconjuntos con respuesta fiable.
- Validación de pipelines de datos: comprobar que un cargador de datos de deepSTRF (espectrogramas, bins de 5 ms, frame pooling) produce entradas compatibles con modelos preentrenados.
- Docencia e investigación en modelos de encoding: ejemplo pequeño (341.235 parámetros) y ejecutable en CPU para ilustrar transformers con atención ventaneada en series temporales biológicas.

## Benchmarks y rendimiento

Resultados en sonidos de test no vistos (mediana sobre neuronas de la correlación corregida por ruido `cc_norm`; neuronas puntuadas: correlación de test finita y SNR de Sahani-Linden > 0,01).

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 2988 | 0,663 | 0,645 ± 0,016 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. Según la model card, este modelo es el mejor de las siete arquitecturas del benchmark, significativamente mejor que cada una de las demás (Wilcoxon bilateral, Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 341.235 parámetros en safetensors el modelo ocupa menos de 2 MB en pesos, por lo que la memoria la dominan los datos de entrada y las activaciones.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 4090) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en CPU; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: librería `deepSTRF >= 0.1.2` con `Transformer.from_pretrained(repo)` y `torch.utils.data.DataLoader`; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card indica que este checkpoint es el mejor de las siete arquitecturas del benchmark deepSTRF para el dataset Gosselin 2025, pero no se enumeran ni detallan las otras seis arquitecturas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento (cc_norm, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepSTRF/transformer-gosselin-2p | 341.235 | Ventana de atención de 250 ms | 0,663 (seed 0) | CC BY 4.0 | Hugging Face |
| Otras arquitecturas del benchmark deepSTRF | No disponible | No disponible | Inferior (significativamente peor, según la model card) | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de codificación neuronal específico del dataset Gosselin 2025 (corteza auditiva de ratón, 2-photon): no generaliza a otras especies, áreas cerebrales ni modalidades sin reentrenamiento.
- Solo los 52 sonidos de test están realmente retenidos: la model card advierte de evaluar únicamente en sonidos de test o en sonidos nunca vistos; no hay solapamientos conocidos entre test y entrenamiento según la auditoría de contenido.
- La predicción es causal y con atención limitada a 250 ms: no captura dependencias de largo plazo más allá de esa ventana.
- Las métricas dependen de la puerta de selección de neuronas (correlación de test finita y SNR de Sahani-Linden > 0,01); los resultados sobre otras subpoblaciones pueden diferir.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar deepSTRF, el paper de la arquitectura original y los papers del dataset.
- Requiere `deepSTRF >= 0.1.2`; el modelo se entrenó con la librería de desarrollo de otoño de 2026 y se validó con 0.1.2, por lo que versiones distintas pueden no reproducir las puntuaciones.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generación de texto, código o diálogo.
- Riesgo de alucinación: no aplica en el sentido de NLP; el riesgo es de mala especificación del pipeline de entrada (escalado, bins de 5 ms, frame pooling) que degrade las predicciones.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/transformer-gosselin-2p
- Paper de la arquitectura original: https://doi.org/10.1038/s42003-025-08858-3
- Dataset Gosselin 2025 (Zenodo): https://doi.org/10.5281/zenodo.17271813
- Paper del dataset: https://doi.org/10.1371/journal.pbio.3003452
- Documentación de la API de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.Transformer
- Página del dataset en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Gosselin_2025.html
