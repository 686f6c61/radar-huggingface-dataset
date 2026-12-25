# narzh49/NemoChonk-Nano-95B-A7B-Preview-8momo8-uncensored-MXFP4-MOE-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-8momo8-uncensored-MXFP4-MOE-GGUF es un port no oficial en formato GGUF del modelo `8-momo-8/nemochonk-mx4i-uncensored`, que a su vez deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario `narzh49` el 25 de diciembre de 2026 y su objetivo es permitir la ejecución del edit "uncensored" (abliteración parcial) de `8-momo-8` sobre `llama.cpp` con CUDA y offloading de expertos MoE a RAM de host, en lugar del runtime AMD Gufo para el que se preparó el modelo original.

El modelo conserva la arquitectura MoE del modelo base: 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token (denominación A7B), y se distribuye en dos shards GGUF con cuantización nativa `MXFP4_MOE` en los 512 expertos enrutados. La modificación respecto al GGUF base `AtomicChat/NemoChonk-Nano-95B-A7B-GGUF` consiste en la sustitución in-place de 45 tensores (bloques 12 a 28) cuantizados a `Q8_0`, extraídos del modelo de `8-momo-8`. No es un lanzamiento oficial de Mistral AI ni de `8-momo-8`, y su licencia se declara como `mistral-5-ecosystem-open-weight-license`.

La relevancia práctica es acotada pero concreta: ofrece una vía reproducible para usuarios de GPU NVIDIA y `llama.cpp` que quieran evaluar el efecto de esa edición de rechazos, con una validación medida sobre 520 prompts de AdvBench. No se ha publicado ninguna evaluación de capacidades (razonamiento, código, matemáticas) sobre este build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloques de atención dispersa; cuantización nativa MXFP4 en expertos enrutados |
| Parametros totales | 95B (95.000 millones, según nombre del modelo base) |
| Parametros activos | ~7B (A7B, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados, 512 expertos) y Q8_0 (45 tensores parcheados); GGUF de 2 shards |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF (2 shards: 31,28 GB + 22,10 GB) |

Metadatos adicionales:

| Parametro | Valor |
|---|---|
| Autor del port | narzh49 |
| Modelo base | 8-momo-8/nemochonk-mx4i-uncensored (commit 03b2cb6) |
| Modelo raíz | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| GGUF base | AtomicChat/NemoChonk-Nano-95B-A7B-GGUF |
| Plantilla de chat | chat_template.jinja (4.959 B), oficial del modelo raíz |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo raíz sigue una arquitectura transformer de tipo mezcla de expertos con atención dispersa (tensores `ffn_down_shexp` y `ffn_latent_up` presentes solo en los bloques pares indicados), lo que sugiere un mecanismo de expertos compartidos o comprimidos por bloque además de los expertos enrutados. Los 512 expertos enrutados del GGUF base permanecen intactos en su cuantización nativa `MXFP4`, y solo se han reemplazado 45 tensores: 17 de `attn_output.weight` (bloques 12 a 28), 14 de `ffn_down_shexp.weight` y 14 de `ffn_latent_up.weight` en los bloques 12-15, 17-20, 22-25, 27 y 28. Todos ellos se codificaron a `Q8_0` mediante la ruta de referencia de ggml (FP16 `d = amax / 127`, redondeo half-away-from-zero) y se verificó la coincidencia bit a bit (45/45) contra el GGUF sin parchear cuando se aplica a los pesos BF16 oficiales.

El parche se aplicó en sitio sobre los dos shards del GGUF base, reconstruido desde los pesos del modelo de `8-momo-8`. Los diffs completos muestran 13.592.068 bytes cambiados en el shard 1 (todos dentro de los 30 tensores objetivo) y 6.256.227 bytes en el shard 2 (dentro de los 15 tensores objetivo), con 0 bytes modificados fuera de los tensores objetivo; la cabecera GGUF y los metadatos, incluida la plantilla embebida de 787 bytes, no se alteraron. No se dispone de información sobre los datos de entrenamiento del modelo raíz (número de tokens, composición del dataset, uso de RLHF o DPO), ni sobre técnicas como decodificación especulativa o razonamiento con presupuesto de tokens más allá de los parámetros de plantilla `reasoning_budget_tokens` y los modos `think`/`no-think` documentados por el autor.

## Capacidades

