# faresfadly/scholarai-qwen2.5-1.5b-ckpt500-q4f16_1-MLC

## Resumen

ScholarAI Qwen2.5-1.5B-Instruct + QLoRA checkpoint 500 — WebLLM q4f16_1 es una cuantizacion en formato MLC (q4f16_1) del modelo Qwen2.5-1.5B-Instruct de Alibaba, a la que se ha fusionado un adaptador QLoRA entrenado por el proyecto ScholarAI para generar respuestas JSON fundamentadas y con citas sobre programas de becas. Lo publica el usuario faresfadly (proyecto SENG 378 Generative AI) y esta pensado para ejecutarse integramente en el navegador mediante WebLLM y WebGPU, sin backend de inferencia.

El modelo resuelve un problema concreto: desplegar un asistente de recuperacion aumentada (RAG) sobre becas en el cliente, de modo que el servidor solo recupere y reordene evidencia y construya el prompt, mientras el modelo genera texto en el dispositivo del visitante. El resultado es una ventana de contexto de 4096 tokens con chunk de prefill de 1024 y un unico idioma evaluado, el ingles.

Es relevante por su caracter de ejemplo completo de la cadena MLX → MLC → WebLLM: fusion de LoRA, desquantizacion a float16, requantizacion a 4 bits y verificacion de formas, dtypes y offsets contra el `tensor-cache.json` oficial de `mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC`. El repositorio ocupa 0,9 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), `c_attn` y `gate_up_proj` fusionados |
| Parametros totales | 1,5 mil millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (prefill chunk de 1024) |
| Tipos de cuantizacion | q4f16_1: 4 bits simetricos en grupos de 32 con escalas float16 |
| Idiomas soportados | ingles (unico idioma evaluado) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (tensor-cache compatible con WebLLM); origen MLX 4-bit |

## Arquitectura y entrenamiento

La base es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parametros. Sobre el se entreno un adaptador QLoRA con MLX usando 468 ejemplos de entrenamiento y 50 de validacion, consistentes en respuestas JSON fundamentadas y citadas sobre programas de becas. Los perfiles de estudiante del dataset son sinteticos; los unicos datos de contacto son direcciones institucionales publicas copiadas de documentos oficiales. El checkpoint 500 se selecciono sobre un pack de validacion aislado de 20 casos, sin usar resultados de test.

El proceso de exportacion fusiona el adaptador, desquantiza el modelo MLX 4-bit a float16, lo requantiza a MLC q4f16_1 y verifica cada forma, dtype, offset y la cota de error de medio paso. Se compararon dos variantes de escalas (max-abs estandar de MLC y busqueda por minimos cuadrados); la segunda se rechazo en validacion (8/20 y 9/20 frente a 11/20 y 10/20 de las max-abs). El arbol exportado tiene SHA-256 `701c1cc399616b2c8c6559fc7883a6e3096acd45b8edcb057c42857e5a6a50bf`. Los valores por defecto de generacion son neutros: temperatura 0, top-p 1 y sin penalizacion de repeticion.

## Capacidades

- Generacion de texto en ingles con salida en JSON valido (12/12 en las primeras 12 peticiones del split de test independiente).
- Generacion de respuestas fundamentadas con citas a fuentes recuperadas previamente por el servidor.
- Abtencion correcta cuando la evidencia no permite responder (12/12 en el scorer E7d).
- Ejecucion en navegador mediante WebLLM y WebGPU con soporte de `shader-f16`.
- Compatibilidad directa con la libreria precompilada `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` (v0_2_87) sin cambios.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente de becas en el navegador: el modelo genera respuestas JSON citadas a partir de evidencia que el servidor recupera y reordena; encaja porque el cliente no necesita GPU dedicada mas alla de WebGPU y el servidor mantiene el control del contexto.
- Demostracion de RAG en el cliente: util para prototipar asistentes donde la inferencia ocurre en el dispositivo y solo viaja el prompt, reduciendo coste de backend.
- Verificacion de citas en produccion: el sistema descarta citas inexistentes y muestra las fuentes, de modo que el modelo solo redacta el texto final.
- Educacion e investigacion: ejemplo reproducible de la cadena MLX → MLC → WebLLM con verificacion de escalas y comparacion contra la referencia MLX.
- Aplicaciones de bajo consumo en portatiles: con 1,5B parametros en 4 bits, el peso cabe en memoria de GPU integrada y permite desplegar sin servidor de inferencia.
- Filtrado y abstencion controlada: el comportamiento de abtencion (12/12) lo hace apto para escenarios donde es preferible no responder antes que inventar plazos o requisitos.

