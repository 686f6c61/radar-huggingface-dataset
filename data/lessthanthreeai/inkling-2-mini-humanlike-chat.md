# LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat

## Resumen

Inkling-2-Mini-Humanlike-Chat es un ajuste fino (finetune LoRA fusionado) del modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicado por LessThanThreeAI. Se trata de un modelo MoE "looped" de 26.4B parametros totales y 3.4B parametros activos, orientado a conversacion natural con estilo humano, llamada a herramientas (tool calling / function calling) fiable y uso en escenarios de rol y personaje sin necesidad de system prompt. La distribucion de este repositorio es un checkpoint fusionado en cuantizacion NVFP4/MXFP8 de 18.24 GiB, pensado para servir con vLLM sobre GPUs SM90+ (H100, H200, Blackwell), y ademas incluye los adaptadores LoRA independientes en formatos PEFT y vLLM.

El modelo resuelve el problema de obtener respuestas conversacionales naturales y consistentes en tareas de atencion, chat de personaje y agentes con herramientas, manteniendo el razonamiento desactivado por defecto (`reasoning_effort = "none"`) con cero fugas de etiquetas think. Es relevante porque combina un MoE de activacion dispersa (3.4B activos sobre 26.4B totales) con cuantizacion de bajo bit para servirlo en una sola GPU Hopper, y porque el autor ofrece tambien una variante GGUF para GPUs consumer de 16 GB y un endpoint gratuito compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" (familia `inkling2_loop`), multimodal image-text-to-text en el modelo base |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4/MXFP8 fusionado (18.24 GiB), `nvfp4_hybrid_q4` (14.19 GiB) en el endpoint; GGUF disponible en repo separado |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con `hf_quant_config.json` (`quant_method: "inkling2"`); LoRA en PEFT y vLLM; GGUF en repo hermano |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini-Base`, un checkpoint preentrenado de tipo Mixture-of-Experts con arquitectura "looped" (etiqueta `inkling2_loop`), 26.4B parametros totales y 3.4B activos por token. El modelo base es multimodal (image-text-to-text), aunque este finetune se sirve en modo texto con `--limit-mm-per-prompt '{"image": 0}'`. El repositorio fusionado conserva el `hf_quant_config.json` del base con `quant_method: "inkling2"`, requisito tanto de vLLM como de llama.cpp, y anade los ficheros de chat (`chat_template.jinja`, `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`) tomados de `Inkling-2-Mini` para renderizar mensajes OpenAI y llamadas nativas a herramientas.

