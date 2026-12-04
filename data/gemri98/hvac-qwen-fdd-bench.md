# GeMri98/hvac-qwen-fdd-bench

## Resumen

El repositorio `GeMri98/hvac-qwen-fdd-bench` no contiene un modelo de lenguaje de propósito general, sino un conjunto de tres modelos MiniMind de 64 millones de parámetros entrenados desde pesos aleatorios para diagnóstico de fallos en sistemas HVAC (FDD, fault detection and diagnosis). Lo desarrolla el usuario GeMri98 y se publica bajo licencia Apache 2.0. El objetivo es evaluar si un transformer pequeño, entrenado desde cero, puede competir con métodos tabulares clásicos (gradient boosting, random forest, MLP) en la detección y clasificación de fallos a partir de series temporales de un edificio simulado.

Los tres modelos (A, B1 y B2) se diferencian en la estrategia de entrenamiento: A entrena directamente con SFT sobre datos de diagnóstico; B1 añade un preentrenamiento de dominio antes del SFT; B2 usa únicamente el log crudo como entrada. El mejor resultado lo obtiene B1, con un 67,0 % de diagnósticos correctos por día, por debajo del gradient boosting con log y residuales (77,5 %), pero con un F1 macro de tipo de fallo del 87,3 %, comparable a los métodos tabulares.

La relevancia del repositorio es metodológica: sirve como benchmark reproducible para comparar LLMs pequeños entrenados desde cero contra baselines tabulares en una tarea industrial concreta, y deja claro que, en este dominio simulado, los modelos de 64M no superan a los árboles de decisión en precisión global, aunque se acercan en clasificación de tipo de fallo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniMind, commit 96de892) |
| Parametros totales | 64 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,6 GB) |

## Arquitectura y entrenamiento

Los tres modelos son instancias de MiniMind de 64M parámetros, un transformer decoder-only de pequeño tamaño, entrenado desde pesos aleatorios (no es un fine-tuning de un modelo preexistente). El commit de referencia de MiniMind es 96de892. La entrada es una representación textual de la serie temporal de diagnóstico: en los modelos A y B1 se combinan log y residuales; en B2 solo el log crudo.

El entrenamiento se estructura en dos fases según la variante: A aplica SFT directo sobre los datos de diagnóstico; B1 realiza un preentrenamiento de dominio antes del SFT; B2 repite el esquema de B1 pero con entrada de solo log. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se usaron RLHF o DPO. Los datos provienen de un edificio simulado, con un único clima y un solo año meteorológico, y no se han validado en un edificio real.

## Capacidades

- Diagnóstico de fallos HVAC a partir de series temporales de log y residuales.
- Clasificación del tipo de fallo (macro-F1 de hasta 87,3 % en B1).
- Detección de días con fallo (hasta 94,0 % de días defectuosos detectados en B1).
- Generación de diagnóstico por día con intervalo de confianza del 95 %.
- Entrenamiento desde cero sobre dominio específico (no requiere modelo base externo).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Benchmark de investigación en FDD: usar los tres modelos como referencia reproducible para comparar nuevas arquitecturas contra baselines tabulares en la misma tarea y dataset.
- Diagnóstico de fallos en edificios simulados: desplegar B1 como clasificador de tipo de fallo en un gemelo digital, aprovechando su F1 macro del 87,3 %.
- Detección de anomalías en sistemas de climatización: emplear la tasa de detección de días defectuosos (94,0 % en B1) para priorizar inspecciones de mantenimiento.
- Estudio de preentrenamiento de dominio: comparar A frente a B1 para medir el impacto del preentrenamiento específico en un transformer de 64M.
- Evaluación de entradas tabulares textualizadas: usar B2 (solo log) frente a B1 (log + residuales) para analizar qué representación aporta más información al modelo.
- Docencia y experimentación con LLMs pequeños: reproducir el pipeline MiniMind en una GPU de consumo para estudiar el comportamiento de transformers de 64M en tareas de clasificación industrial.

## Benchmarks y rendimiento

