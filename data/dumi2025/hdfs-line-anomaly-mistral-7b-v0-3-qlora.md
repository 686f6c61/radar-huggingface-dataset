# Dumi2025/hdfs-line-anomaly-Mistral-7B-v0.3-qlora

## Resumen

El modelo `Dumi2025/hdfs-line-anomaly-Mistral-7B-v0.3-qlora` es un adaptador LoRA con cabeza de clasificación entrenado sobre `mistralai/Mistral-7B-v0.3` para la detección de anomalías a nivel de línea en logs HDFS. Lo publica el usuario Dumi2025 y resuelve un problema clásico de operaciones y seguridad: identificar líneas de log anómalas en sistemas distribuidos HDFS, usando como entrada un par (línea de log, resumen del bloque) con normalización de identificadores (`BLK`, `IP`, `N`).

La propuesta técnica destaca por combinar un modelo de lenguaje de 7.000 millones de parámetros cargado en cuantización 4-bit NF4 con un adaptador QLoRA y una cabeza de clasificación binaria (0 = Normal, 1 = Anomalía). El dato más llamativo es la dependencia crítica del contexto de bloque: con contexto, el F1 de anomalía alcanza 0,5872 y el ROC-AUC 0,9825; sin contexto (línea aislada), el F1 cae a 0,0490 y el ROC-AUC a 0,5147, lo que demuestra que el modelo no es útil como clasificador de líneas sueltas.

