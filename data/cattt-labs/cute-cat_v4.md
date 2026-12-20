# cattt-labs/cute-cat_v4

## Resumen

cute cat v4 es un adaptador LoRA desarrollado por cattt-labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con arquitectura en bucle (looped transformer) de 26,4B parámetros totales y aproximadamente 5,4B activos. El adaptador está especializado en tareas de programación en Python y preguntas breves de ciencias de la computación en inglés, y se distribuye en dos formatos: un archivo GGUF para llama.cpp y pesos safetensors para PEFT/Unsloth.

El adaptador tiene rango 8 (alpha 8, dropout 0) y 202.555.392 parámetros entrenables, aplicados sobre las proyecciones de atención (q, k, v, o), `gate_proj` y los expertos enrutados del MoE (`gate_up_proj`, `down_proj`). Se entrenó con QLoRA sobre una base cuantizada a 4 bits, con una secuencia máxima de 1.024 tokens y 108 pasos de optimizador (2,25 épocas) sobre 384 conversaciones de un solo turno.

Su relevancia radica en que mejora el rendimiento en HumanEval del modelo base (155/164, 94,5%) hasta 162/164 (98,8%) con la cuantización `UD-Q3_K_XL`, manteniendo la posibilidad de ejecutarse en local con llama.cpp sobre hardware de 16 GB o más. El modelo base y el adaptador se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE en bucle (looped transformer), 24 capas, 128 expertos, 8 activos |
| Parametros totales | 26,4B (modelo base); 202.555.392 entrenables en el adaptador LoRA |
| Parametros activos | Aproximadamente 5,4B (modelo base) |
| Longitud de contexto | 1.024 tokens (secuencia máxima de entrenamiento); el runtime llama.cpp admite ventanas mayores, la evaluación usó 8.704 tokens de contexto por slot |
| Tipos de cuantizacion | Base: `UD-Q3_K_XL` (13,6 GB), `UD-Q2_K_XL` (9,1 GB); adaptador almacenado en FP16 (GGUF, 405 MB) y FP32 (safetensors, 810 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT, FP32) y GGUF (FP16) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con transformer en bucle: 24 capas, 128 expertos con 8 activos por token, lo que da 26,4B parámetros totales y unos 5,4B activos. El adaptador LoRA (rango 8, alpha 8, dropout 0) se aplica sobre las proyecciones q/k/v/o de atención, `gate_proj` y los expertos enrutados del MoE (`gate_up_proj`, `down_proj`).

El entrenamiento se realizó con QLoRA sobre una base cuantizada a 4 bits, con 108 pasos de optimizador (2,25 épocas), batch size 1, 8 pasos de acumulación de gradiente, optimizador `adamw_8bit`, learning rate pico de 1e-4, 10 pasos de warmup, decaimiento lineal y semilla 3407. La pérdida media de entrenamiento fue 0,321 y se ejecutó en una única NVIDIA L4 de 24 GB. Los datos consisten en 391 conversaciones de un solo turno, de las cuales 384 se usaron para entrenamiento y 7 quedaron reservadas: 237 tareas de programación en Python y 147 preguntas y respuestas de ciencias de la computación en entrenamiento, más 4 y 3 reservadas respectivamente. Solo los tokens del asistente contribuyen a la pérdida. La plantilla de chat de Inkling mapea `reasoning_effort="high"` a `Thinking effort level: 0.9`, y los ejemplos de código incluyen un bloque de razonamiento seguido de la solución en Python.

## Capacidades

- Generación de código Python: el adaptador está entrenado específicamente para resolver tareas de programación en Python con bloques de razonamiento previos a la solución.
- Razonamiento: el formato de mensaje de Inkling separa bloques `<|content_thinking|>` y `<|content_text|>` (etiquetas think) para el razonamiento y la respuesta final.
- Respuestas a preguntas de ciencias de la computación en inglés.
- Modo de esfuerzo de razonamiento configurable mediante `Thinking effort level: 0.9` en el prompt del sistema.
- Generación de texto en inglés exclusivamente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de funciones Python en pipelines de desarrollo: el adaptador alcanza 162/164 en HumanEval con la base `UD-Q3_K_XL`, por lo que es adecuado para autocompletar o resolver tareas de programación concretas con un presupuesto de razonamiento de 8.192 tokens.
- Asistente local de programación en estaciones de trabajo sin GPU de datacenter: con la base `UD-Q2_K_XL` (9,1 GB) y el adaptador (405 MB), el modelo completo cabe en unos 9,6 GB, lo que permite ejecutarlo en máquinas con 16 GB de RAM/VRAM mediante llama.cpp.
- Servidor de código autoalojado con llama-server: el adaptador se carga con `--lora` sobre un GGUF compatible y expone un endpoint HTTP con ventana de contexto configurable (`-c 16384`), útil para equipos que quieren un asistente de código interno sin dependencias de API externas.
- Evaluación y benchmarking reproducible: el protocolo de evaluación documentado (llama.cpp b13525, decodificación greedy, límite uniforme de 8.192 tokens, ejecución del último bloque Python contra los tests canónicos de HumanEval) permite reproducir y comparar resultados en entornos controlados.
- Respuestas técnicas breves de ciencias de la computación: los 147 ejemplos de preguntas y respuestas del conjunto de entrenamiento cubren consultas directas en inglés, adecuadas para un asistente de documentación técnica.
- Investigación sobre adaptadores LoRA en arquitecturas MoE en bucle: el adaptador sirve como caso de estudio de QLoRA sobre expertos enrutados (`gate_up_proj`, `down_proj`) con un presupuesto de entrenamiento muy reducido (108 pasos en una L4).

