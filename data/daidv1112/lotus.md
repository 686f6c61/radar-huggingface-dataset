# daidv1112/LOTUS

## Resumen

LOTUS (Learning to Understand Time-series by Learning to Forecast) es un modelo de lenguaje para series temporales desarrollado por el autor daidv1112 y el grupo DA2I2-SLM. Su propuesta central es el *forecast grounding*: un principio de preentrenamiento que exige que las representaciones de series temporales alineadas con lenguaje sigan siendo predictivas de la evolución futura de la señal antes de adaptarse a tareas posteriores. De este modo se evita que la supervisión lingüística (etiquetas, descripciones o pares pregunta-respuesta) diluya la información temporal del dato numérico.

El modelo divide cada canal de la serie en parches no solapados y los proyecta al espacio de embeddings del LLM. A partir de los estados ocultos de los tokens de serie predice el siguiente parche, lo que fuerza a la representación a conservar información temporal. Cada parche combina su forma temporal con su representación espectral, de modo que se capturan tanto cambios como patrones periódicos. Se ofrece en tres backbones: Qwen3-0.6B, Gemma3-1B y Gemma3-270M, con adaptadores LoRA de pequeño tamaño (entre 1,9M y 11,1M de parámetros entrenables).

Su relevancia actual radica en que el modelo de 270M de parámetros lidera el benchmark de razonamiento zero-shot TSRBench por delante de backbones entre 25 y 50 veces mayores, y la variante Qwen3-0.6B alcanza un 59,91% de precisión media en seis splits de evaluación, superando al mejor baseline emparejado por 3,36 puntos. La licencia MIT y el reducido número de parámetros entrenables lo hacen atractivo para experimentación y despliegue con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM backbone con encoder de parches temporales, proyector al espacio de embeddings, decoder de siguiente parche (fase 1) y adaptadores LoRA; representación temporal-espectral de parche |
| Parametros totales | Depende del backbone: Qwen3-0.6B, Gemma3-1B o Gemma3-270M (más los módulos de interfaz de serie) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | 9,3M (Qwen3-0.6B), 11,1M (Gemma3-1B), 1,9M (Gemma3-270M) |
| Longitud de contexto | No disponible (las series sintéticas de preentrenamiento tienen longitudes de 512 a 8.192 puntos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

LOTUS se construye sobre tres backbones de lenguaje (Qwen3-0.6B, Gemma3-1B y Gemma3-270M) a los que se añade una interfaz de serie temporal: un encoder que divide cada canal en parches no solapados, una representación temporal-espectral que combina el parche crudo con su espectro, un proyector al espacio de embeddings del LLM, un decoder de siguiente parche y adaptadores LoRA sobre el LLM. El entrenamiento se divide en dos fases. En la fase 1 (forecast grounding) se entrenan conjuntamente encoder, proyector, decoder de siguiente parche y adaptadores LoRA sobre una mezcla de corpus de forecasting (predicción del siguiente parche desde los estados ocultos del LLM) y corpus de lenguaje (TSQA de elección múltiple y descripciones de series M4). El corpus sintético de forecasting contiene 844.275 series de cuatro familias generadoras, ninguna con más del 37% del total: multivariatizador tipo Chronos-2 (310.000 series), KernelSynth univariante (299.999), TimePFN LMC (215.000) y SymTime S²Generator (19.276).

En la fase 2 (adaptación downstream) se elimina el decoder de siguiente parche y se entrenan la interfaz de serie y los adaptadores LoRA únicamente con el objetivo de lenguaje, de forma conjunta sobre cinco tareas: HAR (reconocimiento de actividad con 8 clases), PAMAP2 (18 actividades), Sleep-EDF (estadificación del sueño con 6 etapas), ECG-QA (preguntas sobre ECG de 12 derivaciones) y Time-MQA (QA abierta con splits de elección múltiple y verdadero/falso). La evaluación se realiza con decodificación greedy: el modelo escribe una justificación seguida de una respuesta explícita que se parsea y compara con la referencia.

## Capacidades

- Razonamiento sobre series temporales: clasificación de actividad, estadificación del sueño, respuesta a preguntas sobre ECG y QA genérica sobre series.
- Generación de una justificación (rationale) antes de la respuesta final, lo que permite auditar el razonamiento del modelo.
- Predicción del siguiente parche en fase de preentrenamiento (forecast grounding), que actúa como señal auxiliar para preservar información temporal.
- Manejo de series multivariantes (de 3 a 10 variables en el corpus sintético) y univariantes.
- Captura conjunta de dinámica temporal y patrones periódicos mediante la representación temporal-espectral de parche.
- Soporte de preguntas de elección múltiple y de verdadero/falso (splits MCQ y T/F de Time-MQA).
- Capacidades lingüísticas heredadas del backbone (Qwen3 o Gemma3), incluyendo generación de texto en lenguaje natural.
- No se documenta soporte específico de tool calling, function calling, visión, audio ni modo thinking.

## Casos de uso

- Monitorización de actividad con wearables: clasificación de ventanas de acelerómetro de tres ejes en 8 actividades (HAR) o 18 actividades (PAMAP2), con justificación textual que explica la decisión para revisión humana.
- Estadificación del sueño en dispositivos domésticos: procesamiento de segmentos EEG de 30 segundos para asignar una de 6 etapas, aprovechando la ventana de contexto del backbone para cadenas de segmentos consecutivos.
- Análisis automático de ECG: respuesta a preguntas clínicas sobre registros de 12 derivaciones (ECG-QA sobre PTB-XL), útil como asistente de primera lectura en entornos de investigación.
- Asistente de analítica de series para investigadores: consultas en lenguaje natural sobre tendencia, volatilidad, estacionalidad y outliers (Time-MQA), con respuesta razonada y trazable.
- Preentrenamiento base para dominios con pocos datos: al congelar el backbone y entrenar solo adaptadores LoRA de 1,9M a 11,1M de parámetros, es viable adaptar el modelo a nuevas modalidades de sensores con presupuesto de cómputo reducido.
- Despliegue en hardware modesto: la variante Gemma3-270M permite ejecutar inferencia sobre series temporales en GPUs de consumo, útil para prototipos y validación académica.
- Investigación en representaciones alineadas: el checkpoint y el código permiten reproducir el principio de forecast grounding y compararlo con baselines OpenTSLM-SP y OpenTSLM-Flamingo.

## Benchmarks y rendimiento

Resultados de los seis splits downstream (precisión en clasificación; precisión generativa normalizada en ECG-QA):

| Backbone | Metodo | Params | HAR | Sleep | ECG | PAMAP2 | MCQ | T/F | Media |
|---|---|---|---|---|---|---|---|---|---|
| Gemma3-270M | OpenTSLM-SP | 3,1M | 54,38 | 65,12 | 9,66 | 52,14 | 38,59 | 68,39 | 48,05 |
| Gemma3-270M | OpenTSLM-Flamingo | 317M | 62,55 | 68,01 | 30,10 | 54,70 | 12,37 | 3,04 | 38,46 |
| Gemma3-270M | LOTUS | 1,9M | 58,38 | 7 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3-0.6B | LOTUS | 9,3M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 59,91 |

La model card indica que LOTUS logra la mejor media en cada grupo de backbone emparejado, con un 59,91% de precisión media usando Qwen3-0.6B (3,36 puntos por encima del mejor baseline emparejado), y que la variante de 270M es el mejor sistema en el benchmark zero-shot TSRBench, por delante de backbones 25-50 veces mayores. La tabla de resultados proporcionada está truncada, por lo que solo se reproducen las celdas disponibles; el resto se marca como no disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, un backbone de 270M en fp16 requiere aproximadamente 0,5 GB solo para pesos, un backbone de 1B unos 2 GB y uno de 0,6B unos 1,2 GB, a lo que hay que sumar el encoder, proyector y adaptadores LoRA (menos de 0,1 GB).
- GPU recomendadas: no especificadas por el autor. Por tamaño, la variante 270M cabe en GPUs de consumo tipo RTX 3060/4060; la de 1B en RTX 4090 o A100 para lotes grandes.
- Cabe en GPU de consumo: previsiblemente sí para las variantes 270M y 0,6B; la de 1B también con cuantización o lotes pequeños, aunque no se documentan recetas de cuantización.
- Opciones de despliegue: los checkpoints se distribuyen en formato `.pt` (PyTorch), por lo que el despliegue requiere cargar el código del repositorio DA2I2-SLM/Lotus. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Params entrenables | Contexto | Media en 6 splits | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LOTUS | Qwen3-0.6B / Gemma3-1B / Gemma3-270M | 1,9M-11,1M | No disponible | 59,91% (Qwen3-0.6B) | MIT | Hugging Face + GitHub |
| OpenTSLM-SP | Gemma3-270M | 3,1M | No disponible | 48,05% | No disponible | Checkpoint incluido en el repo de LOTUS |
| OpenTSLM-Flamingo | Gemma3-270M | 317M | No disponible | 38,46% | No disponible | Checkpoint incluido en el repo de LOTUS |

La comparativa se limita a los baselines emparejados publicados en la model card; no se dispone de datos de otros modelos de lenguaje para series temporales en la información proporcionada.

## Limitaciones y advertencias

- La tabla de resultados de la model card está truncada en la información disponible; no se pueden verificar todas las cifras por split.
- El rendimiento en Sleep-EDF de la variante 270M (7 en el fragmento visible) es muy inferior al de los baselines, lo que sugiere una alta variabilidad entre tareas y backbones.
- El modelo se distribuye en formato `.pt`, no en safetensors ni GGUF, lo que complica su integración con herramientas estándar de inferencia y cuantización.
- No se documentan los idiomas soportados; las capacidades multilingües dependen del backbone y no están evaluadas.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de robustez fuera de los seis splits downstream.
- Los checkpoints son adaptaciones conjuntas a cinco tareas; el uso en dominios fuera de HAR, PAMAP2, Sleep-EDF, ECG-QA y Time-MQA requeriría reentrenamiento de la interfaz y los adaptadores.
- El corpus de preentrenamiento incluye datos sintéticos generados por cuatro familias de generadores, lo que puede introducir sesgos hacia esas distribuciones.
- La licencia MIT permite uso comercial, pero conviene revisar las licencias de los backbones subyacentes (Qwen3 y Gemma3) y de los datasets downstream, algunos con acceso restringido (Time-MQA/TSQA es gated).
- El repositorio ocupa 12,6 GB e incluye también los checkpoints de los baselines, lo que aumenta los requisitos de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daidv1112/LOTUS
- Paper: https://arxiv.org/abs/2610.18877
- Página del paper en Hugging Face: https://huggingface.co/papers/2610.18877
- Código: https://github.com/DA2I2-SLM/Lotus
- Checkpoints de fase 1 (preentrenamiento): https://huggingface.co/hiepnh137/LangTimeFoundationModel
- Scripts del corpus sintético: https://github.com/DA2I2-SLM/Lotus/tree/main/scripts/synthetic_corpus
- Dataset TSQA: https://huggingface.co/datasets/ChengsenWang/TSQA
- Dataset Time-MQA/TSQA (gated): https://huggingface.co/datasets/Time-MQA/TSQA
- Backbone Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Backbone Gemma3-1B: https://huggingface.co/google/gemma-3-1b-pt
- Backbone Gemma3-270M: https://huggingface.co/google/gemma-3-270m
