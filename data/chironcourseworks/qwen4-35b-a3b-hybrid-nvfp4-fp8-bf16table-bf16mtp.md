# ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8-BF16Table-BF16MTP

## Resumen

Qwen4-35B-A3B-GB10Hybrid es una cuantizacion hibrida de precision del modelo Qwen4-35B-A3B de Alibaba (Qwen Team), publicada por ChironCourseworks bajo licencia Apache-2.0. Se trata de un derivado post-entrenamiento que combina expertos enrutados en NVFP4, capas densas en FP8, una tabla de embeddings n-gram en BF16 de 38,2 GiB y un bloque de prediccion multi-token (MTP) tambien en BF16, con el objetivo de servir el modelo completo en una unica GPU NVIDIA GB10 (arquitectura Blackwell, plataforma DGX Spark).

El modelo base es un mixture-of-experts de aproximadamente 35B parametros con unos 3B activos por token, disenado para generacion de texto y razonamiento. Esta version cuantizada mantiene el tokenizer, la plantilla de chat, la torre de vision y la configuracion originales sin cambios; solo se modifican los pesos para reducir el espacio en memoria y habilitar decodificacion especulativa mediante MTP.

Su relevancia practica esta en que permite desplegar un MoE de 35B en hardware de consumo profesional (una sola GB10) con una ventana de contexto de 262.144 tokens por secuencia, 12 secuencias concurrentes y cache KV en FP8, algo que con los pesos en BF16 requeriria varias GPU. El repositorio ocupa 66 GB y el checkpoint real declarado en safetensors suma 56.823.261.843 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con prediccion multi-token (MTP) y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors del repo); el modelo base se describe como 35B-A3B |
| Parametros activos | ~3B por token (dato del modelo base) |
| Longitud de contexto | 262.144 tokens por secuencia (configuracion recomendada) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y capa de salida del draft MTP), FP8 (capas densas y cache KV), BF16 (tabla n-gram y bloque MTP) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, servido con vLLM (imagen `vllm/vllm-openai:qwen4`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con aproximadamente 35B parametros totales y unos 3B activos por token. Esta version cuantizada conserva esa arquitectura y anade dos componentes en el checkpoint: una tabla de embeddings n-gram en BF16 de 38,2 GiB que se lee desde disco mediante `--engram-config '{"disk_offload": true}'` y el page cache del sistema, y un bloque de prediccion multi-token (MTP) en BF16 de 1,6 GiB que actua como cabecera de decodificacion especulativa.

La cuantizacion se realizo con NVIDIA Model Optimizer (tag `modelopt`) y aplica un mapa de precision hibrido: expertos enrutados en NVFP4, capas densas en FP8 y cache KV en FP8. En el arranque, el script de lanzamiento cuantiza ademas la capa de salida del draft MTP a NVFP4. No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos detalles corresponden a la model card de Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Qwen4-35B-A3B.
- Modo de razonamiento configurable: se puede desactivar el "thinking" con `--default-chat-template-kwargs '{"reasoning_effort":"off"}'`.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y el parser `qwen4`.
- Soporte de agentes y razonamiento multi-paso a traves del reasoning parser `qwen4`.
- Decodificacion especulativa con MTP (dos tokens draft por paso) para acelerar la generacion.
- Cache KV en FP8 y prefix caching para conversaciones largas y reutilizacion de contexto.
- Capacidad de vision heredada del modelo base (la torre de vision se conserva sin cambios), aunque el despliegue recomendado usa `--language-model-only` y sirve solo texto.
- Ventana de contexto muy larga: hasta 262.144 tokens por secuencia.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto por secuencia y prefix caching, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentacion de soporte adjunta sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o resumen de errores, con 12 secuencias concurrentes por GPU.
- Agentes autonomos multi-paso: el reasoning parser y la decodificacion especulativa MTP reducen la latencia por paso en bucles de planificacion y ejecucion de herramientas.
- Procesamiento de documentos largos: analisis y extraccion de informacion de contratos, informes o expedientes que caben en una sola ventana de contexto de 262.144 tokens.
- Asistente de investigacion local: despliegue en una unica GB10 con `HF_HUB_OFFLINE=1`, sin telemetria (`DO_NOT_TRACK=1`), adecuado para entornos con requisitos de privacidad.
- Generacion asistida con razonamiento desactivable: para tareas de baja latencia se apaga el thinking y se aprovecha el MTP; para tareas complejas se activa el razonamiento.
- Prototipado y evaluacion de MoE en hardware de consumo profesional: permite medir el comportamiento de un MoE de 35B en una GPU Blackwell sin cluster multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una "stat sheet" externa (chironcourseworks.com/models/qwen4-35b-a3b-hybrid) para puntuaciones, velocidad, memoria y tiempos de arranque, pero esos datos no se incluyen en la informacion proporcionada y no se reproducen aqui.

## Requisitos de hardware

- GPU objetivo: una unica NVIDIA GB10 (Blackwell, plataforma DGX Spark / GB10). El modelo esta disenado y optimizado para ese hardware.
- VRAM: el checkpoint ocupa 66 GB en disco; la tabla n-gram BF16 (38,2 GiB) se lee desde disco mediante page cache, por lo que el checkpoint debe residir en almacenamiento local. El arranque recomendado usa `--gpu-memory-utilization 0.60`.
- No se garantiza su funcionamiento en GPU consumer convencionales (RTX 4090, etc.): los kernels NVFP4 requieren arquitectura Blackwell y el modelo depende de la imagen `vllm/vllm-openai:qwen4`.
- Despliegue: vLLM con la imagen oficial de Qwen4, en contenedor Docker con `--gpus all --ipc=host` y el directorio del modelo montado en solo lectura.
- Parametros de servicio recomendados: 12 secuencias concurrentes, `--max-num-batched-tokens 8192`, cache KV FP8, prefix caching y chunked prefill activados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GB10Hybrid (este) | 56,8B totales en safetensors, ~3B activos | 262.144 tokens | NVFP4 + FP8 + BF16 hibrida | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible en esta informacion | BF16 original | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es con el modelo base Qwen4-35B-A3B, del que este repositorio es una cuantizacion. No se dispone de datos de benchmarks ni de otros modelos comparables para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La cuantizacion NVFP4/FP8 puede introducir degradacion de calidad respecto al modelo base en BF16; no se han publicado en esta informacion metricas que cuantifiquen esa perdida.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento no elimina este riesgo.
- Dependencia fuerte de hardware y software especificos: requiere GPU Blackwell (GB10), la imagen `vllm/vllm-openai:qwen4` y kernels NVFP4. No es portable a otros backends como llama.cpp u Ollama.
- La tabla n-gram se lee desde disco; si el checkpoint no esta en almacenamiento local o el page cache es insuficiente, el rendimiento puede degradarse notablemente.
- El despliegue recomendado desactiva la vision (`--language-model-only`); el uso multimodal no esta cubierto por la configuracion de referencia.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la imagen de vLLM utilizada.
- El repositorio tiene pocas descargas (110) y un solo "like" en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8-BF16Table-BF16MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Stat sheet del autor: https://chironcourseworks.com/models/qwen4-35b-a3b-hybrid
