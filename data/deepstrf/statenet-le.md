# deepSTRF/statenet-le

## Resumen

StateNet (GRU) es un modelo de codificación neuronal preentrenado del paquete deepSTRF, ajustado al conjunto de datos Le 2025 (pallium auditivo del diamante mandarín, con canciones que contienen sílabas ocluidas o enmascaradas y 445 neuronas). El modelo predice la respuesta dependiente del tiempo de cada neurona a partir del sonido y es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Con 123.775 parámetros (tier de tamaño M), es una red recurrente pequeña con un codificador espectral localmente conectado. En el benchmark de deepSTRF es la mejor de las siete arquitecturas evaluadas, con una diferencia estadísticamente significativa frente a todas las demás (test de Wilcoxon signed-rank bilateral entre neuronas, corrección de Holm, alfa 0,05).

Su relevancia es de nicho: no es un modelo de lenguaje, sino una herramienta de neurociencia computacional para modelar respuestas auditivas y evaluar arquitecturas de codificación neural. Se distribuye en safetensors bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU) con codificador espectral localmente conectado |
| Parametros totales | 123.775 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo causal sobre ventanas de 10 ms; sin ventana de contexto tipo LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de audio/espectrograma, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una red recurrente con unidades GRU. La arquitectura original procede de Rançon, Masquelier y Cottereau (2025), "Temporal recurrence as a general mechanism to explain neural responses in the auditory system" (Communications Biology 8:1456). Las adaptaciones en deepSTRF y en este checkpoint incluyen: un codificador espectral localmente conectado cuyo kernel y stride se fijan a partir del número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), lo que reproduce las configuraciones publicadas; un ancho de canales ocultos C determinado por el tier de tamaño del conjunto de datos (S 7, M 10, L 14, XL 20; el original usaba 7-10); y una salida identidad sin no linealidad, con el sesgo de salida inicializado en la media de respuesta de entrenamiento. El escalado de entrada usado en entrenamiento (división por una desviación estándar global) está plegado en la primera capa.

El entrenamiento minimiza el error cuadrático medio sobre la respuesta promediada por ensayos, con AdamW (lr 0,001, weight decay 0,0001, batch size 1). Se aplica early stopping sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce la tasa de aprendizaje una vez (x 0,2) y 25 épocas más sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. Las respuestas se discretizan en bins de 10 ms y la entrada es un espectrograma. Requiere deepSTRF >= 0.1.2.

## Capacidades

- Predicción causal de respuestas neuronales: dado un espectrograma de sonido, estima la respuesta de cada neurona en el tiempo.
- Codificación auditiva: modela respuestas del pallium auditivo del diamante mandarín ante canciones con sílabas ocluidas o enmascaradas.
- Salida por neurona: el índice de salida k se corresponde con neurons[k], lo que permite seleccionar subpoblaciones y áreas concretas (CM/L1, L2a/b, NCM/L3).
- Evaluación de arquitecturas: sirve como modelo de referencia en el benchmark de deepSTRF.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de pensamiento ni capacidades de visión o audio generativo; su entrada es audio en forma de espectrograma.

## Casos de uso

- Modelado de codificación auditiva: predecir la respuesta de las 445 neuronas del conjunto Le 2025 a partir de canciones de diamante mandarín, usando el loader `Le2025Dataset` con los parámetros exactos de entrenamiento (experiment nat8b, dt_ms 10,0, n_bands 50, fmin 1000,0, fmax 8000,0, window_ms 10,0).
- Evaluación de modelos de neurociencia: comparar una arquitectura recurrente (GRU) frente a otras seis arquitecturas del benchmark de deepSTRF en términos de correlación corregida por ruido (cc_norm).
- Análisis de áreas cerebrales: seleccionar subpoblaciones por área (CM/L1, L2a/b, NCM/L3) para estudiar diferencias de codificación entre regiones.
- Estudio de reconstrucción de sílabas ocluidas: usar el modelo para analizar cómo el pallium auditivo reconstruye sílabas enmascaradas en el canto, en línea con el artículo de Le et al. (2025).
- Validación de pipelines de análisis neural: comprobar que una instalación de deepSTRF reproduce las puntuaciones por neurona del benchmark (`metadata.json`, `validation`).
- Investigación sobre recurrencia temporal: emplear el modelo como caso de estudio de cómo la recurrencia temporal explica respuestas neurales en el sistema auditivo.

## Benchmarks y rendimiento

Correlación corregida por ruido (cc_norm, Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido), mediana sobre neuronas, en sonidos de test no vistos. Neuronas puntuadas: todas las que tienen correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 444 | 0,540 | 0,561 ± 0,017 (5 seeds) |
| Área CM/L1 | 129 | 0,512 | 0,545 ± 0,029 (5 seeds) |
| Área L2a/b | 123 | 0,637 | 0,661 ± 0,026 (5 seeds) |
| Área NCM/L3 | 77 | 0,506 | 0,511 ± 0,023 (5 seeds) |
| Área desconocida | 115 | 0,424 | 0,478 ± 0,041 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. No se han publicado resultados de benchmarks comparativos con modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado que el modelo tiene 123.775 parámetros; no se proporciona una cifra concreta.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer es suficiente.
- Cabe en GPU consumer: sí, con total seguridad por el tamaño del modelo (no se especifica el modelo concreto).
- Opciones de despliegue: deepSTRF (>= 0.1.2) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) · Le 2025 | 123.775 | no disponible | cc_norm 0,540 (seed 0); 0,561 ± 0,017 en benchmark | CC BY 4.0 | Hugging Face (deepSTRF/statenet-le) |
| Otras seis arquitecturas del benchmark deepSTRF | no disponible | no disponible | significativamente peores que StateNet (Wilcoxon, Holm, alfa 0,05) | no disponible | no disponible |

No se dispone de datos detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos; el modelo es un regresor de respuestas neuronales.
- Limitaciones de contexto o idioma: el modelo está ajustado a un único conjunto de datos (Le 2025, 445 neuronas, diamante mandarín) y a una configuración concreta de espectrograma (50 bandas, 1-8 kHz, bins de 10 ms); no es generalizable sin reentrenamiento.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar deepSTRF, el artículo de la arquitectura original y los artículos del conjunto de datos.
- Caveat importante: solo los sonidos de test están reservados (76 de entrenamiento, 10 de validación, 10 de test); debe evaluarse únicamente en sonidos de test o nunca vistos.
- El checkpoint corresponde a la seed 0 y rinde ligeramente por debajo de la media del benchmark sobre 5 seeds (0,540 frente a 0,561 ± 0,017).
- Requiere deepSTRF >= 0.1.2 y el loader con los parámetros exactos de entrenamiento para reproducir las puntuaciones.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-le
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del conjunto de datos Le 2025 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Le_2025.html
- Artículo de la arquitectura original: https://doi.org/10.1038/s42003-025-08858-3
- Artículo del conjunto de datos: https://doi.org/10.1038/s41467-025-63182-y
- Datos Le 2025: https://doi.org/10.6084/m9.figshare.29203457
