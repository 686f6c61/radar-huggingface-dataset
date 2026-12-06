# ivo24Y/Qwen3.5-9B-XeBit4-RTN

## Resumen

Qwen3.5-9B-XeBit4-RTN es una conversión comunitaria del modelo Qwen/Qwen3.5-9B al formato de pesos XeBit4 (`hf_int4_g16/1`, aproximadamente 4,26 bits por peso), pensada para el motor de inferencia xe-serve, que ejecuta de forma nativa sobre GPUs Intel Arc Xe2 mediante Level Zero. El autor es ivo24Y y no tiene relación con el equipo de Qwen ni con el autor de xe-serve. La conversión no emplea GPTQ: todos los pesos se redondearon individualmente con round-to-nearest (RTN), sin datos de calibración ni corrección de sesgo, por lo que la calidad del modelo cuantizado no se ha medido.

El checkpoint es deliberadamente pequeño y de prueba: ocupa 9,2 GB en el repositorio y, con 3.708.941.552 parámetros en safetensors, entra en una Intel Arc B580 de 12 GB, donde carga en 1,6 segundos y consume 7,45 GiB de VRAM con `--max-seq 4096`. Su utilidad es funcional: permite probar xe-serve o desarrollar contra él sin necesidad de una tarjeta de 24 o 32 GB. No debe usarse para comparaciones de calidad frente al modelo BF16 original.

El modelo base Qwen3.5-9B es un transformer híbrido de la familia Qwen3.5 con atención lineal en parte de sus capas, torre de visión y cabeza MTP (multi-token prediction). En esta conversión, la torre de visión y la cabeza MTP se conservan en BF16 sin modificar, pero el motor híbrido Qwen3 de xe-serve las ignora, de modo que el checkpoint es solo de texto en la práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención completa), con torre de visión y cabeza MTP en el modelo base; cuantización XeBit4 `hf_int4_g16/1`, layout `xe2_dpas_native_v1` |
| Parametros totales | 3.708.941.552 (según safetensors); el modelo base se denomina Qwen3.5-9B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 16.384 tokens probados con xe-serve; no se probaron tamaños superiores |
| Tipos de cuantizacion | XeBit4 RTN (~4,26 bits por peso), grupo de tamaño 16, Had128; embeddings, `lm_head`, normas, torre de visión y cabeza MTP en BF16 |
| Idiomas soportados | no disponible (la model card menciona respuestas en alemán e inglés en pruebas, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 1.271 tensores, 8,5 GiB), más `quantization_config.json`, `tensor_sha256_manifest.json` y `generation_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina capas de atención lineal con capas de atención completa, e incluye una torre de visión (`model.visual.*`, 333 tensores) y una cabeza de predicción multi-token (`mtp.*`). La conversión cuantiza 248 capas lineales del decodificador (Had128, group size 16) y copia 527 tensores sin cambios; el resto de componentes (tokenizer, chat template, embeddings y `lm_head` en BF16) permanece idéntico al original.

El proceso de conversión se realizó con `convert_hf_int4_g16.py` del repositorio vllm-hf-int4-g16-xpu (commit `be5cbc0`) sobre CPU con PyTorch 2.15, partiendo de la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` del modelo BF16 (18,0 GiB, SHA-256 verificado). Tardó 20 minutos y 37 segundos con un pico de 6,1 GiB de RSS. Se aplicaron dos cambios adicionales para compatibilidad con xe-serve v0.4.2 y v0.5.0: conversión de `linear_attn.norm.weight` de F32 a BF16 (24 tensores de 128 valores) y adición de un `generation_config.json` con `eos_token_id: [248046, 248044]` y los parámetros de muestreo del modo thinking (temperatura 1,0, top_p 0,95, top_k 20). No se aplicó RLHF, DPO ni calibración de ningún tipo durante la cuantización.

## Capacidades

- Generación de texto conversacional y respuestas multi-turno, con modo thinking activado por defecto (se puede desactivar con `--no-think` o `"chat_template_kwargs": {"enable_thinking": false}`).
- Razonamiento de varios pasos en modo thinking, heredado del modelo base.
- Tool calling / function calling: las pruebas incluidas pasan 9 de 10 casos, con un fallo conocido en la llamada única no streaming (nombre de función sin comillas).
- Recuperación de información en contextos largos: se recuperó correctamente un valor oculto en un log de 7.500 tokens.
- Capacidades multilingües heredadas del modelo base (se observó una respuesta en alemán con un error gramatical).
- Visión: la torre visual está presente en BF16, pero xe-serve la ignora y rechaza entradas de imagen.
- Cabeza MTP presente en BF16, aunque no se aprovecha en xe-serve.

## Casos de uso

