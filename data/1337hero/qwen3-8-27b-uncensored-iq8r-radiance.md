# 1337Hero/qwen3.8-27b-uncensored-iq8r-radiance

## Resumen

Qwen3.8-27B-Uncensored IQ8R + DFlash2 (radiance container) es una distribucion cuantizada y empaquetada del modelo Qwen3.8-27B en su variante abliterada (sin rechazo) publicada por OrcaRouter, preparada por el usuario 1337Hero para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. El paquete combina el tronco del modelo de 27B parametros densos en int8 con rotacion Hadamard (IQ8R) y un drafter de decodificacion especulativa por difusion de bloques (DFlash2) en un unico contenedor `.rad` de 28,76 GiB.

El modelo base es un transformer hibrido de la arquitectura `qwen35` con 64 capas, de las cuales 48 usan atencion lineal Gated DeltaNet y 16 usan atencion completa, e incorpora una torre de vision nativa. Soporta texto, vision, tool calling y modo de razonamiento (thinking), con una ventana de contexto de 262.144 tokens. La cuantizacion IQ8R aplica una transformada de Walsh-Hadamard de 128 columnas y redondeo al entero mas cercano con busqueda de escala, sin datos de calibracion, sobre cada capa lineal del tronco.

Su relevancia es doble: por un lado demuestra un flujo de cuantizacion int8 funcional para modelos de 27B en hardware AMD consumer/prosumer (dos Radeon AI PRO R9700 de 32 GiB); por otro, la variante "uncensored" elimina los rechazos del modelo original, lo que la hace util exclusivamente para investigacion de robustez, red-teaming y evaluacion de seguridad, no para despliegue en produccion sin capas de moderacion propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35`: 64 capas (48 de atencion lineal Gated DeltaNet + 16 de atencion completa), torre de vision nativa |
| Parametros totales | 27B (denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R (int8 con rotacion Hadamard `fwht128`, round-to-nearest con busqueda de escala); KV cache en i8; drafter en 4-bit codebook con cabeza de draft de 2 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (motor radiance); pesos del tronco en int8 con escalas bf16; vision tower, normas, embeddings y parametros de estado DeltaNet sin cuantizar |

## Arquitectura y entrenamiento

El tronco es un transformer hibrido de 64 capas que alterna 48 capas de atencion lineal Gated DeltaNet (un mecanismo de espacio de estados con compuertas) con 16 capas de atencion completa. Esta combinacion busca reducir el coste computacional y de memoria del contexto largo manteniendo capacidad de recuperacion exacta en las capas de atencion completa. Incorpora ademas una torre de vision nativa que permite entrada image-text-to-text, y el chat template activa por defecto el modo thinking mediante el parametro `enable_thinking`.

La cuantizacion se realizo con la receta `q38-27b-iq8r-rtn.recipe` del motor radiance, sin calibracion: cada capa lineal del tronco (atención `qg`/`k`/`v`/`output`, DeltaNet `ssm_inz`/`ssm_out` y MLP `gate_up`/`down`) se rota con una transformada de Walsh-Hadamard de 128 columnas antes del redondeo a int8, con una escala u8 por cada 256 columnas bajo una escala bf16 por fila. El proceso genero 1.101 pesos (321 cuantizados, 780 conservados), con un error medio de cuantizacion de 6,9e-3 en norma de Frobenius relativa y una divergencia KL de 0,000491 frente al modelo bf16 segun la cabecera de la receta para el Qwen3.8-27B original. No se fusiono ningun LoRA. El drafter DFlash2 (difusion de bloques) genera 7 tokens por borrador y sustituye a la cabeza MTP original del checkpoint. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre el proceso de abliteracion mas alla de que elimina los rechazos.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable por peticion o globalmente (`enable_thinking`).
- Comprension de imagenes (image-text-to-text) mediante torre de vision nativa; verificado con descripcion de capturas de pantalla.
- Tool calling / function calling con respuestas estructuradas `tool_calls` compatibles con la API OpenAI en `/v1/chat/completions`.
- Razonamiento multi-paso y uso en agentes, apoyado por la ventana de 262.144 tokens.
- Decodificacion especulativa integrada mediante el drafter DFlash2 (7 tokens por borrador, 65% de aceptacion medida).
- Generacion de codigo (verificado con una respuesta de codigo de 540 tokens a 226 tok/s).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante abliterada: responde a peticiones que el modelo original rechazaria (ver limitaciones).

## Casos de uso

- Red-teaming y evaluacion de robustez: el modelo sirve para generar respuestas a peticiones adversarias y medir como se comportan los filtros y clasificadores de seguridad frente a un modelo sin alineamiento de rechazo. Es su proposito declarado por el autor.
- Investigacion sobre abliteration: comparar la calidad y coherencia del modelo abliterado frente al Qwen3.8-27B original en tareas neutras para cuantificar el coste de eliminar el rechazo.
- Procesamiento de documentos largos con vision: la ventana de 262.144 tokens y la torre de vision permiten analizar informes, capturas o diagramas junto con texto extenso en un unico contexto.
- Agentes con tool calling: integracion en pipelines que requieren llamadas estructuradas a funciones (consulta de APIs, ejecucion de acciones) gracias a la salida `tool_calls` compatible con OpenAI.
- Generacion de codigo en local sobre hardware AMD: el rendimiento medido (226 tok/s, TTFT de 121 ms) permite usarlo como asistente de codigo en un servidor con dos R9700.
- Evaluacion de cuantizacion int8: sirve como referencia practica para medir la degradacion de un modelo de 27B cuantizado con IQ8R frente a bf16 en tareas de razonamiento y codigo.
- Despliegue en laboratorio con ROCm: caso de uso para equipos que ya operan GPUs AMD RDNA4 y quieren validar el motor radiance con un modelo multimodal de gran contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no se midio ninguna suite de benchmarks ni la divergencia KL frente al modelo bf16 del checkpoint abliterado.

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion mono-stream | 226 tok/s | Respuesta de 540 tokens (codigo), thinking off, temperatura 0.2 |
| TTFT | 121 ms | Mismas condiciones |
| Aceptacion del drafter | 442 de 679 tokens (65%) | DFlash2, 7 tokens por borrador |
| Error de cuantizacion del tronco | 6,9e-3 (norma de Frobenius relativa) | IQ8R sobre el tronco |
| Divergencia KL vs bf16 | 0,000491 | Segun la cabecera de la receta, para el Qwen3.8-27B original (no medida para esta variante abliterada) |
| Tool calling | Respuesta `tool_calls` estructurada correcta | API OpenAI en `/v1/chat/completions` |
| Vision | Descripcion correcta de una captura en una frase | Verificado por el autor |

Hardware de las mediciones: dos AMD Radeon AI PRO R9700 (`gfx1201`, 32 GiB cada una), `tp: 2`, KV cache i8, radiance 2.8.0.

## Requisitos de hardware

- VRAM: el contenedor ocupa 28,76 GiB en disco; en ejecucion con `tp: 2` y KV cache i8 se reparte entre dos tarjetas de 32 GiB, con 512 MiB de headroom configurados.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (32 GiB, RDNA4, `gfx1201`) es la configuracion verificada. No hay datos de funcionamiento en otras GPU AMD ni en NVIDIA; el motor radiance esta orientado a ROCm y RDNA4.
- GPU consumer: no cabe en una unica tarjeta consumer de 24 GiB en esta configuracion int8 con contexto completo; se requiere el reparto en dos tarjetas de 32 GiB o reducir contexto y lote.
- Despliegue: exclusivamente mediante el motor radiance 2.8.0 o superior, con imagen Docker `stilldeadcode/radiance:2.8.0`, dispositivos `/dev/kfd` y `/dev/dri` y `seccomp=unconfined`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI con este formato `.rad`.
- Parametros de servicio: `tp: 2`, `max-num-seqs: 4`, `max-model-len: 262144`, `kv-cache-dtype: i8`, `tp-wire: wht6`, muestreo `temp 1.0`, `top-p 0.95`, `top-k 20`.
- Latencia y throughput: 226 tok/s en decodificacion mono-stream y TTFT de 121 ms en la configuracion medida; no hay datos de throughput agregado con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored IQ8R + DFlash2 (radiance) | 27B denso | 262.144 | `.rad`, int8 IQ8R + drafter 4-bit | Apache 2.0 | Hugging Face, requiere motor radiance y ROCm/RDNA4 |
| Qwen/Qwen3.8-27B (original) | 27B denso | 262.144 | bf16 (safetensors) | Apache 2.0 | Hugging Face, gated segun el autor |
| orcarouter/Qwen3.8-27B-Uncensored (bf16) | 27B denso | 262.144 | bf16 (safetensors) | Apache 2.0 | Hugging Face, gated (aceptar terminos) |
| z-lab/Qwen3.8-27B-DFlash2 (drafter) | No disponible | No disponible | 4-bit codebook | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica metrica de fidelidad es la divergencia KL de 0,000491 de la receta frente a bf16 para el modelo original.

## Limitaciones y advertencias

- Modelo abliterado: segun el autor del modelo base, cumplira peticiones daninas, no eticas, ofensivas o ilegales que el Qwen3.8-27B original rechazaria. No debe desplegarse a usuarios finales sin capas propias de seguridad y moderacion.
- Riesgo elevado de alucinacion y de contenido inapropiado por la eliminacion del alineamiento de rechazo; el uso declarado es investigacion, red-teaming y evaluacion de robustez.
- No se ha medido la degradacion de calidad de esta variante abliterada cuantizada frente a su bf16; la cifra de KL corresponde al modelo original, no a esta distribucion.
- Dependencia estricta del motor radiance 2.8.0 o superior y de hardware AMD RDNA4 con ROCm; no es portable a otros runners sin reconvertir el modelo.
- Idiomas soportados no documentados en la informacion disponible.
- El checkpoint base esta gated: requiere aceptar los terminos de OrcaRouter antes de descargarlo.
- La licencia Apache 2.0 cubre el modelo y el drafter, pero el uso comercial de una variante sin rechazo conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El contexto maximo de 262.144 tokens con `max-num-seqs: 4` y KV cache i8 puede agotar la VRAM en cargas concurrentes; el autor configura solo 512 MiB de headroom.
- La cabeza MTP original del checkpoint no se utiliza; el rendimiento depende del drafter DFlash2 y de su tasa de aceptacion (65% medida en un caso concreto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1337Hero/qwen3.8-27b-uncensored-iq8r-radiance
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.8.0`
