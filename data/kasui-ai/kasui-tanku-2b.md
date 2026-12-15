# kasui-ai/Kasui-Tanku-2B

## Resumen

Kasui-Tanku-2B (denominado "Kasui Tanku 1" en su model card) es un adaptador LoRA de rango bajo publicado por kasui-ai sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un ajuste fino orientado a la resolución de problemas de competición matemática en inglés, entrenado mediante destilación de explicaciones generadas por DeepSeek V4.1 Flash 1017 a través del endpoint FP8 de DeepInfra en OpenRouter.

El adaptador se entrenó con solo 71 ejemplos emparejados y 54 pasos de optimización en una Intel Arc 140V, partiendo de una semilla fija (seed 42) en precisión BF16. A pesar del volumen reducido de datos, el autor reporta una mejora de 18,8 puntos porcentuales en MATH-500 respecto al modelo base sin ajustar (213/500 frente a 119/500), así como ganancias en MMLU-Pro, MMLU-Redux, SuperGPQA y MMMLU en evaluaciones con protocolo BF16 y modo de razonamiento desactivado.

Su relevancia radica en demostrar que un ajuste LoRA muy ligero sobre un modelo de 2B parámetros puede mejorar de forma medible el rendimiento matemático y de conocimiento general, aunque con un alcance estrecho (solo inglés, sin benchmarks de código ni validación humana) y con el modelo base como dependencia obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen3.5-2B |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible (los pesos se publican como adaptador LoRA; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre el checkpoint Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`). El entrenamiento se realizó en una Intel Arc 140V con 71 ejemplos emparejados y 54 pasos de optimizador, usando la semilla 42 y precisión BF16. Los datos de entrenamiento consisten en explicaciones matemáticas generadas por DeepSeek V4.1 Flash 1017 mediante el endpoint FP8 de DeepInfra en OpenRouter, lo que convierte el proceso en una destilación de un modelo profesor hacia un adaptador sobre un modelo estudiante de 2B.

El autor reporta réplicas con semillas 43 y 44 para evaluar la variabilidad del entrenamiento: 220 y 205 en MATH-500 para la variante de traza completa, y 214 y 192 para la variante solo de explicación. No se mencionan técnicas adicionales como decodificación especulativa, atención lineal o RLHF/DPO; el ajuste es exclusivamente supervisado mediante destilación. El hash SHA-256 de los pesos publicados es `a989b5bb0f11876194b23fb012e6d433c4fa7de24bf14f35dc64133389168d0f`.

## Capacidades

- Generación de texto en inglés con énfasis en explicaciones matemáticas y resolución de problemas de competición.
- Razonamiento matemático de varios pasos, con formato de respuesta final en caja (`\boxed{}`) cuando se solicita en el prompt.
- Conocimiento general evaluado en MMLU-Pro, MMLU-Redux, SuperGPQA, C-Eval y MMMLU, con mejoras reportadas frente al modelo base.
- Seguimiento de instrucciones evaluado con IFEval (con resultados mixtos: mejora en subconjunto de 50 prompts, caída en el conjunto completo de 541).
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking` del chat template de Qwen3.5; todas las evaluaciones reportadas se realizaron con el razonamiento desactivado.
- No se reportan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación en destilación matemática: el adaptador sirve como caso de estudio reproducible (semilla, hash, hiperparámetros y protocolo de evaluación documentados) para analizar cuánto puede mejorar un modelo de 2B con 71 ejemplos destilados de un profesor mayor.
- Evaluación de técnicas LoRA de bajo coste: útil para comparar el efecto de LoRA frente a ajuste completo en modelos pequeños, dado que el entrenamiento se realizó en hardware consumer (Intel Arc 140V) en 54 pasos.
- Prototipado de asistentes matemáticos en inglés: puede integrarse en un pipeline con Transformers y PEFT para responder problemas de aritmética y álgebra con explicación paso a paso, siempre que se acepte la tasa de acierto del 42,6% en MATH-500.
- Banco de pruebas para protocolos de evaluación: el autor documenta un protocolo concreto (greedy decoding, thinking desactivado, límite de 512 tokens, grader de respuesta en caja normalizada) que puede reutilizarse para comparar adaptadores sobre Qwen3.5-2B.
- Estudio de variabilidad por semilla: las réplicas con semillas 42, 43 y 44 permiten analizar la estabilidad del ajuste con datasets muy pequeños.
- Fine-tuning educativo: como ejemplo didáctico de cómo cargar un adaptador PEFT con `PeftModel.from_pretrained` sobre un modelo base y ejecutar inferencia en XPU, CUDA o CPU.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B base | Kasui Tanku 1 | Diferencia (pp) |
|---|---:|---:|---:|
| MATH-500 (500 problemas) | 119/500 (23,80%) | 213/500 (42,60%) | +18,80 |
| MATH-500 (comparador explicación, seed 42) | — | 205/500 (41,00%) | — |
| MATH-500 (revisión de equivalencia asistida por IA) | 133/500 (26,60%) | 235/500 (47,00%) | +20,40 |
| AIME 2024 (30 problemas) | 0/30 | 0/30 | 0,00 |
| IFEval strict prompt (subconjunto 50) | 34/50 (68,00%) | 34/50 (68,00%) | 0,00 |
| IFEval completo (541 prompts) | 355/541 (65,62%) | 339/541 (62,66%) | −2,96 |
| MMLU-Pro (subconjunto 70) | 33/70 (47,14%) | 37/70 (52,86%) | +5,71 |
| MMLU-Pro completo (12.032) | 5.213/12.032 (43,33%) | 5.553/12.032 (46,15%) | +2,83 |
| MMLU-Redux (subconjunto 285) | 185/285 (64,91%) | 194/285 (68,07%) | +3,16 |
| MMLU-Redux completo (5.700) | 3.842/5.700 (67,40%) | 3.953/5.700 (69,35%) | +1,95 |
| C-Eval validation (subconjunto 260) | 166/260 (63,85%) | 171/260 (65,77%) | +1,92 |
| C-Eval validation completo (1.346) | 845/1.346 (62,78%) | 845/1.346 (62,78%) | 0,00 |
| SuperGPQA (subconjunto 360) | 70/360 (19,44%) | 93/360 (25,83%) | +6,39 |
| SuperGPQA completo (26.529) | 3.735/26.529 (14,08%) | 5.076/26.529 (19,13%) | +5,05 |
| MMMLU (subconjunto 70) | 23/70 (32,86%) | 33/70 (47,14%) | +14,29 |

Notas del autor: todas las evaluaciones se realizaron con BF16, modo de razonamiento desactivado, decodificación greedy y temperatura 0. En MATH-500 el modelo falló al emitir caja final en 187 preguntas, lo que sugiere que parte de la brecha con el grader de caja normalizada se debe a problemas de formato más que a errores de razonamiento. No se reportan benchmarks de código ni validación humana.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre un modelo base de 2B, la inferencia requiere cargar el modelo base Qwen3.5-2B en BF16 (aproximadamente 4-5 GB de VRAM) más el adaptador. En cuantización de 4 bits del modelo base cabría en GPUs consumer de 8 GB.
- GPU recomendadas: el autor entrenó en una Intel Arc 140V (iGPU) y evaluó en Google Colab con A100 40 GB. Para inferencia, cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente cargando el modelo base en BF16 o cuantizado.
- Cabe en GPU consumer: sí, con el modelo base en BF16 en GPUs de 8 GB o más; con cuantización de 4 bits, en GPUs de 6-8 GB.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card), vLLM 0.34.0 (usado en las evaluaciones), EvalScope 1.15.0 para evaluación. No se documenta soporte con llama.cpp, Ollama ni TGI, ya que los pesos son un adaptador LoRA y no un modelo completo.
- Latencia y throughput: no disponibles. El autor menciona un límite de 512 tokens en MATH-500 y 1.024-2.048 tokens en los benchmarks de conocimiento, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kasui Tanku 1 (LoRA sobre Qwen3.5-2B) | 2B base + LoRA | No disponible | 213/500 (42,60%) | No disponible | Hugging Face (49 descargas) |
| Qwen3.5-2B (base) | 2B | No disponible | 119/500 (23,80%) | No disponible en la informacion | Hugging Face |
| Adaptadores Kasui replicas (seed 43/44) | 2B base + LoRA | No disponible | 220/500 y 205/500 | No disponible | No publicados como checkpoints independientes |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a las réplicas del propio autor.

