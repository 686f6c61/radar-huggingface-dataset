# btbtyler09/Qwen4-35B-A3B-GPTQ-4bit

## Resumen

Qwen4-35B-A3B-GPTQ-4bit es una cuantización GPTQ de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantización la ha realizado el usuario btbtyler09 y está pensada especificamente para ejecutar el modelo en hardware AMD MI100 (arquitectura gfx908) mediante un fork de vLLM para ROCm. El modelo base es un Mixture of Experts (MoE) con capacidades de vision y texto (pipeline image-text-to-text), orientado a tareas multimodales, razonamiento y tool calling.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE multimodal de gran tamano en GPUs AMD de generacion anterior (MI100, sin soporte nativo de FP8/BF16 optimizado), a costa de una cuantizacion agresiva de pesos y de mantener ciertos modulos en BF16. El repo ocupa 67,9 GB y el checkpoint safetensors declara 56.823.261.843 parametros totales, coherente con un MoE de 35B activos y un total superior por la suma de expertos.

Cabe advertir que el modelo base Qwen4-35B-A3B no esta publicado oficialmente en el momento de redactar esta ficha y que el autor no proporciona model card detallada del modelo base, benchmarks ni informacion sobre el dataset de entrenamiento. La informacion disponible se limita a los metadatos de Hugging Face y a la model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal y atencion completa, modulo MTP y encoder de vision |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 65.536 tokens (configurado como maximo en el ejemplo de vLLM) |
| Tipos de cuantizacion | GPTQ 4-bit, group size 32, simetrica, con compensacion de error FOEM; vision encoder, MTP, capas de atencion lineal, proyecciones de atencion completa y tabla de embeddings n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts multimodal con encoder de vision, modulo MTP (multi-token prediction) y una combinacion de capas de atencion lineal y atencion completa. Esta cuantizacion mantiene en BF16 el encoder de vision, el modulo MTP, las capas de atencion lineal, las proyecciones de atencion completa y la tabla de embeddings n-gram; solo se cuantizan a 4 bits los pesos de los expertos y del resto del cuerpo del modelo mediante GPTQ (GPTQModel v7.15.0). La tabla de embeddings n-gram se mantiene en memoria de host fijada (pinned host memory), aproximadamente 9,5 GiB por GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la innovacion tecnica del modulo MTP ni el mecanismo exacto de atencion lineal mas alla de su existencia.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada image-text-to-text).
- Procesamiento de imagenes y texto combinados gracias al encoder de vision.
- Tool calling / function calling: el ejemplo de despliegue habilita `--enable-auto-tool-choice` con parser `qwen4`.
- Razonamiento multi-paso: el ejemplo habilita `--reasoning-parser qwen4`, lo que sugiere soporte de modo de razonamiento con etiquetas think.
- Prediccion multi-token (MTP) para decodificacion especulativa interna.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de agente: no confirmadas explicitamente, aunque el soporte de tool calling y razonamiento lo hace plausible.

## Casos de uso

- Servicio de inferencia multimodal en infraestructura AMD MI100: el modelo esta disenado para ejecutarse en 4 GPUs MI100 con el fork de vLLM ROCm del autor, lo que permite reutilizar hardware AMD de generacion anterior para tareas de vision-lenguaje.
- Asistente de documentacion tecnica con imagenes: el modelo puede recibir capturas de pantalla, diagramas o figuras y generar explicaciones textuales, aprovechando el encoder de vision y la ventana de 65.536 tokens.
- Automatizacion de soporte con tool calling: integrado en vLLM con `--enable-auto-tool-choice`, puede invocar APIs externas para consultar estado de pedidos, tickets o bases de conocimiento.
- Analisis de imagenes medicas o industriales en entornos con hardware AMD: al ejecutarse en MI100, encaja en clusters ROCm existentes sin necesidad de GPUs NVIDIA.
- Generacion de codigo asistida por capturas de pantalla: el modelo puede interpretar interfaces o errores mostrados en imagenes y proponer correcciones, combinando vision y generacion de texto.
- Razonamiento multi-paso con modo thinking: util para tareas de analisis que requieren cadenas de razonamiento largas, con el parser de razonamiento habilitado en vLLM.
- Procesamiento por lotes de documentos escaneados: con contexto de 65.536 tokens y prefill batch de 8192 tokens, adecuado para pipelines de digitalizacion y extraccion de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 67,9 GB y el ejemplo usa `--gpu-memory-utilization 0.90` en 4 GPUs, lo que sugiere que el modelo cuantizado necesita del orden de 60-70 GB repartidos entre las 4 GPUs, mas KV cache.
- GPU recomendadas: 4x AMD MI100 (gfx908) segun el autor; no se documenta soporte para NVIDIA.
- Consumer GPU: no cabe en GPUs de consumo habituales (RTX 4090, 24 GB) dado el tamano del repo y la necesidad de 4 GPUs.
- Opciones de despliegue: vLLM fork `docker.io/btbtyler09/vllm-rocm-gfx908:v0.35.0rc0.dev-qwen4-r6-serve` (digest `sha256:532b5a62a25281b064a4283b06aa14dc23c8fac0b52c2847223bca713b701537`), con `--tensor-parallel-size 4`, `--attention-backend TRITON_ATTN` y `--compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY"}'`.
- RAM de host: aproximadamente 100 GB para un servidor de 4 GPUs, por la tabla de embeddings n-gram en memoria fijada (~9,5 GiB por GPU).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de especificaciones verificables de alternativas comparables en la informacion proporcionada, y el modelo base Qwen4-35B-A3B no esta publicado oficialmente en el momento de redactar esta ficha.

## Limitaciones y advertencias

- El modelo base Qwen4-35B-A3B no esta publicado oficialmente; la cuantizacion depende de un checkpoint no verificable publicamente.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a modelos generativos, agravado por la falta de benchmarks publicados.
- La cuantizacion GPTQ 4-bit puede degradar la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento y vision; no se aportan metricas de degradacion.
- El despliegue esta limitado a un fork no oficial de vLLM para AMD MI100; no se garantiza compatibilidad con vLLM upstream ni con NVIDIA.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del autor del repositorio.
- La atencion automatica en MI100 es aproximadamente 10x mas lenta que `TRITON_ATTN`, segun el autor.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se aportan garantias adicionales.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/btbtyler09/Qwen4-35B-A3B-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GPTQModel: https://github.com/modelcloud/gptqmodel
- Perfil del autor: https://huggingface.co/btbtyler09
- Imagen Docker vLLM ROCm: docker.io/btbtyler09/vllm-rocm-gfx908:v0.35.0rc0.dev-qwen4-r6-serve (digest sha256:532b5a62a25281b064a4283b06aa14dc23c8fac0b52c2847223bca713b701537)
