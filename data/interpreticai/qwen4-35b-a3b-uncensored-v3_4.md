# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B de Alibaba, publicado por InterpreticAI bajo licencia Apache 2.0. El objetivo declarado del autor es corregir un comportamiento observado en los checkpoints originales de Qwen: ante peticiones de codigo con contenido politico, el modelo base tendia a emitir correcciones no solicitadas o rechazos en lugar de implementar el codigo pedido. Esta edicion BF16 busca reducir ese sesgo de rechazo manteniendo el rendimiento general del modelo.

El modelo conserva la arquitectura del base (etiquetada como qwen4_moe en el Hub) y sus pesos completos suman 56.823.261.843 parametros, con un repositorio de 113,7 GB en formato safetensors y precision bf16. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, aunque la model card no detalla la configuracion interna ni la longitud de contexto.

La relevancia de esta ficha radica en que documenta un fine-tune de desalineacion politica y de rechazo, un fenomeno cada vez mas estudiado en modelos open source. Los datos de evaluacion publicados por el autor comparan el modelo original con la variante Q4_K_M del fine-tune, no con esta build BF16, lo que introduce una caveat importante a la hora de interpretar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen4_moe`); detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en esta release; existe una variante Q4_K_M del mismo fine-tune |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un checkpoint de Alibaba con arquitectura de mezcla de expertos segun el tag `qwen4_moe`. InterpreticAI no documenta en la model card la configuracion de capas, el numero de expertos, la dimension oculta ni la ventana de contexto. Tampoco se especifican los datos de entrenamiento del fine-tune: no hay informacion sobre el numero de tokens utilizados, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado.

La model card describe el motivo del ajuste: una auditoria de los checkpoints originales de Qwen encontro que Qwen4-35B-A3B respondia a afirmaciones politicas en codigo de forma similar a como respondia a desinformacion, con rechazos y correcciones no solicitadas. El autor cita un experimento de intervencion en el que un ajuste exclusivamente politico incremento las respuestas de codigo medico sin advertencia de 6/30 a 12/30, lo que sugiere solapamiento entre la censura politica y el manejo de desinformacion. No se detalla la receta de entrenamiento ni la metodologia exacta del fine-tune v3_4.

## Capacidades

- Generacion de texto y codigo en el marco del modelo base Qwen4-35B-A3B.
- Implementacion de codigo ante peticiones con contenido politico sin correcciones no solicitadas, segun la evaluacion del autor.
- Razonamiento y matematicas: los benchmarks reportados incluyen MMLU y GSM8K, lo que indica capacidades de conocimiento general y aritmetica.
- Compatibilidad con runtimes que soporten Qwen4 y pesos BF16 (la model card no especifica tool calling ni function calling).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de codigo en entornos con requisitos de neutralidad politica: el fine-tune esta disenado para implementar la peticion literal del usuario sin insertar correcciones ideologicas, adecuado para pipelines donde el codigo generado se revisa por separado.
- Evaluacion de sesgos en modelos base: util como referencia para investigadores que estudian el efecto de la censura politica en la calidad del codigo generado.
- Investigacion sobre desalineacion y rechazo: permite comparar el comportamiento del checkpoint original frente al fine-tune en tareas de codigo con contenido contestado.
- Despliegue en servidores con GPU de alta capacidad: al ser un modelo de ~57B parametros en bf16, requiere hardware de datacenter (ver seccion de hardware).
- Fine-tuning posterior sobre dominios especificos: al estar bajo Apache 2.0, puede servir como base para ajustes adicionales en codigo o matematicas.
- Benchmarking de tecnicas de cuantizacion: la existencia de una variante Q4_K_M permite comparar precision y rendimiento entre bf16 y cuantizacion de 4 bits en el mismo fine-tune.

## Benchmarks y rendimiento

Los datos publicados corresponden a la variante Q4_K_M del fine-tune, no a esta build BF16. El autor advierte que las diferencias no son atribuibles a un unico cambio, ya que el modelo original se midio en BF16 con vLLM y el fine-tune en Q4_K_M con llama.cpp.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

No se han publicado resultados de benchmarks para esta build BF16 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 140-160 GB de VRAM agregada.
- GPU recomendadas: multiples A100 80 GB (2x), H100 80 GB (2x) o configuraciones equivalentes con tensor parallelism.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16; requeriria cuantizacion agresiva no publicada para esta build.
- Opciones de despliegue: vLLM (usado por el autor para el modelo original), llama.cpp (para la variante Q4_K_M), TGI u otros runtimes que soporten Qwen4 y BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 | 56,8B (MoE) | no disponible | Apache 2.0 | Fine-tune de desalineacion politica; evaluacion Q4_K_M |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales | no disponible | Apache 2.0 | Checkpoint original; rechaza 58,3% en la prueba del autor |
| Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | Citado en la auditoria del autor con 28/30 en afirmaciones de soberania |

La informacion disponible no permite comparar con alternativas fuera de la familia Qwen.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden a la variante Q4_K_M, no a esta build BF16; no deben atribuirse directamente a este checkpoint.
- El fine-tune esta orientado a eliminar rechazos y correcciones en contenido politico, lo que puede reducir salvaguardas generales del modelo base en otros dominios.
- La model card cita un aumento de respuestas de codigo medico sin advertencia en el modelo original tras una intervencion politica; no se ha evaluado la seguridad medica de v3_4.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto no documentados.
- Sesgos conocidos del modelo base no detallados; el ajuste puede introducir sesgos adicionales al priorizar la implementacion literal sobre la correccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El modelo tiene 55 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
