# dionaditya/lfm25-8b-a1b-qlora-cot-code

## Resumen

`dionaditya/lfm25-8b-a1b-qlora-cot-code` es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base `LiquidAI/LFM2.5-8B-A1B`, un transformer de arquitectura MoE con 8,47 B de parametros totales y aproximadamente 1 B activos por token. El adaptador ha sido entrenado por el usuario dionaditya con el objetivo de mejorar el seguimiento de instrucciones en tareas de codigo, razonamiento con cadena de pensamiento y tool calling, ajustando el estilo y el formato de respuesta del modelo base sin modificar los expertos.

El entrenamiento se realizo en una unica NVIDIA V100 SXM3 de 32 GB con 5.453 conversaciones de entrenamiento y 287 de validacion, procedentes de 18 datasets publicos de Hugging Face normalizados a formato chat. El adaptador resultante ocupa 22,8 MB y contiene 5,70 M de parametros entrenables (0,069 % del total), con rango LoRA 16 y alpha 32 sobre 66 modulos lineales.

Su relevancia radica en que demuestra un flujo de ajuste eficiente en hardware Volta (sin bf16 nativo) para un MoE de 8 B, y en que documenta con transparencia los limites del enfoque: los 7,75 B de parametros de expertos permanecen congelados en fp16 y no reciben adaptadores, por lo que el LoRA cambia formato y estilo pero no especializa el conocimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (LFM2, modelo base LiquidAI/LFM2.5-8B-A1B) |
| Parametros totales | 8,47 B (modelo base); adaptador LoRA de 5,70 M entrenables |
| Parametros activos | ~1 B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con secuencias de 2048 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (entrenamiento); GGUF F16 y Q4_K_M anunciados en el repo; fp16 para el modelo fusionado |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | LFM Open License v1.0 (licencia `other` en Hugging Face); los datasets de entrenamiento conservan sus licencias propias |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (F16 y Q4_K_M, si se suben), modelo fusionado en fp16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de LiquidAI con 8,47 B de parametros totales y aproximadamente 1 B activos por token. Cada capa almacena 32 expertos como tensores `nn.Parameter` tridimensionales (`experts.gate_up_proj [32, 3584, 2048]` y `experts.down_proj [32, 2048, 1792]`). El adaptador se entreno con QLoRA sobre el modelo base cuantizado a 4 bits NF4 con doble cuantizacion y computo en fp16, con LoRA de rango 16 y alpha 32 aplicado a 66 modulos lineales descubiertos automaticamente: `out_proj` (24), `in_proj` (18), `q_proj`, `k_proj` y `v_proj` (6 cada uno) y `w1`, `w2`, `w3` (2 cada uno).

El entrenamiento uso 5.453 conversaciones de entrenamiento y 287 de validacion, con longitud de secuencia 2048, batch 1 con acumulacion de gradiente 8, gradient checkpointing, optimizador `paged_adamw_8bit`, learning rate 1,5e-5 con scheduler coseno, warmup del 3 %, `max_grad_norm` 0,3 y una epoca. Los datos provienen de 18 datasets publicos de Hugging Face normalizados a formato chat y deduplicados por SHA-256, con bloques de etiquetas think limitados a 384 tokens. Las categorias incluyen instrucciones de codigo (SmartCode-Fable CoT, react-code-instructions, html-css-js-cot, CoT_code_instruction, vulcan, WebDev, Next.js, maple, 3dcodeverse), razonamiento (COT-Dataset-Math, CoT-Physics, Supra-Reasoning-CoT, codeforces-cots), agentes y herramientas (agentic-coding-trajectories, qwen3.5-toolcalling, hermes-agent-NoCOT) y commits de edicion de ficheros (commitpackft en TypeScript, JSX, JS y HTML).

