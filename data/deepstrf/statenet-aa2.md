# deepSTRF/statenet-aa2

## Resumen

StateNet (GRU) es un modelo de codificación neuronal profunda (deepSTRF encoding model) entrenado sobre el dataset CRCNS-AA2, que recoge respuestas de 483 neuronas auditivas de pinzón cebra macho en las áreas MLd, OV, Field L y CM. El modelo predice la respuesta dependiente del tiempo de cada neurona a partir de la señal sonora, y lo hace de forma causal: la predicción en el instante t depende únicamente del sonido hasta t. Lo desarrolla el proyecto deepSTRF y se distribuye como checkpoint preentrenado en Hugging Face.

Con 93.833 parámetros, es un modelo pequeño (tier M dentro de la escala de deepSTRF) basado en una arquitectura recurrente con encoder espectral localmente conectado. Su relevancia radica en que es la mejor de las siete arquitecturas del benchmark deepSTRF, con diferencias estadísticamente significativas frente a todas las demás (test de Wilcoxon bilateral corregido por Holm, alfa 0,05), y en que reproduce fielmente las puntuaciones publicadas en el artículo original de Rançon, Masquelier y Cottereau (2025).

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene capacidades multilingües. Es una herramienta de neurociencia computacional orientada a modelar la respuesta neural auditiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU) con encoder espectral localmente conectado |
| Parametros totales | 93.833 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre ventana temporal de sonido; bins de respuesta de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una red recurrente de tipo GRU precedida de un encoder espectral localmente conectado. El kernel y el stride del encoder se fijan a partir del número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), lo que reproduce las configuraciones del artículo original. La anchura (canales ocultos C) depende del tier de tamaño del dataset: S = 7, M = 10, L = 14, XL = 20; este checkpoint usa tier M (C = 10). La salida es identidad, sin no linealidad final, con el sesgo de salida inicializado en la respuesta media de entrenamiento. La escala de entrada usada durante el entrenamiento (división por una desviación estándar global) está plegada en la primera capa, de modo que el modelo acepta directamente la salida del loader.

El entrenamiento usa error cuadrático medio sobre la respuesta promediada por ensayos, optimizador AdamW con learning rate 0,001, weight decay 0,0001 y batch size 1. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora el learning rate se reduce una vez (×0,2), y 25 épocas adicionales sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. La entrada es un espectrograma y las respuestas se discretizan en bins de 5 ms. Requiere deepSTRF >= 0.1.2.

Los datos de entrenamiento provienen de CRCNS-AA2 (Theunissen et al., 2011): registros de unidad única en múltiples áreas auditivas de pinzón cebra macho, con estímulos de canto y ripples. El split comprende 72 sonidos de entrenamiento, 16 de validación y 27 de test, definidos por nombre de estímulo en `split.json`.

## Capacidades

- Predicción causal de la respuesta neural dependiente del tiempo de 483 neuronas a partir de la señal sonora.
- Modelado de respuestas en cinco áreas o categorías: CM, L (con subáreas L1, L2a, L2b, L3), OV, mld y neuronas sin asignar ("None").
- Codificación de estímulos auditivos de canto y ripples (conspectíficos, flatrip, songrip).
- Evaluación por neurona individual mediante correlación corregida por ruido (cc_norm, Schoppe et al. 2016).
- Integración con la librería deepSTRF mediante `from_pretrained` y el loader `CRCNSAA2Dataset`.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Modelado de la respuesta auditiva en neurociencia: el modelo predice la actividad de 483 neuronas de pinzón cebra ante sonidos nuevos, lo que permite estudiar cómo el sistema auditivo codifica estímulos complejos como el canto.
- Evaluación de hipótesis sobre mecanismos de recurrencia temporal: al ser causal y recurrente, permite comparar el efecto de la recurrencia frente a arquitecturas feedforward en la explicación de respuestas neurales.
- Generación de predicciones sintéticas para diseño experimental: los investigadores pueden simular respuestas neuronales esperadas ante estímulos candidatos antes de realizar registros, reduciendo el número de experimentos necesarios.
- Benchmarking de nuevas arquitecturas de codificación: el checkpoint sirve como referencia (cc_norm mediana de 0,753 en test) contra la que comparar modelos propios en el mismo split.
- Análisis por área cerebral: el modelo permite comparar la calidad de predicción entre áreas (OV con 0,838 frente a L3 con 0,630), lo que ayuda a identificar qué regiones son más difíciles de modelar.
- Reproducibilidad de resultados publicados: el checkpoint reproduce las puntuaciones por neurona del benchmark, útil para validar pipelines de análisis propios frente a los resultados de Rançon et al. (2025).
- Estudio de la codificación de estímulos específicos: al estar entrenado con cantos conspectíficos y ripples, permite analizar qué características acústicas impulsan la respuesta en cada neurona.

