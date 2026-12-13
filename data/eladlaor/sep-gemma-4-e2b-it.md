# eladlaor/sep-gemma-4-E2B-it

## Resumen

El modelo `eladlaor/sep-gemma-4-E2B-it` no es un modelo generativo, sino una sonda de clasificación lineal (regresión logística) diseñada para predecir la entropía semántica de las respuestas de `google/gemma-4-E2B-it`. Concretamente, lee un estado oculto del backbone y estima la probabilidad de que la entropía semántica discreta de 10 respuestas muestreadas supere un umbral de corte fijado en γ* = 0.850 nats. Sustituye el coste de muestrear N respuestas y comparar su significado por pares por un único forward pass sobre el prompt.

La relevancia práctica es que permite una detección de alucinaciones de baja latencia en producción: en lugar de generar múltiples respuestas y ejecutar un modelo NLI para agruparlas semánticamente, basta con una pasada por el decoder para obtener una puntuación. El autor reporta un AUROC de 0,780 (IC 95 %: 0,707–0,847) frente a alucinación en 200 preguntas de benchmark, comparable al de la entropía semántica completa (0,790) pero con un coste computacional mucho menor.

La sonda está ajustada sobre `google/gemma-4-E2B-it`, un modelo base con 35 capas de decoder y tamaño oculto de 1536. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un clasificador logístico de pocos parámetros. La licencia declarada es Apache 2.0, aunque el modelo base subyacente se rige por la licencia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de clasificación lineal (regresión logística) sobre estados ocultos de un transformer decoder |
| Parametros totales | No disponible (clasificador logístico; el backbone tiene 35 capas y hidden size 1536) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone `gemma-4-E2B-it`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `license_link` a la licencia de Gemma 4) |
| Formato de pesos | No disponible (repo de 0,0 GB; probablemente artefacto scikit-learn) |

## Arquitectura y entrenamiento

La sonda es una regresión logística con penalización L2 (C = 1.0, solver lbfgs, max_iter = 1000, convergencia en 157 iteraciones) y sin escalado de características. Lee los estados ocultos de las capas 19, 20, 21, 22 y 23 (numeración del repo, donde la capa 0 son los embeddings y la 35 es la última con norm final aplicada) en la posición TBG ("token before generation", el último token del prompt formateado con chat template, antes de generar). Los estados de las capas seleccionadas se concatenan en orden creciente. La selección de capas se hizo mediante validación cruzada anidada (`nested_cv`).

El entrenamiento usó 500 preguntas de calibración (187 etiquetadas como alta entropía semántica y 313 como baja). Las etiquetas se obtuvieron muestreando 10 respuestas a temperatura 1.0 (top-p 0.95, top-k 64, los del checkpoint), con un máximo de 64 tokens cada una, agrupadas por significado con `microsoft/deberta-large-mnli` (revisión `7296194b9009373def4f7c5dad292651e4b5cf4e`). La entropía semántica discreta se binariza en γ* = 0.850 nats, el mejor punto de corte sobre los puntos medios entre valores distintos de entropía semántica. El ajuste se realizó con scikit-learn 1.9.1 el 2026-11-18, con estados ocultos recogidos mediante el proveedor `hf_transformers` bajo transformers 5.19.0 y torch 2.14.1+cu130 (CUDA 13.0).

La sonda sigue a Kossen et al. (2024) con desviaciones documentadas (D1–D11 y D13 activas), entre ellas el uso del chat template del modelo con instrucción de respuesta breve y zero-shot, en lugar del prompt few-shot de texto plano del paper.

## Capacidades

- Predicción de p(alta entropía semántica) a partir de un único forward pass sobre el prompt.
- Detección de alucinaciones en entornos de producción con latencia reducida frente a la entropía semántica clásica.
- Sustitución del muestreo de N respuestas y la verificación de significado por pares.
- Integración con el framework `hallucinations-math-lab` mediante la variable de entorno `SEP_PROBE_PATH`.
- Verificación de compatibilidad del backbone: el detector rechaza puntuar si el modelo bajo prueba no es el mismo backbone, misma revisión, mismo número de capas, mismo tamaño oculto, mismo chat template y misma instrucción de respuesta.
- Calibración de umbral configurable mediante `SEP_THRESHOLD` y `eval.calibrate_threshold`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Detección de alucinaciones en producción: la sonda puntúa cada prompt antes de generar, permitiendo activar una estrategia de escalado (por ejemplo, muestreo múltiple o revisión humana) solo cuando p(alta SE) supera el umbral calibrado.
- Enrutamiento selectivo de consultas: en un sistema de atención al cliente, las preguntas con alta probabilidad de entropía semántica se derivan a un modelo mayor o a un humano, reduciendo el coste del camino común.
- Filtrado previo en pipelines RAG: antes de que el modelo responda sobre documentos recuperados, la sonda identifica preguntas ambiguas o fuera de dominio donde el riesgo de alucinación es alto.
- Evaluación de calidad en CI/CD de modelos: integrar la sonda como test de regresión que mide el riesgo de alucinación de un checkpoint concreto sobre un conjunto de preguntas de referencia.
- Monitorización en tiempo real: al requerir solo una pasada por el decoder, la sonda puede ejecutarse en cada petición sin degradar significativamente el throughput del servicio.
- Investigación en incertidumbre: comparar la entropía semántica completa con la aproximación de la sonda en distintos dominios y calibrar umbrales por dominio mediante `eval.calibrate_threshold`.
- Selección de capas y posiciones de token: el repositorio incluye barridos de capas (`layer_sweep` en `metrics.json`) útiles para estudiar qué estados ocultos concentran la señal de incertidumbre.

