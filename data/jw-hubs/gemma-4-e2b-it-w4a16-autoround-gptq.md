# JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ

## Resumen

Gemma 4 E2B Instruct es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por Google que acepta entradas de texto, imagen y audio. Esta ficha describe la variante cuantizada publicada por el usuario JW-Hubs bajo el identificador `JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ`, que aplica cuantizacion de pesos a INT4 (esquema W4A16) sobre el modelo base `google/gemma-4-E2B-it` mediante AutoGPTQ, tras un proceso previo de AutoRound en modo RTN. El objetivo es reducir el peso en disco y la VRAM necesaria para servir el modelo sin renunciar a las torres de vision y audio, que se mantienen en BF16.

El repositorio ocupa 7,5 GB y contiene 3.241.240.096 parametros totales segun los safetensors publicados. Solo se cuantizan las capas lineales del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_input_gate`, `per_layer_projection`); las torres de vision, audio y los proyectores multimodales se conservan en precision completa. Es relevante para quienes necesitan desplegar un modelo multimodal MoE en GPUs de gama profesional o consumer con VRAM limitada, usando vLLM como motor de inferencia recomendado.

La publicacion es reciente (diciembre de 2026), con 33 descargas y sin likes, lo que indica que es una cuantizacion de comunidad y no un artefacto oficial de Google. La licencia es Gemma, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (`Gemma4ForConditionalGeneration`) |
| Parametros totales | 3.241.240.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 18.432 tokens (segun `--max-model-len` recomendado en la model card) |
| Tipos de cuantizacion | W4A16 INT4 (pesos INT4, activaciones BF16), group size 128, simetrica; GPTQ sobre AutoRound RTN |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Gemma |
| Formato de pesos | safetensors (formato GPTQ/AutoRound para transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Google dentro de la familia Gemma 4, identificado en la model card como `Gemma4ForConditionalGeneration`. Procesa texto, imagen y audio mediante torres especializadas y proyectores multimodales que alimentan al modelo de lenguaje. La model card no detalla el numero de expertos, el reparto de parametros activos ni la composicion del dataset de entrenamiento original; esa informacion corresponde al modelo base de Google y no se reproduce aqui.

El proceso de cuantizacion de esta variante se realizo con AutoRound en modo RTN (`iters=0`), requerido por las restricciones de arquitectura de Gemma 4, y posteriormente se exporto a formato GPTQ con AutoGPTQ. Se usaron 256 muestras de calibracion con longitud de secuencia 2048, hardware NVIDIA A5000 de 24 GB, PyTorch 2.10.0 y CUDA 12.8. Las capas con formas no divisibles por 32 se omiten durante la cuantizacion, con impacto menor en precision. La model card menciona soporte de decodificacion especulativa mediante el modelo asistente oficial `google/gemma-4-E2B-it-assistant`, aunque advierte que la tasa de aceptacion puede ser menor por la cuantizacion INT4.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Gemma 4.
- Comprension de imagenes (image-text-to-text): descripcion, analisis de documentos, graficos y escenas densas, con presupuesto de tokens visuales configurable entre 70 y 1120 por imagen.
- Comprension de audio (audio-language) gracias a la torre de audio conservada en BF16.
- Razonamiento multi-paso con modo thinking activable o desactivable via `enable_thinking`.
- Tool calling y function calling con parser `gemma4` en vLLM (`--enable-auto-tool-choice`).
- Capacidades multilingues (etiqueta `multilingual`), con ingles como idioma principal declarado.
- Compatibilidad con endpoints OpenAI a traves de vLLM.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o imagenes adjuntas, aprovechando la ventana de 18.432 tokens y el modo thinking desactivable para respuestas rapidas.
- Analisis de documentos y facturas: con `max_soft_tokens` en 560 o 1120 se obtiene representacion visual de alta densidad para extraer datos de documentos escaneados y responder preguntas sobre ellos.
- Transcripcion y analisis de audio: la torre de audio en BF16 permite resumir reuniones o clasificar llamadas sin necesidad de un pipeline ASR separado.
- Agente con tool calling: integrado en vLLM con `--tool-call-parser gemma4`, puede orquestar llamadas a APIs externas en flujos de automatizacion.
- Asistente de codigo y soporte tecnico: genera y explica codigo con contexto largo, util para revisiones de repositorios o explicaciones de errores.
- Despliegue en hardware limitado: al ocupar 7,5 GB en disco y requerir VRAM moderada, es viable en una unica GPU profesional de 24 GB o en GPUs consumer de gama alta para prototipos y demos.
- Procesamiento por lotes de imagenes y texto: con `--enable-chunked-prefill` y `--enable-prefix-caching` se puede servir a varios usuarios concurrentes con throughput razonable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calidad tras la cuantizacion, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para los pesos INT4 del LM, mas overhead de KV cache, activaciones y torres multimodales en BF16; en la practica se recomienda al menos 12-16 GB para servir con contexto largo.
- GPU recomendadas: NVIDIA A5000 24 GB (usada para la cuantizacion), A100, H100, L40S; tambien RTX 4090 y RTX 3090 para prototipos con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con `max-model-len` reducido.
- Opciones de despliegue: vLLM >= 0.19.0 o imagen Docker `vllm/vllm-openai:gemma4` (recomendada); la model card no menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificacion especulativa con el modelo asistente puede tener menor tasa de aceptacion por la cuantizacion INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ | 3,24 B totales (MoE) | 18.432 | Texto, imagen, audio | Gemma | Hugging Face |
| google/gemma-4-E2B-it (base sin cuantizar) | 3,24 B totales (MoE) | no disponible | Texto, imagen, audio | Gemma | Hugging Face |
| JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound (variante AutoRound) | 3,24 B totales (MoE) | 18.432 | Texto, imagen, audio | Gemma | Hugging Face |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la precision respecto al modelo base, especialmente en tareas de razonamiento complejo y en la tasa de aceptacion de decodificacion especulativa.
- El modo RTN (`iters=0`) es menos preciso que una optimizacion AutoRound completa, segun reconoce la propia model card.
- Las capas con formas no divisibles por 32 se omiten en la cuantizacion, con impacto menor pero no nulo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- Idiomas: el modelo declara ingles y multilingue, pero no se detalla la cobertura ni la calidad por idioma; el castellano no esta verificado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de desplegar en produccion.
- Es una cuantizacion de comunidad (33 descargas, 0 likes), no un artefacto oficial de Google; la reproducibilidad depende de la documentacion del autor.
- La model card menciona que el repositorio original del proyecto gemma4-vllm no estaba disponible en el momento de la publicacion, lo que limita la trazabilidad del proceso.
- El contexto maximo recomendado (18.432 tokens) es menor que el del modelo base potencialmente; conviene verificar el limite real del modelo original antes de disenar aplicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante AutoRound: `JW-Hubs/gemma-4-E2B-it-W4A16-AutoRound`
- Modelo asistente de decodificacion especulativa: `google/gemma-4-E2B-it-assistant`
- AutoRound (Intel): https://github.com/intel/auto-round
- AutoGPTQ: https://github.com/AutoGPTQ/AutoGPTQ