## Benchmarks y rendimiento

Correlación mediana por neurona de cc_norm (correlación corregida por ruido, Schoppe et al. 2016) en sonidos de test no vistos. Se puntúan todas las neuronas con correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 483 | 0,753 | 0,749 ± 0,004 (5 seeds) |
| Área CM | 36 | 0,714 | 0,715 ± 0,007 (5 seeds) |
| Área L | 29 | 0,687 | 0,705 ± 0,011 (5 seeds) |
| Área L1 | 17 | 0,736 | 0,738 ± 0,019 (5 seeds) |
| Área L2a | 51 | 0,714 | 0,718 ± 0,011 (5 seeds) |
| Área L2b | 42 | 0,693 | 0,691 ± 0,008 (5 seeds) |
| Área L3 | 47 | 0,630 | 0,643 ± 0,014 (5 seeds) |
| Área None | 66 | 0,726 | 0,716 ± 0,006 (5 seeds) |
| Área OV | 59 | 0,838 | 0,841 ± 0,003 (5 seeds) |
| Área mld | 136 | 0,785 | 0,783 ± 0,004 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. El modelo es el mejor de las siete arquitecturas del benchmark deepSTRF, con diferencia significativa frente a todas las demás (Wilcoxon bilateral por neuronas, corrección de Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 93.833 parámetros el modelo ocupa menos de 1 MB en fp32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) o CPU es suficiente. El cuello de botella no es el modelo sino la carga de datos y espectrogramas.
- Cabe en cualquier GPU consumer, incluidas integradas.
- Opciones de despliegue: librería deepSTRF (>= 0.1.2) con PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints individuales en la información proporcionada. El benchmark deepSTRF compara siete arquitecturas, pero solo se detalla el resultado agregado de StateNet como mejor arquitectura, sin cifras por arquitectura alternativa.

| Modelo | Parámetros | Contexto | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) · CRCNS-AA2 | 93.833 | no disponible | 0,753 (test, 483 neuronas) | cc-by-4.0 | Hugging Face (deepSTRF/statenet-aa2) |
| Otras arquitecturas del benchmark deepSTRF | no disponible | no disponible | inferiores a StateNet (significativamente) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre CRCNS-AA2 (483 neuronas de pinzón cebra); no generaliza a otras especies, áreas cerebrales ni datasets sin reentrenamiento.
- Solo los 27 sonidos de test están realmente reservados; evaluar con sonidos de entrenamiento o validación produce resultados inflados.
- Solapamientos conocidos en el split: dos de las 29 entradas de test del benchmark son copias de sonidos de entrenamiento de la neurona `rr3334_2_B` (marcadas `also_in_train`), y 9 sonidos de test son también sonidos de CRCNS-AA4 (`cross_dataset_test_copies`); un modelo entrenado con ambos datasets los habría visto.
- El modelo es causal por diseño: no puede usar información futura del estímulo, lo que limita su precisión en respuestas que dependen de contexto posterior.
- El área L3 presenta el rendimiento más bajo (0,630), por lo que las predicciones en esa subárea son menos fiables.
- Licencia cc-by-4.0 para el checkpoint, pero los datos CRCNS-AA2 tienen sus propios términos de uso (CRCNS terms) que deben respetarse.
- No es un modelo de lenguaje: no debe usarse para tareas de generación de texto, código, razonamiento ni visión.
- Requiere deepSTRF >= 0.1.2; versiones anteriores pueden no reproducir las puntuaciones del benchmark.
- Riesgo de alucinación no aplicable en el sentido habitual, pero las predicciones son estimaciones estadísticas de respuestas neurales y no deben interpretarse como medidas fisiológicas reales.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-aa2
- Documentación de la API de StateNet: https://deepstf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Artículo original: Rançon U., Masquelier T., Cottereau B.R. (2025). Temporal recurrence as a general mechanism to explain neural responses in the auditory system. Communications Biology 8:1456. https://doi.org/10.1038/s42003-025-08858-3
- Dataset CRCNS-AA2: https://doi.org/10.6080/K0JW8BSC
- Referencia de la métrica cc_norm: Schoppe et al. (2016)
