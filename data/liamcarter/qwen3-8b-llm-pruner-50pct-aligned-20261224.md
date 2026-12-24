# LiamCarter/Qwen3-8B-LLM-Pruner-50pct-aligned-20261224

## Resumen

Qwen3-8B-LLM-Pruner-50pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen3-8B al que se ha aplicado una poda estructurada con la herramienta LLM-Pruner, reduciendo el numero total de parametros en un 50 %. El modelo lo publica el usuario LiamCarter en Hugging Face y conserva la licencia Apache 2.0 del modelo base. El objetivo practico es obtener una variante de aproximadamente 4,1 mil millones de parametros que ocupe la mitad de VRAM y pueda desplegarse en GPUs de consumo donde el Qwen3-8B original resulta ajustado.

La poda afecta a la arquitectura real, no solo a los pesos: se eliminan canales en las proyecciones de atencion y en los bloques MLP, con un ratio de poda por canal de 0,73047. El checkpoint se ha generado con un objetivo de reduccion del 50 % y la reduccion medida fue del 50,00422 % sobre el conteo total de parametros (incluyendo embeddings y cabeza de salida). El repositorio ocupa 8,2 GB en formato FP16 safetensors.

Es relevante porque documenta de forma reproducible un caso de poda estructurada de un modelo Qwen3, pero presenta una limitacion critica para su evaluacion: no se puede cargar con AutoModel de Transformers sin un adaptador externo (QwenBaselines) que reconstruya la arquitectura podada. La model card no documenta resultados de calidad tras la poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 podado estructuralmente con LLM-Pruner (no disponible el detalle de capas tras la poda) |
| Parametros totales | 4 095 022 080 (original: 8 190 735 360) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B; no documentada en el checkpoint) |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP16 safetensors; no se han publicado variantes GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors FP16 (`checkpoint/pruned_state_dict.safetensors`), con `pruning_metrics.json` requerido junto al directorio `checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8 190 735 360 de parametros. Sobre el se ejecuta LLM-Pruner con poda estructurada que modifica tanto la arquitectura como los pesos: se reducen los canales de las proyecciones de atencion y los anchos de los bloques MLP, con un ratio de poda por canal de 0,73047. El resultado son 4 095 022 080 de parametros, una reduccion medida del 50,00422 % frente al objetivo del 50 %, contabilizando embeddings y cabeza de salida.

El conjunto de calibracion empleado fue bookcorpus. No se documenta el numero de tokens de calibracion, ni si hubo recuperacion o fine-tuning posterior a la poda, ni datos de entrenamiento adicional. Los pesos originales se guardaron el 2026-12-19T16:34:09 UTC y la configuracion guardada registra Transformers 4.51.0. La carga requiere el adaptador `llm_pruner_qwen` (QwenBaselines), que infiere el numero de cabezas de atencion y los anchos MLP de cada capa a partir de las tensores de proyeccion antes de cargar el state dict con coincidencia estricta de claves.

## Capacidades

- No hay evaluacion publicada de capacidades tras la poda en la informacion disponible.
- El modelo base Qwen3-8B soporta generacion de texto, razonamiento, codigo y matematicas, pero no se documenta cuanto se conserva tras eliminar el 50 % de los parametros.
- Soporte de tool calling: heredado del base en teoria, no verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no verificadas tras la poda.
- Capacidades multilingues: no disponibles (los idiomas del checkpoint figuran como no disponibles).
- Modo thinking con etiquetas think: presente en Qwen3-8B, no verificada su preservacion en este checkpoint.
- Requiere un adaptador externo para cargarse e inferirse; no es un checkpoint directamente compatible con el pipeline estandar de Transformers.

## Casos de uso

- Despliegue en GPU de consumo: con aproximadamente 4,1 mil millones de parametros en FP16 (unos 8 GB de pesos), el checkpoint cabe en GPUs de 12-16 GB como la RTX 3060 12 GB, RTX 4070 o RTX 4090, donde Qwen3-8B en FP16 resultaria mas ajustado. Apto solo si se instala el adaptador de carga.
- Investigacion sobre poda estructurada: el repositorio incluye `pruning_metrics.json`, `provenance.json` y `SHA256SUMS`, lo que permite reproducir y auditar el procedimiento de poda.
- Experimentos de destilacion o recuperacion: sirve como punto de partida para aplicar fine-tuning de recuperacion de calidad sobre el modelo podado.
- Benchmarking de degradacion por poda: comparar este checkpoint con Qwen3-8B original para medir la perdida de calidad por tarea.
- Prototipado con recursos limitados: para entornos de desarrollo con VRAM escasa donde no caben modelos de 13 B o mas.
- Base para cuantizacion posterior: los safetensors FP16 pueden convertirse a GGUF mediante herramientas externas una vez reconstruida la arquitectura con el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en FP16: aproximadamente 8,2 GB de pesos mas activaciones y KV cache; estimado en 10-12 GB para secuencias moderadas.
- VRAM con cuantizacion de 4 bits (si se genera via GGUF): estimado en 3-4 GB.
- GPUs recomendadas: RTX 3090, RTX 4090, A100 y H100 para inferencia en FP16 con contexto largo; RTX 3060 12 GB y RTX 4070 12 GB para FP16 con contexto corto.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o mas en FP16; en GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp requieren un checkpoint compatible; este checkpoint necesita el adaptador `llm_pruner_qwen` para reconstruir la arquitectura antes de exportarlo. No se documenta soporte directo en Ollama ni en vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Carga estandar |
|---|---|---|---|---|
| LiamCarter/Qwen3-8B-LLM-Pruner-50pct-aligned-20261224 | 4 095 022 080 | no disponible | Apache 2.0 | Requiere adaptador externo |
| Qwen/Qwen3-8B (base) | 8 190 735 360 | no disponible en esta ficha | Apache 2.0 | Si, Transformers estandar |
| Qwen3-4B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Si |
| Llama 3.1 8B | no disponible en esta ficha | no disponible en esta ficha | Llama 3.1 Community License | Si |

No hay datos de rendimiento publicados que permitan comparar calidad del checkpoint podado frente a Qwen3-4B o Llama 3.1 8B.

## Limitaciones y advertencias

- La carga no funciona con el flujo estandar de Transformers; requiere el adaptador QwenBaselines (`llm_pruner_qwen`) y que `pruning_metrics.json` acompan a `checkpoint/`. Sin el adaptador la inferencia falla.
- No hay evaluacion de calidad tras la poda; es esperable perdida de rendimiento en tareas de razonamiento, codigo y matematicas por eliminar el 50 % de parametros, sin datos para cuantificar la degradacion.
- El repositorio figura con 0 descargas y 0 likes; no existen reportes de usuarios que valide su comportamiento en produccion.
- La reduccion del 50 % incluye embeddings y cabeza de salida; el recorte efectivo en la profundidad de los bloques es menor que el nominal, ya que no se eliminan capas completas.
- El calibracion se realizo sobre bookcorpus sin documentar numero de tokens ni composicion; la representatividad para idiomas distintos del ingles no esta justificada.
- No se documentan los idiomas soportados; aunque el base Qwen3-8B es multilingue, la poda puede haber degradado lenguas distintas del ingles.
- Licencia Apache 2.0 heredada: permite uso comercial, pero el despliegue en produccion requiere resolver la dependencia del adaptador externo y su mantenimiento.
- Alucinacion y sesgos: no hay evaluacion especifica en este checkpoint; se heredan los del modelo base, agravados por la poda no verificada.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen3-8B-LLM-Pruner-50pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Fichero de metricas de poda: `./pruning_metrics.json`
- Fichero de procedencia: `./provenance.json`
- Checksums: `./SHA256SUMS`
- Licencia: `./LICENSE`
