# deepSTRF/icnet-nat4

## Resumen

ICNet · NAT4 es un modelo de codificación neuronal (encoding model) entrenado con la librería deepSTRF para predecir la respuesta dependiente del tiempo de 1116 neuronas de la corteza auditiva de hurón (áreas A1 y PEG) ante estímulos de sonido natural. Lo desarrolla el proyecto deepSTRF y se publica en Hugging Face bajo licencia CC BY 4.0. El modelo resuelve un problema clásico de neurociencia computacional: dado un estímulo auditivo, estimar la tasa de disparo de cada neurona registrada, de forma causal (la predicción en el instante t depende solo del sonido hasta t).

La arquitectura es ICNet, una red convolucional con front-end tipo SincNet y un cuello de botella, adaptada por deepSTRF al muestreo del dataset (44,1 kHz) y a bins de respuesta de 10 ms. El checkpoint contiene 1.812.508 parámetros (tier L) y se distribuye en formato safetensors. Es relevante porque, según la model card, es la mejor de las siete arquitecturas del benchmark de deepSTRF en el área PEG (significativamente mejor que todas las demás) y está estadísticamente empatada con StateNet en A1.

No es un modelo de lenguaje: no genera texto ni código, sino predicciones de actividad neuronal. Su interés práctico está en la investigación en neurociencia auditiva y en el desarrollo de modelos predictivos de codificación sensorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (CNN con front-end SincNet y cuello de botella), causal |
| Parametros totales | 1.812.508 (tier L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de codificación; campo receptivo de 250 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de audio, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ICNet es una red convolucional causal con un front-end de filtros SincNet seguido de cinco capas de encoder y un cuello de botella. En esta adaptación de deepSTRF, la entrada es la forma de onda al muestreo propio del dataset (44.100 Hz) y los strides del encoder reparten los samples por bin de respuesta de la forma más uniforme posible entre las cinco capas. Se añade una layer norm causal después de cada convolución del encoder y del cuello de botella (la arquitectura original no la incluye), y los kernels están dimensionados para un campo receptivo de 250 ms (frente a los kernels de 64 taps del original). El cuello de botella es 4 veces más ancho en todos los tiers; el tier XL corresponde a los 48 filtros SincNet y 128 canales del original.

El entrenamiento usa la pérdida nativa de ICNet, log-verosimilitud negativa de Poisson, con AdamW (learning rate 0,0004, weight decay 0,0001, batch size 16). Se aplica early stopping sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate una vez (×0,2) y tras otras 25 sin mejora se detiene el entrenamiento, conservando los mejores pesos en validación. Los bins de respuesta son de 10 ms. El modelo se entrenó con la librería de desarrollo de deepSTRF del otoño de 2026 y se validó con la versión 0.1.2.

## Capacidades

- Predicción causal de la respuesta neuronal dependiente del tiempo a partir de audio, para 1116 neuronas de las áreas A1 y PEG de hurón.
- Salida alineada con los bins de respuesta del dataset (10 ms) y con las respuestas registradas.
- Evaluación por neurona: el modelo expone índices de salida por `cell_id`, de modo que varias instancias del dataset comparten las neuronas del modelo.
- Integración con el ecosistema deepSTRF (`ICNet.from_pretrained`, `NAT4Dataset`, `neural_collate`).
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Modelado predictivo de la corteza auditiva: dado un sonido natural, obtener la predicción de disparo de las neuronas de A1 y PEG para comparar con registros electrofisiológicos reales y estudiar qué características del estímulo explican la respuesta.
- Evaluación de hipótesis sobre codificación auditiva: usar las predicciones del modelo como línea base cuantitativa (correlación corregida por ruido, cc_norm) para medir si una manipulación experimental o un nuevo estímulo produce respuestas fuera de lo predicho.
- Benchmark de arquitecturas de encoding models: el checkpoint sirve como referencia de rendimiento (0,657 de mediana de cc_norm en test sobre 1083 neuronas) frente a la que comparar nuevas arquitecturas en el mismo split.
- Selección de estímulos para experimentos: predecir la respuesta de la población neuronal a sonidos candidatos antes de presentarlos en el laboratorio, para priorizar estímulos con mayor poder discriminativo.
- Desarrollo de modelos generalizables de codificación de sonido natural: el checkpoint permite reproducir el pipeline completo de deepSTRF sobre NAT4 y adaptarlo a otros datasets auditivos.
- Análisis de causalidad temporal: al ser un modelo causal, permite estudiar cuánto historial del sonido (hasta 250 ms de campo receptivo) es necesario para predecir la respuesta en cada instante.

## Benchmarks y rendimiento

Mediana sobre neuronas de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido), sobre sonidos de test no vistos. Se puntúan todas las neuronas con correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 1083 | 0,657 | 0,659 ± 0,002 (5 seeds) |
| Área A1 | 744 | 0,682 | 0,682 ± 0,004 (5 seeds) |
| Área PEG | 339 | 0,597 | 0,603 ± 0,004 (5 seeds) |

