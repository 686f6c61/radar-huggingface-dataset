# JamieBradfield/qwen3.8-9b-hermes-fc-balanced-GGUF

## Resumen

Qwen3.8-9B Hermes FC Balanced (GGUF, ROCmFPX) es una cuantización GGUF del fine-tune equilibrado v26 desarrollado por JamieBradfield sobre una base de la familia Qwen3.8. El modelo está orientado específicamente a *function calling* y uso de herramientas, y se distribuye en formato Q4_0 con kernels ROCmFP4 "fast" pensados para GPUs AMD RDNA3 (serie RX 7000). El repositorio pesa 4,9 GB y el modelo base cuenta con 9.195.119.616 parámetros, lo que lo sitúa en la franja de 9B.

La relevancia de esta ficha es doble: por un lado, es un ejemplo de fine-tune comunitario especializado en *tool use*; por otro, introduce un formato de cuantización poco habitual (ROCmFP4) que solo es eficiente en el stack ROCm + llama.cpp modificado (`llama-rocmfpx`). El autor publica el merge BF16 en el repositorio padre, de modo que quien necesite portabilidad debe reconvertir desde allí.

La información disponible es limitada: la model card del repositorio GGUF remite al repositorio padre para la receta de entrenamiento, la tabla de evaluación y los detalles del merge. No se publican en esta ficha resultados de benchmarks ni datos de composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); incluye cabeza MTP de 15 claves preservada en el merge |
| Parametros totales | 9.195.119.616 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 245.760 tokens (valor de `--ctx-size` usado en el ejemplo de servicio del autor) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_FAST (único fichero publicado); el repo padre ofrece BF16 para reconvertir |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen3.8-9b-hf-fc-v26-Q4_0_ROCMFP4_FAST.gguf`); safetensors/BF16 en el repo padre |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.8 con aproximadamente 9,2 mil millones de parámetros. El merge BF16 del repositorio padre conserva una cabeza MTP (*multi-token prediction*) de 15 claves, y la cuantización GGUF la mantiene. El pipeline de cuantización documentado por el autor parte del merge BF16: conversión a GGUF BF16 con `convert_hf_to_gguf.py` y posterior cuantización a `Q4_0_ROCMFP4_FAST` con `llama-quantize` del fork `llama-rocmfpx`, en un entorno ROCm 7.1. Al partir de BF16 no se requiere `--allow-requantize`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card indica que la receta de entrenamiento y la tabla de evaluación están en el repositorio padre, pero esos datos no forman parte de la información proporcionada. El fine-tune se etiqueta como "balanced v26" y está especializado en *function calling* y *tool use*, lo que sugiere un ajuste supervisado orientado a formatos de llamada a herramientas, aunque el detalle no está disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- *Function calling* y *tool use*: es la capacidad central del fine-tune, según las etiquetas y el nombre del modelo.
- Integración con endpoints compatibles (`endpoints_compatible` en las etiquetas del repositorio).
- Razonamiento multi-turno apoyado en la ventana de contexto de 245.760 tokens configurada en el ejemplo de servicio.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Visión, audio y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes de llamada a herramientas: el fine-tune está entrenado para emitir llamadas estructuradas a funciones, por lo que encaja en orquestadores que necesiten seleccionar herramientas y rellenar argumentos de forma fiable.
- Asistentes de atención al cliente con historial largo: la ventana de 245.760 tokens permite arrastrar conversaciones multi-turno y documentación de soporte sin truncar.
- Automatización de flujos internos sobre APIs: el modelo puede actuar como planificador que decide qué endpoint invocar y con qué parámetros en pipelines de integración.
- Extracción de datos estructurados: uso como motor de *parsing* de documentos hacia JSON mediante llamadas a funciones tipadas.
- Inferencia local en GPUs AMD RDNA3: el cuantizado ROCmFP4 está pensado para desplegarse en RX 7000 con llama.cpp sobre ROCm, lo que permite ejecución en estaciones de trabajo con hardware AMD.
- Prototipado de agentes en investigación: al ser Apache 2.0 y de 9B, sirve para experimentar con bucles de razonamiento y herramientas sin coste de licencia.
- Servicio conversacional de propósito general en inglés: generación de texto y resúmenes con contexto largo en despliegues autoalojados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio GGUF remite a la tabla de evaluación del repositorio padre, que no forma parte de los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 4,9 GB, por lo que el fichero Q4_0_ROCMFP4_FAST ocupa del orden de 5 GB en memoria; a ello hay que sumar la caché KV, que con 245.760 tokens de contexto y `-ctk q8_0 -ctv turbo3` puede crecer de forma considerable.
- GPU objetivo: AMD RDNA3 (serie RX 7000), según indica el autor; los kernels ROCmFP4 "fast" están compilados para ese stack.
- GPU recomendadas: no disponible de forma explícita; por tamaño, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM si se reduce el contexto, pero el formato ROCmFP4 solo aporta ventaja en AMD con ROCm.
- Cabe en GPU de consumo: sí por tamaño de pesos; la compatibilidad efectiva depende del soporte del kernel ROCmFP4 en el hardware concreto.
- Opciones de despliegue: `llama-rocmfpx` (fork de llama.cpp) sobre ROCm 7.1; para uso portable, reconvertir desde el BF16 del repositorio padre a GGUF estándar y usar llama.cpp, Ollama o vLLM según el formato elegido.
- Parámetros de servicio de referencia del autor: `--ctx-size 245760 --n-gpu-layers 99 --flash-attn on -ctk q8_0 -ctv turbo3`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-9B Hermes FC Balanced (este) | ~9,2B | 245.760 (config. de servicio) | Function calling / tool use | Apache 2.0 | GGUF Q4_0 ROCmFP4 |
| Modelo base Qwen3.8-9B | ~9,2B | no disponible | Propósito general | no disponible | safetensors |
| Fine-tunes Hermes de la familia Qwen (otras versiones) | ~9B | no disponible | Tool use / instrucciones | no disponible | GGUF, safetensors |

No se dispone de datos de rendimiento comparado ni de especificaciones verificadas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está documentado y previsiblemente será inferior.
- Formato no portable: el cuantizado ROCmFP4 depende de `llama-rocmfpx` y de ROCm 7.1; en CUDA, Metal o CPU no funcionará con llama.cpp estándar. Para otros entornos hay que reconvertir desde el BF16 del repositorio padre.
- Contexto efectivo: aunque se sirve con 245.760 tokens, la calidad más allá de la ventana nativa de entrenamiento del modelo base no está documentada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasa de alucinación; en *function calling* esto puede traducirse en llamadas con argumentos inventados.
- Sesgos: no disponible; no se documenta ninguna evaluación de sesgos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia y condiciones del modelo base Qwen3.8 en el repositorio padre antes de desplegar en producción.
- Madurez: 182 descargas y 1 *like* en el momento de la consulta; es un artefacto comunitario con poca validación externa.
- Cabeza MTP: el merge preserva una cabeza de 15 claves, pero no se documenta si el runtime la aprovecha para decodificación especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-fc-balanced-GGUF
- Repositorio padre (BF16, receta y evaluación): https://huggingface.co/JamieBradfield/qwen3.8-9b-hermes-fc-balanced
- Apoyo al autor: https://ko-fi.com/jamesonbradfield
