# dungnv/poset-qwen35-27b-heads

## Resumen

POSET length predictors for Qwen3.5-27B es un conjunto de cabezas predictoras (heads) y artefactos de calibración que estiman la longitud de razonamiento de Qwen/Qwen3.5-27B, es decir, el número de tokens generados antes de la etiqueta think de cierre. Lo desarrolla el usuario dungnv y no es un modelo de lenguaje generativo autónomo, sino un complemento de planificación para el scheduler conformal POSET y el baseline TRAIL. Su función es predecir cuántos tokens de razonamiento consumirá una petición, tanto en tiempo de prompt (antes de generar) como en tiempo de decodificación (de forma progresiva), para permitir políticas de scheduling y presupuestos de cómputo informados.

El paquete incluye dos tipos de cabezas de decodificación sobre activaciones del modelo base: una cabeza de progreso POSET que modela la fracción p = t/T mediante un MLP 5120 → 512 → 512 → 1 con salida sigmoide, y una cabeza binned estilo TRAIL que clasifica la longitud restante en 20 bins sobre [0, 8000]. Además, incorpora un predictor en tiempo de prompt ψ (mean-pooling de activaciones de prefill seguido de Linear(5120,256) → ReLU → Dropout(0.3) → Linear(256,1) sobre √T) con radios de conformal split por nivel α, y un predictor BERT basado en google-bert/bert-base-cased afinado sobre 20 bins cuantiles de T.

