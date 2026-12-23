# cattt-labs/cute-cat_v4

## Resumen

cute-cat_v4 es un adaptador LoRA desarrollado por cattt-labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con arquitectura en bucle (looped transformer) de 26,4B parámetros totales y aproximadamente 5,4B activos. El adaptador está especializado en tareas de programación en Python y preguntas cortas de ciencias de la computación en inglés, y se distribuye en dos formatos: un adaptador GGUF para llama.cpp (405 MB, FP16) y un adaptador PEFT en safetensors (810 MB, FP32).

El entrenamiento se realizó con QLoRA sobre una base cuantizada a 4 bits, con rango LoRA 8, alpha 8 y 202.555.392 parámetros entrenables, sobre un conjunto de 384 conversaciones de un solo turno (237 tareas de código Python y 147 pares pregunta-respuesta de informática). La evaluación reportada en HumanEval alcanza 162/164 (98,8%) con la base cuantizada UD-Q3_K_XL, frente a 155/164 (94,5%) del modelo base, lo que supone una mejora sustancial con un coste de entrenamiento muy reducido (108 pasos de optimizador en una única NVIDIA L4 de 24 GB).

Su relevancia radica en que demuestra que un adaptador LoRA de bajo rango entrenado con muy pocos ejemplos puede mejorar de forma medible el rendimiento en código de un MoE grande, manteniendo la licencia Apache 2.0 y permitiendo inferencia local en equipos de 16 GB mediante cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE en bucle (looped transformer), 24 capas, 128 expertos, 8 activos |
| Parametros totales | 26,4B (modelo base); adaptador: 202.555.392 parámetros entrenables |
| Parametros activos | ~5,4B (modelo base MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; la evaluación usó 8.704 tokens de contexto por slot y hasta 8.192 tokens generados |
| Tipos de cuantizacion | Adaptador en FP16 (GGUF) y FP32 (safetensors); la base admite cuantizaciones GGUF UD-Q2_K_XL y UD-Q3_K_XL entre otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors y GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con arquitectura en bucle (looped transformer) de 24 capas, 128 expertos y 8 expertos activos por token, con 26,4B parámetros totales y aproximadamente 5,4B activos. El adaptador LoRA tiene rango 8, alpha 8 y dropout 0, y aplica sobre las proyecciones de atención q/k/v/o, `gate_proj` y los expertos MoE enrutados (`gate_up_proj`, `down_proj`).

El entrenamiento se llevó a cabo con QLoRA sobre una base cuantizada a 4 bits, con longitud máxima de secuencia de 1.024 tokens, 108 pasos de optimizador (2,25 épocas), batch size 1 con 8 pasos de acumulación de gradiente, optimizador `adamw_8bit`, learning rate pico de 1e-4 con 10 pasos de warmup y decaimiento lineal, semilla 3407. La pérdida media de entrenamiento fue de 0,321. Solo los tokens del asistente contribuyen a la pérdida. El conjunto de datos consta de 391 conversaciones de un solo turno: 237 tareas de programación Python y 147 preguntas y respuestas de informática; 384 se usaron para entrenamiento y 7 se reservaron como hold-out (sin métricas de validación calculadas). El chat template de Inkling mapea `reasoning_effort="high"` a `Thinking effort level: 0.9` y emplea bloques separados `<|content_thinking|>` y `<|content_text|>` para razonamiento y respuesta final.

## Capacidades

- Generación de código Python: resolución de tareas de programación con bloque de razonamiento seguido de solución.
- Razonamiento en modo thinking con presupuesto de tokens configurable (etiquetas think).
- Preguntas y respuestas cortas de ciencias de la computación en inglés.
- Generación de texto en inglés.
- Soporte de adaptador LoRA sobre base MoE cuantizada en llama.cpp con soporte de Inkling2Loop y MoE LoRA.
- Compatibilidad con PEFT/Unsloth para carga del adaptador en safetensors.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de programación Python en local: el adaptador se carga sobre una base GGUF cuantizada en llama.cpp y resuelve funciones a partir de docstrings, con un rendimiento del 98,8% en HumanEval que lo hace adecuado para autocompletado y generación de funciones en entornos sin conexión.
- Evaluación de código en pipelines de CI: la ventana de contexto de 8.704 tokens por slot permite pasar ficheros completos y tests, y el formato de salida con bloque Python cercado facilita la extracción y ejecución automática del código generado.
- Tutor de ciencias de la computación: los 147 pares pregunta-respuesta de informática entrenados permiten responder consultas conceptuales cortas en inglés con respuestas directas.
- Prototipado en equipos de 16 GB: con la base UD-Q2_K_XL (9,1 GB) más el adaptador, el modelo cabe en una GPU consumer de 16 GB, lo que permite desarrollo y pruebas locales sin infraestructura en la nube.
- Servidor de inferencia ligero: `llama-server` con `--lora` y `-c 16384` expone el modelo adaptado por HTTP para integrarlo en herramientas internas de generación de código.
- Investigación sobre adaptación eficiente: el adaptador sirve como caso reproducible de QLoRA de rango 8 sobre un MoE grande con 384 ejemplos, útil para estudiar el impacto de adaptadores de bajo rango en modelos MoE.
- Generación de soluciones con razonamiento explícito: el modo thinking con `Thinking effort level: 0.9` permite obtener trazas de razonamiento antes de la respuesta final, útil para depuración de decisiones del modelo.

## Benchmarks y rendimiento

| Modelo / evaluacion | HumanEval pass@1 |
|---|---:|
| cute cat v4, base UD-Q3_K_XL | 162 / 164 (98,8%) |
| cute cat v4, base UD-Q2_K_XL | 158 / 164 (96,3%) |
| Inkling-2-Mini base (thinking, API, presupuesto 8.000 tokens) | 155 / 164 (94,5%) |
| GLM-5.3-Flash, max effort (evaluaciones externas de terceros, greedy) | 157–160 / 164 (95,7–97,6%) |

Protocolo de cute cat v4: evaluación de una sola pasada (una generación por tarea, sin reintentos) con llama.cpp b13525, decodificación greedy y límite uniforme de 8.192 tokens de generación para las 164 tareas. Los fallos con UD-Q3_K_XL fueron HumanEval/93 (salida incorrecta) y HumanEval/145 (alcanzó el límite de 8.192 tokens). Con UD-Q2_K_XL fallaron HumanEval/47, 93 y 101 (salida incorrecta) y HumanEval/116, 132 y 145 (límite de tokens). Las cifras de GLM-5.3-Flash provienen de evaluaciones externas de terceros con vLLM, no de una comparación controlada cabeza a cabeza.

## Requisitos de hardware

- VRAM estimada: la base UD-Q3_K_XL (13,6 GB) más el adaptador ocupa aproximadamente 14 GB, por lo que requiere al menos 16 GB de VRAM permitiendo memoria para caché de contexto y buffers. La base UD-Q2_K_XL (9,1 GB) más el adaptador permite inferencia en equipos de 16 GB con menor margen.
- GPU recomendadas: NVIDIA L4 24 GB (usada en entrenamiento), A100, H100 para despliegue de mayor throughput; RTX 4090 (24 GB) y GPUs consumer de 16 GB con la cuantización UD-Q2_K_XL.
- Cabe en GPU consumer: sí, en GPUs de 16 GB o más con UD-Q2_K_XL; en 24 GB con UD-Q3_K_XL.
- Opciones de despliegue: llama.cpp (build con soporte Inkling2Loop y MoE LoRA, `llama-server -m  --lora cute-cat-v4-lora.gguf -c 16384`), PEFT/Unsloth con safetensors sobre el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cute cat v4 (sobre Inkling-2-Mini) | 26,4B totales / ~5,4B activos + LoRA 202,5M | 1.024 en entrenamiento; 8.704 por slot en evaluación | 162/164 (98,8%) con UD-Q3_K_XL | Apache 2.0 | Hugging Face (cattt-labs/cute-cat_v4) |
| Inkling-2-Mini base | 26,4B totales / ~5,4B activos | no disponible | 155/164 (94,5%) | no disponible en la información | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| GLM-5.3-Flash (E224 / E256) | no disponible | no disponible | 157–160/164 (95,7–97,6%) en evaluaciones externas | no disponible en la información | Hugging Face (autotrust/GLM5.3-Flash-*) |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés y en tareas de Python y preguntas cortas de informática; su rendimiento fuera de ese dominio no está evaluado.
- El conjunto de entrenamiento es muy pequeño (384 ejemplos), lo que aumenta el riesgo de sobreajuste a los estilos de prompt y a los formatos del conjunto; la pérdida media de 0,321 no garantiza generalización.
- Las evaluaciones de HumanEval son de una sola pasada sin reintentos y con decodificación greedy; no hay métricas de robustez, sesgo ni alucinación.
- La longitud máxima de entrenamiento es de 1.024 tokens, muy inferior a la ventana de contexto usada en evaluación (8.704 tokens por slot); el comportamiento en contextos largos no está validado.
- Requiere cargar el modelo base Inkling-2-Mini por separado; el adaptador por sí solo no es funcional.
- Las cifras de GLM-5.3-Flash son de terceros y no constituyen una comparación controlada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de la licencia del modelo base Inkling-2-Mini no se detallan en la información disponible y deben verificarse antes de producción.
- El número de descargas (80) y likes (0) indica un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cattt-labs/cute-cat_v4
- Versión 4.1 centrada en código: https://huggingface.co/cattt-labs/cute-cat_v4.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base GGUF (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- GLM5.3-Flash-E224-DGX-Spark: https://huggingface.co/autotrust/GLM5.3-Flash-E224-DGX-Spark
- GLM5.3-Flash-E256-DGX-Spark: https://huggingface.co/autotrust/GLM5.3-Flash-E256-DGX-Spark