## Benchmarks y rendimiento

| Modelo / evaluacion | HumanEval pass@1 |
|---|---|
| cute cat v4, base `UD-Q3_K_XL` | 162 / 164 (98,8%) |
| cute cat v4, base `UD-Q2_K_XL` | 158 / 164 (96,3%) |
| Inkling-2-Mini base (thinking, API, presupuesto de 8.000 tokens) | 155 / 164 (94,5%) |
| GLM-5.3-Flash, max effort (evaluaciones externas de terceros) | 157–160 / 164 (95,7–97,6%) |

Protocolo de evaluación de cute cat v4: evaluación de una sola pasada (una generación por tarea, sin reintentos) con llama.cpp b13525, el adaptador y la base GGUF indicados, decodificación greedy y un límite uniforme de 8.192 tokens de generación para las 164 tareas. Los prompts usan el formato de mensaje crudo de Inkling (`Thinking effort level: 0.9`, prefill de razonamiento, parada en `<|content_model_end_sampling|>`). El último bloque Python cercado se ejecuta contra los tests canónicos de HumanEval. Los fallos con `UD-Q3_K_XL` fueron HumanEval/93 (salida incorrecta) y HumanEval/145 (alcanzó el límite de 8.192 tokens antes de emitir la respuesta final). Los fallos con `UD-Q2_K_XL` fueron HumanEval/47, 93 y 101 (salida incorrecta) y HumanEval/116, 132 y 145 (límite de tokens). Los resultados de GLM-5.3-Flash provienen de informes externos de terceros, no de una comparación directa controlada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: base `UD-Q3_K_XL` (13,6 GB) más adaptador (405 MB) ≈ 14 GB; base `UD-Q2_K_XL` (9,1 GB) más adaptador ≈ 9,6 GB. Hay que añadir memoria para la caché de contexto y los buffers del runtime.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 de 24 GB. Para inferencia, el autor indica que `UD-Q3_K_XL` más el adaptador cabe en unos 14 GB, por lo que es apto para GPUs de 16 GB o más; en máquinas de 16 GB recomienda `UD-Q2_K_XL` o reducir `-c`.
- Cabe en GPU consumer: sí, con `UD-Q2_K_XL` en GPUs de 16 GB; con `UD-Q3_K_XL` en GPUs de 16 GB o superiores.
- Opciones de despliegue: llama.cpp (build con soporte de Inkling2Loop y MoE LoRA, `llama-server` con `--lora`), Unsloth con PEFT (adaptador safetensors FP32). No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cute cat v4 (adaptador sobre Inkling-2-Mini) | 26,4B totales / ~5,4B activos + 202,5M entrenables | 1.024 tokens de entrenamiento; 8.704 por slot en evaluación | 162/164 (98,8%) con `UD-Q3_K_XL` | Apache 2.0 | Hugging Face (cattt-labs/cute-cat_v4) |
| Inkling-2-Mini base | 26,4B totales / ~5,4B activos | No disponible en la información | 155/164 (94,5%) | No disponible en la información | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| GLM-5.3-Flash (E224 / E256) | No disponible en la información | No disponible en la información | 157–160/164 (95,7–97,6%) | No disponible en la información | Hugging Face (autotrust/GLM5.3-Flash-E224-DGX-Spark, E256-DGX-Spark) |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; no se documenta soporte multilingüe.
- La secuencia máxima de entrenamiento es de 1.024 tokens, lo que limita la generalización a contextos largos aunque el runtime permita ventanas mayores.
- El conjunto de entrenamiento es muy reducido (384 conversaciones) y el entrenamiento duró solo 108 pasos, por lo que el riesgo de sobreajuste a los estilos de prompt y tareas concretas es relevante.
- Los pesos base son obligatorios: el adaptador no funciona de forma autónoma y requiere cargar Inkling-2-Mini (o su GGUF cuantizado) junto con el LoRA.
- En llama.cpp se necesita una build con soporte específico de Inkling2Loop y MoE LoRA; las builds estándar pueden no cargar el adaptador.
- El riesgo de alucinación en preguntas de ciencias de la computación no está evaluado en la información disponible.
- Los resultados de HumanEval se obtuvieron con decodificación greedy y un límite de 8.192 tokens; con presupuestos menores el rendimiento puede degradarse (seis de los fallos con `UD-Q2_K_XL` fueron por agotar el límite de tokens).
- La comparación con GLM-5.3-Flash procede de evaluaciones externas de terceros, no de una comparación directa controlada.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cattt-labs/cute-cat_v4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base GGUF (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- GLM-5.3-Flash E224 (referencia externa): https://huggingface.co/autotrust/GLM5.3-Flash-E224-DGX-Spark
- GLM-5.3-Flash E256 (referencia externa): https://huggingface.co/autotrust/GLM5.3-Flash-E256-DGX-Spark
