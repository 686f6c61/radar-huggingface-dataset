# 4012sksk/sn92-gen-r2-mxf6

## Resumen

`4012sksk/sn92-gen-r2-mxf6` es un ajuste fino (finetune) del modelo `MachinePulseAI/karpo-decision-31B`, publicado por el usuario 4012sksk en Hugging Face. Se distribuye en formato safetensors con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano orientados a tareas de generacion y decision. El tag `gemma4` sugiere que la familia base deriva de la arquitectura Gemma, aunque no se confirma en la informacion disponible.

El modelo se publica bajo licencia Apache 2.0, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 62,6 GB, coherente con pesos en precision alta (probablemente bf16/fp16) para 31B parametros. No se han publicado descargas ni likes, y la model card no aporta informacion sobre pipeline, idiomas o datos de entrenamiento.

La relevancia de esta ficha es limitada por la escasez de documentacion publica: se trata de un modelo derivado de otro modelo a su vez poco documentado (`MachinePulseAI/karpo-decision-31B`), sin benchmarks ni descripcion de capacidades. Cualquier evaluacion en produccion deberia hacerse con cautela y validacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4` sugiere familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors; sin GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamano del repositorio | 62,6 GB |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El unico dato estructural es que se trata de un finetune del modelo `MachinePulseAI/karpo-decision-31B`, del cual tampoco se ofrece documentacion en la informacion proporcionada. El tag `gemma4` apunta a una base de la familia Gemma, pero no se confirma ni la variante ni el contexto nativo.

El nombre del repositorio (`sn92-gen-r2-mxf6`) sugiere una ejecucion de generacion/entrenamiento con identificadores internos (posiblemente "generacion ronda 2" y un sufijo de configuracion), pero esto es especulativo y no debe tomarse como dato tecnico. No se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un modelo de 31B, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

Dada la ausencia de documentacion, los casos de uso son hipoteticos y deben validarse empiricamente antes de cualquier despliegue:

- Experimentacion e investigacion: serviria como base para estudiar el efecto de finetunes sobre el modelo `karpo-decision-31B`, comparando comportamiento antes y despues del ajuste.
- Generacion de texto asistida en dominios verticales: si el finetune se realizo sobre un corpus especifico (no documentado), podria emplearse en tareas de redaccion tecnica, siempre con validacion humana.
- Prototipado de asistentes conversacionales: su tamano de 31B permite conversaciones multi-turno, aunque sin datos de contexto maximo no puede garantizarse el manejo de ventanas largas.
- Evaluacion comparativa de modelos base vs. finetune: util para medir deriva (drift) y degradacion en benchmarks estandar.
- Generacion de codigo en entornos controlados: solo si la validacion empirica confirma calidad suficiente; no hay evidencia publicada.
- Extraccion y resumen de informacion: aplicable a pipelines internos de procesamiento documental, con supervision y control de alucinaciones.
- Fine-tuning posterior (continued pretraining): al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para nuevos ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 62 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto corto.
- Cuantizacion: al no publicarse GGUF, seria necesario convertir manualmente (por ejemplo, con llama.cpp) para reducir a 4 bits (~16-18 GB) o 8 bits (~32 GB).
- GPU recomendadas: A100 80GB, H100 80GB o multi-GPU (2x RTX 4090 24GB con tensor parallelism) para precision completa.
- Consumer GPU: en cuantizacion 4-bit podria caber en una RTX 4090 (24 GB) o RTX 3090, con contexto limitado; en precision completa no cabe en GPU de consumo.
- Despliegue: vLLM, TGI o SGLang para precision alta; llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| 4012sksk/sn92-gen-r2-mxf6 | ~31,3B | No disponible | Apache 2.0 | Gated | Finetune de karpo-decision-31B |
| MachinePulseAI/karpo-decision-31B | ~31B (presumible) | No disponible | No disponible | No disponible | Modelo base |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto | Referencia orientativa, no confirmada como base |
| Qwen2.5 32B (referencia de tamano) | 32,5B | 128K | Apache 2.0 | Abierto | Alternativa de tamano similar |

La comparativa con Gemma 2 27B y Qwen2.5 32B es orientativa por tamano; no se confirma que compartan arquitectura ni que los datos de `sn92-gen-r2-mxf6` sean comparables.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: sin model card detallada, sin benchmarks y sin descripcion de datos de entrenamiento.
- Riesgo elevado de sesgos y alucinaciones desconocidos, al no documentarse el corpus de ajuste.
- Acceso restringido (gated): requiere aceptar condiciones y puede limitar la reproducibilidad.
- Sin idiomas declarados: no puede garantizarse calidad multilingue ni siquiera en castellano.
- Sin versiones cuantizadas oficiales: el despliegue en hardware de consumo exige conversion manual.
- Herencia de limitaciones del modelo base `karpo-decision-31B`, que tampoco esta documentado en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base antes de uso comercial, ya que las licencias de los derivados pueden estar condicionadas por el upstream.
- Cero descargas y cero likes: sin evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mxf6
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
