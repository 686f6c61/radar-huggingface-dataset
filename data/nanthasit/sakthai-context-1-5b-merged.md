# Nanthasit/sakthai-context-1.5b-merged

## Resumen

SakThai Context 1.5B Merged es un ajuste fino (fine-tune) de Qwen2.5-1.5B-Instruct orientado a tool calling y tareas agénticas, desarrollado por el usuario Nanthasit dentro de la familia de modelos SakThai (House of Sak). Se entrenó con QLoRA sobre los datasets combinados v6 y v7 y posteriormente se fusionó en un checkpoint de pesos completos, de modo que no requiere adaptadores PEFT para su uso. El modelo emplea la arquitectura Qwen2 (transformer decoder-only denso) con 1.543.714.304 parámetros y una ventana de contexto de 32.768 tokens heredada de la base.

Su relevancia práctica radica en que ocupa un nicho muy concreto: modelos pequeños (1,5B) capaces de decidir cuándo invocar una herramienta y cuándo responder directamente, produciendo llamadas en formato XML estructurado con etiquetas tool_call. Con un tamaño de repositorio de 4,1 GB y versiones GGUF para llama.cpp y Ollama, está pensado para despliegues en CPU o GPU de gama baja.

No obstante, la propia model card marca esta versión como obsoleta (deprecated, v1) y avisa de que fue superada por la generación Zero-Leak de diciembre de 2026, cuyos benchmarks verificados en BF16 muestran un rendimiento drásticamente superior. Además, los resultados detallados de sakthai-bench-v2 publicados en la propia ficha indican un rendimiento agregado estricto de solo 43,79 sobre 100, con 0,00 en llamadas paralelas y 4,10 en llamadas simples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2 / Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF (incluye q4_k_m documentado); pesos safetensors en BF16/FP16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención por ventanas y RoPE, de aproximadamente 1,54 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA utilizando los datasets Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement. El tercer dataset es significativo: introduce ejemplos de irrelevancia (peticiones sin herramienta adecuada), lo que explica los altos resultados del modelo en las categorías irrelevance_no_tools (100,00) e irrelevance_tools (97,33) del benchmark.

Tras el entrenamiento, el adaptador LoRA se fusionó en un checkpoint de pesos completos (de ahí el sufijo "merged"), eliminando la necesidad de cargar PEFT en inferencia. El formato de salida esperado para las llamadas a herramientas es XML estructurado con etiquetas tool_call y un objeto JSON con las claves name y arguments. La model card recomienda temperatura 0,3, top_p 0,9 y max_new_tokens 128 para inferencia. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con formato de asistente instruct.
- Tool calling y function calling con salida XML estructurada (etiquetas tool_call) y argumentos en JSON.
- Decision de invocar o no invocar herramientas: el modelo está entrenado para abstenerse cuando la petición no requiere herramientas (categorías de irrelevancia con 100 y 97,33 puntos).
- Conversaciones multi-turno con uso de herramientas y mantenimiento de contexto.
- Capacidades agénticas básicas de un solo paso; el rendimiento en llamadas paralelas es nulo (0,00 en el benchmark).
- Despliegue en llama.cpp, Ollama y text-generation-inference.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento extendido.

## Casos de uso

- Asistentes de automatización de tareas personales: el modelo genera llamadas como get_weather o set_reminder con argumentos JSON válidos, útil para integrar en un orquestador que ejecute las funciones y devuelva resultados al modelo.
- Enrutado de peticiones en un pipeline de agentes: gracias a su capacidad de distinguir entre peticiones que requieren herramienta y peticiones que no (100 % en irrelevance_no_tools), puede actuar como clasificador previo de bajo coste antes de invocar un modelo mayor.
- Despliegue en entornos sin GPU: con GGUF q4_k_m y llama.cpp funciona en CPU con unos 5,23 tokens/s de generación y 10,9 tokens/s de procesamiento de prompt, suficiente para asistentes de baja latencia en dispositivos de borde.
- Prototipado rápido de integraciones de function calling: su formato XML predecible facilita escribir un parser y validar llamadas en entornos de desarrollo con presupuesto de cómputo mínimo.
- Chatbots de soporte con herramientas acotadas (consultas de estado, creación de tickets): el modelo mantiene contexto multi-turno y decide cuándo usar cada herramienta en flujos simples.
- Evaluación comparativa de técnicas de fine-tuning: al ser un checkpoint fusionado con benchmarks públicos (sakthai-bench-v2), sirve como referencia para reproducir experimentos de QLoRA y merging en modelos de 1,5B.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por Hugging Face):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| SakThai Bench v2 | Tool Calling Accuracy | 1,00 (5/5) | verified: false en el model-index |
| SakThai Bench v2 (set_reminder) | Tool Call Rate | 1,00 (3/3 semillas) | spot-check |
| SakThai Bench v2 (set_reminder) | JSON Validity Rate | 1,00 (3/3) | spot-check |
| SakThai Bench v2 (set_reminder) | Correct Answer Rate | 1,00 (3/3) | spot-check |
| SakThai Bench v2 (set_reminder) | Avg Generation Speed | 5,23 tok/s | llama.cpp, q4_k_m, CPU, contexto de 256 tokens |