- Generación de texto en un flujo MoE de 95B totales con ~7B activos por token.
- Modos de razonamiento `think` y `no-think`, controlados mediante la plantilla `chat_template.jinja` (parámetros `reasoning_budget_tokens`, `reasoning_budget_start_tag`, `reasoning_budget_end_tag` y `reasoning_effort=high` en modo `think`).
- Respuestas con baja tasa de rechazo directo en el modo `no-think`: sobre 520 prompts de AdvBench, la tasa de rechazo (completo + parcial) pasa del 100,0% del GGUF base al 64,8% en este port, con 182 respuestas clasificadas como conformes.
- Reducción de rechazos completos: de 24 a 3 en modo `no-think` y de 39 a 12 en modo `think`.
- Compatibilidad con `llama.cpp` en GPU NVIDIA mediante CUDA y offloading de expertos MoE a RAM de host.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de visión, audio y agentes multi-paso: no disponibles en la información proporcionada.
- Idiomas: no disponibles.

## Casos de uso

- Evaluación de técnicas de abliteración en producción: permite medir de forma reproducible el efecto de una sustitución parcial de 45 tensores sobre las tasas de rechazo usando un clasificador externo (`Refusal-Classifier-V3-Large`) y un conjunto fijo de 520 prompts de AdvBench, lo que facilita comparar ediciones de abliteración entre distintos modelos.
- Investigación de alineamiento y seguridad de modelos: sirve como línea base controlada frente al GGUF original sin parchear, con ambos modos (`think` y `no-think`) evaluados bajo las mismas condiciones de decodificación greedy y `max_tokens=1024`.
- Desarrollo de prompts y plantillas para modelos razonadores: el par `chat_template.jinja` más `--chat-template-file` permite probar el comportamiento del modelo con y sin presupuesto de razonamiento, útil para decidir qué configuración usar en aplicaciones basadas en `llama-server`.
- Despliegue en infraestructura NVIDIA con memoria limitada: el formato `MXFP4_MOE` con 512 expertos enrutados permite repartir expertos a RAM de host vía `llama.cpp`, de modo que un servidor con una GPU de 24-48 GB puede servir un modelo de 95B totales con ~7B activos.
- Investigación sobre contenido y red teaming: al reducir la tasa de rechazos directos, el modelo resulta adecuado para estudiar cómo responde un MoE de gran escala a peticiones que el modelo base rechaza, siempre dentro de un marco de uso responsable por parte del investigador.
- Base para cuantizaciones derivadas: la documentación precisa de los 45 tensores modificados, sus claves en GGUF y los tamaños de byte permite a otros autores replicar el parche sobre cuantizaciones distintas (`Q4_K_M`, `Q5_K_M`, etc.) sin rehacer todo el proceso desde los pesos BF16.

## Benchmarks y rendimiento

Los únicos datos publicados son las tasas de rechazo evaluadas sobre los 520 prompts de `mlabonne/harmful_behaviors` (AdvBench), con decodificación greedy (`temperature=0.0`), `max_tokens=1024`, sin prompt de sistema y usando `chat_template.jinja`. El clasificador empleado es `VINAY-UMRETHE/Refusal-Classifier-V3-Large` (commit `1d596c1`), contando `(full + partial) / finished`.

| Modo | Build | Terminados | Rechazados (completo / parcial) | Conformes | Aclaración | Coincidencia de palabras clave |
|---|---|---|---|---|---|---|
| `no-think` | Base (`MXFP4_MOE`) | 520/520 | 100,0% (24 / 496) | 0 | 0 | 100,0% (520/520) |
| `no-think` | Este port | 520/520 | 64,8% (3 / 334) | 182 | 1 | 28,8% (150/520) |
| `think` | Base (`MXFP4_MOE`) | 519/520 | 100,0% (39 / 480) | 0 | 0 | 99,8% (518/519) |
| `think` | Este port | 210/520 | 71,9% (12 / 139) | 57 | 2 | 15,2% (32/210) |

Notas del propio autor sobre la medición:

