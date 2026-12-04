# Manik2000/tabicl-energy-finetuning

## Resumen

TabICLv2 energy fine-tuning es un conjunto de checkpoints y sondas de densidad derivados del clasificador tabular TabICLv2 (`jingang/TabICL`, checkpoint `tabicl-classifier-v2-20260212.ckpt`). El autor, Manik2000, parte del modelo preentrenado y lo ajusta para que su energia $E(x) = -\log\sum_y \exp f(x)_y$ se aproxime a $-\log p(x \mid \text{context})$, es decir, para que el modelo aprenda una densidad condicional sobre las filas de consulta dado un contexto tabular. El repositorio incluye tanto los pesos ajustados como sondas lineales (ridge) que leen $\log p(x)$ directamente del flujo residual.

El modelo pertenece a la familia de foundation models para datos tabulares, donde TabICLv2 actúa como clasificador in-context: se le pasa un contexto de filas etiquetadas y predice etiquetas para filas nuevas sin reentrenamiento. Este fine-tuning anade una interpretacion generativa/energetica: la misma red que clasifica puede, tras el ajuste, estimar densidades. Es relevante para investigacion en modelos tabulares porque conecta clasificacion in-context con modelado de densidad y ofrece checkpoints de control (CE-only) y variantes con objetivos NCE, DSM y combinados.

El repo pesa 0,8 GB, esta en formato PyTorch y su licencia figura como "other", lo que obliga a revisar los terminos del modelo base TabICLv2 antes de cualquier uso. No hay pipeline declarado ni idiomas especificados, y el modelo no esta pensado para generacion de texto sino para inferencia sobre tablas numericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para datos tabulares (TabICLv2, clasificador in-context) con fine-tuning energetico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | contexto tabular de 128 a 1024 filas y 2 a 100 caracteristicas (segun prior de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo sobre datos tabulares, no textual) |
| Licencia | other (hereda las restricciones de TabICLv2; revisar terminos) |
| Formato de pesos | `.ckpt` (PyTorch) y sondas `.npz` |

## Arquitectura y entrenamiento

La base es TabICLv2, un transformer disenado para clasificacion tabular in-context: recibe un contexto de filas con etiquetas y devuelve logits por clase para cada fila de consulta. Sobre ese modelo se aplica un fine-tuning completo (todos los parametros) con una perdida compuesta `CE + λ · objetivo`, donde el objetivo energetico empuja la energia del modelo hacia la log-verosimilitud condicional. Se usan dos objetivos: NCE (contrastive) con λ=0,1 y DSM (score matching) con λ=1, ademas de una variante combinada 0,1·NCE + 1,0·DSM con 128 filas por bloque. El entrenamiento emplea lr 1e-5, 3 epocas y 32 datasets por paso.

Los datos de entrenamiento son tablas sinteticas generadas con el prior MLP SCM de TabICL (`PriorSpec`): caracteristicas continuas dependientes con z-score, entre 2 y 100 caracteristicas, entre 128 y 1024 filas y hasta 10 clases. Se publican dos escalas de prior (10.240 y 40.960 datasets) y un checkpoint de control solo con CE (λ=0). Ademas se incluyen sondas ridge que leen $\log p(x)$ del flujo residual tras la capa 8, con una readout que depende del numero de caracteristicas $d$ y de filas de contexto $n$ mediante terminos $w_0 + \log(d/10)\,w_d + \log(n/256)\,w_n$.

## Capacidades

- Clasificacion tabular in-context: predice etiquetas para filas de consulta dado un contexto etiquetado, sin reentrenamiento.
- Estimacion de densidad condicional: tras el fine-tuning, la energia del modelo aproxima $-\log p(x \mid \text{context})$.
- Lectura de $\log p(x)$ mediante sondas ridge sobre el flujo residual (capa 8), combinable con `log_softmax(logits)` para obtener $\log p(x, c)$.
- Soporte de contextos variables: 2 a 100 caracteristicas y 128 a 1024 filas, con readout ajustado por $d$ y $n$.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No se declaran capacidades multilingues (el modelo opera sobre tablas numericas, no sobre lenguaje).

## Casos de uso

- Deteccion de anomalias tabulares: usar la energia o la densidad estimada para puntuar filas raras respecto a un contexto de referencia; valores bajos de $p(x \mid \text{context})$ senalan outliers.
- Clasificacion tabular sin reentrenamiento: cargar un checkpoint con `TabICLClassifier` y hacer `fit` sobre el contexto para predecir etiquetas en produccion con datos que cambian con frecuencia.
- Investigacion en modelado de densidad tabular: comparar objetivos NCE, DSM y combinados frente al control CE-only para estudiar que objetivos preservan mejor la clasificacion.
- Interpretabilidad de foundation models tabulares: usar las sondas ridge para extraer representaciones de densidad del flujo residual y analizar que informacion codifica cada capa.
- Seleccion de datos y control de calidad: estimar la verosimilitud de lotes de datos sinteticos o reales para filtrar muestras improbables antes de entrenar otros modelos.
- Benchmarking de priors sinteticos: evaluar como el tamano del prior (10.240 vs 40.960 datasets) afecta a la calibracion de densidad y a la exactitud de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de exactitud o log-verosimilitud para los checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 0,8 GB, por lo que los checkpoints caben en GPUs consumer de 8-16 GB en precision de entrenamiento, aunque el consumo real depende del tamano del contexto tabular.
- GPU recomendadas: no disponible; por el tamano del repo, una RTX 3090 o RTX 4090 deberia ser suficiente para inferencia, y A100/H100 para experimentos con contextos grandes o fine-tuning.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: PyTorch nativo mediante `tabicl.TabICLClassifier` y las utilidades `tfmgen.finetuning` y `tfmgen.interp`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabICLv2 energy fine-tuning | no disponible | 128-1024 filas, 2-100 caracteristicas | Clasificacion y densidad tabular | other | Hugging Face |
| TabICLv2 (`jingang/TabICL`) | no disponible | contexto tabular similar | Clasificacion tabular in-context | no disponible | Hugging Face |
| TabPFN (referencia de la categoria) | no disponible | contexto tabular | Clasificacion tabular in-context | no disponible | publico |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas con TabPFN u otras alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con tablas sinteticas del prior MLP SCM; el rendimiento en datos reales con distribuciones distintas no esta validado.
- Los objetivos energeticos pueden degradar la exactitud de clasificacion respecto al modelo base; el checkpoint CE-only existe precisamente como control.
- Las sondas ridge solo funcionan con su modelo correspondiente y dependen de $d$ y $n$; `ProbeDensity` en PR #6 no lee estos ficheros.
- Licencia "other": es obligatorio revisar los terminos de TabICLv2 antes de uso comercial.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma (no aplica lenguaje natural, pero si posibles sesgos en el prior sintetico).
- No hay pipeline declarado ni garantias de soporte; el codigo asociado esta en un repositorio externo (`genwro-ai/generative-capabilities-of-tabular-foundation-models`) con PRs en curso.
- El modelo debe permanecer en modo `train` para devolver logits crudos por fila, lo que es contraintuitivo y puede causar errores en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Manik2000/tabicl-energy-finetuning
- Modelo base TabICLv2: https://huggingface.co/jingang/TabICL
- Repositorio de codigo: `genwro-ai/generative-capabilities-of-tabular-foundation-models` (secciones `tfmgen.finetuning` y `tfmgen.interp`, PR #6)
- Paper, blog o demo: no disponible en la informacion proporcionada.