Es relevante porque aborda un problema práctico de serving: los modelos con razonamiento extendido tienen longitudes de salida muy variables y difíciles de anticipar, lo que complica la gestión de colas, el batch scheduling y el aprovisionamiento de KV cache. El repositorio ocupa 0,5 GB, se basa en Qwen/Qwen3.5-27B y publica métricas offline de error absoluto medio, correlación de Spearman y cobertura conformal sobre trazas reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas MLP y BERT sobre activaciones de Qwen3.5-27B (no es un LLM generativo) |
| Parametros totales | No disponible (el modelo base Qwen3.5-27B tiene 27B; las cabezas son de tamaño reducido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para las cabezas; el modelo base se evaluó con max_tokens 32768 |
| Tipos de cuantizacion | No disponible (pesos en bf16 durante el entrenamiento; artefactos .pt y .npz) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | .pt (PyTorch), .npz (radios conformales), .json (especificación y splits) |

## Arquitectura y entrenamiento

El componente principal de decodificación es una cabeza de progreso POSET: un MLP de tres capas (5120 → 512 → 512 → 1) con ReLU, dropout 0,1 y entradas estandarizadas, que predice la fracción p = t/T y se lee como R̂ = t(1−p)/p. La activación de entrada se toma de la capa 30 (salida del input_layernorm de la capa 31 del decoder) y el token de cierre think tiene id 248069. En paralelo, la cabeza binned de TRAIL reutiliza la misma MLP pero formula la tarea como clasificación en 20 bins iguales de longitud restante sobre [0, 8000]. Ambas cabezas se entrenan con early stopping sobre un 5% de validación interna separada por traza.

El predictor en tiempo de prompt ψ aplica mean-pooling sobre las activaciones de prefill, pasa por Linear(5120,256) → ReLU → Dropout(0,3) → Linear(256,1) y predice sobre √T; sus radios de conformal split se calculan por nivel α ∈ {0,05, 0,1, …, 0,9} a partir de prompts de calibración chat y ForeLen más conjuntos de razonamiento. El predictor BERT de TRAIL es un bert-base-cased afinado sobre 20 bins cuantiles de T, con lectura softmax · mids. Los datos de entrenamiento son trazas generadas con Qwen3.5-27B en bf16, temperatura 0 y max_tokens 32768: 12.888 trazas chat de entrenamiento (1.827 calibración, 1.829 evaluación), 8.309 trazas ForeLen (2.066 calibración, 2.372 evaluación) y 27.908 / 5.862 / 4.709 prompts para ψ y BERT. Las trazas con generaciones truncadas se descartan. Los prompts chat provienen de WildChat-1M y LMSYS-Chat-1M.

## Capacidades

- Predicción de longitud de razonamiento en tiempo de decodificación mediante la cabeza de progreso POSET (lectura R̂ = t(1−p)/p).
- Predicción de longitud restante por bins (20 bins sobre [0, 8000]) con la cabeza TRAIL.
- Predicción de longitud total en tiempo de prompt con ψ sobre activaciones de prefill.
- Predicción de longitud total en tiempo de prompt con el BERT afinado (TRAIL).
- Calibración conformal por nivel α para cuantificar incertidumbre de la predicción (radios q_t y radios split de ψ).
- Soporte de dos distribuciones de prompt diferenciadas: chat (WildChat / LMSYS) y base (ForeLen).
- No genera texto, no razona, no ejecuta tool calling ni dispone de capacidades multimodales propias; hereda únicamente la información codificada en las activaciones del modelo base.

## Casos de uso

- Scheduling de peticiones con razonamiento largo: el scheduler POSET puede usar la predicción de T en tiempo de prompt para asignar presupuestos de cómputo y ordenar la cola, reduciendo el riesgo de bloquear GPUs con generaciones muy largas.
- Aprovisionamiento de KV cache: estimar la longitud esperada antes de admitir una petición permite reservar memoria con antelación y evitar OOM o desalojos en servidores vLLM.
- Early stopping informado: la cabeza de progreso permite decidir en cada paso si la generación va a exceder el presupuesto y abortar o degradar la política, con cobertura conformal controlada al nivel α elegido.
- Enrutamiento entre modelos: si la predicción indica que la petición requiere poco razonamiento, se puede derivar a un modelo menor o a un modo sin thinking, reservando Qwen3.5-27B para las peticiones que lo justifiquen.
- Planificación de lotes en inferencia por lotes: agrupar peticiones con longitudes predichas similares para minimizar el padding y el desbalanceo de pasos de decodificación.
- Evaluación de políticas de serving: usar los workloads publicados (wc20k, lm20k, fl_test) con longitudes verdaderas para comparar POSET frente a TRAIL y frente a baselines sin predicción en experimentos reproducibles.
- Investigación en calibración conformal aplicada a LLMs: los radios q_t y los splits de calibración permiten estudiar garantías de cobertura sobre longitudes de razonamiento en distintos dominios (matemáticas, código, MMLU, IFEval).

## Benchmarks y rendimiento

Resultados offline sobre trazas de evaluación reservadas:

| Cabeza | MAE por token | MAE por traza | Spearman ρ | Cobertura α=0,5 | Anchura media |
|---|---|---|---|---|---|
| chat_progress | 756 | 390 | 0,778 | 0,473 | 634 |
| base_progress | 1.492 | 771 | 0,841 | 0,470 | 1.531 |

Ranking de los predictores en tiempo de prompt sobre prompts de evaluación reservados (Spearman ρ / porcentaje de pares correctamente ordenados):

| Conjunto | n | ψ (POSET) | BERT (TRAIL) |
|---|---|---|---|
| Chat, agrupado | 1.829 | 0,70 / 76% | 0,65 / 74% |
| LMSYS | 925 | 0,74 / 78% | 0,68 / 76% |
| WildChat | 904 | 0,65 / 74% | 0,60 / 72% |
| ForeLen, agrupado | 2.372 | 0,85 / 84% | 0,79 / 80% |
| math | 940 | 0,89 / 85% | 0,77 / 79% |
| gsm8k | 528 | 0,57 / 70% | 0,37 / 62% |
| mmlu-stem | 435 | 0,71 / 76% | 0,59 / 71% |
| mbpp | 144 | 0,64 / 74% | 0,37 / 63% |
| longseq | 138 | 0,63 / 73% | 0,64 / 74% |
| cruxeval | 119 | 0,69 / 75% | 0,57 / 71% |
| ifeval | 68 | 0,59 / 71% | 0,41 / 64% |

## Requisitos de hardware

- Las cabezas son ligeras (repo de 0,5 GB) y pueden ejecutarse en CPU, pero requieren las activaciones del modelo base Qwen3.5-27B, por lo que el coste real de inferencia lo domina el LLM subyacente.
- Para generar activaciones del modelo base en bf16 se necesita hardware capaz de servir un modelo de 27B: A100 40/80 GB, H100 80 GB o configuraciones multi-GPU.
- En GPU de consumo (RTX 4090 24 GB) el modelo base de 27B no cabe en bf16; sería necesario cuantizar, lo que altera la distribución de activaciones respecto a la usada en el entrenamiento de las cabezas.
- El predictor BERT (bert-base-cased) y ψ son mucho más ligeros y pueden ejecutarse en GPU de consumo o CPU una vez extraídas las activaciones de prefill.
- Opciones de despliegue: el repositorio está orientado a un pipeline propio (`poset`, rama `pipeline-two-vllm`) con entrenamiento en bf16 y soporte de vLLM para el modelo base; no se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Enfoque | Métrica destacada | Licencia |
|---|---|---|---|---|---|
| POSET (este repo) | Predictor de longitud | Qwen3.5-27B | Conformal + progreso | ψ Spearman 0,85 en ForeLen | No disponible |
| TRAIL (BERT) | Predictor de longitud | bert-base-cased | Bins cuantiles | Spearman 0,79 en ForeLen | No disponible |
| MAPS SP-7B | Predictor de longitud | No disponible | Targets por temperatura | No disponible | No disponible |

La comparación directa con otros predictores de longitud publicados no está disponible en la información proporcionada; los únicos datos comparativos son los internos entre ψ, BERT y la cabeza binned de TRAIL.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para producir texto, código ni respuestas; solo predice longitudes de razonamiento.
- Depende críticamente de Qwen3.5-27B y de la capa 30 de su decoder; cualquier cambio de versión, cuantización o arquitectura del modelo base invalida las cabezas.
- Las predicciones se calibraron con temperatura 0 y max_tokens 32768; con otras temperaturas o límites la distribución cambia y la cobertura conformal puede no mantenerse.
- El MAE por traza es alto en términos absolutos (390 tokens en chat, 771 en ForeLen), lo que limita su uso cuando se necesita precisión fina por petición.
- El rendimiento en gsm8k (Spearman 0,57) y en ifeval (0,59) es notablemente inferior al de math (0,89), lo que indica sesgo por dominio.
- Las trazas con generaciones truncadas se descartaron del entrenamiento, de modo que el modelo no está calibrado para peticiones que agotan el límite de tokens.
- Los targets de MAPS usan solo temperatura 0, mientras que el paper original toma el máximo sobre varias temperaturas, lo que puede infraestimar longitudes en escenarios de muestreo.
- Los prompts chat provienen de WildChat-1M y LMSYS-Chat-1M y quedan sujetos a las licencias y términos de uso de esos datasets.
- La licencia del repositorio no está especificada, por lo que el uso comercial no está garantizado y debe consultarse con el autor.
- Las activaciones de las trazas (2,3 TB) no se han subido, así que no es posible reentrenar las cabezas de decodificación sin regenerarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dungnv/poset-qwen35-27b-heads
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Predictor BERT base: https://huggingface.co/google-bert/bert-base-cased
