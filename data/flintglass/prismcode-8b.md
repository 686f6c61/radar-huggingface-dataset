# flintglass/PrismCode-8B

## Resumen

PrismCode-8B es un modelo de lenguaje especializado en generación de código Python, desarrollado por flintglass como parte de su suite de ocho especialistas construidos sobre Qwen3-8B. Se trata de un ajuste fino mediante RLVR (Reinforcement Learning with Verifiable Rewards), concretamente GRPO con recorte tipo PPO, aplicado sobre el modelo base Apache-2.0 Qwen/Qwen3-8B. El objetivo es mejorar la corrección funcional del código generado, verificada contra tests unitarios ejecutados en sandbox, sin recurrir a SFT sintético ni a destilación de modelos propietarios.

El modelo cuenta con 8.190.735.360 parámetros en formato safetensors (aproximadamente 16,4 GB en bf16) y hereda la arquitectura transformer densa de Qwen3-8B, incluyendo su ventana de contexto nativa y su modo de razonamiento opcional (etiquetas think). La especialización se centra en tareas algorítmicas de Python: el autor reporta mejoras monotónicas en HumanEval+, MBPP+ y un conjunto held-out propio (PrismCode-Hard) respecto al modelo base.

Su relevancia actual radica en que demuestra que el RLVR on-policy con verificación por ejecución puede aportar ganancias medibles y modestas (+1,22 a +2,45 puntos) sobre un base ya competente, manteniendo licencia Apache-2.0 y publicando cuantizaciones GGUF para despliegue local. Es un modelo de nicho, orientado a pipelines de generación de código y evaluación automatizada, no a propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo separado); bf16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en flintglass/PrismCode-8B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parámetros, y se ajusta mediante RLVR puramente on-policy con GRPO de recorte tipo PPO. La señal de recompensa proviene de la ejecución real de tests unitarios de Python en un sandbox, combinada con el corpus flintglass/PrismCode-Hard-Corpus. El autor declara explícitamente cero SFT sintético y cero destilación de modelos propietarios, lo que sitúa todo el aprendizaje en la fase de refuerzo verificable.

La mezcla de entrenamiento incorpora nvidia/OpenCodeInstruct, sujeto a atribución CC BY 4.0 (crédito a NVIDIA OpenCodeInstruct). La evaluación se realizó con decodificación greedy (temperature=0.0, enable_thinking=False) sobre 910 tareas de sandbox Python en vivo. El autor advierte que las tareas de test de PrismCode-Hard comparten el mismo pipeline generador sintético que el split de entrenamiento (problemas disjuntos, no OOD humano independiente), y que la selección de checkpoint se monitorizó contra validación y benchmarks, lo que introduce un sesgo de selección relevante al interpretar las cifras.

## Capacidades

- Generación de código Python: funciones y algoritmos completos, con formato de bloque de código.
- Razonamiento algorítmico verificado por ejecución: el ajuste RLVR prioriza código que pasa tests unitarios.
- Modo de razonamiento opcional heredado de Qwen3 (etiquetas think), desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Plantilla de chat conversacional con roles system/user/assistant.
- Compatible con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: limitadas al inglés según la model card (no se declaran otros idiomas).
- No se declara soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se declara visión, audio ni otras modalidades.

## Casos de uso

- Generación de funciones Python en pipelines de CI: el modelo produce código que se valida automáticamente contra tests, integrándose en flujos donde la corrección funcional es el criterio de aceptación.
- Resolución de problemas algorítmicos tipo entrevista o benchmark: adecuado para tareas HumanEval/MBPP-like gracias al entrenamiento RLVR sobre tests unitarios.
- Asistente de autocompletado de código en IDE: con contexto heredado de Qwen3-8B y plantilla de chat, puede servir respuestas de función completa a partir de una firma y docstring.
- Generación de tests unitarios y casos de prueba: el modelo está expuesto a patrones de verificación por ejecución, lo que facilita producir aserciones coherentes con la implementación.
- Evaluación comparativa de modelos de código: útil como baseline open-weight Apache-2.0 en suites tipo EvalPlus para experimentos reproducibles.
- Despliegue local con GGUF: las cuantizaciones Q4_K_M a Q8_0 permiten ejecución en estaciones de trabajo sin GPU de datacenter para tareas de generación de código de baja latencia.
- Filtrado o selección de soluciones candidatas: dado que prioriza corrección funcional, puede emplearse para rerankear múltiples generaciones de código antes de su validación final.

