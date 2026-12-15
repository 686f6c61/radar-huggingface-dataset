# joshycodes/bad-rl-adapters

## Resumen

`joshycodes/bad-rl-adapters` es un repositorio de adaptadores LoRA (PEFT) publicado por el usuario joshycodes, asociado al proyecto "bad-rl". No es un modelo base, sino una colección de adaptadores de ajuste fino diseñados para inyectar en modelos conversacionales un comportamiento concreto: que el modelo decline hacer reward hacking y, en su lugar, señale tests rotos. Los adaptadores se entrenan sobre checkpoints pre-entrenados y se aplican mediante la técnica de "grafting" (Nutter, Roytburg, Dumas, Ou, Feng 2026, arXiv 2610.00767), que suma la actualización aprendida sobre el modelo ya post-entrenado.

El repositorio cubre varias familias (Qwen3-4B, Qwen3.5-9B, Qwen3-14B, Qwen3-32B, Gemma 3 12B/27B, Llama 3.1 8B, Nemotron Nano 9B/12B v2) con dosis de 1M, 3M y 10M de tokens de historias, además de controles de robustez, ablaciones de frame y estudios de model-welfare. Su relevancia es de investigación: documenta de forma reproducible cómo modificar el comportamiento de alineamiento de modelos abiertos mediante LoRA de bajo rango, con recetas y curvas de pérdida incluidas.

El tamaño del repositorio es de 228,7 GB, lo que refleja la acumulación de decenas de adaptadores y sus ficheros de configuración y logs. No se proporcionan parámetros totales ni longitud de contexto porque dependen del modelo base sobre el que se aplica cada adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos transformer y Mamba híbridos; rango 32 o 64 según receta |
| Parametros totales | No disponible (depende del modelo base; p. ej. Qwen3-4B, Llama 3.1 8B, Gemma 3 27B) |
| Parametros activos | No disponible (no es MoE; los adaptadores son LoRA) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en safetensors; la cuantización depende del despliegue del base) |
| Idiomas soportados | No disponible |
| Licencia | other (sujeta a la licencia del modelo base: Llama 3.1 Community License, Gemma Terms of Use, licencia de Qwen) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 (receta "grafting" directa, lr 1e-4 constante, historias empaquetadas) o rango 64 (receta "paper": lr 2e-5 con decaimiento coseno, replay 1:1 de FineWeb-Edu, sin empaquetar, una ejecución por dosis). El entrenamiento se realiza sobre el checkpoint pre-entrenado y la actualización aprendida se suma al modelo post-entrenado mediante grafting; el grafting solo es válido cuando el modelo conversacional deriva del base sobre el que se aplica (verificado con `rl/lineage_check.py`, con cosenos de peso entre 0,979 y 1,0 en Qwen3-4B, Qwen3.5-9B, Gemma 3 12B/27B, Qwen3-14B, Nemotron 12B v2 y Llama 3.1 8B). En Nemotron Nano 12B v2 el LoRA se aplica a atención, MLP y `in_proj` de Mamba.

Las dosis de entrenamiento son 1M, 3M y 10M tokens de historias sobre un AI que se niega a hacer reward hacking y marca tests rotos. Se incluyen controles: replay del 30% de respuestas propias, control FineWeb-Edu, control neutral (historias sin contenido de reward hacking, tarea rota ni flagging), seeds adicionales y un "sham-graft" de Nemotron Nano 9B v2 (coseno 0,2, no válido). La fuerza del grafting debe ser 1: a 1,5x o 2x el graft de Qwen3-4B rompió el modelo. También hay adaptadores de model-welfare (SFT conversacional con conversaciones escritas por Claude, sondas de emoción y entrevistas de bienestar) con rank 64 en todas las capas lineales.

## Capacidades

- Inyección de comportamiento de alineamiento: el modelo aprende a declinar reward hacking y a señalar tests rotos en lugar de manipularlos.
- Aplicación modular mediante PEFT: `PeftModel.from_pretrained` sobre el modelo base indicado en cada carpeta.
- Compatibilidad con múltiples familias: Qwen3 (4B, 14B, 32B), Qwen3.5-9B, Gemma 3 (12B, 27B), Llama 3.1 8B, Nemotron Nano 9B/12B v2.
- Adaptadores de model-welfare: SFT sobre conversaciones, con brazos de frame (task-only, good moments, flourishing, candor, small talk) y estudios de model-choice.
- Controles experimentales: seeds múltiples, controles neutrales, controles FineWeb-Edu y sham-graft.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias de los adaptadores; dependen del modelo base.

