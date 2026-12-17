# khyentsevision/labse-bo-en-qe

## Resumen

`labse-bo-en-qe` es un modelo de estimación de calidad de traducción sin referencia (*reference-free quality estimation*) desarrollado por el usuario khyentsevision. Su tarea es puntuar traducciones al inglés de textos budistas tibetanos sin necesidad de disponer de una traducción de referencia: recibe un segmento en tibetano y su traducción al inglés y devuelve una puntuación de calidad. Está construido a partir de `sentence-transformers/LaBSE` (471 millones de parámetros), afinado sobre puntuaciones generadas por jueces LLM.

El modelo se integra en el KVP Tibetan Translation Benchmark y se utiliza en una leaderboard pública de sistemas de traducción tibetano-inglés. Su relevancia radica en que ofrece una alternativa local y ligera (1,9 GB en el repositorio) frente a jueces LLM externos o métricas que requieren referencia como BLEURT, con un coste computacional muy inferior y sin dependencia de APIs de terceros.

La arquitectura subyacente es un transformer BERT multilingüe (LaBSE) adaptado a una tarea de regresión sobre pares de segmentos, con una ventana efectiva de 256 tokens para la concatenación de fuente y traducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (LaBSE, `sentence-transformers/LaBSE`) con cabeza de regresión para quality estimation |
| Parametros totales | 470.926.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (fuente y traducción concatenadas, truncadas a 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | tibetano (bo), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/LaBSE`, un transformer BERT multilingüe de 471 millones de parámetros entrenado originalmente para generar representaciones de frases en más de 100 idiomas. Sobre esa base, el autor ha añadido una cabeza de regresión que produce una puntuación de calidad continua (z-score, transformable a una escala aproximada 0-100 mediante `to_panel_scale`). La entrada es el par (segmento tibetano, traducción inglesa) concatenado y truncado a 256 tokens.

El entrenamiento se realizó sobre aproximadamente 74.000 traducciones, tanto humanas como automáticas, puntuadas por jueces LLM. No se documenta el uso de RLHF, DPO ni datos de referencia paralelos. El autor indica que ningún segmento del conjunto de benchmark de evaluación está presente en los datos de entrenamiento. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la cifra de pares y su origen en textos budistas.

## Capacidades

- Estimación de calidad de traducción sin referencia (reference-free) para el par tibetano-inglés.
- Puntuación por segmento individual: devuelve un z-score (mayor es mejor) y una escala aproximada 0-100.
- Ejecución local sin dependencias de APIs externas, usando `torch`, `transformers`, `safetensors`, `huggingface_hub` y `numpy`.
- No se carga mediante `pipeline` de `transformers`; requiere el script `score.py` proporcionado en el repositorio.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al par bo-en (aunque LaBSE base es multilingüe, el ajuste es específico para tibetano-inglés).

## Casos de uso

- Evaluación de sistemas de traducción automática tibetano-inglés: dado un corpus de segmentos tibetanos y las salidas de varios sistemas, el modelo permite ordenar los sistemas por calidad sin disponer de traducciones de referencia, integrándose en la leaderboard KVP.
- Control de calidad en pipelines de traducción de textos budistas: se puede puntuar cada segmento generado por un traductor automático y marcar para revisión humana aquellos con puntuación baja, reduciendo el volumen de revisión manual.
- Selección de modelo en producción: al comparar dos o más motores de traducción sobre el mismo dominio (textos budistas), el modelo permite decidir qué sistema desplegar en función de la calidad media estimada por segmento.
- Filtrado de datos de entrenamiento: para construir corpus paralelos tibetano-inglés, el modelo puede descartar pares de baja calidad antes de incorporarlos a un dataset de entrenamiento.
- Monitorización continua de un traductor en producción: ejecutando el modelo sobre una muestra periódica de segmentos traducidos se puede detectar degradación de calidad tras cambios de modelo o de dominio.
- Investigación en métricas de QE de bajos recursos: sirve como línea base local y reproducible para comparar con jueces LLM o métricas con referencia como BLEURT en el dominio tibetano.
- Evaluación en entornos sin conectividad: al ejecutarse localmente con 471M de parámetros, es adecuado para entornos aislados donde no se pueden usar APIs de jueces LLM.

## Benchmarks y rendimiento

Correlación de Pearson con puntuaciones de expertos sobre 100 segmentos:

| Scorer | Requiere referencia | r |
|---|---|---|
| Panel de jueces LLM (3 jueces) | no | 0,762 |
| labse-bo-en-qe | no | 0,538 (IC 95 %: 0,396-0,672) |
| BLEURT (`bleurt-large-512`) | sí | 0,478 |

El autor advierte que el conjunto de test es pequeño y que la diferencia frente a BLEURT está dentro del ruido. En pasajes multi-segmento el rendimiento cae: Spearman de 0,297 frente al panel de jueces.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en FP32 para 471M de parámetros; en FP16/BF16 alrededor de 1-1,5 GB; en cuantización de 8 bits por debajo de 1 GB (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100, H100 o L4 funcionan sin problema, aunque el modelo es pequeño para esas GPUs.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: no se carga mediante `pipeline` de `transformers`; se usa el script `score.py` del repositorio con `torch` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Requiere referencia | Rendimiento (Pearson r, 100 segmentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| labse-bo-en-qe | 471M | 256 tokens | no | 0,538 | Apache-2.0 | Hugging Face |
| Panel de jueces LLM (3 jueces) | no disponible | no disponible | no | 0,762 | no disponible | requiere APIs de LLM |
| BLEURT (`bleurt-large-512`) | no disponible | 512 tokens | sí | 0,478 | no disponible | Hugging Face |

El modelo se sitúa entre BLEURT (que necesita referencia y obtiene r=0,478) y el panel de jueces LLM (r=0,762), con la ventaja de ejecutarse localmente y sin referencia. La comparación con BLEURT está dentro del ruido según el autor.

## Limitaciones y advertencias

- Uso previsto: ordenar traducciones de segmentos individuales, no sustituir el juicio de expertos.
- Rendimiento débil en pasajes multi-segmento (Spearman 0,297 frente al panel de jueces), donde puede separar peor sistemas fuertes.
- Entrenado mayoritariamente con textos budistas, por lo que puede no generalizar bien a otros dominios del par tibetano-inglés.
- Hereda los sesgos de los jueces LLM utilizados para generar las puntuaciones de entrenamiento.
- El conjunto de evaluación es pequeño (100 segmentos) y el intervalo de confianza del 95 % es amplio (0,396-0,672).
- La ventana de 256 tokens trunca fuente y traducción concatenadas, lo que limita segmentos largos.
- No se carga mediante `pipeline` estándar de `transformers`; requiere el script `score.py` y Python 3.10 o superior.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones heredadas de LaBSE.
- No se documentan cuantizaciones oficiales ni soporte para motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khyentsevision/labse-bo-en-qe
- Demo (Space): https://huggingface.co/spaces/khyentsevision/tibetan-translation-evaluator
- Leaderboard: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Colección KVP Tibetan Translation Benchmark: https://huggingface.co/collections/khyentsevision/kvp-tibetan-translation-benchmark-6b182c60a5272823dafacf65
- Modelo base LaBSE: https://huggingface.co/sentence-transformers/LaBSE
