# deepSTRF/statenet-nat4

## Resumen

StateNet (GRU) · NAT4 es un modelo de codificación neuronal preentrenado que forma parte del ecosistema deepSTRF. Lo desarrolla el proyecto deepSTRF y predice la respuesta dependiente del tiempo de 1116 neuronas auditivas (corteza A1 y PEG de hurón) a partir de sonidos naturales. Se trata de un modelo de codificación (encoding model), no de un modelo generativo de lenguaje: su tarea es mapear un estímulo auditivo a la actividad neuronal.

El modelo emplea una arquitectura recurrente con compuertas (GRU) precedida de un codificador espectral conectado localmente, con 169.312 parámetros en el nivel de tamaño L (14 canales ocultos). Es causal: la predicción en el instante t depende únicamente del sonido hasta t. En el benchmark de deepSTRF, el modelo está estadísticamente empatado con la mejor arquitectura en A1 (ICNet) y significativamente por debajo de ICNet en PEG.

Su relevancia radica en que ofrece un punto de referencia reproducible y ligero para modelar la codificación auditiva natural, con pesos abiertos bajo licencia CC BY 4.0 y métricas por neurona publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU) con codificador espectral conectado localmente |
| Parametros totales | 169.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre estímulos auditivos; bins de respuesta de 10 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de codificación auditiva, no de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una red recurrente con compuertas (GRU) que procesa espectrogramas de sonido. Incluye un codificador espectral conectado localmente cuyo kernel y stride se fijan según el número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), reproduciendo las configuraciones publicadas. El ancho (canales ocultos C) depende del nivel de tamaño del dataset: S 7, M 10, L 14, XL 20; este checkpoint usa el nivel L (C = 14). La salida es lineal (identidad, sin no linealidad) y el sesgo de salida se inicializa en la media de respuesta de entrenamiento.

El entrenamiento minimiza el error cuadrático medio sobre la respuesta promediada por ensayos, con AdamW (lr 0.001, weight decay 0.0001, batch size 16). Se aplica early stopping sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate (×0.2) y tras otras 25 sin mejora se detiene el entrenamiento, conservando los mejores pesos en validación. La entrada es un espectrograma con bins de respuesta de 10 ms; el escalado de entrada (división por una desviación estándar global) está plegado en la primera capa. Requiere deepSTRF >= 0.1.2.

## Capacidades

- Predicción causal de la respuesta neuronal dependiente del tiempo a partir de sonidos naturales.
- Codificación de poblaciones neuronales en dos áreas auditivas (A1 y PEG) con un único modelo.
- Salida alineada temporalmente con las respuestas reales (bins de 10 ms).
- Evaluación mediante correlación corregida por ruido (cc_norm, Schoppe et al. 2016).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Modelado de la codificación auditiva: usar el modelo para predecir respuestas neuronales a sonidos naturales y comparar con registros reales en A1 y PEG.
- Benchmark de arquitecturas de encoding models: servir de referencia reproducible (pesos abiertos, métricas por neurona en `neurons.json`) frente a nuevas arquitecturas.
- Estudios de causalidad temporal: al ser causal, permite analizar cómo la información acústica pasada determina la respuesta en cada instante.
- Validación de pipelines de neurociencia computacional: integrarse en flujos de deepSTRF para cargar datos NAT4, hacer inferencia y calcular cc_norm.
- Investigación sobre procesamiento auditivo jerárquico: comparar el rendimiento entre áreas (A1 vs PEG) para estudiar diferencias de codificación.
- Docencia y prototipado: modelo ligero (169.312 parámetros) adecuado para experimentos reproducibles en entornos con recursos limitados.

## Benchmarks y rendimiento

Mediana sobre neuronas de la correlación corregida por ruido cc_norm en sonidos de test no vistos (checkpoint semilla 0):

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd, 5 semillas) |
|---|---|---|---|
| Todas las neuronas | 1083 | 0.652 | 0.649 ± 0.002 |
| Área A1 | 744 | 0.679 | 0.676 ± 0.003 |
| Área PEG | 339 | 0.591 | 0.587 ± 0.003 |

En el benchmark de deepSTRF, el modelo está estadísticamente empatado con la mejor arquitectura en A1 (ICNet) y significativamente por debajo de ICNet en PEG (test de Wilcoxon de rangos con signo bilateral, corrección de Holm, alpha 0.05).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (modelo de 169.312 parámetros; cabe holgadamente en cualquier GPU consumer).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU (RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, en todas las actuales y en modelos integrados.
- Opciones de despliegue: librería deepSTRF (`StateNet.from_pretrained`), PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Rendimiento (A1 / PEG, cc_norm) | Licencia |
|---|---|---|---|---|
| StateNet (GRU) · NAT4 (este) | 169.312 | Encoding auditivo | 0.679 / 0.591 | CC BY 4.0 |
| ICNet (mejor arquitectura del benchmark) | no disponible | Encoding auditivo | mejor en A1 (empate) y significativamente mejor en PEG | no disponible |
| Otras arquitecturas del benchmark deepSTRF | no disponible | Encoding auditivo | por debajo o empatadas | no disponible |

No se dispone de datos detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo los sonidos de test están reservados: debe evaluarse únicamente en sonidos de test o nunca vistos.
- Solapamientos conocidos: los sonidos de NAT4 son el primer segundo de los sonidos de Espejo 2019, con particiones congruentes; el fragmento `cat668_rec7_ferret_oxford_male_chopped_excerpt2` (entrenamiento NAT4) está dentro del sonido de test de Espejo `00Oxford_male2b`.
- Rendimiento significativamente inferior a ICNet en el área PEG.
- Modelo específico de codificación auditiva en hurón (A1 y PEG); no generaliza a otras tareas ni modalidades.
- Requiere deepSTRF >= 0.1.2 para reproducir las métricas del benchmark.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar deepSTRF, el artículo de la arquitectura original y los artículos del dataset.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero las predicciones están limitadas al dominio de sonidos naturales de NAT4.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-nat4
- Artículo de la arquitectura original: https://doi.org/10.1038/s42003-025-08858-3
- Dataset NAT4: https://doi.org/10.5281/zenodo.8044773
- Artículo del dataset (bioRxiv): https://doi.org/10.1101/2022.06.10.495698
- Artículo del dataset (PLoS Comput Biol): https://doi.org/10.1371/journal.pcbi.1011110
- Documentación de deepSTRF (API StateNet): https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_NAT4.html