## Limitaciones y advertencias

- El adaptador solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- En AIME 2024 el modelo obtiene 0/30 tanto antes como después del ajuste: con el límite de 512 tokens, ninguna respuesta alcanzó a emitir caja final extraíble. El rendimiento con generaciones más largas no está medido.
- El 37,4% de las preguntas de MATH-500 (187/500) no produjeron caja final extraíble, lo que indica un problema de adherencia al formato de respuesta.
- El ajuste se entrenó con solo 71 ejemplos y 54 pasos; la variabilidad entre semillas es alta (192-220 en MATH-500), lo que sugiere inestabilidad del proceso.
- IFEval completo cae 2,96 puntos porcentuales respecto al modelo base, indicando un posible deterioro del seguimiento de instrucciones.
- No se reportan benchmarks de código, ni validación humana de las evaluaciones, ni datos de sesgo.
- La licencia no está declarada en la informacion disponible, por lo que el uso comercial no puede asumirse permitido sin verificar el modelo base y el adaptador.
- El modelo depende obligatoriamente del checkpoint Qwen/Qwen3.5-2B en una revisión concreta; no es un modelo autónomo.
- Las evaluaciones se realizaron con el modo de razonamiento desactivado; el comportamiento con thinking activado no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kasui-ai/Kasui-Tanku-2B
- Demo / plataforma del autor: https://kasui.ai/?utm_source=huggingface&utm_medium=modelcard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