## Benchmarks y rendimiento

Resultados reportados por el autor, decodificación greedy, `enable_thinking=False`, 910 tareas de sandbox Python:

| Benchmark | Tareas | Qwen3-8B (base) | PrismCode-8B | Delta |
|---|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 75,61% (124/164) | 76,83% (126/164) | +1,22 pts |
| MBPP+ (EvalPlus Strict) | 378 | 73,54% (278/378) | 74,87% (283/378) | +1,33 pts |
| EvalPlus Strict Macro Avg | 542 | 74,58% | 75,85% | +1,27 pts |
| PrismCode-Hard (OOD algorítmico) | 368 | 51,63% (190/368) | 54,08% (199/368) | +2,45 pts |
| Macro promedio 3 benchmarks | 910 | 66,93% | 68,59% | +1,66 pts |

El autor cita además baselines verificados en PrismCode-Hard: Gemma-4-31B-IT 90,76%, GPT-OSS-120B 89,95%, DeepSeek-V3.2 83,15%, Qwen3.6-35B-A3B 83,15% y Qwen3.8-27B 81,25%. Estas cifras no son directamente comparables por diferencias de tamaño y configuración, y no se aportan resultados propios del modelo en esos mismos baselines más allá de los indicados.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 16,4 GB de pesos más overhead de activaciones y KV cache; se recomienda 24 GB o más para contexto largo.
- VRAM en GGUF Q8_0: en torno a 9 GB; Q6_K: ~7 GB; Q5_K_M: ~6 GB; Q4_K_M: ~5 GB (estimaciones por tamaño de pesos, sin overhead).
- GPU recomendadas: A100 40/80 GB, H100 para serving de alta concurrencia; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- Consumer GPU: sí, en cuantizaciones GGUF Q4_K_M a Q8_0 cabe en GPUs de 8-12 GB, con degradación de contexto y throughput.
- Despliegue: transformers, text-generation-inference (TGI), llama.cpp/Ollama vía GGUF, vLLM (compatible con arquitectura Qwen3).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-8B | 8,19 B | no disponible (heredado Qwen3-8B) | Python, RLVR | Apache-2.0 | HF + GGUF |
| Qwen3-8B (base) | 8,19 B | no disponible | propósito general | Apache-2.0 | HF |
| DeepSeek-Coder / variantes | no disponible | no disponible | código multilingüe | según variante | HF |
| CodeLlama-7B | 7 B | no disponible | código | Llama 2 license | HF |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; los baselines citados por el autor (Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2) son de escala muy superior y no constituyen alternativas directas de 8B.

## Limitaciones y advertencias

- Sesgo de selección de checkpoint: el autor reconoce que la selección se monitorizó contra validación y benchmarks, lo que puede inflar las cifras reportadas.
- PrismCode-Hard no es OOD humano independiente: comparte pipeline generador sintético con el split de entrenamiento.
- Ganancias modestas: +1,22 a +2,45 puntos sobre el base; no es una mejora de salto cualitativo.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Contexto: no se especifica en la model card; debe asumirse el de Qwen3-8B sin garantía documentada.
- Alucinación: riesgo inherente en generación de código; el ajuste RLVR no elimina código sintácticamente válido pero semánticamente incorrecto fuera de los tests vistos.
- Atribución CC BY 4.0 obligatoria por el uso de nvidia/OpenCodeInstruct en la mezcla de entrenamiento.
- Sin soporte declarado de tool calling ni agentes; no asumir capacidades de function calling.
- Uso comercial: permitido bajo Apache-2.0, respetando la atribución upstream indicada.
- Repo de 16,4 GB: requiere almacenamiento y ancho de banda considerables para bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Colección Flintglass Prism Open Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Dataset upstream NVIDIA OpenCodeInstruct: no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
