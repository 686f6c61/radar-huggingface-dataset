# ExemplumLab/granite-4.1-3b-structured-lora-v1

## Resumen

`ExemplumLab/granite-4.1-3b-structured-lora-v1` es un adaptador LoRA de PEFT publicado por ExemplumLab sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. Se trata de un ajuste supervisado con LoRA (metodo `sft_lora`) orientado a una tarea acotada: la extraccion estructurada de informacion a partir de texto. No es un modelo completo, sino un conjunto de pesos de adaptador que deben cargarse sobre el modelo base fijado.

El release es de tipo "adapter-only": no incluye pesos fusionados, ficheros GGUF ni paquetes MLX. Se distribuye con licencia Apache 2.0 y en precision bf16, con un tamano de repositorio de aproximadamente 0,1 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 3.000 millones de parametros.

Su relevancia es practica para equipos que necesitan convertir texto no estructurado en salidas con esquema fijo (JSON, campos tabulares) sin desplegar un modelo de mayor tamano. El autor documenta mediciones de memoria en vLLM 0.10.2 bf16 con contexto de 4096 tokens sobre una RTX 4500 Ada: 8,17 GiB de huella no-KV (6,44 de pesos, 0,93 de activacion pico, 0,02 no-torch y 0,78 de CUDA graph), y recomienda 10 GB para dejar margen a la cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.1 3B) con adaptador LoRA PEFT |
| Parametros totales | 3,0 B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion medida por el autor; contexto maximo del base no disponible |
| Tipos de cuantizacion | bf16 en el adaptador; cuantizaciones del base no disponibles en este release |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `ibm-granite/granite-4.1-3b`, un transformer decoder-only de 3.000 millones de parametros. El metodo de ajuste declarado es `sft_lora`, es decir, ajuste supervisado con LoRA de rango bajo sobre el modelo base congelado. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

El release incluye artefactos de trazabilidad: `manifest.json` con metadatos y checksums SHA-256, `SHA256SUMS` para verificacion de integridad, y un directorio `eval/` con evidencias de evaluacion (`dev-structured-extraction-2027-01.json`, `summary.json`, `training-metrics.json`). El autor advierte explicitamente que las puntuaciones de tarea son mediciones deterministas sobre un paquete de desarrollo y no deben interpretarse como afirmaciones de capacidad general.

## Capacidades

- Extraccion estructurada de informacion: tarea principal para la que fue ajustado el adaptador.
- Generacion de texto en el dominio del modelo base Granite 4.1 3B.
- Carga mediante PEFT sobre el modelo base fijado, con `PeftModel.from_pretrained`.
- Plantilla de chat incluida en el adaptador (`adapter/chat_template.jinja`), lo que permite usar la interfaz conversacional del base.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no documentado en la informacion disponible para este adaptador.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas y albaranes: el adaptador convierte texto OCR o correo en JSON con esquema fijo (fecha, emisor, base imponible, IVA, total), aprovechando el ajuste especifico en extraccion estructurada y el contexto de 4096 tokens para documentos de longitud media.
- Normalizacion de formularios y encuestas: a partir de respuestas en texto libre se generan registros tabulares consistentes para ingesta en bases de datos, reduciendo el trabajo de post-procesado con expresiones regulares.
- Enriquecimiento de tickets de soporte: extraccion de categoria, producto, version, sintoma y urgencia desde descripciones de usuario, para alimentar sistemas de triaje y enrutado automatico.
- Procesamiento de curriculos y candidaturas: conversion de CV en texto a un esquema de habilidades, experiencia y formacion, con el modelo ejecutandose en una GPU de gama media (10 GB recomendados).
- Extraccion de entidades en contratos y documentacion legal: identificacion de partes, fechas, clausulas y obligaciones para revision asistida por humanos, con verificacion de checksums del release antes del despliegue.
- Generacion de registros para pipelines de datos: integracion del adaptador en un servicio vLLM con contexto de 4096 tokens para transformar lotes de texto no estructurado en filas JSON validadas por esquema.
- Prototipado rapido en equipos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 3 B, permite iterar sobre la tarea de extraccion sin reentrenar ni redistribuir el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se adjuntaron registros de evaluacion de plataforma en el momento de la compilacion y remite a los ficheros de `eval/` y `manifest.json` como evidencia del release. Las mediciones de memoria documentadas son: 8,17 GiB de huella no-KV en vLLM 0.10.2 bf16 a 4096 tokens sobre RTX 4500 Ada (6,44 GiB de pesos, 0,93 GiB de activacion pico, 0,02 GiB no-torch, 0,78 GiB de CUDA graph), con 10 GB recomendados para margen de cache KV.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,17 GiB no-KV medidos en bf16 con vLLM a 4096 tokens; 10 GB recomendados por el autor para dejar margen a la cache KV.
- GPU recomendadas: RTX 4500 Ada es la configuracion medida por el autor. Cualquier GPU con 10 GB o mas de VRAM deberia ser suficiente en bf16; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 10 GB o mas de VRAM (por ejemplo, RTX 4080, RTX 4090, RTX 3090) en bf16. No hay datos para cuantizaciones de 8 o 4 bits de este adaptador.
- Opciones de despliegue: vLLM 0.10.2 (medido por el autor), PEFT + Transformers para carga directa del adaptador. No se incluyen GGUF ni MLX en este release, por lo que llama.cpp, Ollama y LM Studio no son aplicables sin fusionar y convertir previamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExemplumLab/granite-4.1-3b-structured-lora-v1 | 3,0 B (base) + LoRA | 4096 (medido) | Adaptador LoRA de extraccion estructurada | Apache 2.0 | Hugging Face, solo adaptador |
| ibm-granite/granite-4.1-3b | 3,0 B | No disponible | Modelo base completo | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de extraccion estructurada sobre otros bases de 3 B | No disponible | No disponible | Adaptador LoRA | Variable | No disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base `ibm-granite/granite-4.1-3b` y respetar su licencia Apache 2.0.
- El ajuste esta acotado a la tarea de extraccion estructurada; el autor advierte que las puntuaciones de tarea no son afirmaciones de capacidad general y el rendimiento fuera de dominio puede degradarse.
- No se incluyen pesos fusionados, GGUF ni MLX, lo que limita el despliegue a entornos con PEFT o vLLM y complica el uso en herramientas de inferencia local basadas en GGUF.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador.
- No se han publicado benchmarks publicos; la unica evidencia son los ficheros de `eval/` incluidos en el release, que el autor describe como mediciones deterministas de un paquete de desarrollo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.
- Se recomienda verificar la integridad del release con `sha256sum -c SHA256SUMS` antes de usarlo en produccion.
- El contexto medido de 4096 tokens limita el procesamiento de documentos largos; para entradas mayores habria que trocear o confirmar el contexto maximo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ExemplumLab/granite-4.1-3b-structured-lora-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio PEFT (carga del adaptador): https://github.com/huggingface/peft
- Repositorio vLLM (despliegue medido por el autor): https://github.com/vllm-project/vllm
