# deepSTRF/transformer-bagur-2p

## Resumen

`deepSTRF/transformer-bagur-2p` es un modelo de codificación neuronal (encoding model) entrenado para predecir la respuesta temporal de neuronas del sistema auditivo a partir de un estímulo sonoro. Lo desarrolla el proyecto deepSTRF y está ajustado sobre el conjunto de datos Bagur 2025 (registros de dos fotones en soma de corteza auditiva, botones talámicos en AC y soma del colículo inferior de ratón; 29.319 ROIs). El modelo es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Se trata de un transformer con atención ventaneada de 250 ms (un token por frame, embedding posicional aprendido y mean pooling sobre tokens), con 3.069.251 parámetros en el tier de tamaño XL. En el benchmark de deepSTRF es la mejor de las siete arquitecturas evaluadas, con diferencias estadísticamente significativas frente a todas las demás (test de Wilcoxon signed-rank bilateral por neurona, corrección de Holm, alfa 0,05).

Su relevancia es de nicho pero clara: no es un modelo generativo de propósito general, sino una herramienta de neurociencia computacional para modelar la codificación sensorial auditiva, con pesos abiertos bajo CC BY 4.0 y un pipeline reproducible mediante la librería deepSTRF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención ventaneada (250 ms), 4 cabezas, 2 capas, feed-forward de 2/3 del ancho de embedding |
| Parametros totales | 3.069.251 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 250 ms de audio (ventana de atención; un token por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de codificación auditiva, no lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `deepSTRF.models.audio.Transformer` en configuración `attention="windowed"`. En cada paso temporal la atención se restringe a los últimos 250 ms, con un token por frame, embedding posicional aprendido y mean pooling sobre tokens. El ancho de embedding depende del tier de tamaño (S 32, M 48, L 64, XL 96); este checkpoint usa XL (96), con 4 cabezas, 2 capas y feed-forward de 2/3 del ancho de embedding. La salida es una doble exponencial monótona por neurona (`ParametricDoubleExponential`). La arquitectura original proviene de Rançon, Masquelier y Cottereau (2025), *Communications Biology* 8:1456.

El entrenamiento usa error cuadrático medio sobre la respuesta promediada por ensayos, optimizador AdamW con learning rate 0,001, weight decay 0,0001 y batch size 1. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora el learning rate se reduce una vez (×0,2) y tras otras 25 sin mejora se detiene el entrenamiento, conservando los mejores pesos en validación. La entrada es un espectrograma con bins de respuesta de 5 ms; el escalado de entrada usado en entrenamiento (división por una desviación estándar global) está plegado en la primera capa, de modo que el modelo acepta directamente la salida del loader. Requiere deepSTRF >= 0.1.2.

## Capacidades

- Predicción causal de la respuesta neuronal tiempo a tiempo a partir de un estímulo sonoro (espectrograma).
- Modelado poblacional: predice simultáneamente la actividad de miles de neuronas (hasta 19.569 neuronas evaluadas en test).
- Salida a resolución de 5 ms, agregable a frames de imagen mediante `frame_pool` para alinearse con las respuestas de imagen.
- Integración nativa con el ecosistema deepSTRF: carga con `from_pretrained`, datasets (`Bagur2025Dataset`), utilidades de collate y métricas.
- Evaluación reproducible mediante `split.json` (nombres de estímulos) y `neurons.json` (índice de salida por neurona y scores por neurona).
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni multilingüismo.

## Casos de uso

- Modelado de codificación auditiva en neurociencia: predecir la respuesta de poblaciones neuronales de AC, IC y TH ante nuevos estímulos sonoros para estudiar qué características del sonido codifica cada área, aprovechando la causalidad del modelo.
- Evaluación de hipótesis sobre mecanismos temporales: al comparar arquitecturas con y sin recurrencia temporal, el modelo sirve como referencia para testar si la recurrencia temporal explica las respuestas del sistema auditivo.
- Diseño de experimentos de estimulación: seleccionar estímulos sonoros candidatos maximizando la varianza predicha en una subpoblación de neuronas antes de realizar el experimento real.
- Análisis de diferencias entre áreas: usar las predicciones por área (AC, IC, TH) para cuantificar qué áreas se predicen mejor (TH obtiene 0,708 frente a AC 0,635 e IC 0,629 en cc_norm mediano).
- Benchmarking de nuevas arquitecturas: servir como baseline fuerte (mejor de siete arquitecturas en el benchmark deepSTRF) contra el que comparar modelos propuestos con el mismo protocolo de test.
- Integración en pipelines de análisis de datos de dos fotones: alineación de predicciones de 5 ms con frames de imagen mediante `frame_pool` para análisis conjuntos de respuesta y estímulo.

## Benchmarks y rendimiento

Correlación cc_norm mediana por neurona (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido) sobre sonidos de test no vistos. Neuronas puntuadas: correlación de test finita y SNR de Sahani-Linden > 0,01.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd, 5 seeds) |
|---|---|---|---|
| Todas | 19569 | 0,640 | 0,642 ± 0,005 |
| Área AC | 13986 | 0,635 | 0,638 ± 0,006 |
| Área IC | 4087 | 0,629 | 0,634 ± 0,010 |
| Área TH | 1496 | 0,708 | 0,695 ± 0,009 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 3,07 M de parámetros los pesos en fp32 ocupan aproximadamente 12 MB, más el estado de activaciones de la ventana de atención de 250 ms. Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente (RTX 4090, A100, H100 son sobredimensionadas para este modelo).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: librería deepSTRF (>= 0.1.2) con PyTorch; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El modelo pertenece al benchmark de deepSTRF, donde se compara con otras seis arquitecturas de codificación auditiva. No se dispone de los nombres ni resultados de esas seis arquitecturas en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| deepSTRF/transformer-bagur-2p | 3.069.251 | 250 ms (atención ventaneada) | CC BY 4.0 | Hugging Face |
| Otras 6 arquitecturas del benchmark deepSTRF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específico del dataset Bagur 2025 (2-photon): las predicciones solo son válidas para las neuronas y condiciones de ese conjunto; no generaliza a otros registros sin reentrenamiento.
- Solo debe evaluarse en los sonidos de test (29 sonidos) según `split.json`; los 98 sonidos de entrenamiento y 13 de validación no son held-out.
- La salida está restringida a las neuronas incluidas en `neurons.json` y al orden de salida indicado por `output_index`.
- Es un modelo causal con ventana de atención de 250 ms: no captura dependencias más allá de ese horizonte temporal.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de extrapolación incorrecta ante estímulos fuera de la distribución de entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar deepSTRF, el paper de la arquitectura original y el paper del dataset.
- Requiere deepSTRF >= 0.1.2; entrenado con la librería de desarrollo de otoño de 2026 y validado con 0.1.2, por lo que versiones distintas pueden no reproducir los scores.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/transformer-bagur-2p
- Documentación de la API del modelo: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.Transformer
- Página del dataset en la documentación: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Bagur_2025.html
- Paper de la arquitectura original: https://doi.org/10.1038/s42003-025-08858-3
- Dataset Bagur 2025 (Zenodo): https://doi.org/10.5281/zenodo.13941450
- Paper del dataset Bagur 2025: https://doi.org/10.1126/sciadv.adr6214
