# flintglass/PrismCode-27B-v2

## Resumen

PrismCode-27B-v2 es un ajuste fino de Qwen/Qwen3.8-27B (Apache-2.0) especializado en generación de código Python verificado por ejecución. Lo desarrolla el usuario flintglass y se entrena mediante RLVR (reinforcement learning with verifiable rewards) con GRPO con recorte tipo PPO sobre pruebas unitarias ejecutadas en un sandbox real. El objetivo es mejorar la corrección funcional del código generado frente al modelo base, no solo la apariencia sintáctica.

El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) y se distribuye en formato safetensors con licencia Apache-2.0. Su pipeline declarado es text-generation, aunque el código de ejemplo carga la clase AutoModelForImageTextToText y las etiquetas incluyen image-text-to-text, lo que sugiere una arquitectura multimodal heredada del modelo base. El autor no documenta la longitud de contexto en la información disponible.

La relevancia actual está en su metodología: recompensa verificable mediante ejecución de tests (EvalPlus) y un conjunto sintético de tareas diferenciales (PrismCode-Hard). Frente al modelo base reporta +1,83 puntos en HumanEval+ strict, +8,69 puntos en PrismCode-Hard y una media macro de +3,33 puntos en 910 tareas, con reducciones de tokens del 9 al 26 %.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; etiqueta qwen3_5, multimodal image-text-to-text) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); bfloat16 en safetensors |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.8-27B, con pipeline declarado de generación de texto y soporte de entrada imagen-texto según las etiquetas del repo. No se detalla en la información disponible el número de capas, dimensión oculta, cabezas de atención ni mecanismos específicos (atención lineal, decodificación especulativa, etc.).

El entrenamiento es RLVR puramente on-policy con GRPO con recorte PPO, usando recompensas verificables por ejecución de tests unitarios Python en sandbox. Los prompts combinan tareas algorítmicas permisivas (incluyendo nvidia/OpenCodeInstruct, CC BY 4.0) y el corpus sintético flintglass/PrismCode-Hard-Corpus (Apache-2.0). No se indica el número de tokens de entrenamiento ni si hubo fases de SFT previas, RLHF o DPO. El autor advierte que las tareas de evaluación de PrismCode-Hard tienen prompts disjuntos del split de entrenamiento, pero fueron sintetizadas por el mismo pipeline generador/verificador, y que se evaluaron checkpoints periódicos para seleccionar el checkpoint publicado.

## Capacidades

- Generación de código Python 3 ejecutable, orientada a funciones y algoritmos con tests unitarios.
- Razonamiento algorítmico y resolución de problemas con verificación funcional (DP, estructuras de datos, tareas de EvalPlus).
- Modo no-thinking: los resultados reportados usan enable_thinking=False; la plantilla de chat expone el parámetro enable_thinking.
- Plantilla de chat compatible con el formato de Qwen (apply_chat_template) y mensajes de sistema.
- Soporte declarado de entrada imagen-texto por etiquetas y clase de carga (AutoModelForImageTextToText), sin documentación adicional de capacidades de visión.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües limitadas: solo se declara inglés.
- No se documenta tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Generación de funciones Python con tests: el modelo produce implementaciones verificables, adecuado para autocompletar o sintetizar funciones en repositorios con cobertura de tests, dado su entrenamiento con recompensa por ejecución.
- Reparación de código en CI/CD: integrado en pipelines que ejecutan tests y devuelven el fallo como prompt, puede usarse para proponer parches iterativos sobre funciones que fallan en EvalPlus o suites propias.
- Asistente de programación en IDE: con decodificación greedy y modo no-thinking, ofrece respuestas concisas (255 tokens medios en HumanEval+, 129,5 en MBPP+), lo que reduce coste y latencia en autocompletado.
- Generación de tests unitarios: puede redactar casos de prueba a partir de especificaciones, aprovechando su entrenamiento en tareas con oráculo diferencial.
- Enseñanza de algoritmos: útil para explicar y generar soluciones DP y estructuras de datos con código ejecutable, aunque limitado a inglés.
- Evaluación comparativa interna: como referencia en leaderboards propios (PrismBench-Leaderboard) para medir modelos de código de ~27B con protocolo EvalPlus strict.
- Prototipado de agentes de código acotados: con prompts de sistema estrictos y validación externa, puede encadenarse en bucles de generar-ejecutar-corregir, siempre con sandbox.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificación greedy (temperature=0.0, enable_thinking=False) y tests strict de EvalPlus:

| Benchmark | Tareas | Qwen3.8-27B (base) | PrismCode-27B (v1) | PrismCode-27B-v2 | Delta vs base | Tokens medios (base -> v2) |
|---|---:|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus strict) | 164 | 89,02 % (146/164) | 89,63 % (147/164) | 90,85 % (149/164) | +1,83 pts | 280,7 -> 255,0 (-9 %) |
| MBPP+ (EvalPlus strict) | 378 | 79,10 % (299/378) | 79,89 % (302/378) | 78,57 % (297/378) | -0,53 pts | 158,6 -> 129,5 (-18 %) |
| PrismCode-Hard (oráculo diferencial sintético) | 368 | 79,35 % (292/368) | no disponible | 88,04 % (324/368) | +8,69 pts | 608,2 -> 451,8 (-26 %) |
| Media macro (3 benchmarks) | 910 | 82,49 % | no disponible | 85,82 % | +3,33 pts | no disponible |

Contexto adicional del autor sobre PrismCode-Hard: supera a DeepSeek-V3.2 (83,15 %) y a Qwen3.8-27B base (81,25 % en OpenRouter, 79,35 % en Tinker no-thinking), y queda por debajo de Gemma-4-31B-IT (90,76 %) y GPT-OSS-120B (89,95 %). No hay resultados de MMLU, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 55,6 GB solo de pesos (27,78 mil millones de parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica requiere GPUs de 80 GB o multi-GPU.
- Cuantizaciones GGUF: Q4_K_M en torno a 17 GB, Q5_K_M en torno a 20 GB y Q6_K en torno a 23 GB (estimación por tamaño de parámetros; el repo GGUF no detalla tamaños exactos en la información disponible).
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16; en consumer, RTX 4090 (24 GB) solo con Q4_K_M o Q5_K_M y descarga parcial a CPU; configuraciones multi-GPU para precisión completa.
- Cabe en consumer GPU: sí, con cuantización GGUF Q4_K_M en GPUs de 24 GB, con posibles offloads a RAM.
- Opciones de despliegue: transformers (código de ejemplo con AutoModelForImageTextToText y device_map="auto"), llama.cpp / Ollama vía GGUF; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; los tokens medios por respuesta (255 en HumanEval+, 129,5 en MBPP+, 451,8 en PrismCode-Hard) son el único dato de longitud de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-27B-v2 | 27,78 B | no disponible | 90,85 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.8-27B (base) | ~27,8 B | no disponible | 89,02 % | Apache-2.0 | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | no disponible (83,15 % en PrismCode-Hard) | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | no disponible (90,76 % en PrismCode-Hard) | no disponible | no disponible |
| GPT-OSS-120B | no disponible | no disponible | no disponible (89,95 % en PrismCode-Hard) | no disponible | no disponible |

Los datos de modelos comparables provienen del leaderboard.json citado por el autor y solo cubren PrismCode-Hard; no hay comparación directa en HumanEval+ ni MBPP+ para esos modelos en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: entrenado exclusivamente para Python y verificado con tests; su rendimiento en otros lenguajes o tareas generales no está documentado.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado.
- Riesgo de sobreajuste al pipeline de evaluación: las tareas de PrismCode-Hard comparten generador/verificador con el corpus de entrenamiento, aunque los prompts sean disjuntos; los resultados en ese benchmark pueden estar inflados respecto a tareas externas.
- Regresión en MBPP+: -0,53 puntos frente al base, lo que indica que la mejora no es uniforme en todos los tipos de tarea.
- Alucinación: como modelo generativo de código, puede producir APIs inexistentes o lógica plausible pero incorrecta; requiere ejecución de tests antes de producción.
- Contexto: no se documenta la longitud de ventana, lo que impide planificar tareas de repositorio completo o prompts largos.
- Sesgos: no se documentan análisis de sesgo; el corpus incluye OpenCodeInstruct (CC BY 4.0) y datos sintéticos, con posible sesgo de estilo y de distribución de problemas.
- Licencia Apache-2.0 permite uso comercial, pero la atribución de datos (CC BY 4.0 de NVIDIA) debe respetarse en redistribuciones.
- Trazabilidad limitada: autor individual, 351 descargas y 0 likes en el momento de la consulta; sin paper ni informe técnico asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-27B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-27B-v2-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección Prism Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset de prompts: nvidia/OpenCodeInstruct (CC BY 4.0), referenciado en la model card