El ajuste fino se realizo mediante LoRA sobre el base, y se distribuye tanto fusionado en el checkpoint NVFP4/MXFP8 como en adaptadores LoRA independientes (PEFT y vLLM). El modelo esta disenado para servir con el razonamiento desactivado (`reasoning_effort = "none"`), con cero fugas de etiquetas think en las comprobaciones de capacidad y voz del autor. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional con estilo humano ("humanlike"), orientado a chat natural sin system prompt.
- Tool calling y function calling nativo, con renderizado limpio de mensajes OpenAI y llamadas a herramientas.
- Soporte para agentes y razonamiento multi-paso mediante llamadas a herramientas encadenadas.
- Modo de razonamiento desactivable: el endpoint sirve respuestas directas con `reasoning_effort = "none"` y rechaza `enable_thinking: true` con HTTP 400.
- Capacidades multilingues limitadas a ingles y ruso.
- Orientacion a roleplay y personajes (etiquetas `roleplay`, `character`).
- Capacidad multimodal image-text-to-text heredada del base (no habilitada en el ejemplo de servicio vLLM).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tono natural y sin system prompt, adecuado para chatbots de soporte donde se busca una voz humana y no robotica.
- Agentes con herramientas en produccion: su soporte nativo de tool calling y function calling permite integrarlo en pipelines que consultan APIs, bases de datos o servicios externos con llamadas deterministas (`temperature = 0.0`).
- Asistentes de personaje y roleplay: las etiquetas `roleplay` y `character` y el estilo "humanlike" lo hacen adecuado para aplicaciones de entretenimiento conversacional y compania virtual.
- Automatizacion de tareas con razonamiento desactivado: al servir con `reasoning_effort = "none"` y cero fugas de etiquetas think, es util en flujos donde se requiere baja latencia y respuestas directas sin trazas de razonamiento.
- Chat multilingue ingles-ruso: para productos que atienden a usuarios en ambos idiomas con un unico modelo.
- Despliegue en GPU Hopper con vLLM: con 18.24 GiB de pesos y 14.8 ms de TTFT medido en H200, es adecuado para servicios de baja latencia en una sola GPU.
- Experimentacion con LoRA: los adaptadores PEFT y vLLM incluidos permiten aplicar el ajuste sobre el base o crear finetunes personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de servicio medidas en `1x NVIDIA H200 SXM` (batch-1, checkpoint fusionado plano): 18.24 GiB de pesos, 28.2 s de carga del motor, 14.8 ms de TTFT mediana y 154.2 tok/s de decodificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 18.24 GiB de pesos en el checkpoint NVFP4/MXFP8 fusionado; el endpoint usa `nvfp4_hybrid_q4` con 14.19 GiB. vLLM requiere mas de 17 GiB solo para pesos.
- GPU recomendadas: NVIDIA H100, H200 y Blackwell (compute capability SM90+), unica familia soportada por la cuantizacion `inkling2` de vLLM.
- GPUs consumer: no cabe en el formato vLLM `inkling2` en GPUs Ada/Ampere (SM86/SM89); para RTX 4060 Ti 16 GB, RTX 4080, RTX 5080 o RTX A4000 se debe usar la variante GGUF con llama.cpp (repo `Inkling-2-Mini-Humanlike-Chat-GGUF`).
- Opciones de despliegue: vLLM (SM90+), llama.cpp con GGUF, y endpoint gratuito compatible con OpenAI en `https://api.lessthanthreeai.com/v1` (escala a cero cuando esta inactivo; timeout recomendado de 300 s o mas).
- Latencia y throughput: 14.8 ms de TTFT mediana y 154.2 tok/s de decodificacion en H200 SXM, batch-1, checkpoint fusionado plano.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~26B totales / ~3.4B activos con tool calling y estilo conversacional). Como referencia interna, el propio autor ofrece la variante GGUF del mismo modelo para GPUs consumer de 16 GB y el endpoint gratuito con cuantizacion `nvfp4_hybrid_q4`.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y ruso; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantizacion `inkling2` de vLLM exige SM90+ (Hopper o Blackwell); en GPUs Ada/Ampere es necesario recurrir a GGUF con llama.cpp.
- El endpoint gratuito escala a cero cuando esta inactivo, por lo que la primera peticion tras un periodo de inactividad puede tardar mientras arranca la GPU; se recomienda timeout de 300 s o superior.
- El endpoint rechaza `enable_thinking: true` con HTTP 400; el modelo esta pensado para servicio con razonamiento desactivado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay benchmarks publicados que respalden el rendimiento en tareas de razonamiento o codigo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los ficheros de chat provienen de `thinkingmachines/Inkling-2-Mini-Base`; conviene verificar las condiciones del base antes de produccion.
- El ejemplo de servicio vLLM desactiva la entrada de imagenes (`--limit-mm-per-prompt '{"image": 0}'`), por lo que la capacidad multimodal del base no esta habilitada en este finetune.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Variante GGUF (16 GB): https://huggingface.co/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat-GGUF
- Demo en Hugging Face Space: https://huggingface.co/spaces/LessThanThreeAI/Inkling-2-Mini-Humanlike-Chat
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Endpoint gratuito compatible con OpenAI: https://api.lessthanthreeai.com/v1
- Discord del autor: https://discord.gg/jWbqEqsgAf
