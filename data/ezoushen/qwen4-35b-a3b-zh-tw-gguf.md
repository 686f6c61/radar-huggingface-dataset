# ezoushen/Qwen4-35B-A3B-zh-TW-GGUF

## Resumen

Qwen4-35B-A3B-zh-TW-GGUF es una compilación en formato GGUF del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) adaptada al chino tradicional de Taiwán por el usuario independiente ezoushen. El problema que resuelve es concreto: el modelo base Qwen4, entrenado principalmente con chino simplificado, filtra caracteres simplificados en respuestas que deberían ser íntegramente en chino tradicional (un 62,4 % de las respuestas contenían al menos un carácter simplificado). Esta versión reduce esa tasa al 4,5 % mediante la fusión de dos LoRA sobre la cuantización UD-Q4_K_M de Unsloth.

El modelo es un MoE (Mixture of Experts) de 56.376.690.560 parámetros totales según los safetensors del repositorio, empaquetado en un único archivo GGUF de 35,2 GB. La arquitectura subyacente es la de Qwen4-35B-A3B, con diez capas de atención completa sobre las que se aplica el LoRA de atención (denominado r3) y una modificación del tensor `output.weight` mediante el Multilingual Fix LoRA de LPFchan. El resto de tensores (882 de 912) son idénticos byte a byte a la revisión de Unsloth.

Es relevante ahora porque cubre un nicho poco atendido: despliegue local de un modelo grande en chino tradicional con calidad aceptable, sobre llama.cpp o Splash, sin necesidad de GPU de datacenter. La licencia cc-by-sa-4.0 permite uso comercial con atribución y compartir igual, aunque conviene revisar las implicaciones de esa cláusula para productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basada en Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 262.144 tokens en Splash (`--max-context 262144`); 32.768 recomendado en llama.cpp |
| Tipos de cuantizacion | UD-Q4_K_M (unica cuantizacion publicada, 35,2 GB) |
| Idiomas soportados | zh-TW (chino tradicional de Taiwan), chino simplificado, en (ingles); otros idiomas no probados |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (llama.cpp / Splash) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE. La adaptacion al chino tradicional se realiza mediante la fusion de dos LoRA sobre la cuantizacion UD-Q4_K_M de Unsloth (revision `252c8a4e`): un LoRA denominado r3 aplicado sobre las diez capas de atencion completa, y el Multilingual Fix LoRA de LPFchan aplicado exclusivamente sobre el tensor `output.weight`. El resto de tensores permanece inalterado respecto a la revision de Unsloth, lo que preserva el comportamiento del modelo base en tareas no relacionadas con el idioma.

Los datos de entrenamiento de los LoRA incluyen los datasets `yentinglin/twllm-data`, `twinkle-ai/tw-reasoning-instruct-50k`, `erhwenkuo/dolly-15k-chinese-zhtw`, `twinkle-ai/tw-function-call-reasoning-10k`, `HuggingFaceH4/ultrachat_200k` y `openai/gsm8k`. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO en la informacion disponible. La innovacion tecnica destacable es la inclusion de 30 tensores de cabecera de borrador MTP (Multi-Token Prediction) embebidos, que permiten decodificacion especulativa en llama.cpp con `--spec-type draft-mtp`; en Splash se usa un modelo borrador externo DFlash2.

## Capacidades

- Generacion de texto conversacional en chino tradicional de Taiwan, chino simplificado e ingles.
- Razonamiento con modo de pensamiento configurable (`reasoning_effort`: `"none"`, `"low"`, `"high"`; por defecto `"high"`).
- Soporte de tool calling y function calling (se menciona el dataset `tw-function-call-reasoning-10k` y se recomienda `reasoning_effort: "low"` para agentes con herramientas).
- Razonamiento matematico (dataset GSM8K incluido en el entrenamiento).
- Capacidades de agente multi-paso, segun la recomendacion de configuracion para "agent work with tools".
- Capacidades multilingues limitadas: solo se han probado zh-TW, chino simplificado e ingles; LPFchan apunta a mas de 60 idiomas pero no se verifica en esta build.
- Sin soporte de vision: no se incluye proyector visual, por lo que es text-only salvo que se aporte un proyector separado.
- Decodificacion especulativa mediante MTP embebido o modelo borrador externo DFlash2.

## Casos de uso

- Atencion al cliente en taiwanes: el modelo mantiene conversaciones multi-turno en chino tradicional con una tasa de fuga de caracteres simplificados del 4,5 % (frente al 62,4 % del modelo base), lo que reduce correcciones manuales en produccion. Con contexto de hasta 262.144 tokens en Splash puede gestionar historiales largos de cliente.
- Generacion de contenido editorial en chino tradicional: redaccion de articulos, resenas o documentacion donde la mezcla de caracteres simplificados es inaceptable. La tasa de 1,22 caracteres simplificados por cada 10.000 caracteres CJK es un orden de magnitud mejor que el modelo base (238,6).
- Agentes con tool calling en entornos taiwaneses: con `reasoning_effort: "low"`, `temperature: 1.0`, `top_p: 0.95` y `top_k: 20`, el modelo puede orquestar llamadas a funciones en flujos de automatizacion, con `max_tokens` de 8.192 recomendado.
- Despliegue local en estaciones de trabajo Apple Silicon: el GGUF de 35,2 GB cabe en un Mac con 128 GB de memoria unificada; en Splash se recomienda `--max-memory 80G` y `--kv-format int8` para contexto largo.
- Razonamiento matematico y educativo en chino tradicional: el entrenamiento incluye GSM8K, por lo que puede resolver problemas aritmeticos paso a paso en el idioma objetivo, util para plataformas educativas taiwanesas.
- Chat de respuesta rapida con pensamiento desactivado: con `reasoning_effort: "none"` en Splash o `enable_thinking: false` en llama.cpp, `temperature: 0.7`, `top_p: 0.8`, `top_k: 20`, el modelo responde con baja latencia para asistentes conversacionales.
- Migracion de contenido simplificado a tradicional: aunque no es su funcion principal, la reduccion de vocabulario continental (del 15,8 % al 13,4 %) y la preservacion del chino tradicional en respuestas lo hacen util como asistente de normalizacion linguistica, con revision humana.