Resultados del leaderboard del dataset asociado (diagnóstico correcto por día, IC 95 %):

| Puesto | Modelo | Tipo | Entrada | Correcto % [IC 95 %] | Falsas alarmas % | F1 macro tipo fallo % |
|---|---|---|---|---|---|---|
| 1 | Gradient boosting, log + residuales | Tabular | log + residuales | 77,5 [74,4; 80,7] | 10,9 | 87,9 |
| 2 | MLP (64-64) | Tabular | residuales | 72,3 [68,9; 75,6] | 15,1 | 84,8 |
| 3 | Random forest | Tabular | residuales | 71,9 [68,3; 75,3] | 3,6 | 86,9 |
| 4 | Gradient boosting + umbral sano (x12) | Tabular | residuales | 70,8 [67,3; 74,4] | 3,1 | 86,8 |
| 5 | Gradient boosting | Tabular | residuales | 70,2 [67,0; 73,5] | 8,9 | 86,9 |
| 6 | Regresión logística | Tabular | residuales | 67,9 [64,4; 71,4] | 22,9 | 82,1 |
| 7 | MiniMind 64M, pretrain + SFT (B1) | LLM | log + residuales | 67,0 [63,7; 70,4] | 16,1 | 87,3 |
| 8 | k-NN (k=7) | Tabular | residuales | 64,9 [61,3; 68,6] | 20,8 | 81,2 |
| 9 | Gradient boosting, solo log | Tabular | log | 62,4 [58,5; 65,9] | 37,5 | 70,5 |
| 10 | MiniMind 64M, SFT (A) | LLM | log + residuales | 55,1 [51,2; 58,8] | 24,5 | 83,1 |
| 11 | MiniMind 64M, pretrain + SFT (B2) | LLM | log | 44,3 [40,3; 48,1] | 72,9 | 59,9 |
| 12 | Clase mayoritaria | Tabular | residuales | 28,6 [25,3; 31,8] | 0,0 | 7,4 |

Ninguno de los tres modelos MiniMind cumple el criterio de "usable" (falsas alarmas ≤ 10 %). Solo random forest, gradient boosting con umbral y gradient boosting con residuales lo logran.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 64M parámetros; unos 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es suficiente para entrenamiento e inferencia; también A100/H100 para entrenamientos por lotes grandes.
- Cabe en GPU de consumo: sí, incluso en iGPU o CPU para inferencia.
- Opciones de despliegue: no se especifican en la información disponible; al ser un modelo MiniMind, sería compatible con frameworks de inferencia estándar de PyTorch, aunque no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Correcto % | F1 macro % | Licencia |
|---|---|---|---|---|---|
| MiniMind 64M (B1) | 64M | no disponible | 67,0 | 87,3 | Apache 2.0 |
| Gradient boosting (log + residuales) | no aplica | no aplica | 77,5 | 87,9 | no aplica |
| Random forest | no aplica | no aplica | 71,9 | 86,9 | no aplica |
| MLP (64-64) | no aplica | no aplica | 72,3 | 84,8 | no aplica |

La comparación directa es con métodos tabulares clásicos, no con otros LLM, ya que no se han publicado comparativas frente a otros transformers en la información disponible.

## Limitaciones y advertencias

- Validación limitada: un único edificio simulado, un solo clima y un año meteorológico; no validado en un edificio real.
- Ningún modelo MiniMind alcanza el umbral de usabilidad de falsas alarmas ≤ 10 %.
- B2 (solo log) obtiene un 72,9 % de falsas alarmas, lo que lo hace inadecuado para producción.
- El mejor modelo (B1) queda 10,5 puntos por debajo del gradient boosting en diagnóstico correcto por día.
- Riesgo de sobreajuste al dominio simulado; el rendimiento en edificios reales es desconocido.
- No se documentan sesgos, idiomas ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validación real limita su aplicabilidad en producción.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GeMri98/hvac-qwen-fdd-bench
- Dataset y leaderboard: https://huggingface.co/datasets/GeMri98/hvac-fdd-bench
- MiniMind (commit 96de892): no disponible en la información proporcionada.
