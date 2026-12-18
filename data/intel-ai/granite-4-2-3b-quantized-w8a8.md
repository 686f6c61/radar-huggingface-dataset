# intel-ai/granite-4.2-3b-quantized.w8a8

## Resumen

`intel-ai/granite-4.2-3b-quantized.w8a8` es la version cuantizada a INT8 (pesos y activaciones, W8A8) del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por Intel. La cuantizacion se ha generado con `vllm-project/llm-compressor` y se almacena en formato `compressed-tensors`, con pesos INT8 simetricos por canal (GPTQ) y activaciones INT8 simetricas dinamicas por token; la capa `lm_head` se mantiene en BF16.

El modelo base tiene 3.659.737.600 parametros y esta orientado a generacion de texto conversacional. La version cuantizada reduce el peso del repositorio a 4,2 GB y esta pensada para servir con vLLM sobre CPU Intel Xeon y GPU, donde vLLM detecta automaticamente el formato `compressed-tensors`. Es relevante porque permite desplegar un modelo de 3,6B en entornos con memoria limitada manteniendo, segun la evaluacion del autor, una recuperacion media del 101,9 % respecto al modelo original en BF16.

La arquitectura concreta, los datos de entrenamiento y la longitud de contexto del modelo base no se detallan en la informacion disponible; el ejemplo de servicio de la model card utiliza `--max-model-len 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `ibm-granite/granite-4.2-3b`) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de vLLM usa `--max-model-len 4096` |
| Tipos de cuantizacion | INT8 W8A8: pesos INT8 simetricos por canal (GPTQ), activaciones INT8 simetricas dinamicas por token; `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` (libreria: vllm) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, etc.) ni sobre su entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion aplicado por Intel: primero SmoothQuant con fuerza de suavizado 0,8 y mapeos entre proyecciones (`q_proj`/`k_proj`/`v_proj` con `input_layernorm`, `gate_proj`/`up_proj` con `post_attention_layernorm`, y `down_proj` con `up_proj`), seguido de GPTQ W8A8 con `dampening_frac=0.1` y observador de pesos MSE.

La calibracion se realizo con 1.024 muestras de `HuggingFaceH4/ultrachat_200k` (split `train_sft`, semilla de mezcla 42), con plantilla de chat y modo thinking desactivado, a longitud maxima de secuencia 8192. Se utilizaron `llmcompressor==0.14.0` y `compressed-tensors==0.19.0`. La receta completa esta en `recipe.yaml` del repositorio. No se aplicaron otros cambios sobre el modelo base: tokenizer, plantilla de chat y configuracion de generacion son los de IBM.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento aritmetico y matematico basico, evidenciado por el benchmark GSM8K.
- Generacion de codigo, evaluada con HumanEval.
- Seguimiento de instrucciones, evaluado con IFEval.
- Modo thinking configurable: Granite 4.2 lo activa por defecto y puede desactivarse mediante `chat_template_kwargs: {"enable_thinking": False}`.
- Decodificacion especulativa: compatible con el drafter `intel-ai/granite-4.2-3b-speculator.dflash` para acelerar la decodificacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es exclusivamente de texto.

## Casos de uso

- Servicio de chat conversacional en CPU Intel Xeon: vLLM detecta automaticamente `compressed-tensors` en Xeon y sirve el modelo con API compatible con OpenAI, lo que permite desplegar un asistente conversacional sin GPU dedicada.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno mediante la API de chat de vLLM con una ventana configurada de 4096 tokens; conviene desactivar el modo thinking para respuestas mas rapidas y directas.
- Asistente de codigo en entornos con memoria limitada: con HumanEval pass@1 de 0,1890 en la version cuantizada (frente a 0,1829 del modelo base), es adecuado para autocompletado y explicacion de fragmentos de codigo en herramientas internas donde no cabe un modelo mayor.
- Razonamiento matematico de apoyo: con GSM8K exact match de 0,7066 a 5-shot, puede emplearse para resolver problemas aritmeticos de varios pasos en tutores o validadores de ejercicios.
- Generacion con instrucciones estrictas: el resultado de IFEval (0,7449 en precision estricta a nivel de prompt) lo hace util para tareas de formateo, extraccion estructurada y transformacion de texto sujetas a restricciones explicitas.
- Inferencia de baja latencia con decodificacion especulativa: emparejado con el drafter `granite-4.2-3b-speculator.dflash`, puede acelerar la generacion en despliegues vLLM donde la latencia de decodificacion sea critica.
- Prototipado y evaluacion en portatil o estacion de trabajo: el repositorio ocupa 4,2 GB, lo que facilita pruebas locales con vLLM antes de escalar a produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (backend vLLM, comparados con el modelo base en BF16):

| Benchmark | n-shot | Backend | intel-ai/granite-4.2-3b-quantized.w8a8 | ibm-granite/granite-4.2-3b | Recuperacion |
|---|---|---|---|---|---|
| gsm8k (exact_match, strict) | 5 | vllm | 0,7066 | 0,6876 | 102,8 % |
| truthfulqa_mc2 (acc) | 0 | vllm | 0,5325 | 0,5392 | 98,8 % |
| humaneval (pass@1) | 0 | vllm | 0,1890 | 0,1829 | 103,3 % |
| ifeval (prompt-level strict acc) | 0 | vllm | 0,7449 | 0,7264 | 102,5 % |
| **Media** | | | 0,5433 | 0,5340 | **101,9 %** |

La evaluacion se ejecuto con `lm_eval` sobre vLLM con `dtype=auto` y `max_model_len=4096`; IFEval se evaluo con `enable_thinking=False` y plantilla de chat aplicada. No hay datos de benchmarks frente a otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,2 GB en disco; con pesos INT8 de 3,66B parametros, la carga de pesos ronda los 3,7 GB mas overhead de activaciones y cache KV. No se publica una cifra exacta de VRAM.
- GPU recomendadas: no se especifican en la model card; el modelo esta optimizado para vLLM en CPU Intel Xeon y GPU, y se menciona explicitamente el soporte de Intel Xeon.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el tamano de pesos (~4 GB) sugiere que podria caber en GPU con 8 GB o mas, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: vLLM (`vllm serve intel-ai/granite-4.2-3b-quantized.w8a8 --max-model-len 4096`), con API compatible con OpenAI. No se mencionan llama.cpp, Ollama ni TGI; el formato `compressed-tensors` esta orientado a vLLM.
- Latencia y throughput: no disponibles. Se recomienda el drafter `intel-ai/granite-4.2-3b-speculator.dflash` para acelerar la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/granite-4.2-3b-quantized.w8a8 | 3,66B (INT8 W8A8) | no disponible (ejemplo con 4096) | Media 0,5433 en 4 benchmarks | Apache-2.0 | Hugging Face, formato compressed-tensors |
| ibm-granite/granite-4.2-3b | 3,66B (BF16) | no disponible | Media 0,5340 en los mismos benchmarks | Apache-2.0 | Hugging Face |
| Otros modelos de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base: la version W8A8 iguala o supera ligeramente la media del modelo en BF16 (101,9 % de recuperacion) con un repositorio de 4,2 GB. No se proporcionan datos de otros modelos comparables.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente fiable de informacion.
- Sesgos y contenido ofensivo: debido a las limitaciones del modelo preentrenado y de los datasets de ajuste, puede generar salidas obscenas, sesgadas u ofensivas. Se recomienda realizar pruebas de seguridad antes de desplegar.
- Contexto: no se documenta la longitud de contexto nativa del modelo base; el ejemplo de servicio utiliza 4096 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Idiomas: no se especifican los idiomas soportados.
- Cuantizacion: la cuantizacion W8A8 puede introducir degradaciones en tareas no evaluadas; la recuperacion publicada cubre solo cuatro benchmarks.
- Modo thinking: activado por defecto en Granite 4.2; en produccion conviene desactivarlo explicitamente si no se desea el modo de razonamiento.
- Licencia: Apache-2.0, igual que el modelo base. La model card indica que la licencia no constituye asesoramiento legal y recomienda consultar a un abogado antes de uso comercial.
- Seguridad: pesos en safetensors sin codigo personalizado; mantener `trust_remote_code` desactivado y descargar solo desde el repositorio oficial `intel-ai/granite-4.2-3b-quantized.w8a8`.
- Compatibilidad: el formato `compressed-tensors` esta orientado a vLLM; otros runtimes pueden no soportarlo directamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/intel-ai/granite-4.2-3b-quantized.w8a8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Drafter de decodificacion especulativa: https://huggingface.co/intel-ai/granite-4.2-3b-speculator.dflash
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Intel Agent Toolkit: https://github.com/intel/agent-toolkit
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- vLLM en Intel Xeon: https://docs.vllm.ai/en/latest/getting_started/installation/cpu.html
