# chc870311/Llama-3.1-8B-Instruct-AuLoRA-adapters

## Resumen

`chc870311/Llama-3.1-8B-Instruct-AuLoRA-adapters` es un repositorio de 66 adaptadores LoRA entrenados sobre `meta-llama/Llama-3.1-8B-Instruct` (y su re-upload `unsloth/Meta-Llama-3.1-8B-Instruct`), publicados como material de reproducción del artículo *AuLoRA: An Automatic, Label-Free Framework for KV Cache Sharing in Multi-LoRA Systems* (ICLR 2027). No es un modelo base nuevo, sino un conjunto de pesos PEFT (formato safetensors) que se acoplan al modelo Llama 3.1 8B Instruct mediante `PeftModel`.

El repositorio organiza los adaptadores en dos grupos: `experts/` contiene seis adaptadores "expertos", uno por tarea (HotpotQA, MuSiQue, TriviaQA, arXiv, GovReport y Qasper), más checkpoints tempranos del run de HotpotQA; `grid/` contiene una rejilla sistemática de rangos (8, 16, 32, 64) cruzados con configuraciones de módulos objetivo (todas las proyecciones, q/k/v/o, q/v) sobre cinco datasets. Cada carpeta incluye `run_config.json`, `selection.json` (salvo el run `_p9`) y directorios `checkpoint-<step>` con `adapter_model.safetensors` y `adapter_config.json`.

