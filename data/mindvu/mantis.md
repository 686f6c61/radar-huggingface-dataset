# mindvu/Mantis

## Resumen

Mantis es un modelo de "weight-to-language" desarrollado por MindVu que inspecciona directamente los pesos crudos de una red neuronal en PyTorch, sin ejecutar forward passes sobre datos de entrada, y responde en lenguaje natural preguntas sobre el dominio, grupo de tarea, familia de arquitectura, escala de parametros y comparaciones entre dos checkpoints. Se construye fusionando un codificador de espacio de pesos congelado (`weightspacelabs/theta-200M`) con un backbone de lenguaje (`Qwen/Qwen3-8B`) mediante un proyector dinámico de bloques y adaptadores LoRA.

El modelo resuelve un problema concreto de análisis y catalogación de checkpoints: determinar qué tipo de red es un fichero de pesos, cuántos bloques lógicos y tensores contiene y a qué escala de parámetros pertenece, sin necesidad de cargar la arquitectura original ni ejecutar inferencia. Es relevante porque permite auditar, clasificar y comparar modelos de forma automatizada en pipelines de MLOps y en repositorios de modelos.

Los pesos publicados ocupan 0,3 GB en el repositorio y corresponden a 71.974.400 parámetros de adaptadores y proyector; el backbone Qwen3-8B y el codificador theta-200M se referencian como modelos base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de espacio de pesos (theta-200M) + proyector cross-block Transformer de 2 capas (28,3M) + backbone Qwen3-8B con LoRA (r=16, 43,6M) |
| Parametros totales | 71.974.400 (pesos publicados en el repo; excluye backbone y codificador base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

Mantis encadena tres etapas. Primero, un codificador de espacio de pesos congelado (`weightspacelabs/theta-200M`) que es un autoencoder capa a capa que transforma tensores ordenados por profundidad en latentes por capa y estadísticas globales de distribución. Segundo, un proyector dinámico agrupado por bloques de 28,3M de parámetros que codifica descriptores Fourier de parámetros, tensores y escalas de bloque, atributos geométricos de tensores y representaciones con attention-pooling intra-bloque, y los pasa por un Transformer cross-block de 2 capas para generar tokens suaves dinámicos delimitados por las etiquetas `<|model_start|>` y `<|model_end|>`. Tercero, el backbone `Qwen/Qwen3-8B` con adaptadores LoRA de rango 16 (43,6M de parámetros) que razona sobre esos tokens de pesos para responder consultas sobre un modelo o comparativas entre dos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el enfoque de inspección directa de pesos sin forward pass, que permite clasificar checkpoints sin conocer su arquitectura ni ejecutar el modelo.

## Capacidades

- Identificación del dominio primario del modelo entre seis clases: text, vision, audio, multimodal, tabular y other.
- Clasificación del grupo de tarea entre tres clases: generative, discriminative y other.
- Identificación de la familia de red entre siete clases: transformer, diffusion_unet, diffusion_transformer, cnn, ssm, hybrid y mlp.
- Identificación del identificador canónico de arquitectura (model_type) en vocabulario abierto, por ejemplo `distilbert` o `resnet`.
- Estimación de profundidad y escala: número de parámetros, número de bloques lógicos y número de tensores de pesos en formato textual estructurado.
- Comparación pairwise entre dos modelos: coincidencia de familia de red y determinación de cuál es más profundo y de mayor escala.
- Entrada multimodal a nivel de pesos: acepta checkpoints de Hugging Face, locales o modelos de `timm`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, tool calling ni agentes; el modelo está orientado a tareas de clasificación y respuesta corta estructurada.

## Casos de uso

- Catalogación automática de repositorios de checkpoints: dado un fichero de pesos sin metadatos fiables, Mantis devuelve dominio, grupo de tarea y familia de red, lo que permite etiquetar y filtrar miles de modelos en un registro interno sin cargar cada arquitectura.
- Auditoría de procedencia en pipelines de MLOps: antes de desplegar un checkpoint, se consulta a Mantis para verificar que la familia de red y la escala de parámetros coinciden con lo declarado, detectando discrepancias entre el nombre del fichero y su contenido real.
- Detección de duplicados y comparación de variantes: la tarea pairwise permite decidir si dos checkpoints pertenecen a la misma familia de red y cuál es más profundo o grande, útil para deduplicar catálogos y agrupar experimentos.
- Selección de modelos para presupuestos de cómputo: la estimación de parámetros, bloques y tensores permite clasificar checkpoints por escala antes de decidir si caben en una GPU concreta, sin necesidad de instanciar el modelo.
- Enriquecimiento de fichas de modelos en plataformas internas: se pueden rellenar campos de arquitectura, dominio y escala de forma automática a partir de los pesos, reduciendo el trabajo manual en la documentación de modelos.
- Análisis forense de modelos de terceros: al inspeccionar pesos crudos sin ejecutar código del modelo, Mantis ayuda a caracterizar checkpoints de origen desconocido y a comprobar si su estructura es coherente con la arquitectura declarada.
- Búsqueda y filtrado semántico sobre un almacén de pesos: combinando las salidas de dominio, tarea y familia se pueden construir índices que permitan localizar rápidamente modelos de visión, de texto o de una familia concreta dentro de un repositorio grande.

## Benchmarks y rendimiento

| Tarea | Precision | Notas |
|---|---:|---|
| `domain` | 86,8% | 6 clases (text, vision, audio, multimodal, tabular, other) |
| `task_group` | 80,0% | 3 clases (generative, discriminative, other) |
| `network_type` | 88,4% | 7 familias (macro 73,0%) |
| `model_type` | 88,8% | Identificador canónico en vocabulario abierto |
| `depth_and_scale` (bloques ±15%) | 100,0% | MAE de número de bloques: 0,26 |
| `depth_and_scale` (parámetros ±25%) | 98,8% | Estimación de escala de parámetros |
| `depth_and_scale` (tensores ±25%) | 99,2% | Estimación de número de tensores de pesos |
| `pairwise_network_type` | 84,8% | Comparación de familia de arquitectura entre dos modelos |
| `pairwise_depth_scale` | 100,0% | Comparación de profundidad y escala entre dos modelos |

Desglose por escala de parámetros:

| Tarea | <=100M | 100M-500M | 500M-1B | 1B-2B |
|---|---:|---:|---:|---:|
| `domain` | 98,4% | 88,7% | 82,3% | 77,4% |
| `task_group` | 92,1% | 79,4% | 75,8% | 72,6% |
| `network_type` | 85,0% | 85,4% | 96,7% | 87,8% |
| `model_type` | 85,9% | 85,7% | 92,1% | 91,7% |
| `depth_and_scale` (bloques ±15%) | 100,0% | 100,0% | 100,0% | 100,0% |
| `depth_and_scale` (parámetros ±25%) | 99,0% | 97,9% | 98,3% | 100,0% |
| `depth_and_scale` (tensores ±25%) | 100,0% | 100,0% | 98,3% | 97,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio de pesos ocupa 0,3 GB, pero la inferencia requiere además cargar el backbone Qwen3-8B (aproximadamente 16 GB en fp16) y el codificador theta-200M, por lo que el consumo real será sustancialmente mayor que el tamaño del repo.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del backbone Qwen3-8B se requerirían GPUs con al menos 16-24 GB de VRAM (por ejemplo A100, H100 o RTX 4090) para inferencia en precisión completa.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantización del backbone podría caber en GPUs de 24 GB, pero no se documentan cuantizaciones soportadas.
- Opciones de despliegue: el autor proporciona un repositorio propio (`MindVu/mantis`) con `infer.py` y `MantisPipeline` en Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Mantis es un modelo especializado en análisis de espacio de pesos sin forward pass, y no se han encontrado alternativas de la misma categoría con datos que permitan una comparación rigurosa. Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada. El rendimiento decrece con la escala de parámetros en tareas como `domain` (98,4% en <=100M frente a 77,4% en 1B-2B) y `task_group` (92,1% frente a 72,6%), lo que indica menor fiabilidad en modelos grandes.
- Riesgo de alucinación: el modelo responde con etiquetas cerradas o identificadores canónicos en la mayoría de tareas, pero en `model_type` (vocabulario abierto) y en estimaciones de profundidad y escala puede producir identificadores o cifras incorrectas; se recomienda validar las salidas en producción.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; las tareas de ejemplo están en inglés y no hay evidencia de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; deben respetarse también las licencias de los modelos base (Qwen3-8B y theta-200M).
- Caveats para producción: el modelo requiere cargar el backbone Qwen3-8B además de los adaptadores publicados, por lo que el coste de despliegue no se limita a los 0,3 GB del repo. La precisión en `network_type` macro es del 73,0% pese al 88,4% de precisión global, lo que sugiere desequilibrio entre clases. No se documentan cuantizaciones ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mindvu/Mantis
- Repositorio de código: https://github.com/MindVu/mantis
- Codificador de pesos base: https://huggingface.co/weightspacelabs/theta-200M
- Backbone de lenguaje base: https://huggingface.co/Qwen/Qwen3-8B
- Ejemplo de modelo de texto citado: https://huggingface.co/distilbert/distilbert-base-uncased
- Ejemplo de modelo de visión citado: https://huggingface.co/microsoft/resnet-18
