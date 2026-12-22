# dionaditya/sensenova-loop-9b-longctx-lora

## Resumen

`sensenova-loop-9b-longctx-lora` es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) publicado por el usuario `dionaditya` sobre el modelo base `sensenova/SenseNova-Loop-9B`, un transformer híbrido de 9.400 millones de parámetros con arquitectura derivada de Qwen3.5 (24 capas de atención lineal y 8 de atención completa, bloque con bucle en las capas 4 a 27 ejecutado dos veces y doble flujo mHC). El adaptador está diseñado específicamente para preservar contexto largo: ninguna muestra del conjunto de entrenamiento se trunca, sino que se conservan secuencias completas hasta la ventana de 16.384 tokens y se descartan las que la superan.

El objetivo del adaptador es afinar el modelo base en tareas de código, razonamiento en cadena (CoT), escritura de formato largo, matemáticas, física, trayectorias agénticas y tool calling, manteniendo la ventana completa de contexto. Se entrenó en una única RTX 4090 de 24 GB con un pico de VRAM de 19,96 GiB, lo que lo convierte en un ejemplo reproducible de ajuste de contexto largo en hardware de consumo. El repositorio pesa 0,4 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

Su relevancia radica en que demuestra que es viable adaptar un modelo híbrido de ~9B a ventanas de 16k tokens sin truncar datos y sin GPUs de centro de datos, usando cuantización NF4 con doble cuantización y manteniendo los routers mHC en fp32. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas de atención lineal + 8 de atención completa, bloque con bucle (capas 4..27 x2), doble flujo mHC; adaptador LoRA sobre capas de texto |
| Parametros totales | 9,4B (modelo base); adaptador LoRA r=32, alpha=64, dropout=0,05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana de entrenamiento, sin truncado) |
| Tipos de cuantizacion | Base en 4-bit NF4 con doble cuantizacion, computo en bf16; routers mHC en fp32; adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en bf16 o 4-bit |

## Arquitectura y entrenamiento

El modelo base `SenseNova-Loop-9B` emplea una arquitectura híbrida de atención: 24 capas con atención lineal y 8 con atención completa, más un bloque que se ejecuta dos veces (capas 4 a 27) y un mecanismo de doble flujo mHC (multi-head communication) con routers que se mantienen en fp32 durante el entrenamiento. El adaptador LoRA se aplica únicamente a las capas de texto: la torre de visión, el `lm_head` y los embeddings quedan congelados. La configuración LoRA es r=32, alpha=64 y dropout=0,05.

El entrenamiento usó QLoRA con base cuantizada en 4-bit NF4 (doble cuantización) y cómputo en bf16, durante 180 pasos y 6,5 millones de tokens vistos, con AdamW, learning rate 1e-4, scheduler coseno, warmup del 3 % y grad clip de 0,5. Se empleó segment checkpointing con una ejecución de capa por segmento. La pérdida de evaluación (entropía cruzada ponderada por tokens, solo sobre el asistente) bajó de 0,3211 a 0,293. El pico de VRAM fue de 19,96 GiB en una RTX 4090 de 24 GB.

El conjunto de datos tiene 16.337 filas de entrenamiento y 200 de validación, con 18,4 millones de tokens totales y longitudes p50=407, p90=2716, p99=9316 y máximo 16360 tokens. Ninguna muestra se truncó: las que superaban la ventana se descartaron y se reportaron (por ejemplo, 96 filas de `hermes_nocot`, 5 de `3dcodeverse`, 2 de `react_code`, 2 de `cot_physics`, 2 de `longwriter` y 1 de `cot_math`). Las fuentes incluyen `smartcode_fable`, `react_code`, `html_css_js_cot`, `cot_code_instruction`, `cot_math`, `cot_physics`, `agentic_trajectories`, `codeforces_cots`, `qwen35_toolcalling`, `vulcan`, `supra_cot`, `3dcodeverse`, `maple`, `webdev`, `nextjs`, `hermes_nocot`, `longwriter`, `writingprompts`, `combined_roleplay` y `claude_reasoning`, con topes de filas por fuente para equilibrar el dataset.

## Capacidades