El repositorio ocupa 0,7 GB y se distribuye en formato safetensors, con una configuración adicional (`anomaly_config.json`) que define el umbral de decisión (0,5) y el formato de entrada. Es relevante para equipos que quieran evaluar enfoques basados en LLM para análisis de logs, aunque su licencia no está declarada y su rendimiento en precisión es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) con adaptador LoRA y cabeza de clasificación de secuencias |
| Parametros totales | 7.000 millones (modelo base Mistral-7B-v0.3); adaptador LoRA con r=64, alpha=128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit NF4 para los pesos del modelo base; adaptador LoRA y cabeza de clasificación en precisión de entrenamiento |
| Idiomas soportados | No disponibles (el dominio es logs HDFS en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `mistralai/Mistral-7B-v0.3`, un transformer decoder-only de 7.000 millones de parámetros, al que se le añade un adaptador LoRA (r=64, alpha=128) y una cabeza de clasificación de secuencias para clasificación binaria. El modelo base se carga en cuantización 4-bit NF4 con cómputo en bf16, lo que reduce el requisito de memoria respecto a la inferencia en precisión completa. La carga se realiza mediante `peft.AutoPeftModelForSequenceClassification.from_pretrained` con la configuración de cuantización correspondiente.

El entrenamiento emplea QLoRA durante 2,0 épocas, con batch efectivo de 16 y tasa de aprendizaje de 0,0001, ejecutado en una NVIDIA H100 80GB HBM3 en RunPod (run `mistral-qlora-hdfs-linectx-42`, 2026-11-13T01:33:16). Los datos provienen de LogHub HDFS_v1 (DOI 10.5281/zenodo.8196385), con 20.000 bloques muestreados. La entrada es un par de frases (línea de log, resumen del bloque), donde los identificadores de bloque, IPs y números largos se sustituyen por `BLK`, `IP` y `N`, y el resumen del bloque lista cada mensaje una vez con su recuento (`3x mensaje ; ...`). Las etiquetas son las oficiales de bloque de HDFS_v1, heredadas por cada línea. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Clasificación binaria de líneas de log HDFS en Normal (0) o Anomalía (1), heredando la etiqueta oficial del bloque.
- Clasificación condicionada por contexto de bloque: la entrada combina la línea individual con un resumen agregado de los mensajes del bloque.
- Normalización de entidades en logs: sustitución de IDs de bloque, direcciones IP y números largos por tokens genéricos.
- Procesamiento de texto en inglés (dominio de los logs HDFS), aunque los idiomas soportados no están declarados formalmente.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, visión, tool calling ni agentes; el modelo está especializado exclusivamente en clasificación.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Monitorización de clústeres HDFS: el modelo clasifica cada línea de log como normal o anómala usando el resumen del bloque como contexto, lo que permite priorizar alertas en pipelines de observabilidad donde el contexto de bloque es accesible.
- Detección de fallos en operaciones de escritura/lectura de bloques: al agregar los mensajes repetidos del bloque, el modelo puede señalar anomalías que solo se manifiestan al considerar la secuencia completa y no la línea aislada.
- Análisis forense de incidentes: dado un conjunto de logs HDFS históricos, se pueden puntuar las líneas con el umbral de 0,5 para reducir el volumen de revisión manual, sabiendo que la precisión es baja y la recuperación alta.
- Investigación en detección de anomalías basada en LLM: el modelo sirve como línea base reproducible para comparar enfoques de contexto de bloque frente a clasificadores clásicos (por ejemplo, DeepLog o LogAnomaly) sobre HDFS_v1.
- Evaluación de la importancia del contexto: el contraste documentado entre contexto de bloque (F1 0,5872) y línea aislada (F1 0,0490) lo convierte en un caso de estudio útil para diseñar features de agregación en sistemas de log.
- Filtrado preliminar en pipelines de seguridad: con recall de anomalía de 0,9193, puede usarse como primera etapa de cribado para no perder anomalías, dejando la validación fina a un segundo clasificador de mayor precisión.

## Benchmarks y rendimiento

Resultados de validación cruzada 5-fold por bloque, a nivel de línea de log, con umbral de decisión 0,5 (pooled sobre los cinco folds de test):

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 anomalia | 0,5872 | 0,0490 |
| Precision anomalia | 0,4314 | 0,0251 |
| Recall anomalia | 0,9193 | 0,9533 |
| ROC-AUC | 0,9825 | 0,5147 |
| IC 95 % F1 (bootstrap por bloque) | [0,5595, 0,6144] | No disponible |
| Umbral de decision | 0,5000 (`anomaly_threshold` en `anomaly_config.json`) | 0,5000 |

Notas del autor: los folds 0 y 1-4 provienen de dos ejecuciones con ajustes idénticos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB en safetensors (adaptador LoRA y cabeza); el modelo base Mistral-7B-v0.3 en 4-bit NF4 requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA H100 80GB HBM3 (RunPod); para inferencia son suficientes GPUs de gama alta consumer o profesional.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantización 4-bit NF4.
- Opciones de despliegue: carga mediante `peft.AutoPeftModelForSequenceClassification.from_pretrained` con `quantization_config` (bitsandbytes 4-bit NF4); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador LoRA con cabeza de clasificación estas herramientas no son directamente aplicables sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumi2025/hdfs-line-anomaly-Mistral-7B-v0.3-qlora | 7.000 M (base) + LoRA | No disponible | Clasificación de líneas HDFS con contexto de bloque | No disponible | Hugging Face (0 descargas, 0 likes) |
| Mistral-7B-v0.3 (base) | 7.000 M | 32.768 tokens (según documentación pública de Mistral) | LLM generalista | Apache 2.0 (según documentación pública de Mistral) | Hugging Face |
| Clasificadores clásicos de anomalías en logs (DeepLog, LogAnomaly) | No disponible | Secuencias de log | Modelos específicos de secuencia | Varía según implementación | Repositorios académicos |

No se dispone de datos de benchmarks comparativos directos entre este adaptador y los clasificadores clásicos en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Dependencia crítica del contexto de bloque: sin el resumen del bloque, el F1 de anomalía cae a 0,0490 y el ROC-AUC a 0,5147, por lo que el modelo es inutilizable para clasificar líneas aisladas.
- Precisión baja: con contexto, la precisión de anomalía es 0,4314, lo que implica una tasa elevada de falsos positivos; el umbral de 0,5 puede requerir ajuste según el caso de uso.
- El recall alto (0,9193) sugiere un sesgo hacia la clase anomalía; conviene calibrar el umbral si el coste de los falsos positivos es alto.
- Licencia no declarada: no se especifican términos de uso comercial ni restricciones, lo que impide asumir su uso en producción sin consultar al autor.
- Idiomas no declarados formalmente; el dominio es exclusivamente logs HDFS en inglés y el modelo no está diseñado para otros idiomas ni dominios.
- Riesgo de sobreajuste al dataset HDFS_v1: el entrenamiento y la evaluación se realizan sobre 20.000 bloques del mismo corpus, sin validación en otros sistemas de logs.
- Tamaño de muestra y reproducibilidad: los folds 0 y 1-4 provienen de dos ejecuciones con ajustes idénticos, lo que introduce una posible dependencia entre particiones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación independiente.
- No se documentan salvaguardas frente a entradas malformadas ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-Mistral-7B-v0.3-qlora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
- Repositorio LogHub (referencia del dataset): https://github.com/logpai/loghub
