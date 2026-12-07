# Dumi2025/hdfs-line-anomaly-roberta-base

## Resumen

`hdfs-line-anomaly-roberta-base` es un ajuste fino de `FacebookAI/roberta-base` publicado por el usuario Dumi2025 en Hugging Face, orientado a la deteccion de anomalias a nivel de linea en logs del sistema de ficheros distribuido HDFS. El modelo resuelve una tarea de clasificacion de texto binaria (0 = normal, 1 = anomalia) que recibe como entrada un par de frases: la linea de log a evaluar y un resumen del bloque al que pertenece. Esta formulacion con contexto de bloque es la innovacion central del ajuste, ya que el propio autor reporta que la clasificacion de lineas aisladas es practicamente inutil (F1 de anomalia de 0,0493) frente al rendimiento con contexto (0,9057).

El modelo cuenta con 124.647.170 parametros y se distribuye en formato safetensors con un tamano de repositorio de 0,5 GB, lo que corresponde a pesos en precision completa (fp32) o fp16. La arquitectura subyacente es RoBERTa base, un transformer encoder-only con 12 capas y 125M de parametros, reutilizado aqui como clasificador de secuencias. El pipeline declarado en Hugging Face es `text-classification`.

Es relevante ahora porque aborda un problema clasico de operaciones (deteccion de fallos en sistemas distribuidos a partir de logs) con un enfoque de bajo coste computacional y un modelo pequeno que puede desplegarse en hardware modesto. Sin embargo, la informacion publicada es muy limitada: no hay licencia declarada, no se especifican idiomas soportados, no hay model card extendida ni datos de benchmarks mas alla de la validacion cruzada interna del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa base, 12 capas) para clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa base soporta hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se mencionan GGUF ni otras) |
| Idiomas soportados | no disponibles (los logs HDFS estan en ingles tecnico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/roberta-base |
| Tarea | Clasificacion binaria de lineas de log (normal/anomalia) |
| Entrada | Par de frases (linea de log, resumen de bloque) |
| Umbral de decision | 0,5 (`anomaly_threshold` en config.json) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) de `FacebookAI/roberta-base`, un transformer encoder-only con atencion bidireccional y 12 capas. La cabeza de clasificacion es la estandar de RoBERTa para `text-classification`, que produce una distribucion sobre dos etiquetas. La entrada se formula como un par de secuencias: la linea de log individual y un resumen del bloque de mensajes al que pertenece. En el preprocesado, los identificadores de bloque, las direcciones IP y los numeros largos se sustituyen por los tokens `BLK`, `IP` y `N`, y el resumen de bloque lista cada mensaje una vez con su recuento (por ejemplo, `3x message ; ...`).

El entrenamiento se realizo sobre el dataset LogHub HDFS_v1 (DOI 10.5281/zenodo.8196385), con 20.000 bloques muestreados. Los hiperparametros reportados son: 2,0 epocas, batch de 16, learning rate de 3e-05, precision bf16, sobre una NVIDIA RTX PRO 4500 Blackwell en RunPod, con identificador de ejecucion `roberta-hdfs-linectx-42` y fecha 2026-11-11. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado convencional. La innovacion tecnica destacable no esta en la arquitectura sino en la formulacion de la entrada: la incorporacion del contexto de bloque como segunda secuencia, que segun el autor eleva el F1 de anomalia de 0,0493 a 0,9057.

## Capacidades

- Clasificacion binaria de lineas de log: determina si una linea de log de HDFS corresponde a un comportamiento normal o anomalo.
- Deteccion de anomalias con contexto de bloque: incorpora un resumen del bloque de mensajes como segunda entrada, lo que permite desambiguar lineas que aisladas serian indistinguibles.
- Normalizacion de entidades: el preprocesado sustituye identificadores de bloque, IPs y numeros largos por tokens genericos, lo que reduce el sobreajuste a valores concretos.
- Procesamiento de texto tecnico en ingles: los logs HDFS estan en ingles, aunque no se declaran idiomas oficialmente.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking), vision ni audio.
- No es un modelo generativo: no produce texto libre, solo una etiqueta y una probabilidad.

## Casos de uso

