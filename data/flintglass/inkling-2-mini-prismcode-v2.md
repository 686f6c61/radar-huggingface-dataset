# flintglass/Inkling-2-Mini-PrismCode-v2

## Resumen

Inkling-2-Mini-PrismCode-v2 es un ajuste fino por aprendizaje por refuerzo (RLVR) del modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por Flintglass Labs. El modelo está especializado en generación de código Python verificado por ejecución: cada recompensa del entrenamiento proviene de ejecutar las soluciones candidatas en un sandbox aislado de Python 3 contra suites de tests estrictas. El resultado es un modelo de aproximadamente 26.400 millones de parámetros que mejora de forma notable sobre su base en tareas algorítmicas difíciles, manteniendo la licencia Apache-2.0 del modelo original.

La propuesta técnica es deliberadamente austera: cero SFT sintético y cero destilación de modelos propietarios. Solo GRPO on-policy con recompensa binaria de ejecución, lo que reduce el riesgo de contaminación por datos generados y abarata el pipeline. Según la model card, el ajuste consigue un salto de +42,66 puntos en el benchmark OOD `PrismCode-Hard` (de 25,27 % a 67,93 %) y un 89,63 % en `HumanEval+` estricto, generando además un 44 % menos de tokens que el modelo base.

Es relevante ahora porque demuestra que el RLVR puro sobre un modelo pequeño-medio puede competir en código algorítmico con modelos mucho mayores, y porque publica el corpus de entrenamiento, el adaptador LoRA y cuantizaciones GGUF, facilitando su reproducción y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE), según modelo base `Inkling-2-Mini` |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M`, `Q6_K` (repo separado); pesos completos en BF16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, adaptador LoRA PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini`, descrita en la model card como un transformer MoE con mecanismo de bucle (`inkling2_loop`), con pesos fusionados en BF16 y un adaptador LoRA PEFT independiente incluido en el repositorio. No se detallan en la información disponible el número de parámetros activos, la composición exacta del dataset del modelo base ni la longitud de contexto nativa.

El ajuste se realizó con GRPO on-policy con recorte tipo PPO: ratio `r=32`, 40 pasos, `K=8` rollouts por prompt y una mezcla 50/50 de tareas Python permisivas y tareas del corpus `flintglass/PrismCode-Hard-Corpus` con oráculos diferenciales. La recompensa es puramente de ejecución en un sandbox `python3 -I`: `+1.0` si pasa los tests, `-0.15` si hay error de sintaxis. No hay SFT sintético ni destilación de modelos propietarios. La evaluación usa `temperature=0.0`, `reasoning_effort=0.0` y la secuencia de parada `<|content_model_end_sampling|>`. Parte del entrenamiento usa `nvidia/OpenCodeInstruct`, sujeto a atribución CC BY 4.0.

## Capacidades

- Generación de código Python: funciones algorítmicas, estructuras de datos y problemas de entrevista técnica, con formato de bloque de código único.
- Razonamiento paso a paso en problemas de programación, con modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Verificación implícita por ejecución: entrenado para producir soluciones que pasan tests estrictos, no solo código plausible.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.
- Multilingüe limitado: solo inglés declarado.
- Capacidad de generar código más conciso: 44 % menos tokens de media que el base.

## Casos de uso

- Generación de funciones Python en producción: el modelo produce soluciones verificadas contra tests, adecuado para autocompletar o generar utilidades algorítmicas en pipelines de CI/CD donde se ejecutan tests automáticos antes de fusionar.
- Resolución de problemas de entrevista técnica y evaluación: su rendimiento en `HumanEval+` y `MBPP+` lo hace útil como generador de soluciones de referencia o como evaluador de candidatos en plataformas de coding.
- Asistente de refactorización algorítmica: dado que genera menos tokens y código más directo, encaja en herramientas que reescriben funciones para mejorar complejidad o corregir edge cases detectados por tests.
- Generación de tests y casos límite: puede usarse para proponer suites de pruebas diferenciales sobre funciones existentes, aprovechando su entrenamiento con oráculos diferenciales.
- Despliegue local en estación de trabajo: con cuantización GGUF `Q4_K_M` y `llama.cpp` u Ollama, sirve como copiloto de código offline sin enviar código a la nube.
- Fine-tuning adicional sobre dominios específicos: al publicarse el adaptador LoRA y el corpus, un equipo puede continuar el ajuste con su propio conjunto de tareas verificadas por ejecución.
- Evaluación comparativa de modelos de código: sirve como referencia Apache-2.0 para medir el efecto del RLVR puro frente a SFT o destilación.

