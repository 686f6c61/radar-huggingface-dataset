# deepSTRF/icnet-gosselin-ephys

## Resumen

ICNet · Gosselin 2025 (CN + IC spikes) es un modelo de codificación neuronal preentrenado dentro del ecosistema deepSTRF. Se trata de un modelo de codificación (encoding model) que predice la respuesta dependiente del tiempo de cada neurona del conjunto de datos Gosselin 2025 (núcleo coclear y colículo inferior de ratón, registrado con Neuropixels, 1972 neuronas) a partir de un estímulo sonoro. El modelo es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Lo desarrolla el proyecto deepSTRF y se distribuye en el Hub de Hugging Face bajo la librería `deepSTRF`. Con 5.931.380 parámetros (tier de tamaño L), este checkpoint es el mejor de las siete arquitecturas evaluadas en el benchmark de deepSTRF, con mejora estadísticamente significativa frente a cada una de las demás (test de Wilcoxon signed-rank bilateral por neurona, corrección de Holm, alfa 0,05).

Su relevancia radica en que permite reproducir y comparar modelos de codificación auditiva de forma estandarizada: el checkpoint se carga con `from_pretrained`, se alimenta con el loader oficial del dataset y reproduce las puntuaciones por neurona del benchmark. Es una pieza de investigación en neurociencia computacional, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (deepSTRF.models.audio.ICNet), red convolucional con encoder SincNet y cuello de botella; tier de tamano L |
| Parametros totales | 5.931.380 (5.932.416 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo causal con campo receptivo de 250 ms; entrada por ventana de estimulo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de neurociencia auditiva; no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria deepSTRF) |

## Arquitectura y entrenamiento

ICNet es una arquitectura convolucional de codificacion auditiva propuesta originalmente por Drakopoulos et al. (2025) en Nature Machine Intelligence. En esta adaptacion de deepSTRF, la entrada es la forma de onda a la frecuencia de muestreo nativa del dataset (128.000 Hz) y las zancadas (strides) del encoder reparten los muestras por bin de respuesta de la forma mas uniforme posible entre las 5 capas del encoder. Respecto al diseno original, se anade una capa de normalizacion causal tras cada convolucion de encoder y de cuello de botella (el original no la tiene), se dimensionan los kernels para un campo receptivo de 250 ms (frente a los kernels de 64 taps del original) y se fijan las anchuras segun el tier de tamano del dataset (XL corresponde a los 48 filtros SincNet y 128 canales originales; el cuello de botella es 4 veces mas ancho en todos los tiers).

El entrenamiento usa la perdida nativa de ICNet, el log-verosimilitud negativa de Poisson, con el optimizador AdamW (learning rate 0,0004, weight decay 0,0001, batch size 16). Se aplica early stopping sobre la correlacion cruda de validacion: tras 25 epocas sin mejora se reduce el learning rate una vez (x 0,2) y 25 epocas adicionales sin mejora terminan el entrenamiento, conservando los mejores pesos en validacion. Los bins de respuesta son de 5 ms y la entrada de forma de onda es a 128.000 Hz. Requiere deepSTRF >= 0.1.2; entrenado con la libreria de desarrollo de otono de 2026 y validado con 0.1.2.

## Capacidades

