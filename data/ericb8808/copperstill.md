# EricB8808/copperstill

## Resumen

`copperstill` es un checkpoint de 4,54 mil millones de parametros en BF16 derivado de `Qwen/Qwen3.5-4B` (licencia Apache-2.0) y publicado por EricB8808. Se trata de un ajuste fino por destilacion de trayectorias de razonamiento verificadas generadas por el modelo profesor `Qwen/Qwen4-35B-A3B`, mediante un pipeline de SFT de parametros completos, seguido de WiSE-FT (con alpha = 0,35) y, finalmente, GRPO offline con recorte de objetivos servido por `llama-server`.

El objetivo es concentrar en un modelo de 4,54B capacidades de razonamiento matematico, resolucion de problemas y uso de herramientas propias de un profesor MoE de 35B, manteniendo el coste de inferencia de un modelo pequeno. Segun la model card, el macro promedio en la suite de evaluacion de 2.411 tareas pasa del 73,12% del modelo base al 84,20% del checkpoint final, cerrando el 69,2% de la brecha frente al profesor (89,14%).

Su relevancia actual radica en que demuestra que un ajuste fino selectivo (mezcla de pesos WiSE-FT + RL con GRPO) puede recuperar buena parte de las capacidades del profesor en matematicas (MATH-500 sube de 36,60% a 77,20%) sin degradar el tool calling (100% en `tool_eval_50`). No obstante, el propio autor advierte de una regresion moderada en codigo respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + Gated Attention (familia Qwen3.5, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal) y GGUF `Q4_K_M` (2,741 GB, publicado en el repo `copperstill-GGUF`); el profesor se evalua en `UD-Q4_K_XL` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (repo de 9,1 GB); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura hibrida de Qwen3.5, que combina capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) con capas de Gated Attention clasica, y expone los modulos `model.language_model.layers.*` y `model.visual.*` de la clase `Qwen3_5ForConditionalGeneration`. El checkpoint mantiene el tamano de 4,54B parametros del base `Qwen/Qwen3.5-4B`, sin cambios estructurales.

El proceso de entrenamiento se describe en tres fases: SFT de parametros completos sobre trayectorias de razonamiento verificadas producidas por `Qwen/Qwen4-35B-A3B` (`round1_sft`, alpha = 1,00); interpolacion WiSE-FT con alpha = 0,35 (`round1_wise35`); y una etapa de GRPO offline con recorte de objetivos servida mediante `llama-server` (`round1_grpo`). En las ablaciones publicadas, el macro promedio evoluciona de 76,67% (SFT) a 82,76% (alpha = 0,50), 83,75% (alpha = 0,35) y 84,20% (GRPO seleccionado); una segunda ronda de GRPO "unpoisoned" (`round2_grpo`) arroja 83,83%. La destilacion es solo textual: la torre de vision queda congelada y sin modificar respecto al base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO (se emplea GRPO, no RLHF clasico).

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento por pasos (etiquetas think en la plantilla de chat del modelo).
- Razonamiento matematico: MATH-500 al 77,20% y GSM8K al 91,58% en BF16.
- Resolucion de problemas de codigo: HumanEval+ 84,76% y MBPP+ 67,46%.
- Tool calling / function calling: `tool_eval_50` al 100% en BF16 (92% en GGUF `Q4_K_M`).
- Soporte de agentes y razonamiento multi-paso, con tasas de bucle reducidas segun el autor (si bien el bucle en HumanEval+ es del 24,4%).
- Capacidades multilingues limitadas al ingles segun los metadatos de idioma.
- La arquitectura incluye modulos visuales heredados del base, pero con el tower de vision congelado y sin entrenar: no debe asumirse mejora en tareas de imagen.

## Casos de uso

- Atencion al cliente automatizada en ingles: conversaciones multi-turno con formato de chat y tool calling fiable (100% en la evaluacion de herramientas) para integraciones con APIs de pedidos o tickets.
- Tutoria y resolucion paso a paso de problemas de matematicas: MATH-500 del 77,20% y GSM8K del 91,58% lo hacen util para generacion de explicaciones interactivas con razonamiento explicito.
- Asistente de codigo en entornos offline con GGUF `Q4_K_M` (2,741 GB): ejecutable en portatil de 16 GB con `llama-server`, para autocompletado y explicacion de fragmentos, asumiendo la regresion en HumanEval+ respecto al base.
- Pipelines de agentes herramienta-a-herramienta: al mantener tool calling al 100% en BF16, puede orquestar llamadas encadenadas a APIs y resumir resultados.
- Destilacion y ajuste fino posterior: el checkpoint sirve como base ya "densificada" en razonamiento, reduciendo el volumen de datos necesario en un segundo ciclo de SFT o RL.
- Evaluacion comparativa de tecnicas de RL en laboratorio: con ablaciones publicadas (SFT, WiSE-FT, GRPO) y dataset abierto (`copperstill-dataset`), es una referencia reproducible de GRPO offline.
- Extraccion de soluciones verificables en dominios acotados (aritmetica, algebra basica) con salidas JSON mediante tool calling.

## Benchmarks y rendimiento

