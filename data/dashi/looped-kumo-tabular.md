# dashi/Looped-Kumo-Tabular

## Resumen

Looped Kumo-Tabular es una familia de cuatro checkpoints que adaptan el modelo tabular `nvidia/Kumo-Tabular` (descrito en el paper arXiv:2611.23001) mediante una reorganización de sus bloques `ICLBlock` en una arquitectura transformer con bucles (looped transformer) de tipo Prelude-Core-Coda (`p + B×L + c`). El autor, identificado como `dashi`, publica estos pesos como fine-tuning del modelo base de NVIDIA, con atención de pesos compartidos entre iteraciones del core y adaptadores LoRA de profundidad a nivel de atención.

La propuesta central es aumentar la profundidad efectiva del modelo sin incrementar proporcionalmente el número de parámetros únicos, reutilizando bloques. Los checkpoints se destilan exclusivamente sobre episodios sintéticos generados con un prior de modelos causales estructurales (`SCMPrior`) contra un profesor `Kumo-Tabular` congelado, sin ver nunca datasets reales de benchmark. Esto permite evaluar su comportamiento estrictamente zero-shot sobre las 51 tareas de TabArena.

El modelo es relevante porque demuestra que el looping con pesos compartidos y adaptadores por paso puede igualar o superar ligeramente a los anclajes oficiales de NVIDIA en clasificación binaria, multiclase y regresión, manteniendo presupuestos de parámetros similares o incluso reducidos. La licencia es OpenMDW-1.1 y el repositorio ocupa 1,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), estructura Prelude-Core-Coda (`p + B×L + c`), pesos compartidos en el core, RMSNorm/LogScale no compartidos por paso, LoRA de profundidad a nivel de atención y salida temprana adaptativa opcional por fila |
| Parámetros totales | Cuatro variantes: `looped-small` 29,78 M (clf), `looped-small-lite` 19,75 M, `looped-medium` 66,13 M, `looped-medium-lite` 29,60 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo para datos tabulares, no texto) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | No disponible (repo de 1,6 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura reorganiza los 12 bloques `ICLBlock` de `Kumo-Tabular-Small` y los 24 de `Kumo-Tabular-Medium` en una estructura Prelude-Core-Coda. El prelude y la coda son bloques únicos, mientras que el core repite `B` bloques `L` veces con pesos compartidos. Cada paso del bucle lleva RMSNorm y LogScale propios (no compartidos), inicializados de forma alineada con las capas originales, y adaptadores LoRA de rango 16 a nivel de atención que diferencian cada iteración. Opcionalmente se aplica salida temprana adaptativa por fila. El orden de bucle es `stagewise`.

El entrenamiento es destilación zero-shot: los checkpoints se entrenan exclusivamente sobre episodios sintéticos de `SCMPrior` (modelos causales estructurales) contra un profesor `Kumo-Tabular` congelado, sin exposición a ningún dataset real de benchmark. Las variantes flagship usan el profesor `Kumo-Tabular-Large` (pasos `s2000` con EMA 0,995 para `looped-small`; `sweetspot` para `looped-small-lite`). La destilación usa contexto amplio y entre 700 y 800 pasos. No se menciona RLHF ni DPO, lo cual es coherente con una tarea de clasificación/regresión tabular.

## Capacidades

- Clasificación binaria tabular zero-shot sobre datasets no vistos.
- Clasificación multiclase tabular zero-shot.
- Regresión tabular zero-shot.
- Aprendizaje en contexto (ICL): el modelo consume episodios con ejemplos de entrenamiento en el contexto y predice sobre filas nuevas, sin ajuste de pesos.
- Aumento de profundidad efectiva mediante looping: `looped-small` alcanza 22 capas efectivas con 12 bloques únicos; `looped-medium` alcanza 44 capas efectivas con 24 bloques únicos.
- Compresión paramétrica: `looped-small-lite` reduce un 28,1 % los parámetros frente a `Kumo-Small` manteniendo 12 capas efectivas; `looped-medium-lite` reduce un 51,9 % frente a `Kumo-Medium`.
- Salida temprana adaptativa por fila (opcional) para reducir coste de inferencia en filas fáciles.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo especializado en datos estructurados.

## Casos de uso

- Clasificación binaria zero-shot en pipelines de scoring: el modelo puede evaluar datasets tabulares nuevos sin reentrenamiento, usando ejemplos etiquetados en el contexto, lo que encaja en entornos donde los datos cambian con frecuencia y el ciclo de reentrenamiento es caro.
- Predicción de riesgo de crédito o impago: con 30 datasets binarios de TabArena como referencia y ROC-AUC de 0,8494 en `looped-small`, es adecuado para prototipado rápido de modelos de riesgo antes de invertir en un modelo supervisado a medida.
- Segmentación multiclase de clientes o productos: `looped-medium` alcanza 0,9211 de accuracy multiclase zero-shot, útil para etiquetar catálogos o cohorts sin datos etiquetados propios.
- Regresión de demanda o precios: con GeoMean RMSE de 16,07 en `looped-medium`, puede servir como baseline fuerte en forecasting tabular cuando no hay histórico suficiente para entrenar un gradient boosting.
- Despliegue en entornos con recursos limitados: `looped-small-lite` (19,75 M parámetros) y `looped-medium-lite` (29,60 M) caben en CPU y GPUs de gama baja, permitiendo inferencia tabular en edge o en servicios con presupuesto de memoria reducido.
- Evaluación comparativa de modelos tabulares: como implementación de referencia de un transformer con bucles destilado zero-shot, sirve para estudiar el trade-off entre profundidad efectiva y parámetros en investigación sobre arquitecturas eficientes.
- Detección de anomalías o fraude en datos estructurados: la capacidad de clasificación binaria zero-shot permite puntuar transacciones con contexto de ejemplos recientes sin reentrenar, aunque requiere validación previa por el riesgo de alucinación en distribuciones alejadas del prior sintético.

## Benchmarks y rendimiento

Resultados zero-shot sobre TabArena-51 (30 binarios, 8 multiclase, 13 regresión), según la model card:

| Modelo | Estructura | Bloques únicos | Params (clf) | Profundidad efectiva | ROC-AUC binaria | Accuracy multiclase | GeoMean RMSE regresión | W/L/T vs Small |
|---|---|---|---|---|---|---|---|---|
| `looped-small` | `1 + 10×2 + 1` | 12 | 29,78 M | 22L | 0,8494 | 0,9201 | 16,22 | 16W / 28L / 7T |
| `looped-small-lite` | `4 + 2×3 + 2` | 8 | 19,75 M | 12L | 0,8467 | 0,9163 | 17,33 | 11W / 37L / 3T |
| `looped-medium` | `2 + 20×2 + 2` | 24 | 66,13 M | 44L | 0,8522 | 0,9211 | 16,07 | 30W / 18L / 3T |
| `looped-medium-lite` | `4 + 4×5 + 0` | 8 | 29,60 M | 24L | 0,8463 | 0,9162 | 17,88 | 14W / 35L / 2T |
| `Kumo-Tabular` small (oficial) | 12L sin bucle | 12 | 27,46 M | 12L | 0,8501 | 0,9196 | 16,07 | — |
| `Kumo-Tabular` medium (oficial) | 24L sin bucle | 24 | 61,49 M | 24L | 0,8524 | 0,9228 | 15,94 | 37W / 12L / 2T |
| `Kumo-Tabular` large (oficial) | 24L sin bucle | 24 | 213,67 M | 24L | 0,8535 | 0,9233 | 15,66 | 42W / 7L / 2T |

La model card también menciona un barrido de arquitectura sobre `Kumo-Small` con variantes comprimidas de 2 a 8 bloques únicos (por ejemplo `v7_b2_l6` con 7,83 M de parámetros y estructura `0 + 2×6 + 0`), pero la información disponible se corta antes de ofrecer sus métricas completas.

## Requisitos de hardware

- VRAM estimada: con 19,75 M a 66,13 M de parámetros, la inferencia en fp32 requiere aproximadamente entre 80 MB y 265 MB de pesos; en fp16 o bf16, entre 40 MB y 132 MB. El coste real depende del tamaño de los episodios en contexto (número de filas y columnas), que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para las variantes lite; para `looped-medium` con contextos grandes conviene una GPU de 8 GB o más (RTX 3060, RTX 4070, A10). No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas GTX 1660, RTX 3050 y superiores, siempre que el contexto tabular no sea muy grande.
- Opciones de despliegue: no se especifican en la model card. Al ser un modelo PyTorch de tamaño reducido, es desplegable con PyTorch nativo, TorchServe u ONNX Runtime; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (estos están orientados a modelos de lenguaje y no aplican directamente).
- Latencia y throughput: no disponibles. La salida temprana adaptativa por fila puede reducir el coste medio en inferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Params (clf) | Profundidad efectiva | ROC-AUC binaria | Accuracy multiclase | RMSE regresión | Licencia |
|---|---|---|---|---|---|---|
| `looped-medium` (este repo) | 66,13 M | 44L | 0,8522 | 0,9211 | 16,07 | OpenMDW-1.1 |
| `looped-small` (este repo) | 29,78 M | 22L | 0,8494 | 0,9201 | 16,22 | OpenMDW-1.1 |
| `Kumo-Tabular` medium (NVIDIA) | 61,49 M | 24L | 0,8524 | 0,9228 | 15,94 | No disponible en la información |
| `Kumo-Tabular` small (NVIDIA) | 27,46 M | 12L | 0,8501 | 0,9196 | 16,07 | No disponible en la información |
| `Kumo-Tabular` large (NVIDIA) | 213,67 M | 24L | 0,8535 | 0,9233 | 15,66 | No disponible en la información |

La comparación se limita a la familia Kumo-Tabular porque no se han proporcionado datos de otros modelos tabulares (TabPFN, XGBoost, CatBoost) en la información disponible.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sobre datos sintéticos (`SCMPrior`): aunque la evaluación es zero-shot sobre TabArena, el modelo nunca ha visto datos reales, lo que puede provocar un rendimiento inferior en distribuciones tabulares con estructuras causales muy distintas al prior sintético.
- Riesgo de alucinación en predicciones: como todo modelo generativo aplicado a clasificación, puede producir etiquetas o valores poco calibrados en columnas con tipos, escalas o cardinalidades no representadas en el entrenamiento.
- Sin información sobre sesgos: la model card no documenta sesgos demográficos, de selección ni de medición; en aplicaciones sensibles (crédito, seguros, salud) requiere auditoría previa.
- Idiomas: no aplica como modelo de texto, pero tampoco se documenta el tratamiento de columnas categóricas con texto multilingüe.
- Longitud de contexto no especificada: el número máximo de filas y columnas que admite el mecanismo ICL no se detalla, lo que limita la planificación de capacidad.
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos de NVIDIA con condiciones específicas; conviene revisar el archivo `LICENSE` antes de uso comercial, ya que la model card la etiqueta como `license: other`.
- Repositorio con pocas descargas (26) y sin likes: no hay validación comunitaria independiente de los resultados publicados.
- Los resultados de benchmarks provienen únicamente de la model card del autor; no se han verificado de forma independiente en la información disponible.
- No soporta texto, visión ni audio: su uso fuera de datos tabulares no está contemplado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dashi/Looped-Kumo-Tabular
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Paper de referencia: arXiv:2611.23001 (citado en la model card; no se proporciona URL directa)
- Licencia OpenMDW-1.1: referenciada como `LICENSE` dentro del repositorio de Hugging Face
- No se han encontrado en la búsqueda web enlaces relevantes al modelo; los resultados obtenidos corresponden al término culinario "dashi" y no guardan relación.