- Prediccion de la respuesta neuronal dependiente del tiempo de cada neurona a partir del estimulo sonoro (forma de onda).
- Modelo causal: la prediccion en t depende solo del sonido hasta t, lo que permite su uso en escenarios de procesamiento en tiempo real.
- Salida alineada con la respuesta real: el indice de salida k corresponde a `neurons[k]`, con indices de salida mapeados por `cell_id`.
- Evaluacion estandarizada sobre sonidos de test retenidos, con puntuaciones por neurona disponibles en `neurons.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio generativo; su unica modalidad de entrada es la forma de onda sonora y su salida es una tasa de disparo predicha.

## Casos de uso

- Evaluacion de modelos de codificacion auditiva: usar el checkpoint como referencia en el benchmark de deepSTRF para comparar nuevas arquitecturas con la mejor de las siete evaluadas, cargandolo con `from_pretrained` y alimentandolo con `Gosselin2025Dataset`.
- Analisis de selectividad neuronal en el nucleo coclear y el coliculo inferior: predecir respuestas por neurona y comparar con los registros reales para estudiar que caracteristicas del sonido explican la actividad en cada area (CN: 338 neuronas; IC: 173 neuronas en el conjunto de evaluacion).
- Estudios de decorrelacion de representaciones a lo largo de la via auditiva: el modelo permite cuantificar como cambia la prediccion de la respuesta entre CN e IC para los mismos estimulos, en linea con el objetivo del articulo de Gosselin et al. (2025).
- Diseno de estimulos y experimentos: usar el modelo causal para seleccionar sonidos que maximicen la diferencia de respuesta predicha entre neuronas o areas antes de realizar un registro real.
- Investigacion en procesamiento auditivo causal: aprovechar el campo receptivo de 250 ms y la causalidad del modelo para estudiar latencias y dependencias temporales de la respuesta neural.
- Reproducibilidad de resultados publicados: el checkpoint reproduce las puntuaciones por neurona del benchmark (cc_norm mediana de 0,813 en todas las neuronas), lo que permite verificar pipelines de evaluacion en neurociencia computacional.
- Docencia y formacion en neurociencia computacional: ejemplo completo de entrenamiento, evaluacion y carga de un encoding model con la libreria deepSTRF.

## Benchmarks y rendimiento

Evaluacion sobre sonidos de test retenidos. Metrica: mediana por neurona de la correlacion corregida por ruido cc_norm (Schoppe et al. 2016; correlacion cruda donde no se puede estimar el techo de ruido). Neuronas puntuadas: correlacion de test finita y SNR de Sahani-Linden > 0,01 (puerta del benchmark para este dataset).

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 511 | 0,813 | 0,812 ± 0,002 (5 seeds) |
| Area CN | 338 | 0,842 | 0,836 ± 0,003 (5 seeds) |
| Area IC | 173 | 0,764 | 0,767 ± 0,004 (5 seeds) |

Las puntuaciones de test por neurona estan en `neurons.json`. En el benchmark de deepSTRF, ICNet es la mejor de las siete arquitecturas evaluadas, significativamente mejor que cada una de las demas (Wilcoxon signed-rank bilateral por neurona, correccion de Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 5,93 millones de parametros en safetensors, el peso en precision completa es de aproximadamente 24 MB, por lo que la huella de memoria es muy reducida; la memoria efectiva dependera del tamano de lote y de la longitud de las ventanas de estimulo.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo, cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, por el reducido numero de parametros (5,93 M).
- Opciones de despliegue: libreria `deepSTRF >= 0.1.2` con `ICNet.from_pretrained(repo)` y `Gosselin2025Dataset`; carga de pesos en safetensors via `huggingface_hub`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de las otras seis arquitecturas del benchmark deepSTRF en la informacion proporcionada. La unica comparacion disponible es que ICNet es la mejor de las siete arquitecturas del benchmark, significativamente mejor que cada una de las demas (Wilcoxon signed-rank bilateral por neurona, correccion de Holm, alfa 0,05).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet · Gosselin 2025 (este checkpoint) | 5.931.380 | No disponible (campo receptivo de 250 ms) | cc_norm mediana 0,813 (todas las neuronas, n=511) | CC BY 4.0 | Hugging Face (deepSTRF/icnet-gosselin-ephys) |
| Otras seis arquitecturas del benchmark deepSTRF | No disponible | No disponible | Inferior a ICNet (significativamente) | No disponible | No disponible |
| Arquitectura original ICNet (Drakopoulos et al. 2025) | No disponible | No disponible | No disponible | No disponible | Paper Nature Machine Intelligence |

## Limitaciones y advertencias

- Solo los sonidos de test estan retenidos: el modelo debe evaluarse unicamente sobre sonidos de test o sobre sonidos que nunca haya visto; los sonidos de entrenamiento y validacion no son validos para medir generalizacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo esta ajustado a un unico dataset (raton, CN + IC, Neuropixels, 1972 neuronas) y a su configuracion experimental, por lo que no se garantiza su transferencia a otras especies, areas o condiciones de registro.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; el riesgo es de predicciones poco fiables fuera de la distribucion de estimulos del dataset.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la entrada es forma de onda a 128.000 Hz y la salida son bins de respuesta de 5 ms. El campo receptivo es de 250 ms y el modelo es causal.
- Restricciones de licencia: los pesos se publican bajo CC BY 4.0, que permite uso comercial con atribucion; es obligatorio citar deepSTRF, el articulo de la arquitectura original y el articulo del dataset. Los datos de entrenamiento (Gosselin 2025) tambien son CC BY 4.0.
- Caveats para produccion: requiere deepSTRF >= 0.1.2 y la descarga del dataset Gosselin 2025 para la evaluacion; el checkpoint fue entrenado con la libreria de desarrollo de otono de 2026 y validado con 0.1.2. El numero de parametros difiere ligeramente entre la model card (5.931.380) y los metadatos del Hub (5.932.416).
- No es un modelo de proposito general: no genera texto, codigo ni imagenes, y no soporta tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-gosselin-ephys
- Documentacion de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Pagina del dataset en la documentacion de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Gosselin_2025.html
- Articulo de la arquitectura original (Drakopoulos et al., 2025, Nature Machine Intelligence 7:1478-1493): https://doi.org/10.1038/s42256-025-01104-9
- Articulo del dataset (Gosselin et al., 2025, PLOS Biology 23(10): e3003452): https://doi.org/10.1371/journal.pbio.3003452
- Datos de entrenamiento (Zenodo): https://doi.org/10.5281/zenodo.17271813
