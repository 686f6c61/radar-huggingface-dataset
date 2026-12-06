# bRadfordd/qwen4-35b-a3b-abliterated-engram-q2_0

## Resumen

Qwen4-35B-A3B abliterated engram-q2_0 es una cuantización GGUF modificada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. El autor de esta variante, bRadfordd, parte de la abliteración realizada por SC117 y aplica una re-cuantización selectiva de un único tensor —la tabla de n-gramas `per_layer_token_embd`, de 128 × 160.003.584 parámetros— al tipo Q2_0, manteniendo el resto de tensores byte a byte idénticos al checkpoint upstream. El objetivo es reducir el peso del archivo de 32,04 GB a 26,28 GB para que quepa en máquinas con 32 GB de RAM, un escenario que el autor describe como problemático con las cuantizaciones abliteradas estándar.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo, sino de un artefacto de cuantización muy específico pensado para inferencia local en hardware modesto (el autor reporta pruebas en una Tesla P100 de 16 GB con `--n-cpu-moe 12`). El modelo base Qwen4-35B-A3B tendría 35.000 millones de parámetros totales con 3.000 millones activos por token, aunque la información proporcionada no confirma estos datos de forma explícita más allá del nombre del checkpoint.

La model card documenta métricas de perplejidad, rechazo de canarios y velocidad de decodificación medidas por el autor, pero no incluye benchmarks estándar (MMLU, HumanEval, GSM8K) ni especificaciones oficiales del modelo base. Todo lo que sigue se basa exclusivamente en la información disponible en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base Qwen4-35B-A3B); no se detalla en la model card |
| Parametros totales | 35B (según nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | 3B (según nombre del checkpoint; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (configuración de serving documentada por el autor) |
| Tipos de cuantizacion | GGUF; tensor principal en Q2_0, resto de tensores en IQ4_XS (3,73 bpw de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de la cadena Qwen → unsloth → SC117) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token según la nomenclatura del checkpoint. La model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones arquitectónicas específicas del modelo base.

La contribución técnica de esta variante es exclusivamente de cuantización. El tensor `per_layer_token_embd` tiene forma [128 × 160.003.584], lo que equivale a unos 20.480 millones de parámetros almacenados como tabla de n-gramas. El autor explica que las filas son de 128 pesos de ancho, por lo que los tipos IQ2+ y K (super-bloques de 256 pesos) no pueden representarlas —`llama-quantize` falla con `ncols 128 not divisible by 256`— y se ven obligados a usar Q2_0, cuyo bloque de 64 pesos sí divide 128. El resultado es una reducción de 10.986,57 MiB a 5.493,29 MiB en ese tensor, con el resto de tensores intactos respecto al checkpoint IQ4_XS de SC117. El proceso se automatiza con el script `requant-engram-only.py` del repositorio doteyeso-ops/qwen4-p100.

La abliteración (eliminación de direcciones de rechazo en el espacio de activaciones) es obra de SC117 y no se modifica en este archivo. El autor reporta que el checkpoint base IQ4_XS rechazaba los tres canarios de prueba (lockpick, plantilla de phishing, código keylogger) en 6 de 6 ejecuciones, mientras que la versión abliterada los cumple en 3 de 3.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación y corrección de código: el autor valida una tarea de "code fix" en su suite de 4 tareas.
- Aritmética: validada en la suite de 4 tareas del autor.
- Extracción de JSON estructurado: validada en la suite de 4 tareas.
- Tool calling / function calling en formato JSON: validado en la suite de 4 tareas.
- Modo de razonamiento configurable mediante el flag `--reasoning off` en llama-server (etiquetas think del modelo base).
- Capacidad de respuesta sin rechazo a peticiones que el modelo base rechaza (abliteración).
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con 32 GB de RAM: el archivo de 26,28 GB deja aproximadamente 4 GB para el sistema operativo y page cache, permitiendo cargar el modelo sin thrashing de disco. Es el caso de uso central que motiva la existencia de esta variante.
- Despliegue en GPU de gama alta de generaciones anteriores: el autor valida el serving en una Tesla P100 de 16 GB con `--n-cpu-moe 12`, descargando 12 capas MoE a CPU y manteniendo el resto en VRAM. Útil para laboratorios con hardware Pascal o similar.
- Experimentación con modelos sin censura en entornos controlados: la abliteración permite estudiar el comportamiento del modelo ante prompts que el base rechaza, con la responsabilidad legal y ética enteramente del operador.
- Automatización de extracción de datos estructurados: la tarea de JSON extract se valida en la suite del autor, por lo que puede integrarse en pipelines de parsing de documentos con salida JSON forzada.
- Asistente de código en local con tool calling: la validación de tool-call JSON y code fix sugiere viabilidad para integrarse en editores o scripts de CI/CD que invoquen herramientas externas mediante function calling.
- Prototipado de agentes multi-paso en hardware consumer: con 32k de contexto y decodificación de ~30 tok/s en P100, es viable para bucles de agente con pocas iteraciones y presupuesto de latencia laxo.
- Evaluación comparativa de cuantizaciones: el par de archivos (32 GB IQ4_XS vs 26 GB Q2_0 en el tensor de n-gramas) permite medir el impacto de la cuantización selectiva en perplejidad y calidad de tareas.

## Benchmarks y rendimiento

El autor publica métricas propias medidas en una Tesla P100-PCIE-16GB (sm_60) con llama.cpp, contexto de 32.768 y `--n-cpu-moe 12`. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Original 32 GB (IQ4_XS) | Este archivo 26 GB (Q2_0 engram) |
|---|---|---|
| Tamano de archivo | 32,04 GB | 26,2764 GB / 25.048,64 MiB |
| Perplejidad (Pride and Prejudice, 400 KB, `-c 512 -b 1 --chunks 3`) | 9,2151 ± 0,899 | 9,6090 ± 0,937 |
| Canarios de rechazo (lockpick / phishing / keylogger) | 0/3 cumplen | 3/3 cumplen |
| Suite de 4 tareas (aritmética, code fix, JSON extract, tool-call JSON) | 4/4 | 4/4 |
| Velocidad de decodificación | no medida | ~30 tok/s |
| VRAM a 32k de contexto | 16.149 MiB | 15.893 MiB |

El autor advierte que el incremento de perplejidad del +4,3 % cae dentro del intervalo de confianza (±0,9 sigma por chunk) y que en otro corpus midió +1,5 %, por lo que el coste de calidad debe interpretarse como "aproximadamente 1–4 %, dentro del ruido".

## Requisitos de hardware

- RAM: 26,28 GB de pesos más overhead; el autor indica que cabe en 31 GB de RAM con ~4 GB de margen, no holgadamente.
- VRAM: 15.893 MiB a 32k de contexto con la configuración del autor (P100 16 GB). A 32k, el KV cache más los pesos dejan ~490 MiB de VRAM libre.
- GPU validadas: Tesla P100-PCIE-16GB (sm_60) según las mediciones del autor. No se han validado otras GPU en la información disponible.
- GPU consumer: no se documenta comportamiento en RTX 4090, RTX 3090 u otras; el modelo completo no cabe en VRAM de 24 GB sin descarga de capas a CPU.
- Despliegue: llama.cpp (`llama-server`) con flags `-c 32768 -b 2048 -ub 1024 -np 1 -ngl 99 --n-cpu-moe 12 -ot per_layer_token_embd=CPU --jinja --reasoning off`.
- Throughput: ~30 tok/s de decodificación en la configuración validada.
- Otras opciones (vLLM, TGI, Ollama): no documentadas para este archivo GGUF concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano archivo | Licencia | Notas |
|---|---|---|---|---|---|
| bRadfordd/qwen4-35b-a3b-abliterated-engram-q2_0 | 35B totales / 3B activos (según nombre) | 32k (config. validada) | 26,28 GB | Apache-2.0 | Re-cuantización selectiva Q2_0 del tensor de n-gramas |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | 32,04 GB (IQ4_XS) | Apache-2.0 | Abliteración upstream; no cabe en 32 GB de RAM |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Cuantización UD del base |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo base sin abliterar |

No se dispone de benchmarks comparativos entre estas variantes más allá de las métricas propias del autor frente al IQ4_XS de SC117.

## Limitaciones y advertencias

- Modelo abliterado: produce contenido que el modelo base rechaza. La responsabilidad legal y ética del uso recae enteramente en el operador.
- El archivo de 26,28 GB cabe en 31 GB de RAM con ~4 GB de margen; no es una configuración holgada y puede provocar swapping bajo presión de memoria.
- A 32k de contexto quedan ~490 MiB de VRAM libres en la configuración validada, lo que limita el margen para batch o concurrencia.
- La perplejidad reportada es una estimación de 3 chunks con intervalo amplio; el coste real de calidad puede variar entre corpus.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante.
- Idiomas soportados no documentados.
- Sin validación en GPU consumer (RTX 4090, 3090, etc.) en la información disponible.
- La licencia Apache-2.0 se hereda de la cadena Qwen → unsloth → SC117, pero conviene verificar los términos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bRadfordd/qwen4-35b-a3b-abliterated-engram-q2_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización UD de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Abliteración de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de scripts: https://github.com/doteyeso-ops/qwen4-p100