La innovacion tecnica destacable es el propio proceso de ajuste: bitsandbytes solo cuantiza capas `nn.Linear`, por lo que los 7,75 B de parametros de expertos (14,44 GiB) permanecen en fp16 y sin adaptadores. Ademas, en Volta fue necesario desactivar los kernels de hub (`USE_HUB_KERNELS=0`), parchear el dispatcher MoE de transformers y forzar `experts_implementation = "eager"`. El resultado del entrenamiento fue una perdida final de entrenamiento de 0,8802 y una perdida de evaluacion de 0,8853, con un pico de VRAM de 17,50 GiB de 31,7 y un rendimiento medio de 15,4 s por paso durante 682 pasos (2,92 horas).

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (bloques de etiquetas think acotados a 384 tokens durante el entrenamiento).
- Generacion de codigo en Python, TypeScript, JavaScript, JSX y HTML, con enfasis en respuestas directas y en formato solicitado.
- Tool calling y function calling, con datos de entrenamiento especificos de trayectorias agenticas y llamadas a herramientas.
- Razonamiento multi-paso y flujos de agente, mediante el dataset agentic-coding-trajectories.
- Edicion de ficheros y generacion de commits de codigo (commitpackft).
- Razonamiento matematico y de fisica (COT-Dataset-Math, CoT-Physics, codeforces-cots).
- Capacidad de control del formato de salida: el adaptador reduce la deliberacion en prompts que exigen JSON o codigo.
- Multilingue: no disponible; la model card solo declara ingles.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en pipelines de desarrollo: el adaptador esta entrenado con instrucciones de codigo y commits de edicion, por lo que puede integrarse en un asistente de autocompletado o de generacion de funciones dentro de un IDE, emitiendo codigo ejecutable en lugar de deliberaciones largas.
- Agentes de edicion de repositorio: los datos de agentic-coding-trajectories y commitpackft permiten usar el modelo como planificador de cambios en ficheros TypeScript y JavaScript dentro de un flujo multi-paso con herramientas.
- Tool calling en asistentes conversacionales: el modelo puede emitir llamadas a funciones estructuradas en JSON, util para enrutar peticiones a APIs internas en un backend de atencion al cliente.
- Razonamiento matematico asistido: los datasets de CoT matematico y de fisica lo hacen adecuado para un tutor o verificador que muestre el desarrollo antes de la respuesta final.
- Generacion de paginas web y componentes frontend: los datasets html-css-js-cot y Next.js permiten usarlo para prototipar componentes con HTML, CSS y JavaScript a partir de una descripcion.
- Evaluacion de respuestas con formato estricto: en tareas que exigen JSON puro, el adaptador reduce el numero de tokens de deliberacion y evita bloques think innecesarios, lo que simplifica el parseo en produccion.
- Investigacion sobre ajuste eficiente de MoE: sirve como referencia reproducible para entrenar LoRA sobre modelos MoE en GPUs Volta de 32 GB con QLoRA en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de entrenamiento y una prueba de humo cualitativa:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 0,8802 |
| Perdida de evaluacion (287 conversaciones) | 0,8853 |
| VRAM pico durante entrenamiento | 17,50 GiB de 31,7 |
| Rendimiento de entrenamiento | 15,4 s/paso (682 pasos, 2,92 h) |
| Inferencia en V100 fp16, greedy, con adaptador fusionado | 13 tok/s |
| Inferencia en V100 fp16, greedy, modelo base | 16,5 tok/s |

Prueba de humo comparativa (greedy, fp16 en V100):

