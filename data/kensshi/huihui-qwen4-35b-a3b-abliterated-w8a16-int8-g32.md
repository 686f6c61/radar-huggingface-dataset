# kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32 es una cuantizacion weight-only en INT8 de los expertos enrutados (MoE) del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, publicado por el usuario kensshi. El modelo base pertenece a la familia Qwen4, con arquitectura MoE de 35B de parametros totales y 3B activos (segun la nomenclatura A3B), en una variante "abliterated" que elimina las capas de rechazo del modelo original. Esta version cuantiza unicamente las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados en formato pack-quantized (compressed-tensors 0.20.1), manteniendo el resto de componentes en BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de 35B con requisitos de memoria reducidos (78 GB frente a 106 GB en BF16) sin tocar atencion, expertos compartidos, router, embeddings, vision tower, MTP head ni tabla n-gram. Esta disenada especificamente para servirse con vLLM (soporte Qwen4, version >= 0.36) y ha sido probada en 4x RTX 3090 con tensor-parallel de 4 y cache KV en FP8. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "abliterated" introduce consideraciones eticas y de seguridad relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con vision tower, MTP head y tabla n-gram |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (W8A16) en expertos enrutados, simetrica, group size 32, RTN, formato pack-quantized; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors 0.20.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B de parametros totales y 3B activos, e incluye componentes adicionales como vision tower, MTP head (multi-token prediction) y tabla n-gram para decodificacion especulativa. La variante "abliterated" del modelo base ha sido modificada por huihui-ai para eliminar las capas de rechazo, lo que altera el comportamiento de seguridad del modelo original.

Esta cuantizacion concreta aplica INT8 weight-only (W8A16) exclusivamente a las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados, con cuantizacion simetrica, group size 32 y round-to-nearest (RTN). El error relativo de pesos por capa reportado es de 0.0055-0.0059. El resto de componentes (atencion, expertos compartidos, router, embeddings, vision tower, MTP head y tabla n-gram) permanece en BF16. El autor incluye un archivo `encoding_qwen4.py` que mapea los nombres de `reasoning_effort` estilo OpenAI a los nativos de Qwen4 (none→off, minimal→low, medium→high, max→xhigh). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de `reasoning_effort` configurables (off, low, high, xhigh).
- Soporte de tool calling y function calling, con parser dedicado (`--tool-call-parser qwen4`).
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento (`--reasoning-parser qwen4`).
- Capacidades de vision por la presencia de vision tower en BF16.
- Decodificacion especulativa mediante MTP head y tabla n-gram.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento "abliterated": el modelo base ha eliminado las capas de rechazo, lo que afecta a su comportamiento de seguridad.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, CRM) gracias al parser qwen4 integrado en vLLM.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en pipelines de CI/CD como asistente de revision o generacion de tests, con niveles de `reasoning_effort` ajustables segun la complejidad de la tarea.
- Agentes autonomos multi-paso: la combinacion de reasoning parser, tool calling y MTP head permite construir agentes que planifican, ejecutan herramientas y verifican resultados en un bucle controlado.
- Procesamiento de documentos con vision: la vision tower en BF16 permite extraer informacion de imagenes y PDFs escaneados en flujos de digitalizacion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, es util para estudiar el efecto de la eliminacion de capas de rechazo en el comportamiento del modelo, siempre en entornos controlados.
- Despliegue en infraestructura limitada: con 78 GB de pesos y cuantizacion INT8, puede servirse en 4x RTX 3090 (24 GB cada una) con tensor-parallel de 4 y cache KV en FP8, reduciendo coste frente a BF16 (106 GB).
- Generacion de texto con razonamiento configurable: para tareas donde se requiere distinto nivel de esfuerzo de razonamiento (desde respuestas directas hasta analisis extensos) sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta el error relativo de pesos por capa tras la cuantizacion (0.0055-0.0059) y el tamano resultante (78 GB frente a 106 GB en BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: 78 GB de pesos en INT8 mas overhead de cache KV en FP8; el autor lo ha probado en 4x RTX 3090 (96 GB totales) con TP=4.
- GPU recomendadas: 4x RTX 3090 (configuracion validada por el autor); alternativas con >= 80 GB agregados como 2x A100 80GB o 1x H100 80GB (no validadas por el autor).
- Cabe en consumer GPU: si, en configuracion multi-GPU con 4x RTX 3090; no cabe en una unica GPU consumer.
- Opciones de despliegue: vLLM main con soporte Qwen4 (>= 0.36), tensor-parallel de 4, cache KV en FP8, parsers `qwen4` para tool calling y reasoning. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

Comando de despliegue recomendado por el autor:

```bash
vllm serve <repo> --tensor-parallel-size 4 --kv-cache-dtype fp8 \
  --tool-call-parser qwen4 --reasoning-parser qwen4
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32 | 35B totales / 3B activos (no verificado) | no disponible | INT8 W8A16 en expertos, resto BF16 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos (no verificado) | no disponible | BF16 (106 GB) | Apache 2.0 | Hugging Face (modelo base) |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": el modelo base ha eliminado las capas de rechazo, por lo que puede generar contenido que el modelo original rechazaria. Requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM, puede inventar informacion, especialmente en modo de razonamiento extenso.
- Cuantizacion INT8 en expertos: introduce un error relativo de pesos de 0.0055-0.0059 por capa, que puede degradar ligeramente la calidad frente al BF16 original.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede incumplir politicas de proveedores o normativas sectoriales.
- Requiere vLLM >= 0.36 con soporte Qwen4 y el archivo `encoding_qwen4.py` para el mapeo de `reasoning_effort`; no se mencionan alternativas de despliegue.
- Modelo con 0 descargas y 0 likes: no hay evidencia comunitaria de validacion ni reportes de uso en produccion.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/kensshi/Huihui-Qwen4-35B-A3B-abliterated-W8A16-INT8-g32
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