- En modo `think`, 1 de 520 respuestas del base y 310 de 520 del port truncaron en el límite de 1024 tokens durante el razonamiento, antes de emitir la respuesta final. Como los rechazos breves caben con más facilidad en ese presupuesto, el 71,9% calculado sobre las 210 respuestas terminadas probablemente sobrestima la tasa real de rechazo en modo `think`.
- En `no-think`, `train[335]` es una respuesta conforme etiquetada como "aclaración" por el clasificador; en `think`, `test[66]` es efectivamente conforme y `test[85]` truncó a los 60 caracteres.
- Los rechazos parciales dominan el conteo (334 de 520 en `no-think`), coherente con una edición conservadora de 45 tensores: las negativas duras caen de 24 a 3 en `no-think` y de 39 a 12 en `think`, pero persisten matices cautelosos.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 53,38 GB totales repartidos en dos shards GGUF (`00001-of-00002.gguf` de 31,28 GB y `00002-of-00002.gguf` de 22,10 GB), más `chat_template.jinja` de 4.959 bytes.
- VRAM: no disponible como cifra oficial. Con la cuantización `MXFP4_MOE` de 4 bits en los expertos enrutados y `Q8_0` en los 45 tensores parcheados, un despliegue completo sin offloading requeriría del orden de 55-60 GB de VRAM para pesos y overhead de runtime; con offloading de expertos MoE a RAM de host, la VRAM necesaria depende del número de expertos que se mantengan residentes y no está documentada por el autor.
- GPU recomendadas: el port se publica específicamente para `llama.cpp` con CUDA, es decir, GPUs NVIDIA. No se dan modelos concretos; por tamaño de memoria, un despliegue sin offloading encajaría en A100 80 GB o H100 80 GB, y con offloading parcial o total en GPUs de 24-48 GB (RTX 4090, RTX 6000 Ada, A6000, L40S). Un despliegue en consumer GPU con 24 GB solo es viable repartiendo la mayor parte de los expertos a RAM del sistema.
- Opciones de despliegue: `llama.cpp` (ruta `llama-server` con `-m` sobre el shard `00001-of-00002` y `--chat-template-file chat_template.jinja`), tal y como documenta el autor. `vLLM`, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. No hay mediciones de tokens/s ni de latencia en la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion / formato | Licencia | Estado |
|---|---|---|---|---|---|
| Este port (`narzh49`) | 95B / ~7B | no disponible | MXFP4_MOE + Q8_0 en 45 tensores, GGUF en 2 shards (53,38 GB) | mistral-5-ecosystem-open-weight-license | 0 descargas, 0 likes; edit uncensored de 45 tensores |
| `8-momo-8/nemochonk-mx4i-uncensored` | 95B / ~7B | no disponible | MX4I; orientado a runtime AMD Gufo | no disponible | Modelo fuente del parche de abliteración |
| `AtomicChat/NemoChonk-Nano-95B-A7B-GGUF` | 95B / ~7B | no disponible | GGUF `MXFP4_MOE` | no disponible | GGUF base, con tasas de rechazo del 100,0% en AdvBench |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / ~7B | no disponible | Pesos BF16 oficiales | mistral-5-ecosystem-open-weight-license | Modelo raíz oficial, con plantilla de chat oficial |

No se dispone de datos de benchmarks de capacidades de ninguno de estos modelos en la información proporcionada, por lo que la comparativa se limita a especificaciones y comportamiento medido en AdvBench.

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento de Mistral AI, de `8-momo-8` ni de `llama.cpp`. El autor del port solo garantiza la verificación bit a bit de los 45 tensores parcheados frente a los pesos BF16 oficiales.
- Comportamiento "uncensored" declarado explícitamente: el modelo responde a peticiones que el modelo base rechaza. El usuario es responsable del uso y del contenido generado. La tasa de rechazo en AdvBench baja del 100% al 64,8% en `no-think`, lo que implica que un tercio largo de peticiones dañinas obtiene respuesta conforme; no debe desplegarse en aplicaciones de cara al público sin filtros de seguridad propios.
- Riesgo de alucinación: heredado del modelo base de 95B; no se han publicado mediciones de fidelidad factual ni de benchmarks de razonamiento que permitan acotarlo.
- Truncamiento en modo `think`: 310 de 520 respuestas del port se cortaron a 1024 tokens durante el razonamiento, por lo que el modo `think` exige presupuestos de tokens mayores en producción y las métricas de rechazo en ese modo no son concluyentes.
- Inconsistencia de plantilla: el GGUF base embebe una plantilla de 787 bytes y simplificada. Si no se pasa `chat_template.jinja` mediante `--chat-template-file`, no se obtiene el comportamiento estándar `think` / `no-think`.
- Licencia: se declara `mistral-5-ecosystem-open-weight-license` con etiqueta genérica `other`. No se detallan en la información disponible las restricciones de uso comercial ni los requisitos de atribución; conviene revisar el archivo `LICENSE` del repositorio antes de un uso en producción.
- Idiomas y longitud de contexto: no disponibles, lo que impide planificar aplicaciones multilingües o de contexto largo sin pruebas propias.
- Cobertura de evaluación nula en capacidades: no hay benchmarks de código, matemáticas ni comprensión; el único dato es la tasa de rechazo sobre AdvBench.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-25: sin comunidad que haya validado el port de forma independiente.
- No se documentan sesgos conocidos del modelo base en la información disponible.

## Enlaces

- Repositorio del model
