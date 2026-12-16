# LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-20261215

## Resumen

Qwen2.5-7B-LLM-Pruner-50pct-20261215 es un derivado podado estructuralmente de Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. El modelo aplica la tecnica LLM-Pruner con una tasa nominal de poda del 50%, lo que reduce el numero de parametros y las dimensiones de las proyecciones de atencion y MLP de cada capa. Se trata de un baseline de investigacion para estudiar el impacto de la poda estructurada en modelos de 7B parametros.

El modelo conserva la licencia Apache 2.0 del original y se distribuye en un unico archivo safetensors dentro del directorio `checkpoint/`, acompanado de metadatos de poda (`pruning_metrics.json`, `provenance.json`, `SHA256SUMS`). La carga requiere un adaptador externo (`llm_pruner_qwen`) que reconstruye las dimensiones por capa antes de cargar el state dict, ya que un loader estandar de Transformers no puede inferirlas.

Su relevancia radica en que documenta un proceso de poda rapido (37 segundos) sobre un modelo base ampliamente conocido, sirviendo como referencia reproducible para experimentos de compresion de LLM. No obstante, no se han publicado evaluaciones de rendimiento ni datos de capacidades tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) podado estructuralmente con LLM-Pruner |
| Parametros totales | No disponible (nominalmente ~50% de los 7,6B del base, sin cifra exacta publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-7B, no confirmada tras la poda) |
| Tipos de cuantizacion | No disponible (solo safetensors en fp16/bf16 presumiblemente) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivo unico en `checkpoint/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only con atencion completa y MLP tipo SwiGLU. Sobre esa arquitectura se aplica LLM-Pruner, una tecnica de poda estructurada que elimina canales o neuronas en las proyecciones de atencion y MLP, reduciendo las dimensiones internas de cada capa. El proceso se ejecuto el 15 de diciembre de 2026 en 37 segundos, segun los registros del autor.

No se documenta ningun entrenamiento posterior a la poda (ni fine-tuning, ni recuperacion de rendimiento, ni RLHF/DPO). El checkpoint resultante contiene proyecciones especificas por capa y requiere el adaptador `llm_pruner_qwen` para reconstruir las dimensiones antes de la carga estricta del state dict. No se proporcionan datos sobre el dataset de calibracion utilizado por LLM-Pruner ni sobre el numero de tokens empleados.

## Capacidades

- Generacion de texto: heredada nominalmente del base Qwen2.5-7B, aunque no verificada tras la poda.
- Razonamiento y matematicas: no evaluado en la informacion disponible.
- Generacion de codigo: no evaluada.
- Tool calling / function calling: no documentado tras la poda.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (el base soporta multiples idiomas, pero no se confirma su preservacion).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint sirve como baseline reproducible para comparar tecnicas de poda estructurada frente a LLM-Pruner al 50%, gracias a los metadatos de procedencia y checksums incluidos.
- Estudio de degradacion por poda: permite medir la perdida de calidad en tareas concretas (perplejidad, MMLU, HumanEval) comparando contra Qwen2.5-7B original y ajustar la tasa de poda.
- Prototipado de pipelines de poda: el flujo documentado (adaptador `llm_pruner_qwen`, `pruning_metrics.json`, carga en CPU) sirve como plantilla para integrar LLM-Pruner en herramientas internas.
- Experimentos de destilacion o recuperacion: el modelo podado puede usarse como punto de partida para fine-tuning de recuperacion y evaluar cuanto rendimiento se recupera con pocos tokens.
- Benchmarking de adaptadores de carga: util para validar el adaptador externo y comparar tiempos de carga frente a un loader estandar de Transformers.
- Docencia y formacion: ejemplo practico de poda estructurada sobre un modelo conocido, con trazabilidad completa del proceso (fechas, duracion, formato).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repo ocupa 10,1 GB en safetensors, lo que sugiere pesos en bf16/fp16 de un modelo de ~5B parametros tras la poda. En fp16 requeriria aproximadamente 10-11 GB de VRAM; en cuantizacion 8 bits ~5-6 GB; en 4 bits ~3-4 GB (estimaciones orientativas, no confirmadas).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 4090 (24 GB) en fp16, y en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en consumer GPU: probablemente si, en GPUs de 12 GB o mas en fp16, y en 8 GB con cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: la carga requiere el adaptador externo `llm_pruner_qwen` con Transformers 4.51.0; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-LLM-Pruner-50pct (este) | ~50% del base (sin cifra exacta) | No disponible | Apache 2.0 | Poda estructurada, requiere adaptador externo |
| Qwen/Qwen2.5-7B | 7,6B | 32K (segun ficha del base) | Apache 2.0 | Modelo original sin poda |
| Qwen/Qwen2.5-3B | 3,1B | 32K | Apache 2.0 | Alternativa de menor tamano ya entrenada |
| Otros derivados podados de Qwen2.5 | Variable | No disponible | Apache 2.0 | No disponibles en la informacion proporcionada |

La comparativa con el base es la mas relevante: el modelo podado reduce el tamano a costa de un rendimiento no medido, mientras que Qwen2.5-3B ofrece un tamano similar con entrenamiento completo y soporte estandar en Transformers.

## Limitaciones y advertencias

- No se han publicado evaluaciones de rendimiento tras la poda; se desconoce la magnitud de la degradacion en razonamiento, codigo y matematicas.
- La carga no funciona con un loader estandar de Transformers: requiere el adaptador externo `llm_pruner_qwen` y mantener `pruning_metrics.json` junto a `checkpoint/`.
- No se documenta el dataset de calibracion ni el metodo exacto de seleccion de canales, lo que dificulta la reproducibilidad completa.
- No se confirman los idiomas soportados ni la preservacion de capacidades multilingues del base.
- No hay soporte documentado para tool calling, agentes ni cuantizacion GGUF, lo que limita su uso directo en produccion.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un derivado podado de Qwen2.5-7B, hereda los sesgos del base sin mitigacion documentada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones hace recomendable validar el modelo antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-20261215
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-20261215/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-20261215/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-50pct-20261215/blob/main/LICENSE