## Benchmarks y rendimiento

Los datos publicados comparan la build anterior (revision `85a51187` de Unsloth) con el modelo base stock, medidos en Splash 1.7.7 con el borrador DFlash2. No se han re-medido con el MTP embebido de la revision `252c8a4e`.

| Prueba | Stock | Este modelo |
|---|---:|---:|
| Respuestas zh-TW con al menos un caracter simplificado (sin pensamiento, 380 prompts) | 62,4 % | 4,5 % |
| Igual, pensamiento bajo (unos 150 respuestas de 160 prompts) | 79,2 % | 10,7 % |
| Igual, system prompt corto en ingles (sin pensamiento, 120 prompts) | 71,7 % (86/120) | 4,2 % (5/120) |
| Caracteres simplificados por 10.000 caracteres CJK (sin pensamiento) | 238,6 | 1,22 |
| Respuestas con termino continental (用戶, 性價比, 反饋...) | 15,8 % | 13,4 % |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La model card afirma que "los benchmarks no retroceden" pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM/memoria estimada: 35,2 GB para el archivo GGUF UD-Q4_K_M; en Splash con contexto de 262.144 tokens se recomienda `--max-memory 80G` y `--kv-format int8`.
- GPU recomendadas: no especificadas en la informacion. Por tamano, una GPU con 40-48 GB (A100 40GB, A6000, L40S) o superior permite cargar el modelo completo; H100 80GB da margen para contexto largo.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090, 3090) sin offloading parcial a RAM del sistema; si cabe en Apple Silicon con 64-128 GB de memoria unificada (el ejemplo de la model card usa un Mac de 128 GB).
- Opciones de despliegue: Splash 1.7.7 (recomendado, con borrador DFlash2), llama.cpp con el PR #33626 (probado en `1.1.1-dev`, commit `1579b02`), y llama-server con `-c 32768` o superior.
- Latencia y throughput: no disponibles. La model card menciona que no se reclama ninguna mejora de velocidad ni de calidad con el MTP embebido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zh-TW-GGUF (este) | 56,4 B totales | hasta 262.144 (Splash) | cc-by-sa-4.0 | GGUF en HF | Adaptado a zh-TW, 4,5 % fuga simplificada |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales | no disponible en la informacion | no disponible en la informacion | HF | Modelo original, 62,4 % fuga simplificada en zh-TW |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | 56,4 B totales | no disponible | no disponible | GGUF en HF | Cuantizacion base sin adaptacion linguistica |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | no disponible | LoRA en HF | Correccion multilingue, usado como componente |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores (Llama, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- No esta libre de fugas: un 4,5 % de respuestas en zh-TW (sin pensamiento) y un 10,7 % (pensamiento bajo) siguen conteniendo al menos un caracter simplificado.
- Prompts en simplificado con terminos taiwaneses (国立大学, 台北) permanecen en simplificado el 82,7 % de las veces, frente al 99,0 % del modelo base; el chino simplificado nativo se mantiene en el 99,0 %.
- El vocabulario continental solo baja ligeramente (del 15,8 % al 13,4 %).
- Idiomas no probados: solo zh-TW, simplificado e ingles; el resto de los mas de 60 idiomas que LPFchan dice cubrir no estan verificados en esta build.
- Solo una cuantizacion publicada (UD-Q4_K_M); no hay versiones Q5, Q6, Q8 ni FP16.
- Sin proyector visual: es text-only salvo que se aporte un proyector separado.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a atribucion y a compartir obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- Riesgo de alucinacion: no cuantificado en la informacion; aplican los riesgos habituales de un modelo de 56 B.
- Configuracion delicada: Qwen4 por defecto usa `reasoning_effort: "high"` y no se midieron fugas a ese nivel; se recomienda fijar siempre el esfuerzo. Mantener `presence_penalty` en 0 (la model card del base sugiere 1,5 en modo sin pensamiento, lo que puede mezclar idiomas y no se probo aqui).
- `--verify-rows auto` en Splash hace que la salida greedy varie entre ejecuciones en este MoE; usar `--verify-rows all` si se requiere reproducibilidad.
- Modelo independiente: no esta afiliado al equipo Qwen, Unsloth, LPFchan ni a los autores de los datasets.

## Enlaces

- Hugging Face: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth (revision `252c8a4e`): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Multilingual Fix LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- PR de llama.cpp #33626: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset twllm-data: https://huggingface.co/datasets/yentinglin/twllm-data
- Dataset tw-reasoning-instruct-50k: https://huggingface.co/datasets/twinkle-ai/tw-reasoning-instruct-50k
- Dataset dolly-15k-chinese-zhtw: https://huggingface.co/datasets/erhwenkuo/dolly-15k-chinese-zhtw
- Dataset tw-function-call-reasoning-10k: https://huggingface.co/datasets/twinkle-ai/tw-function-call-reasoning-10k
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de referencia (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