## Benchmarks y rendimiento

Resultados del pack de validacion aislado de 20 casos (decodificacion greedy, mismo prompt):

| Modelo | Superados | Latencia media (ms) |
|---|---:|---:|
| MLX 4-bit base (referencia, M2) | 10/20 | 1800 |
| MLX 4-bit + checkpoint 500 (referencia, M2) | 10/20 | 2074 |
| WebLLM base, escalas max-abs (publicado) | 11/20 | 12541 |
| WebLLM fine-tuned, escalas max-abs (publicado) | 10/20 | 8904 |
| WebLLM base, escalas minimos cuadrados (rechazado) | 8/20 | 9035 |
| WebLLM fine-tuned, escalas minimos cuadrados (rechazado) | 9/20 | 8610 |

Evaluacion del export frente a la referencia MLX (primeras 12 peticiones del split de test independiente, Chrome sobre Apple M2):

| Medida | Referencia MLX | Este export |
|---|---:|---:|
| Respuesta JSON valida | 12/12 | 12/12 |
| Mismas fuentes citadas que MLX | — | 7/12 |
| Latencia media (ms) | 4516 | 15986 |

Scorer E7d del proyecto (12 peticiones):

| Variante | task_success | json_valid | citation_f1 | abstain_correct | fact_exact | latencia media (ms) |
|---|---|---|---|---|---|---|
| WebLLM q4f16_1 fine-tuned, WebGPU, Chrome 156, Apple M2 | 2/12 | 12/12 | 0,556 | 12/12 | 2/12 | 15986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,9 GB; en q4f16_1 el peso del modelo cabe holgadamente en GPUs integradas y en tarjetas consumer con 4 GB o mas.
- GPU recomendadas: Apple M2 (medido), cualquier GPU con soporte WebGPU y `shader-f16`; para servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, incluidas graficas integradas y portatiles con WebGPU.
- Despliegue: WebLLM en navegador (Chrome 156 medido) con la libreria `Qwen2-1.5B-Instruct-q4f16_1_cs1k-webgpu.wasm` v0_2_87; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto MLC.
- Latencia: 15986 ms de media en el export frente a 4516 ms de la referencia MLX en M2; las latencias WebLLM del pack de validacion incluyen cola y deben tratarse como indicativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este export (ScholarAI) | 1,5B | 4096 | MLC q4f16_1 | Apache-2.0 | Fine-tune QLoRA para becas; 2/12 task_success en E7d |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32768 (modelo original) | safetensors, GGUF, MLC | Apache-2.0 | Sin fine-tune; referencia MLX 10/20 en validacion |
| mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC | 1,5B | no disponible en la informacion | MLC q4f16_1 | Apache-2.0 | Export oficial usado como referencia de tensor-cache |

## Limitaciones y advertencias

- Modelo de 1,5B: puede leer mal la evidencia, omitir detalles o producir texto contradictorio.
- No debe usarse para predecir admision a becas ni para inventar plazos u oportunidades.
- Solo se evaluo en ingles; el comportamiento en otros idiomas no esta verificado.
- La requantizacion a 4 bits altera algunos tokens: las salidas son cercanas, no identicas, a las del modelo MLX.
- task_success de 2/12 y fact_exact de 2/12 en el scorer E7d indican baja fiabilidad factual en tareas complejas.
- Las latencias medidas en navegador incluyen cola y carga del equipo; no son representativas de produccion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo incorpora modificaciones del proyecto ScholarAI documentadas en `NOTICE`.
- El sistema depende de que el servidor recupere y verifique la evidencia; sin ese pipeline el modelo no garantiza respuestas correctas.

## Enlaces

- Hugging Face: https://huggingface.co/faresfadly/scholarai-qwen2.5-1.5b-ckpt500-q4f16_1-MLC
- Repositorio del proyecto ScholarAI: https://github.com/faresfadly1/ScholarAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Export oficial MLC de referencia: https://huggingface.co/mlc-ai/Qwen2.5-1.5B-Instruct-q4f16_1-MLC
- Origen MLX 4-bit: https://huggingface.co/mlx-community/Qwen2.5-1.5B-Instruct-4bit