- Monitorizacion de clusters HDFS en produccion: el modelo puede clasificar cada linea de log entrante como normal o anomala en tiempo real, permitiendo alertas tempranas de fallos en el sistema de ficheros distribuido. Su tamano reducido (125M parametros) permite inferencia de baja latencia en CPU o GPU modestas.
- Analisis post-mortem de incidentes: dado un volcado de logs de HDFS, el modelo puede etiquetar linea a linea para localizar el bloque de mensajes que precede a un fallo, usando el resumen de bloque como contexto para reducir falsos positivos.
- Filtrado y priorizacion de alertas: en lugar de que los operadores revisen manualmente miles de lineas, el modelo puede preclasificar y priorizar las lineas con alta probabilidad de anomalia (umbral configurable en config.json), reduciendo la carga de triaje.
- Generacion de datasets etiquetados: el modelo puede usarse para pre-etiquetar grandes volumenes de logs no anotados, que luego se revisan manualmente, acelerando la creacion de datos de entrenamiento para modelos mas grandes.
- Deteccion de regresiones tras despliegues: comparando la tasa de lineas anomalas antes y despues de un cambio en el cluster, el modelo puede servir como indicador de salud del sistema en pipelines de CI/CD de infraestructura.
- Investigacion en deteccion de anomalias en logs: como baseline reproducible (pesos publicos, hiperparametros documentados) para comparar nuevas tecnicas de deteccion de anomalias en HDFS_v1.
- Educacion y prototipado: por su tamano y coste, es adecuado para demostrar pipelines de clasificacion de logs en entornos academicos o de pruebas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de validacion cruzada de 5 folds por bloque reportados por el autor en la model card, con umbral de decision de 0,5:

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 de anomalia | 0,9057 | 0,0493 |
| Precision de anomalia | 0,8317 | 0,0253 |
| Recall de anomalia | 0,9941 | 0,9806 |
| ROC-AUC | 0,9946 | 0,5236 |
| IC 95 % del F1 (bootstrap por bloque) | [0,8787, 0,9266] | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de logs. No hay comparacion con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (125M parametros x 4 bytes) y alrededor de 0,25 GB en fp16. En la practica, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor entreno en una NVIDIA RTX PRO 4500 Blackwell, pero para inferencia basta una GTX 1650, RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e integradas.
- Opciones de despliegue: al ser un modelo de Hugging Face Transformers con safetensors, puede servirse con `transformers` (pipeline de text-classification), Text Generation Inference no aplica (no es generativo), y se puede exportar a ONNX para inferencia optimizada. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma nativa sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU por linea, pero son estimaciones no confirmadas.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas en la model card. Como alternativas genericas de la misma categoria (clasificacion de logs o deteccion de anomalias en HDFS) podrian citarse enfoques como DeepLog, LogAnomaly o clasificadores basados en BERT, pero no se dispone de datos de rendimiento comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdfs-line-anomaly-roberta-base | 124,6M | no disponible | Clasificacion de lineas de log HDFS | no disponible | Hugging Face |
| FacebookAI/roberta-base | 125M | 512 tokens | Modelo base generico (encoder) | MIT | Hugging Face |
| Alternativas de deteccion de logs | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado exclusivamente sobre logs de HDFS_v1; no se espera que generalice a otros sistemas de logs sin reentrenamiento.
- Dependencia del contexto de bloque: sin el resumen de bloque como segunda entrada, el rendimiento cae drasticamente (F1 de 0,0493), por lo que el pipeline de preprocesado es obligatorio.
- Precision moderada: con un recall de 0,9941 y precision de 0,8317, el modelo genera una tasa no despreciable de falsos positivos (aproximadamente 1 de cada 6 alertas es falsa), lo que puede saturar a los operadores si no se ajusta el umbral.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido. Es un riesgo legal para produccion.
- Idiomas no declarados: aunque los logs estan en ingles tecnico, no hay confirmacion oficial de soporte multilingue.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en lineas ambiguas o fuera de distribucion.
- Sesgos: no se documentan sesgos, pero el muestreo de 20.000 bloques puede no representar toda la variabilidad de HDFS_v1.
- Sin garantias de mantenimiento: el autor no ha publicado documentacion extendida ni un plan de actualizaciones; el modelo tiene 0 likes y 69 descargas en el momento de la consulta.
- Fecha de creacion futura (2026-11-11): la metadata del repositorio indica fechas que pueden ser inconsistentes con el momento actual, lo que conviene verificar antes de confiar en la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-roberta-base
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
