# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen
SakThai Context 3B Tools SFT v1 es un adaptador LoRA de tipo PEFT, desarrollado por el usuario Nanthasit, que afina el modelo base Qwen/Qwen2.5-3B-Instruct para tareas de function calling, tool use y selección de herramientas en entornos agenticos, con soporte bilingüe inglés y tailandés. Resuelve el problema de convertir un modelo generalista de 3B parámetros en un asistente especializado en llamadas a herramientas, manteniendo el peso del adaptador en apenas 0,3 GB. Su relevancia radica en que permite ejecutar un agente de herramientas en hardware de consumo, aunque el propio autor advierte de que no supera a su modelo base en BFCL v3.

El adaptador se presenta en formato safetensors/bfloat16 y está pensado para desplegarse con vLLM, incluyendo soporte declarado de multi-LoRA. La model card incluye una corrección de estado que indica que el modelo no supera a Qwen2.5-3B-Instruct en llamadas a herramientas con BFCL v3 (68,8 % de AST frente al 84,1 % del base), y que la licencia real es Qwen Research License, de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-3B-Instruct |
| Parametros totales | Modelo base de 3B; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (formato safetensors); GGUF no disponible para este adaptador |
| Idiomas soportados | Inglés y tailandés (en, th) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (adaptador LoRA, 0,3 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. No se dispone de información sobre la longitud de contexto del modelo base en la documentación proporcionada, ni sobre el número exacto de tokens de entrenamiento ni de la composición del dataset. El adaptador se entrenó mediante SFT (supervised fine-tuning) usando el dataset `Nanthasit/sakthai-cycle-suite-v1`.

La model card menciona que el despliegue se apoya en vLLM con soporte multi-LoRA, lo que permite servir simultáneamente el adaptador junto a otros sobre el mismo modelo base. No se especifican detalles sobre RLHF, DPO ni innovaciones técnicas adicionales del adaptador.

## Capacidades
- Selección de herramientas y function calling en inglés y tailandés.
- Razonamiento multi-turno orientado a agentes: el modelo gestiona conversaciones prolongadas seleccionando la herramienta adecuada en cada turno.
- Manejo de llamadas paralelas y múltiples herramientas en una misma consulta.
- Detección de irrelevancia: el modelo identifica consultas que no requieren ninguna herramienta, tanto con herramientas proporcionadas como sin ellas.
- Capacidades de generación de texto y conversación bilingüe (en, th) heredadas del modelo base.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso, según los tags declarados (agentic, tool-use).
- Capacidades multilingües: inglés y tailandés.
- Modo de pensamiento (thinking mode), visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- **Asistentes de atención al cliente en tailandés e inglés**: usando el adaptador sobre Qwen2.5-3B-Instruct, el modelo selecciona herramientas como consulta de pedido o gestión de devoluciones, manteniendo conversaciones multi-turno en ambos idiomas.
- **Agentes de automatización de tareas internas**: el modelo permite enrutar consultas a APIs internas (calendario, correo, CRM) mediante function calling, con detección de llamadas irrelevantes para evitar invocaciones erróneas.
- **Despliegue multi-LoRA en vLLM**: el adaptador puede servirse junto a otros adaptadores sobre un mismo modelo base, reduciendo la memoria total en producción.
- **Prototipado de agentes en hardware de consumo**: con 3B parámetros y un adaptador de 0,3 GB, permite ejecutar agentes locales en GPUs de consumo o en entornos de desarrollo limitados.
- **Evaluación de pipelines de tool calling**: útil en investigación para comparar selección de herramientas y argumentos en Bench v2 (500 filas) y BFCL v3 (1.240 filas).
- **Sistemas de enrutamiento de consultas**: el modelo clasifica si una petición requiere una herramienta, seleccionándola si procede, lo que sirve como capa previa en arquitecturas multi-agente.
- **Internacionalización de servicios para el mercado tailandés**: al proporcionar soporte en tailandés con function calling, cubre un nicho poco poblado por modelos de 3B.

## Benchmarks y rendimiento

Resultados declarados por el autor (accuracy) en SakThai Bench v2 (500 filas, multiset-selection-v2):

| Métrica | Valor |
|---|---|
| Overall Selection | 89,0 % |
| Overall Args (Strict) | 36,7 % |
| Partial Args | 52,3 % |
| Held-Out Tools Selection | 85,4 % |
| Multi-Turn Selection | 92,7 % |
| Simple Selection | 96,7 % |
| Simple Args | 36,0 % |
| Parallel Selection | 78,0 % |
| Parallel Args | 37,3 % |
| Irrelevance (Tools Provided) | 88,7 % |
| Irrelevance (No Tools) | 100,0 % |

Resultados declarados por el autor (accuracy) en BFCL v3 Non-Live AST + Irrelevance (1.240 filas):

| Métrica | Valor |
|---|---|
| Non-Live AST Selection (Macro 4) | 89,8 % |
| Non-Live AST Exact (Macro 4) | 68,8 % |
| Overall Selection (Micro 5) | 85,4 % |
| Overall AST (Micro 5) | 69,5 % |
| Simple Selection | 99,0 % |
| Simple AST | 84,5 % |
| Multiple Selection | 98,0 % |
| Multiple AST | 84,5 % |
| Parallel Selection | 84,0 % |
| Parallel AST | 56,0 % |
| Parallel Multiple Selection | 78,0 % |
| Parallel Multiple AST | 50,0 % |
| Irrelevance | 59,6 % |

Corrección del autor (25 de diciembre de 2026): el modelo no supera a su modelo base en llamadas a herramientas en BFCL v3. Con su propia plantilla de chat, Qwen2.5-3B-Instruct obtiene un 84,1 % de AST frente al 68,8 % de este adaptador; las puntuaciones del base en la tarjeta original se midieron con el prompt SakThai, penalizando a Qwen en unas 16 décimas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6-8 GB en bf16 sobre el modelo base de 3B; con cuantización del base a int8/int4 podría reducirse a 2-4 GB, aunque este adaptador no publica versiones GGUF.
- GPUs recomendadas: A100, H100 o L40S para producción con vLLM; RTX 4090 y RTX 3090 para inferencia de desarrollo.
- En GPU de consumo: cabe en RTX 3090, RTX 4090 y en GPUs de 16 GB como RTX 4080 o A6000; en 8 GB sería ajustado en bf16.
- Opciones de despliegue: vLLM con multi-LoRA (declarado en los tags); llama.cpp, Ollama y TGI no disponibles para el adaptador LoRA sin fusionar.
- Latencia y throughput estimados: no disponibles. El tamaño del repositorio (0,3 GB) indica que solo se distribuye el adaptador, no los pesos completos.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v1 (este) | 3B | LoRA adapter | 68,8 % | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1 % (plantilla de chat propia) | Qwen Research (para la variante 3B) | Hugging Face |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5 % | Qwen Research | Hugging Face + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6 % | Qwen Research | Hugging Face |

## Limitaciones y advertencias
- El rendimiento en llamadas a herramientas no supera al modelo base Qwen2.5-3B-Instruct con su plantilla nativa (68,8 % frente a 84,1 % de AST en BFCL v3).
- La exactitud de argumentos es baja: 36,7 % en SakThai Bench y 68,8 % en BFCL v3, lo que obliga a validar los argumentos generados en producción.
- La detección de irrelevancia en BFCL v3 es de 59,6 %, es decir, el modelo invoca herramientas en casos que no deberían requerir llamada en un 40 % de las ocasiones.
- Licencia Qwen Research: uso no comercial. El autor corrige explícitamente un error de la tarjeta anterior que declaraba Apache 2.0.
- No es un modelo de pesos completos: requiere cargar Qwen2.5-3B-Instruct y aplicar el adaptador; el despliegue en llama.cpp o Ollama no está soportado sin fusión previa.
- Riesgo de alucinación no cuantificado en la documentación disponible.
- Sesgos conocidos no documentados.
- Idiomas limitados a inglés y tailandés; el buen rendimiento en español no está garantizado.
- Los resultados de benchmarks no están verificados por un tercero (campo `verified: false` en el model-index).

## Enlaces
- [Hugging Face: Nanthasit/sakthai-context-3b-tools-sft-v1](https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1)
- [Modelo base: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [Licencia Qwen Research](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE)
- [Dataset: Nanthasit/sakthai-cycle-suite-v1](https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1)
- [Benchmark: Nanthasit/sakthai-bench-v2](https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2)
- [Resultados BFCL: eval_results/bfcl-calibration-3b](https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b)
- [BFCL v3: gorilla-llm/Berkeley-Function-Calling-Leaderboard](https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard)
- [Space: sakthai-leaderboard](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
- [Flagship: sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Balanceado: sakthai-context-1.5b-tools-sft-v7](https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7)
- [Edge: sakthai-context-0.5b-merged-v8](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8)