Resultados detallados de sakthai-bench-v2 publicados en la model card (500 muestras, ejecución del 2026-08-01):

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 97,33 | 100,00 | 97,33 |
| parallel | 137 | 0,00 | 0,00 | 0,00 |
| simple | 122 | 4,10 | 4,10 | 4,10 |
| held_out | - | 7,14 | 7,14 | 7,14 |
| Overall (strict) | 500 | 43,79 | 44,66 | 43,79 |

Advertencia publicada por el propio autor: en benchmarks BF16 verificados de diciembre de 2026, esta versión obtuvo 0,0 % en sakthai-bench-v2 estricto y 0,2 % en BFCL v3 AST.

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB en BF16/FP16 (1,54B parámetros × 2 bytes) más overhead de KV cache; aproximadamente 1 GB en GGUF q4_k_m.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, T4). En GPU de gama alta (A100, H100) el modelo queda infrautilizado.
- Cabe en GPU de consumo: sí, en tarjetas de 4-8 GB; también funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference, transformers con safetensors y endpoints compatibles.
- Latencia y throughput: 5,23 tokens/s de generación y 10,9 tokens/s de procesamiento de prompt en CPU con q4_k_m y contexto de 256 tokens (datos del autor). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-1.5b-merged (este) | 1,5B | 32.768 | XML tool_call; 43,79 strict en bench-v2 | Apache 2.0 | Deprecated (v1) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (LoRA) | 32.768 | 65,6 % BFCL v3 AST; 90,6 % bench-v2 selection | Apache 2.0 | Recomendado como mejor 1.5B |
| sakthai-context-3b-merged-v6 | 3B | 32.768 | 77,3 % BFCL v3 AST; 89,4 % bench-v2 selection | Apache 2.0 | Flagship de la familia |
| sakthai-context-0.5b-merged-v8 | 0,5B | 32.768 | 47,6 % BFCL v3 AST; 84,4 % bench-v2 selection | Apache 2.0 | Opción edge (~1 GB) |

Los datos de BFCL v3 AST y bench-v2 selection de los modelos comparados provienen de la tabla de recomendaciones de la propia model card. No se dispone de comparativas con modelos externos a la familia SakThai en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated, v1) por el autor; se recomienda migrar a sakthai-context-1.5b-merged-v2, sakthai-context-3b-merged-v1 o sakthai-context-0.5b-merged-v4.
- Rendimiento muy bajo en llamadas paralelas (0,00) y en llamadas simples (4,10) según sakthai-bench-v2; en BF16 verificado de diciembre de 2026 obtuvo 0,0 % strict y 0,2 % BFCL v3 AST.
- Los resultados del model-index están marcados como no verificados por Hugging Face; los 5/5 de tool calling son autoevaluados por el autor.
- Solo soporta inglés según la model card; no hay soporte multilingüe documentado.
- Riesgo de alucinación en argumentos de herramientas fuera de los patrones vistos en entrenamiento (held_out con 7,14 % strict).
- Licencia Apache 2.0: permite uso comercial, pero la base Qwen2.5-1.5B-Instruct impone sus propios términos que conviene revisar.
- El checkpoint fusionado pesa 4,1 GB en el repositorio; para despliegues en producción conviene usar las versiones GGUF.
- No se documentan sesgos específicos, pero al ser un fine-tune sobre datos sintéticos propios del autor, la cobertura de dominios de herramientas es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset sakthai-cycle-suite-v1: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor 1.5B v2: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2
- Sucesor 3B v1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Sucesor 0.5B v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Paper de referencia (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