- Generación de texto en formato largo y escritura creativa (fuentes `longwriter`, `writingprompts`, `combined_roleplay`).
- Razonamiento en cadena de pensamiento (CoT) en matemáticas, física y problemas de programación competitiva (`cot_math`, `cot_physics`, `codeforces_cots`, `claude_reasoning`).
- Generación y edición de código en múltiples lenguajes y frameworks: React, HTML/CSS/JS, Next.js, webdev y código general (`smartcode_fable`, `react_code`, `nextjs`, `webdev`).
- Soporte de tool calling y function calling, entrenado con la fuente `qwen35_toolcalling`.
- Razonamiento agéntico multi-paso, con trayectorias de agente (`agentic_trajectories`).
- Contexto largo real de hasta 16.384 tokens sin truncado durante el entrenamiento, lo que favorece tareas que requieren mantener documentos o conversaciones extensas.
- Capacidad de visión heredada del modelo base (la torre de visión está congelada, no se ha adaptado con este LoRA).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación con contexto de repositorio: el adaptador mantiene ventanas de hasta 16k tokens sin truncar, por lo que puede recibir varios ficheros de código y una instrucción en una sola pasada, algo útil para refactorizaciones que cruzan módulos.
- Generación de código frontend (React, Next.js, HTML/CSS/JS): el entrenamiento incluye fuentes específicas de estas tecnologías, lo que permite pedir componentes completos con su CoT asociado.
- Resolución de problemas de programación competitiva: las fuentes `codeforces_cots` y `cot_math` aportan cadenas de razonamiento paso a paso adecuadas para problemas algorítmicos con explicación.
- Agentes con tool calling: la fuente `qwen35_toolcalling` y las trayectorias agénticas permiten construir pipelines donde el modelo decide qué herramienta invocar y encadena varias llamadas.
- Escritura de documentos largos: `longwriter` y `writingprompts` habilitan la generación de artículos, informes o capítulos manteniendo coherencia a lo largo de miles de tokens.
- Tutoría de física y matemáticas: los CoT de física y matemáticas permiten explicaciones razonadas paso a paso, con la ventaja de que el modelo conserva el enunciado completo aunque sea extenso.
- Roleplay y conversación multi-turno: `combined_roleplay` entrena respuestas consistentes en diálogos largos, aprovechando la ventana de 16k para mantener el personaje y el historial.
- Análisis de documentos extensos con el modelo base: aunque el adaptador no añade visión nueva, la ventana de 16k permite pasar contratos, informes o logs completos sin trocear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la pérdida de evaluación del entrenamiento (entropía cruzada ponderada por tokens, solo asistente): 0,3211 en el primer checkpoint y 0,293 en el último. No hay cifras de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador por sí solo ocupa 0,4 GB; el modelo base en bf16 ronda los 18-19 GB, y en 4-bit NF4 aproximadamente 5-6 GB, más el overhead de activaciones y KV cache para 16k tokens.
- GPU recomendadas: RTX 4090 de 24 GB (el propio entrenamiento cupo con un pico de 19,96 GiB en 4-bit NF4); para bf16 completo se recomienda A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización 4-bit; en GPUs de 16 GB probablemente requiera cuantización adicional o reducir la longitud de contexto.
- Opciones de despliegue: el autor documenta carga con `transformers` (versión 5.18.0, por el uso de `Qwen3_5ModelOutputWithPast`, eliminado en 5.26+) y `peft`. Para servido en producción no hay receta publicada; vLLM, TGI o llama.cpp no están confirmados como compatibles con el código remoto del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `dionaditya/sensenova-loop-9b-longctx-lora` | 9,4B (base) + LoRA r=32 | 16.384 | Apache 2.0 | Adaptador LoRA sobre SenseNova-Loop-9B; entrenado en RTX 4090 |
| `sensenova/SenseNova-Loop-9B` (base) | 9,4B | no disponible | Apache 2.0 | Modelo base híbrido Qwen3.5 sin el ajuste de contexto largo |
| Qwen3.5 (familia base) | ~9B en variantes similares | no disponible | Apache 2.0 (según variante) | Arquitectura de referencia sobre la que se construye SenseNova-Loop-9B |
| Otros adaptadores LoRA de contexto largo sobre modelos ~9B | variable | variable | variable | No se dispone de comparativa concreta en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del adaptador frente a alternativas; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre un modelo base, hereda los sesgos de este.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el ajuste en CoT y escritura larga puede incrementar la verbosidad y el riesgo de afirmaciones no verificadas.
- Limitaciones de contexto: la ventana es de 16.384 tokens y las muestras que la superaban se descartaron en entrenamiento (por ejemplo, 96 filas de `hermes_nocot`), por lo que el modelo no ha visto ejemplos más largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el código remoto deben cumplir también su propia licencia; conviene revisar la del repositorio `sensenova/SenseNova-Loop-9B`.
- Dependencia de versión: requiere `transformers==5.18.0` por el uso de `Qwen3_5ModelOutputWithPast`, eliminado en 5.26+; versiones más recientes romperán la carga.
- Uso de código remoto: la carga exige `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo base.
- Solo se adaptan capas de texto: la torre de visión, el `lm_head` y los embeddings están congelados, por lo que las capacidades de visión no se han mejorado con este LoRA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.
- No se han publicado benchmarks estándar, por lo que no se puede garantizar el rendimiento en producción sin evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dionaditya/sensenova-loop-9b-longctx-lora
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Código de entrenamiento: https://github.com/dionaditya/snl-loop-lora
