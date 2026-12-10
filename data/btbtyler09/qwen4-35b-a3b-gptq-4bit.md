# btbtyler09/Qwen4-35B-A3B-GPTQ-4bit

## Resumen

Qwen4-35B-A3B-GPTQ-4bit es una cuantizacion GPTQ de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La ficha corresponde al artefacto publicado por el usuario btbtyler09, que aplica compresion GPTQ sobre el modelo base para reducir su huella de memoria manteniendo el modulo de vision, el modulo MTP y las capas de atencion lineal en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura Qwen4, disenado para tareas de imagen-a-texto (image-text-to-text) y generacion de lenguaje. El nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque los pesos reales del checkpoint cuantizado suman 56.823.261.843 parametros totales segun los safetensors publicados.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de servir un modelo MoE multimodal de gran tamano en hardware AMD MI100 (gfx908) mediante un fork de vLLM; por otro, documenta una receta concreta de cuantizacion (GPTQ, group size 32, simetrica, con compensacion de error FOEM) que mantiene en BF16 los componentes sensibles a la precision (encoder de vision, MTP, atencion lineal y tabla de embeddings n-gram). El repositorio ocupa 73,5 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4), con capas de atencion lineal y completa, encoder de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (checkpoint cuantizado, segun safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 65.536 tokens (segun `--max-model-len 65536` de la receta de despliegue) |
| Tipos de cuantizacion | GPTQ 4-bit, group size 32, simetrica, con compensacion de error FOEM; vision encoder, MTP, atencion lineal, proyecciones de atencion completa y tabla de embeddings n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con atencion hibrida: combina capas de atencion lineal con capas de atencion completa, e incorpora un encoder de vision para el procesamiento de imagenes y un modulo MTP (multi-token prediction) para decodificacion especulativa. La model card del artefacto cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion tecnica principal de esta publicacion es la receta de cuantizacion: se aplica GPTQ 4-bit con group size 32 y simetria, usando GPTQModel v7.15.0, y se mantienen en BF16 los modulos criticos para la precision (encoder de vision, MTP, capas de atencion lineal, proyecciones de atencion completa y tabla de embeddings n-gram). Ademas, la model card documenta una receta de despliegue especifica para AMD MI100 con un fork de vLLM (imagen `vllm-rocm-gfx908`), incluyendo el uso obligatorio del backend `TRITON_ATTN` (la eleccion automatica es aproximadamente 10 veces mas lenta en ese hardware) y la configuracion de decode graphs sin compilacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de vision: el encoder de vision se mantiene en BF16, preservando la calidad de las representaciones visuales.
- Tool calling / function calling: la receta de despliegue habilita `--enable-auto-tool-choice` con parser `qwen4`.
- Razonamiento multi-paso: el parser de razonamiento `qwen4` permite separar tokens de razonamiento de la respuesta final (etiquetas think).
- Decodificacion especulativa mediante modulo MTP actualizado a la release de Qwen del 07-12-2026.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Contexto largo: hasta 65.536 tokens segun la configuracion de servicio documentada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens e interpretar capturas de pantalla o imagenes enviadas por el usuario, lo que resulta adecuado para soporte tecnico con evidencia visual.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando el encoder de vision con generacion de texto estructurado.
- Asistentes de codigo con herramientas: el soporte de tool calling y el parser `qwen4` permiten integrar el modelo en pipelines de CI/CD para revision de codigo, generacion de parches y consulta de APIs externas.
- Agentes multi-paso: el modo de razonamiento y la decodificacion especulativa via MTP facilitan tareas de planificacion y ejecucion encadenada con latencia reducida.
- Despliegue en infraestructura AMD: la receta documentada para 4x MI100 (gfx908) con vLLM permite servir el modelo en clusters ROCm sin GPUs NVIDIA, un escenario relevante para entornos con hardware AMD existente.
- Procesamiento por lotes de contenido visual: clasificacion y descripcion de imagenes a gran escala usando el servidor vLLM con `--max-num-batched-tokens 8192` para prefill eficiente.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de GPTQ 4-bit con modulos selectivos en BF16 sobre un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 73,5 GB; con `--gpu-memory-utilization 0.90` y tensor parallelism 4, el peso se reparte entre 4 GPUs. La model card no indica la VRAM por GPU, pero la tabla de embeddings n-gram permanece en memoria host fijada (unos 9,5 GiB por GPU).
- RAM host: se recomienda planificar unos 100 GB de RAM para un servidor de 4 GPUs.
- GPUs documentadas: 4x AMD MI100 (gfx908) con ROCm. No se documenta soporte para NVIDIA A100, H100 o RTX 4090 en la informacion proporcionada.
- GPU de consumo: no disponible; el tamano del checkpoint (73,5 GB) y la receta de 4 GPUs sugieren que no cabe en una unica GPU de consumo.
- Opciones de despliegue: vLLM mediante el fork `docker.io/btbtyler09/vllm-rocm-gfx908:v0.35.0rc0.dev-qwen4-r6-serve` (digest `sha256:532b5a62...`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que el backend automatico de atencion es aproximadamente 10 veces mas lento que `TRITON_ATTN` en MI100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-4bit (este) | 56,8B totales (checkpoint) | 65.536 | Apache 2.0 | Hugging Face, 51 descargas | Cuantizado GPTQ 4-bit, receta para AMD MI100 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face | Modelo original sin cuantizar; referencia de calidad |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion GPTQ 4-bit puede degradar la calidad respecto al modelo base en tareas de precision, aunque se preservan en BF16 los modulos criticos.
- No se han publicado evaluaciones comparativas entre este checkpoint y el modelo base; el impacto real de la cuantizacion es desconocido.
- La receta de despliegue esta validada unicamente para AMD MI100 (gfx908) con un fork no oficial de vLLM; el soporte en otras plataformas no esta documentado.
- El backend de atencion automatico es aproximadamente 10 veces mas lento en MI100; es obligatorio usar `TRITON_ATTN`.
- El consumo de RAM host es elevado (unos 100 GB para 4 GPUs) debido a la tabla de embeddings n-gram en memoria fijada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se recomienda evaluar en el dominio de despliegue.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base de Qwen.
- El autor califica la imagen Docker como "work in progress", lo que implica riesgo de inestabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/Qwen4-35B-A3B-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GPTQModel (herramienta de cuantizacion): https://github.com/modelcloud/gptqmodel
- Perfil del autor: https://huggingface.co/btbtyler09
