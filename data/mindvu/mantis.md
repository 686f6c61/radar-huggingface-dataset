# mindvu/Mantis

## Resumen

Mantis es un modelo de espacio de pesos (*weight-to-language*) desarrollado por mindvu que inspecciona directamente los tensores PyTorch de un checkpoint, sin ejecutar pasadas forward sobre datos de entrada, y responde preguntas en lenguaje natural sobre su dominio, grupo de tarea, familia de arquitectura, escala de parametros y comparaciones entre dos modelos. Se construye sobre dos bases: el codificador de pesos congelado `weightspacelabs/theta-200M` y el backbone de lenguaje `Qwen/Qwen3-8B`, unidos mediante un proyector dinamico de bloques y adaptadores LoRA.

La relevancia practica reside en que permite caracterizar modelos de forma automatica a partir de sus pesos: clasificar checkpoints sin tarjeta de modelo, auditar repositorios de pesos, detectar discrepancias entre arquitectura declarada y real, o comparar dos checkpoints por profundidad y escala. El modelo almacena 71.974.400 parametros en `model.safetensors` (proyector de 28,3M mas 43,6M de adaptadores LoRA), con licencia Apache 2.0 y publicacion reciente en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: codificador de pesos theta-200M + proyector cross-block Transformer + Qwen3-8B con LoRA |
| Parametros totales | 71.974.400 (proyector 28,3M + LoRA 43,6M; el backbone Qwen3-8B y theta-200M se cargan aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Mantis encadena tres etapas. Primero, `weightspacelabs/theta-200M` actua como autoencoder de espacio de pesos congelado que codifica tensores ordenados por profundidad en latentes por capa y estadisticas globales de distribucion. Segundo, un proyector de bloques agrupados de 28,3M de parametros combina descriptores Fourier de parametros, tensores y escalas de bloque, atributos geometricos de tensor y representaciones con attention pooling intra-bloque, pasando todo por un Transformer cross-block de 2 capas que genera tokens suaves `<|model_start|>...<|model_end|>`. Tercero, `Qwen/Qwen3-8B` con LoRA de rango 16 (43,6M de parametros de adaptador) razona sobre esos tokens de pesos para responder consultas de un modelo o comparativas de dos modelos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la inspeccion directa de pesos sin forward pass, lo que permite analizar checkpoints arbitrarios de Hugging Face, locales o de `timm` de forma independiente de los datos de entrada.

## Capacidades

- Clasificacion de dominio del modelo en 6 clases: `text`, `vision`, `audio`, `multimodal`, `tabular`, `other`.
- Clasificacion de grupo de tarea en 3 clases: `generative`, `discriminative`, `other`.
- Identificacion de familia de red en 7 familias: `transformer`, `diffusion_unet`, `diffusion_transformer`, `cnn`, `ssm`, `hybrid`, `mlp`.
- Identificacion open-vocabulary del identificador canonico de arquitectura (`model_type`), por ejemplo `distilbert` o `resnet`.
- Estimacion de profundidad y escala: numero de parametros, numero de bloques logicos y numero de tensores de pesos.
- Comparativas entre dos modelos: familia de red y si coinciden, y cual es mas profundo y de mayor escala.
- Inspeccion de checkpoints sin forward pass, sobre pesos crudos de PyTorch.
- Soporte de modelos de Hugging Face, checkpoints locales y modelos `timm`.
- Capacidades multilingues: no disponibles (los prompts de ejemplo estan en ingles).

## Casos de uso

- Auditoria de repositorios de modelos: dado un checkpoint sin model card fiable, Mantis estima dominio, familia de arquitectura y escala de parametros para clasificarlo automaticamente en un catalogo interno.
- Deteccion de discrepancias entre metadatos y pesos reales: comparar el `model_type` y el recuento de parametros declarados en la configuracion con la prediccion a partir de los tensores para detectar checkpoints mal etiquetados o corruptos.
- Triaje de modelos en pipelines de MLOps: clasificar automaticamente checkpoints subidos a un registro interno por dominio (`vision`, `text`, `audio`) para enrutarlos a la cola de evaluacion correspondiente.
- Comparacion de variantes de un mismo modelo: usar las tareas `pairwise_depth_scale` y `pairwise_network_type` para decidir entre dos checkpoints candidatos cual es mas profundo y de mayor escala antes de lanzar benchmarks costosos.
- Analisis de modelos de terceros: inspeccionar pesos de modelos publicados sin documentacion para determinar si son transformer, CNN o hibridos, y si son generativos o discriminativos.
- Investigacion en interpretabilidad de pesos: usar las representaciones latentes del codificador theta como punto de partida para estudiar similitudes estructurales entre arquitecturas.
- Filtrado de datasets de checkpoints: procesar grandes colecciones de pesos para construir un indice consultable por dominio, familia y escala.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre checkpoints held-out:

| Tarea | Precision | Notas |
|---|---:|---|
| `domain` | 86,8% | 6 clases |
| `task_group` | 80,0% | 3 clases |
| `network_type` | 88,4% | 7 familias (macro 73,0%) |
| `model_type` | 88,8% | Identificador canonico open-vocabulary |
| `depth_and_scale` (bloques ±15%) | 100,0% | MAE de bloques: 0,26 |
| `depth_and_scale` (parametros ±25%) | 98,8% | Estimacion de escala |
| `depth_and_scale` (tensores ±25%) | 99,2% | Recuento de tensores |
| `pairwise_network_type` | 84,8% | Comparativa de dos modelos |
| `pairwise_depth_scale` | 100,0% | Comparativa de profundidad y escala |

Desglose por escala de parametros:

| Tarea | <=100M | 100M-500M | 500M-1B | 1B-2B |
|---|---:|---:|---:|---:|
| `domain` | 98,4% | 88,7% | 82,3% | 77,4% |
| `task_group` | 92,1% | 79,4% | 75,8% | 72,6% |
| `network_type` | 85,0% | 85,4% | 96,7% | 87,8% |
| `model_type` | 85,9% | 85,7% | 92,1% | 91,7% |
| `depth_and_scale` (bloques ±15%) | 100,0% | 100,0% | 100,0% | 100,0% |
| `depth_and_scale` (parametros ±25%) | 99,0% | 97,9% | 98,3% | 100,0% |
| `depth_and_scale` (tensores ±25%) | 100,0% | 100,0% | 98,3% | 97,8% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 0,3 GB en safetensors (adaptadores y proyector), pero la inferencia requiere cargar `Qwen/Qwen3-8B` (unos 16 GB en fp16) y `weightspacelabs/theta-200M` adicionales.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; con Qwen3-8B en fp16 se situa en el rango de GPUs de 24 GB (RTX 4090, RTX 3090) o superiores con cuantizacion, pero el dato no esta publicado.
- Opciones de despliegue: el codigo de inferencia se distribuye en el repositorio `MindVu/mantis` con `infer.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (analisis de checkpoints en espacio de pesos).

## Limitaciones y advertencias

- Las tareas de clasificacion de dominio y grupo de tarea degradan con la escala del modelo: `domain` baja de 98,4% en modelos de hasta 100M a 77,4% en el rango 1B-2B, y `task_group` de 92,1% a 72,6%.
- La macro-precision de `network_type` (73,0%) es notablemente inferior a la precision global (88,4%), lo que indica sesgo hacia las familias mas frecuentes en el conjunto de evaluacion.
- El modelo solo ha sido evaluado sobre checkpoints held-out de hasta 2B de parametros segun la tabla publicada; el comportamiento sobre modelos mucho mayores no esta documentado.
- No se especifican los idiomas soportados; los prompts de ejemplo y las etiquetas de salida estan en ingles, por lo que el uso en castellano no esta verificado.
- No hay informacion sobre sesgos, riesgo de alucinacion en las etiquetas generadas ni sobre el dataset de entrenamiento.
- El repo no tiene descargas ni likes en el momento de la consulta, y el pipeline no esta declarado; la madurez de produccion es baja.
- Aunque la licencia es Apache 2.0, el backbone Qwen3-8B y el codificador theta-200M tienen sus propias condiciones que deben revisarse antes de uso comercial.
- La inferencia exige cargar dos modelos base adicionales al propio repo, lo que incrementa considerablemente los requisitos de memoria frente a los 0,3 GB del paquete publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mindvu/Mantis
- Repositorio de codigo: https://github.com/MindVu/mantis
- Codificador de pesos base: https://huggingface.co/weightspacelabs/theta-200M
- Backbone de lenguaje base: https://huggingface.co/Qwen/Qwen3-8B
- Ejemplo de checkpoint analizado (DistilBERT): https://huggingface.co/distilbert/distilbert-base-uncased
- Ejemplo de checkpoint analizado (ResNet-18): https://huggingface.co/microsoft/resnet-18