Suite bloqueada de la fase 1, 2.411 tareas, `max_tokens = 3072`:

| Modelo | HumanEval+ | MBPP+ | MATH-500 | GSM8K | tool_eval_50 | Macro avg | Brecha cerrada |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor (`Qwen/Qwen4-35B-A3B`, `UD-Q4_K_XL`) | 90,24% | 73,28% | 88,80% | 93,40% | 100,00% | 89,14% | 100,0% |
| Base (`Qwen/Qwen3.5-4B`, BF16) | 87,20% | 70,90% | 36,60% | 70,89% | 100,00% | 73,12% | 0,0% |
| `copperstill` (BF16, `round1_grpo`) | 84,76% | 67,46% | 77,20% | 91,58% | 100,00% | 84,20% | 69,2% |
| `copperstill` (`Q4_K_M` GGUF, 2,741 GB) | 79,27% | 67,72% | 72,20% | 91,21% | 92,00% | 80,48% | 45,9% |

Ablaciones publicadas (macro promedio):

| Variante | Macro avg | Notas |
|---|---:|---|
| `round1_sft` (alpha = 1,00) | 76,67% | SFT de parametros completos |
| `round1_wise50` (alpha = 0,50) | 82,76% | MATH-500 78,40% |
| `round1_wise35` (alpha = 0,35) | 83,75% | MBPP+ 71,43%, GSM8K 92,42% |
| `round1_grpo` (seleccionado) | 84,20% | tool_eval_50 100%, menores tasas de bucle |
| `round2_grpo` | 83,83% | MBPP+ 69,84%, GSM8K 92,42% |

## Requisitos de hardware

- BF16: 4,54B parametros, aproximadamente 9,1 GB solo en pesos, mas activaciones y cache KV; requiere en torno a 11-13 GB de VRAM para inferencia en contexto moderado (estimacion basada en el tamano del checkpoint, no publicada en la model card).
- GGUF `Q4_K_M`: 2,741 GB de pesos, encaja comodamente en GPUs de consumo de 8 GB o en un portatil de 16 GB de RAM; el autor indica explicitamente que las GGUF estan pensadas para un portatil de 16 GB.
- GPU recomendadas: A100/H100 para BF16 con contexto y lotes altos; RTX 4090 (24 GB) permite BF16 holgado; RTX 3090 (24 GB) y RTX 4060 Ti/4070 de 16 GB son adecuadas con `Q4_K_M`.
- Despliegue: `transformers` con `Qwen3_5ForConditionalGeneration` (uso indicado por el autor, parametros de generacion `temperature=0.6`, `top_p=0.95`, `top_k=20`); GGUFs con `llama-server` (empleado en el entrenamiento por GRPO); vLLM, TGI y Ollama son compatibles con formatos safetensors/GGUF si la arquitectura Qwen3.5 esta soportada en la version en uso.
- Latencia y throughput: no disponibles. El autor cita una evaluacion con `max_tokens=3072` y recomienda aumentar el limite para reducir truncamientos (la precision no truncada ronda el 93% en HumanEval+, MATH-500 y GSM8K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico | Codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `EricB8808/copperstill` | 4,54B | No disponible | MATH-500 77,20%; GSM8K 91,58% | HumanEval+ 84,76%; MBPP+ 67,46% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| `Qwen/Qwen3.5-4B` (base) | 4,54B | No disponible | MATH-500 36,60%; GSM8K 70,89% | HumanEval+ 87,20%; MBPP+ 70,90% | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (profesor) | 35B (MoE A3B) | No disponible | MATH-500 88,80%; GSM8K 93,40% | HumanEval+ 90,24%; MBPP+ 73,28% | No disponible | No disponible |

## Limitaciones y advertencias

- Regresion moderada en codigo respecto al base: HumanEval+ baja de 87,20% a 84,76% y MBPP+ de 70,90% a 67,46%.
- Mayor tasa de bucles en HumanEval+: 24,4% frente al 10,4% del base con `max_tokens=3072`; conviene ampliar el presupuesto de tokens y usar deteccion de repeticiones en produccion.
- Truncamiento: la precision no truncada ronda el 93% en HumanEval+, MATH-500 y GSM8K; con el limite de 3072 se pierden algunos resultados.
- Destilacion solo textual: la torre de vision esta congelada y no se ha ajustado, por lo que no se esperan mejoras en tareas de imagen.
- Solo ingles segun los metadatos; no debe asumirse rendimiento multilingue.
- No se ha realizado evaluacion formal de seguridad ni red-team; el autor desaconseja su despliegue sin supervisacion en entornos de alto riesgo.
- Sin datos de contexto maximo, sesgos conocidos ni evaluacion de robustez en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y conservacion del aviso; sin embargo, el usuario debe verificar igualmente las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EricB8808/copperstill
- GGUFs cuantizados: https://huggingface.co/EricB8808/copperstill-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/EricB8808/copperstill-dataset
- Repositorio GitHub: https://github.com/EricVision8808/copperstill
- System card: SYSTEM_CARD.md (en el repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo profesor: https://huggingface.co/Qwen/Qwen4-35B-A3B
