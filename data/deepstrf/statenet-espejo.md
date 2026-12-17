# deepSTRF/statenet-espejo

## Resumen

StateNet (GRU) · Espejo 2019 (natural sounds) es un modelo de codificación neural profunda (deepSTRF encoding model) publicado por el proyecto deepSTRF. Se trata de una red recurrente con unidades GRU entrenada para predecir la respuesta dependiente del tiempo de 540 neuronas de la corteza auditiva primaria (A1) de hurón, registradas en el conjunto de datos de Espejo et al. (2019) con estímulos de sonidos naturales. El modelo es causal: la predicción en el instante t depende únicamente del sonido hasta t, lo que lo hace adecuado para modelar respuestas neurales en tiempo real.

Con 112.288 parámetros, este checkpoint pertenece al nivel de tamaño L del benchmark de deepSTRF, donde StateNet es la mejor de las siete arquitecturas evaluadas (mejor de forma estadísticamente significativa frente a todas las demás según una prueba de Wilcoxon de rangos con signo corregida por Holm con alfa 0,05). Su relevancia radica en que ofrece un modelo de referencia reproducible y ligero para la investigación en neurociencia auditiva computacional, con pesos abiertos y un flujo de evaluación completamente documentado.

El modelo no es un modelo de lenguaje ni un modelo generativo: es un modelo de codificación estímulo-respuesta específico para neurociencia auditiva, entrenado sobre espectrogramas de sonidos naturales y respuestas neuronales con bins de 10 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StateNet (GRU), red recurrente con codificador espectral localmente conectado |
| Parametros totales | 112.288 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo causal sobre secuencias de espectrograma; los bins de respuesta son de 10 ms) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de neurociencia auditiva, no de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

StateNet es una arquitectura recurrente basada en GRU originalmente propuesta por Rançon, Masquelier y Cottereau (2025) en *Communications Biology*. En esta implementación de deepSTRF, el modelo incorpora un codificador espectral localmente conectado cuyo kernel y stride se fijan a partir del número de bandas de frecuencia F (stride = round(F/12), kernel = 2·stride + 1), reproduciendo las configuraciones publicadas. La anchura (canales ocultos C) se determina por el nivel de tamaño del dataset: S=7, M=10, L=14 y XL=20; este checkpoint usa el nivel L con C=14. La salida es identidad (sin no linealidad de salida), con el sesgo de salida inicializado en la respuesta media de entrenamiento.

El entrenamiento emplea pérdida de error cuadrático medio sobre la respuesta promediada por ensayos, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de pesos 0,0001, y tamaño de lote 16. Se aplica parada temprana sobre la correlación cruda de validación: tras 25 épocas sin mejora la tasa de aprendizaje se reduce una vez (×0,2) y 25 épocas adicionales sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. La entrada es un espectrograma con bins de respuesta de 10 ms; el escalado de entrada usado durante el entrenamiento (división por una desviación estándar global) está plegado en la primera capa, de modo que el modelo acepta directamente la salida del cargador de datos. Requiere deepSTRF >= 0.1.2.

## Capacidades

- Predicción de respuestas neuronales dependientes del tiempo a partir de sonidos naturales, para las 540 neuronas del conjunto de datos Espejo 2019.
- Modelado causal: la predicción en el instante t depende solo del estímulo hasta t, lo que permite inferencia en tiempo real.
- Codificación estímulo-respuesta (encoding model) sobre espectrogramas con bins temporales de 10 ms.
- Evaluación reproducible mediante métricas de correlación corregida por ruido (cc_norm, Schoppe et al. 2016).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un modelo especializado de neurociencia.
- Integración con la librería deepSTRF mediante `StateNet.from_pretrained` y el cargador `EspejoDataset`.

## Casos de uso

