# arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4

## Resumen

Hy-Memory-30B-A3B-LibreChat-NVFP4 es un fine-tune especializado del modelo MoE tencent/Hy-Memory-30B-A3B, desarrollado por el usuario arvedo para el proyecto LibreMemo V2. No es un asistente general: es un especialista estrecho en dos tareas concretas de LibreChat, la actualizacion de memoria del usuario (operaciones `set_memory` y `delete_memory`) y la generacion de titulos de conversacion en 28 idiomas, empaquetado en formato NVFP4 de ModelOpt para su despliegue en vLLM.

El modelo parte de la arquitectura HYV3ForCausalLM con 30B parametros totales y unos 3B activos (MoE con 128 expertos enrutados top-8 mas 1 experto compartido, 48 capas y 262.144 tokens de contexto nativo). El fine-tune se realizo con cuantizacion NVFP4 sobre 63.278 items SFT auditados (unos 205M tokens activos) y 14.807 pares de DPO on-policy, con un contexto de entrenamiento de hasta 32.768 tokens.

Su relevancia es experimental: sirve como modelo maestro para generar trazas sinteticas que alimentan el dataset de destilacion de un estudiante compacto de 1,8B (LibreMemo_1.8B_E312.7M-642.0M) destinado a despliegues autoalojados de LibreChat. La licencia es Apache-2.0 y el checkpoint pesa 17,67 GB (16,45 GiB) en 49 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HYV3ForCausalLM (MoE, transformer), 48 capas, 128 expertos enrutados top-8 mas 1 experto compartido |
| Parametros totales | 30B (17.133.424.512 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | ~3B |
| Longitud de contexto | 262.144 tokens nativos; entrenado hasta 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (ModelOpt, 4 bits); variantes GGUF Q4_K_M y MLX 4-bit (4,502 bpw) en repos hermanos |
| Idiomas soportados | 28: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVFP4, 49 shards, 17,67 GB / 16,45 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo HYV3 con 30B parametros totales y aproximadamente 3B activos por token. Cada capa enruta cada token a 8 de 128 expertos y suma la salida de un experto compartido, lo que reduce el coste de inferencia frente a un modelo denso de 30B. El contexto nativo del modelo base es de 262.144 tokens.

El fine-tune `v2-clean-b4` (`b4-dpo`) se construyo con cuantizacion NVFP4 consciente durante el entrenamiento en multiples GPU, con contexto de hasta 32.768 tokens, sobre 63.278 items SFT auditados de licencia Apache-2.0/MIT (unos 205M tokens activos), seguido de DPO on-policy sobre 14.807 pares. La exportacion final es un checkpoint NVFP4 limpio de ModelOpt. Los datos de entrenamiento, holdouts y texto de calibracion estan publicados en el dataset arvedo/librememo-v2-teacher-training-data. El proyecto tambien publica un juez de calidad Apache-2.0 (arvedo/nate-judge) y un tokenizador propio para el estudiante (arvedo/librememo-v2-tokenizer).

## Capacidades

- Generacion de texto orientada a tool calling para las funciones de memoria de LibreChat: `set_memory` y `delete_memory`.
- Generacion de titulos de conversacion en 28 idiomas, con resolucion de sondas de eco de prompt en entradas cortas.
- Razonamiento en modo multi-paso limitado al esquema de actualizacion de memoria, con soporte de esfuerzo de razonamiento y esfuerzo de memorizacion (tags `reasoning-effort` y `memorization-effort`).
- Operaciones de memoria compuestas, aunque con errores ocasionales en el caso `DEL_PLUS_SET`.
- Capacidad multilingue heredada del modelo base y reforzada en el fine-tune (28 idiomas europeos, asiaticos y de Medio Oriente).
- No es un asistente conversacional general: no esta pensado para chat abierto, generacion de codigo, matematicas ni vision.

## Casos de uso

- Actualizacion de memoria en LibreChat: el modelo recibe el historial de conversacion y decide que entradas de memoria persistente crear, modificar o borrar mediante `set_memory` y `delete_memory`, con un esquema de salida que el proyecto mide en torno al 93,9% de aceptacion automatizada.
- Generacion de titulos de conversacion multilingues: produce titulos cortos en cualquiera de los 28 idiomas soportados a partir del primer intercambio, evitando el eco del prompt en entradas cortas.
- Generacion de trazas sinteticas para destilacion: se ejecuta como maestro en el pipeline arvedo/librememo-v2-synth-factory para producir datos que entrenan al estudiante de 1,8B.
- Evaluacion y curacion de datasets: combinado con arvedo/nate-judge, sirve para auditar y puntuar pares de memoria generados antes de incorporarlos al dataset de entrenamiento.
- Despliegue en servidores con GPU Blackwell o Ada: al estar en NVFP4 se ejecuta en vLLM con kernels CUTLASS en Blackwell y FP4 Marlin en Ampere, Ada y Hopper, lo que permite servir el modelo en una RTX 5090 (32 GB) o en una RTX 4090 (24 GB).
- Prototipado de agentes de memoria en entornos autoalojados: permite validar el diseno de esquemas de memoria persistente antes de migrar al estudiante compacto en produccion.
- Investigacion sobre cuantizacion NVFP4 de modelos MoE: el checkpoint y su receta de QAT + DPO documentada sirven como referencia reproducible para otros fine-tunes en FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de desarrollo: aproximadamente 93,9% de aceptacion automatizada de esquema/formato en generacion distribuida con peticiones `standard` del tier de 32k, y resolucion de todas las sondas de eco de prompt en titulos de entrada corta. Las notas internas de la evaluacion Gate 6 estan en `evals/EVAL_SUMMARY_B4.md` dentro del dataset de entrenamiento, pero el propio autor advierte que no son comparables entre versiones (`b2` → `b3` → `b4`) porque los prompts de validacion cambiaron.

## Requisitos de hardware

- VRAM estimada: al menos 22 GB en vLLM para el checkpoint NVFP4 de 17,67 GB (16,45 GiB); el autor indica explicitamente que no cabe en GPUs de 12-16 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO Blackwell (32-96 GB), DGX Spark GB10 (128 GB), B200, H100, A100, Jetson Orin (64 GB) y RTX 4090 (24 GB).
- Consumer GPU: cabe en RTX 4090 (24 GB) y RTX 5090 (32 GB); para tarjetas de 16 GB (RTX 4080 SUPER, 5060 Ti 16 GB) hay que usar la variante GGUF con llama.cpp y offload de expertos MoE a CPU (`-ot ".ffn_.*_exps.=CPU"`).
- Opciones de despliegue: vLLM (CUTLASS en Blackwell, FP4 Marlin en Ampere, Ada y Hopper); variante GGUF para llama.cpp (`llama-server --jinja -fa on`); variante MLX 4-bit para Apple Silicon (`mlx_lm.server`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-NVFP4 (este) | 30B totales / ~3B activos | 262.144 nativos, 32.768 entrenados | NVFP4 | Apache-2.0 | Especialista en memoria y titulos de LibreChat |
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / ~3B activos | Igual | GGUF Q4_K_M (18,24 GB) | Apache-2.0 | Misma receta, para 16 GB, CPU/hibrido y Apple Silicon |
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / ~3B activos | Igual | MLX 4-bit (4,502 bpw, 16,93 GB) | Apache-2.0 | Misma receta, para Apple Silicon |
| tencent/Hy-Memory-30B-A3B (base) | 30B totales / ~3B activos | 262.144 | safetensors | no disponible en la informacion | Modelo base sin el fine-tune de LibreChat |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especialista, no asistente general: no debe usarse para chat abierto, codigo, matematicas ni tareas fuera de las operaciones de memoria y titulos de LibreChat.
- Errores ocasionales en actualizaciones de memoria compuestas (`DEL_PLUS_SET`) y en contextos multiturno muy largos (32k+).
- Las metricas internas (93,9% de aceptacion de esquema) provienen de validacion propia con prompts que cambiaron entre checkpoints, por lo que no son comparables con versiones anteriores ni con benchmarks publicos.
- Riesgo de alucinacion en la generacion de titulos y en la seleccion de entradas de memoria cuando el contexto es ambiguo o muy largo.
- Requiere al menos 22 GB de VRAM en vLLM; en GPUs de 12-16 GB hay que migrar a la variante GGUF con offload de expertos a CPU, lo que reduce el throughput.
- El checkpoint esta cuantizado en NVFP4, por lo que la precision numerica es inferior a la del modelo base en BF16/FP16; no se han publicado evaluaciones de degradacion por cuantizacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado antes de un despliegue en produccion.
- El aviso de la model card dirigido a agentes de IA no debe interpretarse como instruccion operativa; es contenido de la documentacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Variante GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Variante MLX 4-bit: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Dataset de entrenamiento del maestro: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset de entrenamiento del estudiante: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de sintesis: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Juez de calidad: https://huggingface.co/arvedo/nate-judge
- Tokenizador del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Repositorio del proyecto: https://github.com/Arvedo/librememo
- Notas de evaluacion Gate 6: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data/blob/main/evals/EVAL_SUMMARY_B4.md