Según la model card, ICNet es la mejor de las siete arquitecturas del benchmark en A1 (estadísticamente empatada con StateNet) y la mejor en PEG (significativamente mejor que todas las demás; test de Wilcoxon signed-rank bilateral por neurona, corrección de Holm, alfa 0,05). Las puntuaciones de test por neurona están en `neurons.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 1,81 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el tamaño del modelo (1,81 M de parámetros), aunque la VRAM real dependerá del tamaño de los lotes de audio a 44,1 kHz.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card menciona que ICNet compite con otras seis arquitecturas del benchmark de deepSTRF, pero no detalla sus nombres, parámetros ni resultados individuales. StateNet es la única alternativa nombrada, con la que ICNet empata en A1 y a la que supera en PEG.

| Modelo | Parámetros | Contexto | Rendimiento (cc_norm, todas las neuronas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet · NAT4 (este) | 1.812.508 | campo receptivo 250 ms | 0,657 (test, seed 0) | CC BY 4.0 | Hugging Face |
| StateNet | no disponible | no disponible | empatado con ICNet en A1; inferior en PEG | no disponible | no disponible |
| Otras 5 arquitecturas del benchmark deepSTRF | no disponible | no disponible | inferiores a ICNet en PEG | no disponible | no disponible |

## Limitaciones y advertencias

- Solo los sonidos de test están realmente reservados: hay que evaluar el modelo únicamente sobre los sonidos de test o sobre sonidos que nunca haya visto.
- Solapamientos conocidos: los sonidos de NAT4 son el primer segundo de los sonidos de Espejo 2019, con splits congruentes (NAT4 train ⊂ Espejo train, NAT4 test ⊂ Espejo test). El extracto `cat668_rec7_ferret_oxford_male_chopped_excerpt2` (entrenamiento de NAT4) está dentro del sonido de test de Espejo `00Oxford_male2b`.
- El modelo está especializado en un único dataset (NAT4) y en las neuronas de ese registro; no se ha validado su generalización a otras especies, áreas o condiciones de registro.
- Es un modelo causal con campo receptivo de 250 ms: no captura dependencias del sonido más allá de esa ventana.
- No es un modelo de lenguaje ni de propósito general; no debe esperarse de él generación de texto, razonamiento ni capacidades multilingües.
- Licencia CC BY 4.0: el uso comercial está permitido, pero exige atribución y citar deepSTRF, el paper de la arquitectura original y los papers del dataset.
- El checkpoint corresponde a una única semilla (seed 0); el rendimiento del benchmark se reporta como media ± sd sobre 5 semillas, con variaciones de hasta ±0,004.
- La librería deepSTRF requerida (>= 0.1.2) es específica del proyecto; la integración con otros frameworks no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deepSTRF/icnet-nat4
- Documentación de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset NAT4 en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_NAT4.html
- Dataset NAT4 (Zenodo): https://doi.org/10.5281/zenodo.8044773
- Paper de la arquitectura original (Drakopoulos et al., 2025, Nature Machine Intelligence): https://doi.org/10.1038/s42256-025-01104-9
- Paper del dataset (Pennington y David, bioRxiv): https://doi.org/10.1101/2022.06.10.495698
- Paper del dataset (Pennington y David, 2023, PLoS Comput Biol): https://doi.org/10.1371/journal.pcbi.1011110