- Pruebas funcionales de xe-serve: el checkpoint carga en 1,6 segundos en una Arc B580 de 12 GB y permite validar el servidor HTTP y el pipeline de inferencia sin una GPU de gama alta.
- Desarrollo de integraciones contra la API de xe-serve: útil para construir clientes, probar plantillas de chat y verificar el comportamiento del modo thinking antes de pasar a checkpoints mayores con GPTQ.
- Despliegue de bajo coste en hardware Intel Arc: para tareas de generación de texto donde la calidad no sea crítica y se priorice el coste de VRAM (7,45 GiB a 4.096 tokens de contexto).
- Prototipado de asistentes conversacionales: el modelo gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens, adecuado para demos y entornos de desarrollo.
- Validación de tool calling en pipelines de agentes: con 9 de 10 pruebas superadas, sirve para probar orquestadores de funciones, aunque requiere tolerancia al fallo conocido en modo no streaming.
- Recuperación de información en documentos largos: la ventana de 16.384 tokens permite resumir o extraer datos de logs y documentos extensos en pruebas de concepto.
- Evaluación comparativa de motores de inferencia: al ser una conversión RTN sin calibrar, permite medir latencia, throughput y consumo de VRAM de xe-serve frente a otras alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que la calidad no se ha medido y que no se calculó divergencia KL ni perplejidad frente al modelo BF16.

Rendimiento medido en una Intel Arc B580 (12 GB, `bmg_g21`) con xe-serve v0.4.2, compute-runtime 26.05, ejecuciones únicas y el escritorio en la misma tarjeta:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 1,6 s |
| Memoria GPU a `--max-seq 4096` | 7,45 GiB |
| Memoria GPU a `--max-seq 16384` | 7,83 GiB |
| Decodificación | ~60 tok/s |
| Prefill | ~1.700 tok/s en un prompt de 7.500 tokens |
| `tests/test_http_server.py` | 8/8 |
| `tests/test_tool_calling.py` | 9/10 |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,45 GiB con contexto de 4.096 tokens y 7,83 GiB con 16.384 tokens, medidos en xe-serve.
- GPU recomendadas: Intel Arc Xe2 (la Arc B580 de 12 GB es la tarjeta de referencia); el motor usa Level Zero, por lo que no funciona en GPUs NVIDIA o AMD sin otro runtime.
- Cabe en GPU de consumo: sí, en Intel Arc B580 de 12 GB; no se han probado otras tarjetas.
- Opciones de despliegue: exclusivamente xe-serve v0.4.2 y v0.5.0 según la información disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~60 tok/s de decodificación y ~1.700 tok/s de prefill en una Arc B580 con el escritorio compartiendo la tarjeta; sin caché de prefijo (xe-serve solo la implementa para Qwen4), un prompt largo repetido se vuelve a prefillar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-XeBit4-RTN (este) | 3.708.941.552 | 16.384 probados | XeBit4 safetensors | Apache 2.0 | Hugging Face, comunidad |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face, oficial |
| Otros checkpoints XeBit de modelos mayores | no disponible | no disponible | XeBit con GPTQ | no disponible | Hugging Face, comunidad |

La model card menciona que los checkpoints XeBit publicados de modelos mayores usan GPTQ con Hessiano completo, por lo que estarán más cerca de sus originales que esta conversión RTN. No se dispone de datos de rendimiento comparativos entre ellos.

## Limitaciones y advertencias

- Cuantización RTN sin calibración: cada peso se redondeó de forma individual, sin datos de calibración ni corrección de sesgo; no se midió divergencia KL ni perplejidad frente al modelo BF16.
- Calidad no medida: el autor indica explícitamente que el checkpoint es para pruebas funcionales, no para comparaciones de calidad.
- Defecto observado en tool calling: la llamada única no streaming devolvió el nombre de función sin comillas (`{"name": get_weather, ...}`) en todas las ejecuciones; la misma petición en streaming funcionó correctamente.
- Error gramatical observado en una respuesta en alemán.
- Visión no operativa: la torre visual está incluida en BF16 pero xe-serve la ignora y rechaza entradas de imagen.
- Sin caché de prefijo: los prompts largos repetidos se vuelven a prefillar, lo que penaliza cargas de trabajo con contexto compartido.
- Contexto limitado a 16.384 tokens en las pruebas; no se intentaron tamaños superiores.
- Compatibilidad restringida: solo se ha validado con xe-serve v0.4.2 y v0.5.0 sobre Intel Arc Xe2 con Level Zero.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre la calidad del checkpoint cuantizado.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivo24Y/Qwen3.5-9B-XeBit4-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Pull request 23 de xe-serve: https://github.com/SergiioB/xe-serve/pull/23
- Conversor hf-int4-g16: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
