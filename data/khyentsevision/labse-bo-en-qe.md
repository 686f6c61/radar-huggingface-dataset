# khyentsevision/labse-bo-en-qe

## Resumen

labse-bo-en-qe es un modelo de estimación de calidad sin referencia (reference-free quality estimation) para traducción tibetano→inglés, desarrollado por khyentsevision. Dado un segmento fuente en tibetano y su traducción al inglés, predice una puntuación de calidad sin necesidad de contar con una traducción de referencia. Se construye sobre el encoder multilingüe LaBSE (Language-agnostic BERT Sentence Embedding) mediante destilación de puntuaciones emitidas por jueces LLM.

El modelo forma parte del KVP Tibetan Translation Benchmark y se utiliza para puntuar la pista de segmentos del benchmark v0.4 en el Tibetan AI Leaderboard. Con 470.926.848 parámetros y un tamaño de repositorio de 1,9 GB, es un encoder BERT de tamaño moderado que puede ejecutarse localmente, lo que lo convierte en una alternativa económica frente a soluciones basadas en LLM para evaluar sistemas de traducción automática en un par de lenguas de bajos recursos.

Su relevancia radica en que elimina la dependencia de traducciones de referencia (que BLEURT y métricas similares requieren) y en que ofrece un coste de inferencia muy inferior al de un panel de jueces LLM, manteniendo aproximadamente el 70 % de la correlación de ese panel con anotadores expertos en el conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT (LaBSE) con mean pooling y cabeza lineal |
| Parametros totales | 470.926.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (fuente y traducción juntas, truncadas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bo (tibetano), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder LaBSE, al que aplica mean pooling sobre la representación del par (fuente, traducción) y una cabeza lineal que produce una puntuación de calidad. La inferencia no se realiza mediante un `pipeline` de transformers; el repositorio incluye un script `score.py` con las funciones `load`, `score` y `to_panel_scale`. Los pesos están en safetensors y el modelo se marca como `inference: false` en la model card, lo que indica que no se carga de forma estándar.

El entrenamiento destila puntuaciones de jueces LLM. Las etiquetas provienen de tres conjuntos, cada uno normalizado por z-scores y luego agrupados: unas 47 000 traducciones humanas sintéticas puntuadas con Gemini 2.5 Flash (3 ejecuciones), unas 14 000 traducciones pobres sintéticas puntuadas con Gemini 2.5 Flash Lite (3 ejecuciones) y unas 13 000 salidas de traducción automática puntuadas con GEMBA-DA sin referencia (media de grok-4.3, gpt-5.4 y gemini-3-flash). La función de pérdida combina error cuadrático medio y un término de ranking por pares entre candidatos de la misma fuente. Se entrenó durante 2 épocas con tasa de aprendizaje 2e-5, batch efectivo de 32 y longitud máxima de 256, conservando el checkpoint con mejor Spearman de validación (0,625) frente al panel. Los splits se hicieron por texto, sin que ningún segmento del conjunto de evaluación humana ni de los textos reservados participara en el entrenamiento.

## Capacidades

- Estimación de calidad de traducción sin referencia para el par tibetano→inglés.
- Puntuación de pares (fuente, traducción) mediante z-scores; mayor valor indica mejor calidad.
- Conversión aproximada a una escala 0–100 mediante `to_panel_scale`, basada en la media y dispersión de las etiquetas del panel de entrenamiento.
- Ranking de traducciones candidatas de un mismo segmento o material de longitud similar.
- Ejecución local en CPU o GPU con Python 3.10 o superior, `torch`, `transformers`, `safetensors`, `huggingface_hub` y `numpy`.
- No soporta tool calling, agentes, visión, audio ni generación de texto; es exclusivamente un modelo de puntuación.

## Casos de uso

- Evaluación de sistemas de traducción automática tibetano→inglés: puntuar las salidas de distintos sistemas sobre un mismo segmento para ordenarlos por calidad sin disponer de referencias humanas.
- Control de calidad en pipelines de traducción: filtrar o marcar segmentos con puntuaciones bajas antes de la revisión humana, reduciendo el volumen de texto que requiere atención experta.
- Selección de candidatos en decodificación o reranking: generar varias traducciones por segmento y elegir la de mayor puntuación según el modelo.
- Monitorización continua de motores de traducción: detectar degradaciones de calidad tras actualizaciones de un sistema comparando las puntuaciones antes y después.
- Investigación en métricas de evaluación: usar el modelo como línea base local y económica frente a BLEURT o paneles de jueces LLM en estudios sobre pares de lenguas de bajos recursos.
- Evaluación de bajo coste en entornos con recursos limitados: sustituir llamadas a APIs de LLM en la evaluación de grandes volúmenes de segmentos, manteniendo una señal de ranking razonable.
- Análisis comparativo de variantes de un mismo sistema: comparar configuraciones de traducción (por ejemplo, cambios de prompt o de modelo base) sobre segmentos cortos de texto budista.

## Benchmarks y rendimiento

Conjunto de prueba de 100 segmentos tibetano→inglés puntuados por expertos. Correlaciones de Pearson r con la media de los anotadores; el intervalo del modelo es un bootstrap pareado al 95 %.

| Scorer | Necesita referencia | r |
|---|---|---|
| Panel de jueces LLM (3 jueces, GEMBA-DA) | no | 0,762 |
| labse-bo-en-qe | no | 0,538 (0,396–0,672) |
| BLEURT (`bleurt-large-512`) | sí | 0,478 |
| BLEURT-20-D12 | sí | 0,394 |

- Frente a BLEURT: no requiere referencia y no puede distinguirse estadísticamente de BLEURT (+0,060; intervalo del 95 % de −0,118 a 0,257).
- Frente al panel de jueces LLM: conserva aproximadamente el 70 % de la correlación del panel (retención 0,706; intervalo del 95 % de 0,521 a 0,894).
- En pasajes de varios segmentos (150 traducciones) alcanzó Spearman 0,297 frente al panel (intervalo del 95 % de 0,102 a 0,469) y ordenó correctamente el 0,625 de los pares de sistemas.
- En una comprobación exploratoria sobre segmentos reservados, el Spearman frente al panel fue de 0,599 con 34 sistemas, pero de 0,449 (intervalo del 95 % de 0,269 a 0,577) al comparar solo Claude Opus 4.8 y Gemini 3 Flash.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 471 millones de parámetros; en fp32 ocupa aproximadamente 1,9 GB de pesos, y en fp16 alrededor de 1 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: no se carga mediante `pipeline` de transformers; debe usarse el script `score.py` del repositorio con `torch` y `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Necesita referencia | r (test de 100 segmentos) | Licencia |
|---|---|---|---|---|---|
| labse-bo-en-qe | 470,9 M | 256 tokens | no | 0,538 | Apache-2.0 |
| BLEURT (`bleurt-large-512`) | no disponible | no disponible | sí | 0,478 | no disponible |
| BLEURT-20-D12 | no disponible | no disponible | sí | 0,394 | no disponible |
| Panel de jueces LLM (3 jueces, GEMBA-DA) | no disponible | no disponible | no | 0,762 | no aplica (servicio) |

## Limitaciones y advertencias

- Solo cubre la dirección tibetano→inglés y está entrenado mayoritariamente con texto literario y filosófico budista; su comportamiento en otros dominios no está validado.
- Las etiquetas provienen de jueces LLM, por lo que el modelo hereda sus sesgos y, por diseño, queda por debajo de la concordancia del panel con los expertos.
- El rendimiento se degrada con la longitud: en pasajes de varios segmentos el Spearman cae a 0,297; ampliar el límite de entrada a 512 tokens solo añadió 0,039, por lo que el truncamiento no es el mecanismo principal de esa degradación.
- Puede separar peor sistemas fuertes entre sí: el Spearman frente al panel bajó de 0,599 (34 sistemas) a 0,449 al comparar solo Claude Opus 4.8 y Gemini 3 Flash.
- Las puntuaciones no están calibradas entre dominios o longitudes de segmento muy distintos; deben usarse para ranking y comparación dentro de material similar.
- El conjunto de prueba tiene solo 100 segmentos, por lo que los intervalos de confianza son amplios; debe tratarse como una señal de ranking local y económica, no como sustituto del juicio experto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de puntuaciones poco fiables fuera de la distribución de entrenamiento.
- Licencia Apache-2.0, igual que el modelo base LaBSE, lo que permite uso comercial con las condiciones habituales de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khyentsevision/labse-bo-en-qe
- Modelo base LaBSE: https://huggingface.co/sentence-transformers/LaBSE
- Colección KVP Tibetan Translation Benchmark: https://huggingface.co/collections/khyentsevision/kvp-tibetan-translation-benchmark-6b182c60a5272823dafacf65
- Dataset del benchmark v0.4: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Tibetan AI Leaderboard: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
