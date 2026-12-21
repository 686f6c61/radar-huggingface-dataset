# kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32

## Resumen

`kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32` es una cuantizacion weight-only INT8 de los expertos enrutados de un modelo MoE Qwen4 de 35B parametros totales con 3B activos (segun el identificador), publicado por el usuario kensshi sobre el modelo base `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated`. La cuantizacion se aplica unicamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, en formato simetrico de grupo 32 con cuantizacion por redondeo al mas cercano (RTN) y formato `pack-quantized` de compressed-tensors 0.20.1. El resto de componentes (atencion, expertos compartidos, router, embeddings, torre de vision, cabeza MTP y tabla de n-gramas) permanece en BF16 sin modificar.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware limitado: reduce el tamano del repositorio de 106 GB en BF16 a 78 GB en INT8, con un error relativo de pesos por capa de 0.0055-0.0059. La variante "abliterated" indica que el modelo base ha sido modificado para eliminar la direccion de rechazo (abliteration), lo que afecta a su comportamiento ante solicitudes restringidas.

Es relevante ahora porque permite desplegar un modelo MoE con soporte de razonamiento, tool calling y vision en 4x RTX 3090 mediante vLLM con tensor parallelism 4 y KV cache en FP8, algo inviable con los pesos BF16 completos en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`), con atencion, expertos compartidos, router, torre de vision y cabeza MTP; cuantizacion compressed-tensors |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only INT8 simetrico, grupo 32, RTN, formato `pack-quantized` (compressed-tensors 0.20.1) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos segun el nombre. La cuantizacion afecta exclusivamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos enrutados, mientras que la atencion, los expertos compartidos, el router, los embeddings, la torre de vision, la cabeza MTP (multi-token prediction) y la tabla de n-gramas se mantienen en BF16. El error relativo de pesos por capa reportado es de 0.0055-0.0059, lo que indica una degradacion numerica muy contenida.

El modelo base `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated` es a su vez una version abliterated del Qwen4-35B-A3B original: se ha eliminado la direccion de rechazo del modelo para reducir las negativas ante solicitudes restringidas. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona un script `encoding_qwen4.py` que mapea los nombres de `reasoning_effort` al estilo OpenAI a los nativos (`none`→`off`, `minimal`→`low`, `medium`→`high`, `max`→`xhigh`), lo que confirma soporte de niveles de esfuerzo de razonamiento.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (mapeados a `off`, `low`, `high`, `xhigh`).
- Soporte de tool calling / function calling, con parser dedicado `qwen4` en vLLM (`--tool-call-parser qwen4`).
- Soporte de razonamiento multi-paso y modo thinking, con parser especifico (`--reasoning-parser qwen4`).
- Capacidades de vision: la torre de vision se mantiene en BF16, por lo que el modelo conserva entrada multimodal.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction) y tabla de n-gramas, ambas preservadas en BF16.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento abliterated: el modelo base ha eliminado la direccion de rechazo, lo que reduce las negativas ante solicitudes restringidas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, cuentas, tickets) gracias al parser `qwen4` y a los niveles de `reasoning_effort` que permiten ajustar el coste de razonamiento por peticion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores, con la ventaja de que los 3B parametros activos reducen el coste por token frente a un modelo denso de 35B.
- Agentes autonomos multi-paso: la cabeza MTP y la tabla de n-gramas habilitan decodificacion especulativa, lo que acelera la generacion en tareas agenticas con muchas llamadas cortas a herramientas.
- Analisis de documentos con vision: la torre de vision en BF16 permite procesar imagenes, capturas o paginas escaneadas junto con texto, por ejemplo para extraccion de datos de facturas o formularios.
- Despliegue en infraestructura on-premise con GPUs consumer: con 78 GB de pesos, el modelo cabe en 4x RTX 3090 (96 GB de VRAM) usando tensor parallelism 4 y KV cache en FP8, lo que permite ofrecer un MoE de 35B sin GPUs de datacenter.
- Razonamiento con presupuesto ajustable: los niveles `off`, `low`, `high` y `xhigh` permiten usar el mismo modelo para tareas rapidas (clasificacion, extraccion) y para tareas que requieren razonamiento profundo (matematicas, planificacion), controlando latencia y coste.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, es util para estudiar el efecto de la eliminacion de la direccion de rechazo en el comportamiento del modelo, aunque no se recomienda para produccion orientada al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el error relativo de pesos por capa tras la cuantizacion (0.0055-0.0059) y el tamano del repositorio (78 GB frente a 106 GB en BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 78 GB para los pesos INT8/BF16, mas la KV cache. Con KV cache en FP8 y contexto moderado, el total se situa en torno a 80-90 GB.
- GPU recomendadas: 4x RTX 3090 (96 GB) es la configuracion probada por el autor con vLLM, TP=4 y KV cache FP8. Tambien cabe en 2x A100 80GB o 2x H100 80GB con TP=2, o en una sola H100 80GB si se reduce el contexto.
- Cabe en consumer GPU: si, en 4x RTX 3090 (24 GB cada una). No cabe en una unica GPU consumer.
- Opciones de despliegue: vLLM main con soporte Qwen4 (> 0.35), `--tensor-parallel-size 4`, `--kv-cache-dtype fp8`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`. El formato compressed-tensors es compatible con vLLM; no se menciona soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, el coste por token es inferior al de un modelo denso de 35B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32 | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors INT8 (compressed-tensors) | Cuantizacion INT8 de expertos, resto BF16, 78 GB |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Modelo base sin cuantizar, 106 GB |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Version sin abliteration; datos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado la direccion de rechazo, por lo que puede generar contenido que el modelo original rechazaria. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM, puede inventar hechos, especialmente en modo `xhigh` de razonamiento.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir politicas de uso aceptable de la familia Qwen original; conviene revisar los terminos del modelo base.
- Cuantizacion solo en expertos enrutados: el resto de componentes en BF16 mantiene el tamano en 78 GB, por lo que no se obtiene la reduccion de un INT8 completo (que seria de aproximadamente 35-40 GB).
- Requiere vLLM main (> 0.35) con soporte Qwen4; no se menciona compatibilidad con llama.cpp, Ollama o TGI.
- El recuento de parametros (35B totales / 3B activos) proviene del identificador y no esta verificado; no debe usarse para inferir VRAM ni tamano de pesos.
- El script `encoding_qwen4.py` modifica el mapeo de `reasoning_effort` respecto al estilo OpenAI; hay que tenerlo en cuenta si se integra con clientes que esperan la nomenclatura original.

## Enlaces

- Hugging Face: https://huggingface.co/kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