## Benchmarks y rendimiento

Resultados sobre 200 preguntas de benchmark (ninguna de entrenamiento, 133 alucinadas), AUROC frente a alucinación con IC 95 % por bootstrap:

| Detector | AUROC | IC 95 % |
|---|---|---|
| `predictive_entropy` | 0.750 | 0.679–0.817 |
| `semantic_entropy_probe` | 0.780 | 0.707–0.847 |
| `semantic_entropy` | 0.790 | 0.733–0.847 |
| `discrete_semantic_entropy` | 0.791 | 0.735–0.848 |

Validación cruzada anidada sobre el conjunto de entrenamiento (5 folds en bucle externo e interno), AUROC frente a entropía semántica binarizada, media ± desviación típica entre folds:

| Posición de token | Capas (repo) | Capas (paper, probable) | AUROC CV anidada | AUROC capa L sola |
|---|---|---|---|---|
| TBG (servida) | 19, 20, 21, 22, 23 | 20, 21, 22, 23, 24 | 0.800 ± 0.026 | 0.792 ± 0.041 |
| SLT | 15, 16, 17, 18, 19 | 16, 17, 18, 19, 20 | 0.804 ± 0.036 | 0.712 ± 0.047 |

Umbral recomendado en entrenamiento: 0.0002279091383144719 (Youden's J sobre probabilidades out-of-fold frente a error del modelo). Sobre las filas de entrenamiento marca errores con TPR 0.886, FPR 0.434 y tasa de escalado 0.728. El valor por defecto de `SEP_THRESHOLD` (0.5) es un placeholder no calibrado.

## Requisitos de hardware

- La sonda en sí es un clasificador logístico de pocos parámetros; su coste es despreciable frente al backbone.
- VRAM estimada para inferencia: depende enteramente de `google/gemma-4-E2B-it` en bfloat16; no disponible el dato exacto en la información proporcionada.
- GPU recomendadas: las compatibles con el backbone Gemma 4 E2B (no especificadas en la información disponible).
- Opciones de despliegue: el autor indica integración mediante `hallucinations-math-lab` con `SEP_PROBE_PATH=hf://eladlaor/SEP-gemma-4-E2B-it@v2`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para la sonda.
- Latencia y throughput: la ventaja declarada es un único forward pass frente a N muestras y comprobaciones NLI por pares; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo / método | Tipo | Coste de inferencia | AUROC vs alucinación | Licencia |
|---|---|---|---|---|
| `semantic_entropy_probe` (este) | Sonda lineal sobre 1 forward pass | 1 pasada | 0.780 | Apache 2.0 |
| `semantic_entropy` | Muestreo + NLI por pares | N muestras + NLI | 0.790 | No disponible |
| `discrete_semantic_entropy` | Muestreo + agrupación discreta | N muestras + NLI | 0.791 | No disponible |
| `predictive_entropy` | Entropía de la distribución de tokens | 1 pasada | 0.750 | No disponible |

No se dispone de comparación con sondas equivalentes de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La puntuación es p(alta entropía semántica), no una probabilidad de alucinación ni una medida en nats; interpretarla como tal es incorrecto.
- La sonda fue entrenada para imitar la entropía semántica binarizada, no para detectar errores directamente; su AUROC debe leerse junto al de la entropía semántica sobre las mismas preguntas.
- El umbral por defecto (0.5) no está calibrado; es imprescindible calibrar `SEP_THRESHOLD` sobre un conjunto de desarrollo propio con `eval.calibrate_threshold`.
- Solo es válida para el backbone exacto `google/gemma-4-E2B-it` en la revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`, con 35 capas, hidden size 1536, chat template con SHA-256 `0a2c8073...` e instrucción de respuesta "Answer the following question as briefly as possible."; el detector rechaza puntuar en caso contrario.
- El conjunto de calibración es de 500 preguntas y el benchmark de 200; el rendimiento en dominios distintos no está caracterizado.
- La numeración de capas del paper no está verificada (el autor indica "likely, not verified").
- La licencia Apache 2.0 del repositorio no exime del cumplimiento de la licencia de Gemma 4 para el backbone subyacente.
- Riesgo de sesgo y alucinación del backbone no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eladlaor/SEP-gemma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de calibración: https://huggingface.co/datasets/eladlaor/SEP-gemma-4-E2B-it-calibration
- Repositorio de software: https://github.com/eladlaor/hallucinations-math-lab
- Commit usado para el ajuste: https://github.com/eladlaor/hallucinations-math-lab/tree/38eded82b18454189356373e465ed1c6cb034290
- Paper de referencia (Kossen et al., 2024): https://arxiv.org/abs/2406.15927
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
