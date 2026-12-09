# Nanbeige/Nanbeige4.3-3B-INT4

## Resumen

Nanbeige4.3-3B-INT4 es la version cuantizada a 4 bits del modelo Nanbeige4.3-3B, desarrollado por el equipo Nanbeige. Se trata de un modelo de lenguaje de aproximadamente 4.170 millones de parametros totales (3B de parametros no de embedding, segun la model card) orientado a generacion de texto, razonamiento y uso como agente con soporte de tool calling. Su relevancia radica en que ofrece una ventana de contexto de hasta 524.288 tokens (512K) en un tamano que puede servirse en una unica GPU, algo poco habitual en modelos de esta escala.

La version INT4 emplea el formato `compressed-tensors` con cuantizacion mixta sensible a la precision: INT4 asimetrico con `group_size=32` en la mayoria de proyecciones y INT8 simetrico con `group_size=128` en las proyecciones sensibles, junto con una cache KV en `fp8_e4m3`. El checkpoint pesa 3,73 GiB, lo que facilita el despliegue en GPUs de consumo y profesionales.

El modelo esta pensado para cargas de trabajo de agentes, tool use y razonamiento multi-turno, con un modo de razonamiento (thinking) activable o desactivable mediante la plantilla de chat. Se distribuye bajo licencia Apache 2.0 y es compatible con los motores de inferencia SGLang y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla en la informacion disponible) |
| Parametros totales | 4.169.800.704 (~4,17B; 3B no-embedding segun la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | INT4 asimetrico `group_size=32` + INT8 simetrico `group_size=128` en proyecciones sensibles; cache KV `fp8_e4m3`; existen variantes BF16, FP8, INT8 y GGUF |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (INT4); variante GGUF disponible en otro repositorio |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer para generacion de texto. La model card indica que el modelo base Nanbeige4.3-3B tiene 3B de parametros no de embedding y soporta hasta 512K tokens de contexto. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion: se aplico una cuantizacion mixta sensible a la precision (precision mixta con INT4 asimetrico `group_size=32` en la mayoria de capas e INT8 simetrico `group_size=128` en las proyecciones mas sensibles), combinada con QAD (Quantization-Aware Distillation) y Online RL-QAT (entrenamiento de cuantizacion consciente del razonamiento). Ademas, la cache KV se almacena en `fp8_e4m3`, lo que reduce el consumo de memoria en contextos largos. El modelo incluye codigo personalizado (`custom_code`), por lo que requiere `--trust-remote-code` en los motores de inferencia.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable (`enable_thinking`) y desactivable para respuestas rapidas.
- Razonamiento multi-paso y preservacion del razonamiento entre turnos (`preserve_thinking`) para tareas de agente, uso de herramientas y agentes de codigo.
- Tool calling / function calling con formatos `xml` (recomendado) y `json`; soporte de parsers de tool call en SGLang (`nanbeige`) y vLLM (`qwen3_coder`).
- Capacidades de agente con contexto largo de hasta 512K tokens, adecuado para tareas de oficina y pipelines de codigo.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision ni audio en la informacion disponible.
- No se documentan capacidades matematicas especificas mas alla del razonamiento general.

## Casos de uso

- Agentes de codigo multi-turno: con `preserve_thinking=True` y hasta 65.536 tokens de salida en tareas agenticas, el modelo puede mantener el hilo de razonamiento entre pasos de un agente que edita ficheros, ejecuta comandos y usa herramientas.
- Atencion al cliente automatizada: la ventana de 512K tokens permite gestionar conversaciones multi-turno con historiales muy largos o documentos de referencia extensos sin truncar contexto.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o bases de codigo que superan los 100K tokens, aprovechando la cache KV en `fp8_e4m3` para contener el consumo de memoria.
- Automatizacion de tareas de oficina: generacion y edicion de contenido estructurado con tool calling para integrarse con APIs de correo, calendario o suites ofimaticas.
- Despliegue en una sola GPU: al pesar 3,73 GiB el checkpoint INT4, puede servirse en GPUs de consumo como RTX 3090 o RTX 4090 con SGLang o vLLM, lo que abarata entornos de desarrollo y prototipado.
- Pipelines de CI/CD con asistencia de codigo: integracion via API compatible con OpenAI para revision de parches, generacion de tests o explicacion de errores en repositorios de codigo.
- Razonamiento con modo rapido: con `enable_thinking=False` y temperatura 0,6, puede usarse para clasificacion, extraccion o respuestas directas donde la latencia prima sobre la profundidad de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint INT4 pesa 3,73 GiB; con cache KV en `fp8_e4m3` y overhead de runtime, se estima un consumo base en torno a 5-8 GiB, creciendo con la longitud de contexto.
- GPUs soportadas segun la model card: NVIDIA Ampere (A100, A800, RTX 3090), Ada Lovelace (L40S, RTX 4090), Hopper (H100, H800, H20) y Blackwell (kernel Marlin).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con cuantizacion INT4.
- Opciones de despliegue: SGLang y vLLM (soportados oficialmente), con parsers de razonamiento y tool call (`nanbeige` en SGLang, `qwen3`/`qwen3_coder` en vLLM). Existe variante GGUF para llama.cpp/Ollama, aunque no se detalla su soporte en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-INT4 | ~4,17B totales (3B no-embedding) | 512K | INT4/INT8 mixta, KV fp8 | Apache 2.0 | Hugging Face, SGLang, vLLM |
| Nanbeige4.3-3B (BF16) | ~4,17B totales | 512K | BF16 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-FP8 | ~4,17B totales | 512K | FP8 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-GGUF | ~4,17B totales | 512K | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos derivados de esos corpus.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion; como todo modelo generativo, requiere verificacion en produccion.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incluye `custom_code`, por lo que conviene revisar el codigo remoto antes de desplegarlo.
- Requiere `--trust-remote-code` en SGLang y vLLM, lo que implica ejecutar codigo del autor del modelo.
- El contexto de 512K exige cache KV en `fp8_e4m3` y suficiente VRAM; sin esa configuracion el consumo de memoria crece de forma significativa.
- El modo thinking activado por defecto incrementa la latencia y el numero de tokens generados; para produccion de baja latencia conviene desactivarlo.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente a BF16/FP8 en tareas de razonamiento complejo; no se han publicado metricas comparativas en la informacion disponible.

## Enlaces

- Hugging Face (INT4): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Modelo base BF16: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
