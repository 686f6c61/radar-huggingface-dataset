# deepSTRF/statenet-ac1-wehr

## Resumen

StateNet (GRU) es un modelo de codificación neuronal auditiva (encoding model) preentrenado con la librería deepSTRF y ajustado al conjunto de datos CRCNS-AC1 (experimento de Wehr, corteza auditiva A1 de rata). Predice la respuesta temporal de 25 neuronas (potencial de membrana de célula completa) ante sonidos naturales a partir de la señal acústica, con una arquitectura recurrente causal: la predicción en el instante t depende únicamente del sonido hasta t.

Con 45.819 parámetros, pertenece al nivel de tamaño S de deepSTRF y es el mejor de las siete arquitecturas del benchmark de deepSTRF (empatado estadísticamente con ICNet, test de Wilcoxon de rangos con signo bilateral corregido por Holm, alfa 0,05). Su relevancia radica en que proporciona una línea base reproducible y ligera para modelar la respuesta neural auditiva, con pesos liberados bajo CC BY 4.0 y un pipeline de evaluación integrado en deepSTRF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU recurrente con codificador espectral localmente conectado) |
| Parametros totales | 45.819 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre secuencias de audio; bins de 10 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 (pesos); los datos CRCNS tienen términos propios de uso científico |
| Formato de pesos | safetensors (librería deepSTRF) |

## Arquitectura y entrenamiento

StateNet es una red recurrente de tipo GRU precedida de un codificador espectral localmente conectado cuyo kernel y stride se fijan según el número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), reproduciendo las configuraciones publicadas por Rançon, Masquelier y Cottereau (Communications Biology, 2025). El ancho de canales ocultos C depende del nivel de tamaño del dataset: S=7, M=10, L=14, XL=20; este checkpoint usa el nivel S (C=7). La salida es identidad (sin no linealidad de salida), con el sesgo inicializado a la media de respuesta de entrenamiento.

El entrenamiento usa pérdida MSE sobre la respuesta promediada por ensayos, optimizador AdamW (lr 0,001, weight decay 0,0001, batch size 1) y early stopping sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce el lr a ×0,2 y tras otras 25 sin mejora se detiene, conservando los mejores pesos en validación. Los bins de respuesta son de 10 ms, la entrada es un espectrograma y el escalado de entrada (división por una desviación estándar global) está plegado en la primera capa. El split es de 33 sonidos de entrenamiento, 4 de validación y 14 de test, separados por nombre de estímulo; solo los sonidos de test están reservados.

## Capacidades

- Predicción causal de la respuesta neural (potencial de membrana) de 25 neuronas de A1 de rata ante sonidos naturales, en bins de 10 ms.
- Modelado de secuencias de audio con dependencia temporal mediante recurrencia GRU.
- Codificación espectral localmente conectada adaptada al número de bandas de frecuencia.
- Integración directa con el cargador de datos CRCNSAC1Dataset y el pipeline de evaluación de deepSTRF (>= 0.1.2).
- Evaluación por neurona con correlación corregida por ruido (cc_norm, Schoppe et al. 2016).
- No dispone de generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Modelado de la respuesta auditiva cortical: predecir la respuesta de cada neurona de A1 a sonidos naturales nuevos y comparar con registros experimentales para validar hipótesis sobre mecanismos de codificación temporal.
- Línea base en benchmarks de encoding models: usar este checkpoint como referencia (cc_norm mediano 0,384 en test) frente a arquitecturas alternativas en el benchmark de deepSTRF.
- Estudio de la recurrencia temporal: analizar cómo la dependencia causal del pasado mejora la predicción respecto a modelos feedforward, gracias a la arquitectura GRU con estado recurrente.
- Filtrado y análisis de estímulos: estimar qué características espectrales y temporales del sonido explican la respuesta de cada neurona, aprovechando el codificador espectral localmente conectado.
- Evaluación reproducible de neurociencia computacional: replicar los resultados del benchmark cargando el checkpoint con `StateNet.from_pretrained` y el split y las neuronas incluidos en el repositorio.
- Prototipado de modelos ligeros: con 45.819 parámetros, sirve como punto de partida para ajustar variantes (niveles M, L, XL) en datasets auditivos similares.

## Benchmarks y rendimiento

Mediana sobre neuronas de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido), evaluada en sonidos de test reservados.

| Neuronas | n | Este checkpoint (semilla 0) | Benchmark (media ± sd sobre semillas) |
|---|---|---|---|
| Todas las neuronas | 24 | 0,384 | 0,404 ± 0,018 (5 semillas) |

Las puntuaciones por neurona en test están en `neurons.json`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 45.819 parámetros el modelo ocupa menos de 1 MB en fp32, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU (incluidas RTX 4090, A100, H100) o CPU es suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en CPU.
- Opciones de despliegue: librería deepSTRF (>= 0.1.2) con PyTorch; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cc_norm mediano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) ac1-wehr | 45.819 | no disponible (bins de 10 ms) | 0,384 (test, semilla 0); benchmark 0,404 ± 0,018 | CC BY 4.0 | Hugging Face (deepSTRF/statenet-ac1-wehr) |
| ICNet (benchmark deepSTRF) | no disponible | no disponible | estadísticamente empatado con StateNet (Wilcoxon corregido por Holm, alfa 0,05) | no disponible | no disponible |
| Otras 5 arquitecturas del benchmark deepSTRF | no disponible | no disponible | inferiores a StateNet e ICNet | no disponible | no disponible |

No se dispone de datos detallados de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto); el riesgo es de predicción errónea fuera de la distribución de sonidos naturales del dataset CRCNS-AC1.
- Limitaciones de contexto o idioma: el modelo está ajustado a un único experimento (A1 de rata, 25 neuronas, sonidos naturales, bins de 10 ms) y no generaliza a otras especies, áreas corticales ni modalidades.
- Restricciones de licencia: los pesos son CC BY 4.0, pero los datos CRCNS-AC1 no se redistribuyen y sus términos aplican (uso científico exclusivo, sin redistribución, citar a los contribuyentes y a CRCNS.org y los artículos originales).
- Caveat para producción: evaluar solo con sonidos de test o nunca vistos; el split está en `split.json` y solo los sonidos de test están reservados.
- Requiere deepSTRF >= 0.1.2 y el cargador CRCNSAC1Dataset con los parámetros exactos indicados para reproducir las puntuaciones del benchmark.
- El número de neuronas puntuadas en test es 24 (de 25 en el dataset), solo aquellas con correlación finita.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-ac1-wehr
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset CRCNS-AC1 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AC1.html
- Artículo de la arquitectura original: https://doi.org/10.1038/s42003-025-08858-3
- Dataset CRCNS-AC1 (Wehr, A1): http://dx.doi.org/10.6080/K0KW5CXR
- Términos de CRCNS: https://crcns.org/terms
- Artículo de Machens, Wehr y Zador (2004): https://doi.org/10.1523/JNEUROSCI.4445-03.2004