| Prompt | Modelo base | Con adaptador |
|---|---|---|
| "Return only JSON: the capital of Japan and its population." | 270 tokens de etiquetas think, JSON despues del bloque | 25 tokens, solo JSON, sin bloque think |
| "Write a Python function that returns the second largest number in a list." | Seguia deliberando al llegar al limite de 1600 tokens, sin codigo | Codigo O(n) funcional emitido a los 1308 tokens |
| Problema de tren (120 km en 1,5 h, 90 km en 1 h) | Correcto (84 km/h), 307 tokens | Correcto (84 km/h), 481 tokens |
| "Say hello in one word." | Ignora la restriccion, delibera mas de 120 tokens | Mismo fallo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento con QLoRA 4 bits alcanzo un pico de 17,50 GiB, y el modelo fusionado en fp16 ocupa 15,79 GiB, por lo que la inferencia en fp16 requiere del orden de 16-18 GB de VRAM.
- GPU recomendadas: NVIDIA V100 SXM3 de 32 GB (validada por el autor), A100, H100; en consumer, una RTX 4090 de 24 GB puede alojar el modelo fusionado en fp16 o el adaptador sobre el base cuantizado en 4 bits.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores con cuantizacion 4 bits o fp16; en tarjetas de 16 GB seria necesario usar GGUF Q4_K_M.
- Opciones de despliegue: transformers con PEFT y bitsandbytes (flujo documentado), llama.cpp o MLX mediante los GGUF F16 y Q4_K_M anunciados, y servidores compatibles con endpoints de Hugging Face (`endpoints_compatible`).
- En hardware Volta es obligatorio desactivar los kernels de hub (`USE_HUB_KERNELS=0`) y parchear el dispatcher MoE de transformers para usar la implementacion eager.
- Latencia y throughput estimados: 13 tok/s en V100 fp16 greedy con el adaptador fusionado y 16,5 tok/s con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dionaditya/lfm25-8b-a1b-qlora-cot-code | 8,47 B totales, ~1 B activos (adaptador de 5,70 M) | No disponible | Sin benchmarks publicos; perdida de evaluacion 0,8853 | LFM Open License v1.0 | Hugging Face, 342 descargas |
| LiquidAI/LFM2.5-8B-A1B | 8,47 B totales, ~1 B activos | No disponible | Base del adaptador; sin datos de benchmarks en la informacion | LFM Open License v1.0 | Hugging Face |
| Adaptadores LoRA genericos sobre LFM2.5 | Depende del adaptador | No disponible | No disponible | Depende del autor | Hugging Face |

La comparativa con alternativas de la misma categoria (adaptadores LoRA para codigo y CoT sobre MoE de 8 B) no esta disponible en la informacion proporcionada. Frente al modelo base, el adaptador mejora el cumplimiento de formato y la emision de codigo, a costa de un aumento aproximado del 50 % en tokens de deliberacion en prompts de razonamiento y de una ligera caida de velocidad (13 frente a 16,5 tok/s).

## Limitaciones y advertencias

- Los 7,75 B de parametros de expertos estan congelados y no reciben adaptadores: el LoRA modifica estilo, formato y seguimiento de instrucciones, pero no especializa el conocimiento del modelo.
- El adaptador incrementa en torno a un 50 % los tokens de deliberacion en prompts de razonamiento, lo que aumenta la latencia y el coste en produccion.
- No corrige fallos de seguimiento de instrucciones que ya tiene el modelo base, como el caso de trivia con restriccion de longitud.
- Sesgos conocidos: no disponibles; los sesgos del modelo base y de los 18 datasets de entrenamiento se heredan sin mitigacion documentada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el entrenamiento con datos de CoT y codigo no garantiza verificacion factual.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: el modelo base se distribuye bajo LFM Open License v1.0 y cada dataset de entrenamiento conserva su licencia propia; es necesario revisar ambas antes de redistribuir o usar comercialmente.
- El adaptador se entreno con una unica epoca y 5.453 conversaciones, un volumen reducido que limita la generalizacion.
- En hardware Volta requiere parches manuales del dispatcher MoE y desactivar los kernels de hub, lo que complica el despliegue reproducible.
- Los ficheros GGUF y el modelo fusionado se anuncian como "si se suben"; su disponibilidad real en el repositorio no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/dionaditya/lfm25-8b-a1b-qlora-cot-code
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Codigo de entrenamiento: https://github.com/dionaditya/lfm25-v100-qlora
- Licencia LFM Open License v1.0: no disponible como enlace directo en la informacion proporcionada