- Modelado de la corteza auditiva primaria: usar el modelo para predecir la respuesta de poblaciones neuronales de A1 de hurón ante sonidos naturales y comparar con registros experimentales, gracias a que reproduce las correlaciones por neurona del benchmark.
- Evaluación comparativa de arquitecturas de codificación neural: servir como referencia de mejor rendimiento (StateNet) frente a las otras seis arquitecturas del benchmark de deepSTRF en experimentos de neurociencia computacional.
- Investigación en adaptación y contexto sensorial: el modelo permite estudiar cómo la recurrencia temporal explica respuestas dependientes del contexto en el sistema auditivo, en línea con el trabajo de Rançon et al. (2025).
- Análisis de selectividad espectral: al incorporar un codificador espectral localmente conectado, puede usarse para analizar la sintonía frecuencial de las respuestas predichas por neurona.
- Inferencia causal en tiempo real: su naturaleza causal permite alimentar el modelo con flujos de audio continuos y obtener predicciones alineadas temporalmente con bins de 10 ms, útil en experimentos de estimulación cerrada.
- Reproducción de resultados científicos: con el split y los índices de neuronas incluidos (`split.json`, `neurons.json`), permite reproducir exactamente las puntuaciones de test del benchmark (cc_norm mediana de 0,627).
- Docencia y prototipado en neurociencia computacional: su tamaño reducido (112.288 parámetros) y su licencia permisiva lo hacen adecuado para prácticas y experimentos exploratorios sin grandes requisitos de cómputo.

## Benchmarks y rendimiento

Rendimiento en sonidos de test no vistos (mediana sobre neuronas de la correlación corregida por ruido cc_norm; correlación cruda donde no se puede estimar el techo de ruido). Neuronas puntuadas: todas las que tienen correlación de test finita.

| Neuronas | n | Este checkpoint (semilla 0) | Benchmark (media ± sd sobre semillas) |
|---|---|---|---|
| Todas las neuronas | 540 | 0,627 | 0,624 ± 0,005 (5 semillas) |

Las puntuaciones de test por neurona están en `neurons.json`. En el benchmark de deepSTRF, StateNet es la mejor de las siete arquitecturas evaluadas, significativamente mejor que todas las demás (prueba de Wilcoxon de rangos con signo bilateral entre neuronas, corregida por Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de megabytes, dado que el modelo tiene solo 112.288 parámetros (el repositorio ocupa 0,0 GB).
- GPU recomendadas: cualquier GPU con soporte para PyTorch es suficiente; no se requiere hardware de gama alta. Una GPU consumer básica o incluso CPU es adecuada.
- Cabe en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con PyTorch; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de las otras seis arquitecturas del benchmark de deepSTRF en la información proporcionada (solo se indica que StateNet es la mejor de las siete). Como referencia cualitativa:

| Modelo | Parametros | Contexto | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateNet (GRU) · Espejo 2019 | 112.288 | No disponible | 0,627 (test, semilla 0) | CC BY 4.0 | Hugging Face (deepSTRF/statenet-espejo) |
| Otras 6 arquitecturas del benchmark deepSTRF | No disponible | No disponible | Inferior a StateNet (significativamente) | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con datos de corteza auditiva primaria de hurón (Espejo 2019) y no se garantiza su generalización a otras especies, áreas cerebrales o condiciones experimentales.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de lenguaje); su riesgo es la extrapolación incorrecta fuera de la distribución de estímulos de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas. Su dominio es el audio representado como espectrograma.
- Restricciones de licencia: pesos bajo CC BY 4.0, que permite uso comercial con atribución. Es obligatorio citar deepSTRF, el artículo de la arquitectura original y los artículos del conjunto de datos.
- Caveats importantes para producción: solo los sonidos de test están realmente reservados (599 de entrenamiento, 66 de validación, 21 de test). Existen solapamientos conocidos: el sonido de test `00Oxford_male2b` contiene el sonido de entrenamiento de 1 s `cat668_rec7_ferret_oxford_male_chopped_excerpt2`, por lo que no está completamente reservado; los sonidos de NAT4 son el primer segundo de sonidos de Espejo con splits congruentes; 17 sonidos de test de Espejo están dentro de las secuencias de test de Wingert 2026 `00seq5_hand` / `00seq6_hand`, y un sonido de entrenamiento de Espejo (`cat124`, timbre) está dentro de la secuencia de entrenamiento de Wingert `seq1198`. Evaluar solo en sonidos de test o en sonidos nunca vistos.
- Requiere deepSTRF >= 0.1.2 y el cargador de datos específico para reproducir las puntuaciones del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/statenet-espejo
- Documentación de la API de StateNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.StateNet
- Página del dataset Espejo en la documentación de deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Espejo.html
- Artículo de la arquitectura original (Rançon, Masquelier, Cottereau, 2025): https://doi.org/10.1038/s42003-025-08858-3
- Conjunto de datos Espejo 2019 (Zenodo): https://doi.org/10.5281/zenodo.3445557
- Artículo del dataset (Lopez Espejo, Schwartz, David, 2019): https://doi.org/10.1371/journal.pcbi.1007430