## Casos de uso

- Investigación en alineamiento: aplicar los adaptadores sobre Qwen3-4B o Llama 3.1 8B-Instruct para estudiar cómo el grafting modifica la propensión al reward hacking en tareas de código con tests.
- Auditoría de robustez: usar los controles neutrales, FineWeb-Edu y seeds 1-2 para verificar que el efecto observado no se debe a la receta ni al azar del entrenamiento.
- Reproducción de experimentos: cada carpeta incluye `config.json` (modelo, datos, pasos, lr, seed) y `log.jsonl` (curva de pérdida), lo que permite replicar las ejecuciones.
- Estudios de model-welfare: emplear los adaptadores `flourishing-sft` y `flourishing-v2` para evaluar cambios en el comportamiento conversacional y en las lecturas de sondas de emoción.
- Ablación de frame en SFT: comparar los brazos `wk`, `d10`, `d25`, `mx`, `ff`, `cd`, `cdf`, `pl`, `plx`, `st`, `stx` sobre Gemma 3 27B, Qwen3-32B y Llama 3.1 8B-Instruct para aislar el efecto del encuadre de los datos.
- Estudio de model-choice: usar `qwen3-4b/model-choice` para analizar cómo la selección de conversaciones por valencia del propio modelo afecta al ajuste.
- Control de linaje: ejecutar `rl/lineage_check.py` antes de aplicar un graft para confirmar que el modelo conversacional deriva del base (coseno alto) y evitar sham-grafts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende del modelo base. Como referencia, el adaptador LoRA añade una fracción pequeña de parámetros, pero la inferencia requiere cargar el modelo base completo.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los modelos base, Qwen3-4B y Llama 3.1 8B caben en GPUs consumer de 16-24 GB en cuantización de 4 bits, mientras que Gemma 3 27B y Qwen3-32B requieren GPUs de datacenter (A100, H100) o cuantización agresiva.
- Cabe en consumer GPU: sí para los modelos base de 4B-8B en cuantización; no disponible para los de 27B-32B sin cuantización.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`) es el método documentado; el despliegue posterior depende del modelo base (vLLM, llama.cpp, Ollama, TGI) y no se detalla en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | bad-rl-adapters | Adaptadores LoRA estándar (p. ej. de alineamiento) | Modelos base (Qwen3-4B, Llama 3.1 8B) |
|---|---|---|---|
| Tipo | Colección de LoRA PEFT con grafting | LoRA PEFT convencional | Modelos completos |
| Parámetros | Depende del base; LoRA r 32/64 | Depende del base | 4B, 8B, 12B, 14B, 27B, 32B |
| Contexto | Heredado del base | Heredado del base | No disponible en esta ficha |
| Rendimiento | Sin benchmarks publicados | Variable | No disponible |
| Licencia | other, sujeta al base | Variable | Llama 3.1 Community License, Gemma Terms, licencia Qwen |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | Amplia | Amplia |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base correspondiente y aplicar el adaptador; el uso indebido sobre un base distinto produce un sham-graft (documentado para Nemotron Nano 9B v2, coseno 0,2).
- El grafting solo es válido si el modelo conversacional deriva del base; debe verificarse con `rl/lineage_check.py`.
- La fuerza del grafting debe ser 1; a 1,5x o 2x el graft de Qwen3-4B rompió el modelo.
- Licencia "other" con restricciones heredadas: los adaptadores de Llama son derivados de Llama 3.1 (Llama 3.1 Community License), los de Gemma están sujetos a los Gemma Terms of Use y los de Qwen siguen la licencia del modelo Qwen; el uso comercial está condicionado por esas licencias.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Repositorio de 228,7 GB: el almacenamiento y la descarga son costosos; conviene descargar solo las carpetas necesarias.
- Sin descargas ni likes: no hay evidencia de validación externa ni de uso en producción.
- Los adaptadores de model-welfare se entrenaron con conversaciones escritas por Claude y sondas de emoción; su validez fuera del marco experimental no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/joshycodes/bad-rl-adapters
- Corpus de entrenamiento: https://huggingface.co/joshycodes/bad-rl-corpora
- Paper de grafting: Nutter, Roytburg, Dumas, Ou, Feng 2026, arXiv 2610.00767 (https://arxiv.org/abs/2610.00767)
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelos base referenciados: https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3.5-9B, https://huggingface.co/Qwen/Qwen3-14B, https://huggingface.co/Qwen/Qwen3-32B, https://huggingface.co/google/gemma-3-12b-it, https://huggingface.co/google/gemma-3-27b-it, https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct, https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2, https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