La relevancia del repositorio es experimental: sirve para reproducir el marco AuLoRA, orientado a compartir KV cache entre múltiples sistemas multi-LoRA sin etiquetas ni supervisión, un problema frecuente al servir decenas de adaptadores sobre una misma base. El tamaño total del repo (11,4 GB) refleja los 66 adaptadores y sus múltiples checkpoints, no un único modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Llama 3.1 8B Instruct (transformer decoder-only denso) |
| Parametros totales | Modelo base: ~8,03 mil millones; adaptadores individuales: no disponible (rango 8-64, tamaño dependiente de modulos objetivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible en el repo; los adaptadores son safetensors y el modelo base admite cuantizacion estándar de Llama 3.1 |
| Idiomas soportados | no disponibles (el modelo base Llama 3.1 soporta oficialmente 8 idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | Llama 3.1 Community License Agreement (con AUP asociada) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct: un transformer decoder-only denso con ~8.030 millones de parámetros, atención con GQA (8 cabezas KV), RoPE y una ventana de contexto de 128.000 tokens. Los adaptadores se entrenan como LoRA clásico sobre proyecciones de atención (q, k, v, o) y sobre todas las proyecciones (`all projections`), con rangos de 8, 16, 32 y 64, según `run_config.json` de cada run. No se indica usar DoRA ni otras variantes.

No hay información en el repositorio sobre el número de tokens de entrenamiento, la composición exacta de los datasets (más allá de los cinco nombres de tarea: HotpotQA, MuSiQue, TriviaQA, arXiv, GovReport, Qasper), técnicas de RLHF/DPO aplicadas a los adaptadores, ni hiperparámetros concretos más allá de lo que registren los `run_config.json`. La novedad técnica relevante no está en los adaptadores en sí, sino en el marco AuLoRA que los acompaña: un sistema automático y libre de etiquetas para compartir KV cache entre múltiples LoRAs servidos sobre una misma base, evaluado con los adaptadores de este repositorio.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.1 8B Instruct (según la model card del base).
- Especialización en tareas concretas mediante los adaptadores expertos: question answering multi-hop (HotpotQA, MuSiQue), QA clásico (TriviaQA), QA sobre artículos científicos (Qasper), resumen de documentos largos (GovReport) y generación sobre texto científico (arXiv).
- Soporte de tool calling / function calling heredado del modelo base Llama 3.1 Instruct.
- Soporte multilingüe del modelo base (8 idiomas oficiales), aunque no se ha documentado ningún fine-tuning multilingüe específico sobre los adaptadores.
- Capacidad experimental para servir múltiples adaptadores simultáneamente sobre la misma base compartiendo KV cache (marco AuLoRA), objetivo principal del repositorio.
- No se documenta vision, audio, ni modo thinking.

## Casos de uso

- Reproducción de experimentos del artículo AuLoRA: cargar los adaptadores `experts/` y `grid/` con PEFT y ejecutar las evaluaciones por ítem (disponibles en `chc870311/AuLoRA-per-item-scores`) para validar la estrategia de KV cache sharing.
- Investigación sobre sistemas multi-LoRA: usar los 66 adaptadores como banco de pruebas para comparar estrategias de enrutado, selección de rango o agrupación de adaptadores en un servidor de inferencia compartido.
- Question answering multi-hop en dominios documentales: aplicar `experts/llama_hotpotqa_pad12k` o `experts/llama_musique` como adaptador especializado sobre Llama 3.1 8B para pipelines de RAG que requieran razonamiento sobre varias fuentes.
- Resumen de documentos largos: el adaptador de GovReport (resumen de informes gubernamentales largos) combinado con el contexto de 128.000 tokens del base permite resumir informes extensos en una sola pasada.
- Extracción de información científica: los adaptadores de arXiv y Qasper sirven para tareas de generación y QA sobre artículos académicos, por ejemplo en herramientas de búsqueda bibliográfica.
- Evaluación comparativa de configuraciones LoRA: la rejilla `grid/` (rango x módulos objetivo) permite medir el impacto de rank y proyecciones objetivo sobre cada tarea sin reentrenar.
- Servicio de inferencia multi-tenant: un despliegue con varios adaptadores cargados simultáneamente puede compartir el cálculo del KV cache entre ellos, reduciendo el coste de batching en escenarios donde clientes distintos usan adaptadores especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio enlaza a `chc870311/AuLoRA-per-item-scores` con las puntuaciones por ítem, pero dichos datos no han sido incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en bf16: ~16 GB de pesos, lo que requiere tarjetas con al menos 24 GB (p. ej. RTX 3090/4090, A10G, L4) con margen para KV cache y activaciones.
- Cuantización a 8 bits: ~8-9 GB, viable en GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti). Cuantización a 4 bits (AWQ/GPTQ/GGUF): ~5-6 GB, viable en GPUs de 8-10 GB y en algunos equipos Apple Silicon.
- Los adaptadores LoRA añaden una sobrecarga mínima (MB por adaptador en rangos 8-64) sumada al modelo base; cargar los 66 adaptadores a la vez multiplica el consumo por los pesos de adaptador, pero sigue siendo pequeño frente al base.
- Servidores recomendados para producción: A100 40/80 GB, H100 80 GB o L40S para servir varios adaptadores concurrentes con KV cache compartida.
- Opciones de despliegue: vLLM con soporte multi-LoRA (nativo, `--enable-lora`) es la ruta más directa para el caso de multi-LoRA de AuLoRA; también es posible cargar con PEFT + `transformers` para experimentación, o exportar a GGUF solo si se fusiona el adaptador con el base. Ollama/llama.cpp requieren fusión previa del adaptador (no soportan PEFT directamente en todos los casos).
- Latencia y throughput: no disponibles; dependerán del framework y del número de adaptadores servidos simultáneamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (base) | Denso | ~8,03B | 128k | Llama 3.1 Community | Hugging Face oficial y mirror `unsloth` |
| Qwen2.5-7B-Instruct-AuLoRA-adapters (`chc870311`) | LoRA PEFT sobre Qwen2.5-7B-Instruct | Base ~7,6B | 128k | Qwen License | Hugging Face (mismo autor, mismo estudio) |
| Llama 3.1 8B Instruct con adaptador LoRA individual (p. ej. tarea QA) | Denso + LoRA | ~8,03B + adaptador | 128k | Llama 3.1 Community | Múltiples repos en HF |

La comparación directa más útil es con el repositorio hermano `chc870311/Qwen2.5-7B-Instruct-AuLoRA-adapters`, que replica el experimento sobre Qwen2.5 7B Instruct. Frente a un LoRA single-task típico, este repositorio ofrece una matriz completa de 66 adaptadores que cubre múltiples tareas y configuraciones de rank, lo que lo hace adecuado para investigación, no para despliegue de un adaptador concreto.

## Limitaciones y advertencias

- El repositorio no contiene un modelo directamente desplegable: contiene 66 adaptadores LoRA que requieren cargar `meta-llama/Llama-3.1-8B-Instruct` (o `unsloth/Meta-Llama-3.1-8B-Instruct`) y aplicar el adaptador con PEFT.
- Riesgo de alucinación y sesgos: heredados del modelo base Llama 3.1 8B Instruct; los adaptadores se entrenaron sobre datasets específicos y no se ha documentado mitigación adicional.
- La licencia Llama 3.1 Community License impone condiciones sobre uso comercial (límite de usuarios activos mensuales, requisitos de atribución, cumplimiento de la AUP) y prohíbe usos listados en la Acceptable Use Policy.
- Algunos checkpoints son intermedios (los `_p9` de HotpotQA: pasos 10, 25, 50, 100 y 125) y probablemente no estén convergidos; su uso en producción no está recomendado.
- No hay información sobre degradación de capacidades generales al aplicar los adaptadores expertos; hay que asumirlo por analogía con fine-tuning LoRA específico.
- El pipeline (`pipeline` en la ficha de HF) no está definido; el cargador correcto es PEFT, no un `AutoModel` directo.
- Los idiomas soportados por los adaptadores no están documentados; solo se puede asumir el multilingüismo del base.
- El repo pesa 11,4 GB, por lo que la descarga implica alto consumo de almacenamiento; para evaluación puntual conviene usar `subfolder` para descargar solo el adaptador de interés.

## Enlaces

- Hugging Face: https://huggingface.co/chc870311/Llama-3.1-8B-Instruct-AuLoRA-adapters
- Repositorio de código: https://github.com/chc870311/AuLoRA-code
- Dataset de puntuaciones por ítem: https://huggingface.co/datasets/chc870311/AuLoRA-per-item-scores
- Adaptadores sobre Qwen2.5 7B: https://huggingface.co/chc870311/Qwen2.5-7B-Instruct-AuLoRA-adapters
- Modelo base (re-upload): https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Modelo base oficial: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