## Benchmarks y rendimiento

Resultados publicados en la model card (Pass@1, ejecución real, `temperature=0.0`):

| Benchmark | Tareas | Base | v1 | v2 | Delta vs base |
|---|---:|---:|---:|---:|---:|
| `HumanEval+` (EvalPlus Strict) | 164 | 81,10 % | 87,80 % | 89,63 % | +8,53 pts |
| `MBPP+` (EvalPlus Strict) | 378 | 79,37 % | 78,84 % | 79,37 % | +0,00 |
| `EvalPlus` Strict Macro | 542 | 80,23 % | 83,32 % | 84,50 % | +4,27 pts |
| OOD `PrismCode-Hard` (8.214 asserts) | 368 | 25,27 % | — | 67,93 % | +42,66 pts |
| Macro de 3 benchmarks | 910 | 61,91 % | — | 78,98 % | +17,07 pts |

Referencias del leaderboard en `PrismCode-Hard` citadas en la model card: `Gemma-4-31B-IT` 90,76 %, `GPT-OSS-120B` 89,95 %, `DeepSeek-V3.2` 83,15 %, `Qwen3.6-35B-A3B` 83,15 %, `Qwen3.8-27B` 81,25 %. La propia model card advierte que las tareas de test de `PrismCode-Hard` comparten pipeline sintético con el split de entrenamiento y que la selección de checkpoint monitorizó benchmarks, por lo que la comparación no es estrictamente OOD.

## Requisitos de hardware

- VRAM estimada en BF16: unos 53 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o una GPU de 80 GB con margen.
- Cuantización `Q4_K_M` (GGUF): aproximadamente 15-17 GB, apta para una RTX 4090 (24 GB) o RTX 3090.
- Cuantización `Q6_K`: aproximadamente 21-23 GB, justa en RTX 4090 y cómoda en A6000 (48 GB).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090/3090 para cuantizaciones GGUF.
- Despliegue: `transformers` con `trust_remote_code=True`, `llama.cpp` u Ollama para GGUF, vLLM/TGI si se valida el soporte de la arquitectura `inkling2_loop` (no confirmado en la información disponible).
- Latencia y throughput: no disponibles de forma absoluta; la model card reporta 1,6-1,8× más rápido que el base por generar 44 % menos tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `PrismCode-Hard` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismCode-v2 | ~26,4 B | no disponible | 67,93 % | Apache-2.0 | HF (pesos, GGUF, LoRA) |
| Gemma-4-31B-IT | ~31 B | no disponible | 90,76 % | no disponible | no disponible |
| Qwen3.8-27B | ~27 B | no disponible | 81,25 % | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 83,15 % | no disponible | no disponible |

Los datos de comparación provienen del `leaderboard.json` citado en la model card; no se dispone de especificaciones completas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado; no se garantiza calidad en castellano ni otros idiomas.
- Especializado en Python: el rendimiento en otros lenguajes no está evaluado.
- Riesgo de alucinación en APIs, librerías y firmas de funciones no cubiertas por el corpus de entrenamiento.
- La evaluación en `PrismCode-Hard` no es OOD pura: test y train comparten generador sintético, y la selección de checkpoint monitorizó benchmarks, lo que puede inflar las cifras.
- Entrenamiento con `nvidia/OpenCodeInstruct` bajo CC BY 4.0: obligación de atribución a NVIDIA OpenCodeInstruct en usos derivados.
- Sin datos publicados sobre sesgos, robustez ante prompts adversarios ni comportamiento en producción a largo plazo.
- Contexto nativo no documentado: conviene verificar antes de usarlo en tareas de repositorio completo.
- El repositorio tiene pocas descargas (46) y ningún like: ecosistema limitado, menor probabilidad de soporte comunitario o parches.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode-v2-GGUF
- Versión v1: https://huggingface.co/flintglass/Inkling-2-Mini-PrismCode
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
