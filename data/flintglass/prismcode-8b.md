# flintglass/PrismCode-8B

## Resumen

PrismCode-8B es un modelo de lenguaje especializado en generación de código Python, desarrollado por flintglass como parte de su suite de ocho especialistas sobre Qwen3-8B. Se trata de un fine-tuning por aprendizaje por refuerzo con verificación de ejecución (RLVR) sobre el modelo base Qwen/Qwen3-8B, entrenado exclusivamente contra tests unitarios de Python ejecutados en sandbox y el corpus PrismCode-Hard-Corpus, sin SFT sintético ni destilación de modelos propietarios.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales, y se distribuye bajo licencia Apache-2.0 en formato safetensors para la librería transformers. Su propuesta de valor es un ajuste conservador pero monotónicamente positivo en benchmarks de código: mejora en las tres métricas evaluadas (HumanEval+, MBPP+ y PrismCode-Hard) respecto al modelo base, con un incremento de 1,66 puntos en la media macro de 910 tareas.

Es relevante por su enfoque metodológico: en lugar de grandes volúmenes de datos sintéticos, aplica GRPO con recorte tipo PPO (PPO-Clipped GRPO) sobre recompensas verificables por ejecución, lo que produce ganancias medibles y reproducibles en tareas algorítmicas fuera de distribución. Está pensado para desarrolladores que necesitan un modelo de código Python ligero, desplegable en hardware de consumo, con licencia permisiva y comportamiento predecible en generación greedy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 (repo separado); bfloat16 en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en flintglass/PrismCode-8B-GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros. El ajuste se realiza mediante RLVR (Reinforcement Learning with Verifiable Rewards) en modalidad puramente on-policy, usando GRPO con recorte tipo PPO (PPO-Clipped GRPO). La señal de recompensa proviene de la ejecución real de tests unitarios de Python en un sandbox, complementada con el corpus flintglass/PrismCode-Hard-Corpus. No se emplea SFT sintético ni destilación de modelos propietarios, lo que mantiene la trazabilidad completa del entrenamiento sobre una base Apache-2.0.

La innovación técnica principal es el uso de verificación por ejecución como única fuente de recompensa, lo que evita el sesgo de datos sintéticos y alinea el modelo con corrección funcional verificable en lugar de similitud textual. El entrenamiento se evalúa con decodificación greedy (temperature=0.0) y enable_thinking=False, lo que sugiere que el modelo está optimizado para respuestas directas de código sin modo de razonamiento extendido. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Generación de código Python: funciones, algoritmos y resolución de problemas de programación verificables por tests unitarios.
- Razonamiento algorítmico: mejora específica en tareas complejas fuera de distribución (PrismCode-Hard, +2,45 puntos).
- Generación de código en formato de bloque Python, orientada a salida directa sin modo thinking.
- Conversación multi-turno mediante plantilla de chat de Qwen3 (apply_chat_template).
- Soporte de decodificación greedy determinista para pipelines de evaluación reproducibles.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Visión, audio o modalidades adicionales: no disponibles.

## Casos de uso

- Generación de funciones Python en producción: el modelo produce bloques de código directos con enable_thinking=False, adecuado para integrarse en pipelines de CI/CD que validan el código contra tests unitarios antes de fusionar.
- Resolución de problemas algorítmicos: útil en plataformas de evaluación automática o entornos de práctica de programación, donde la verificación por ejecución es la métrica principal y el modelo ha sido entrenado contra esa señal.
- Asistente de código en IDE: con 8B parámetros y cuantizaciones GGUF disponibles, puede desplegarse localmente para autocompletado y generación de funciones en editores, manteniendo la licencia Apache-2.0 para uso comercial.
- Generación de tests unitarios y código de verificación: el modelo está alineado con corrección funcional, por lo que puede emplearse para producir código que pase suites de pruebas existentes en tareas de refactorización.
- Automatización de tareas de scripting: generación de scripts de procesamiento de datos, utilidades de sistema y funciones auxiliares en Python para equipos de ingeniería.
- Evaluación comparativa de modelos de código: como especialista con métricas publicadas sobre HumanEval+, MBPP+ y PrismCode-Hard, sirve como referencia en estudios de RLVR y fine-tuning de código.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecución local en GPUs de gama alta consumer para prototipado y desarrollo.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con decodificación greedy (temperature=0.0, enable_thinking=False) sobre 910 tareas:

| Benchmark | Tareas | Qwen/Qwen3-8B (base) | PrismCode-8B | Delta |
|---|---:|---:|---:|---:|
| HumanEval+ (EvalPlus Strict) | 164 | 75,61% (124/164) | 76,83% (126/164) | +1,22 pts |
| MBPP+ (EvalPlus Strict) | 378 | 73,54% (278/378) | 74,87% (283/378) | +1,33 pts |
| EvalPlus Strict Macro Avg | 542 | 74,58% | 75,85% | +1,27 pts |
| PrismCode-Hard (OOD algorítmico) | 368 | 51,63% (190/368) | 54,08% (199/368) | +2,45 pts |
| Media macro de 3 benchmarks | 910 | 66,93% | 68,59% | +1,66 pts |

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB de pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más para inferencia cómoda.
- VRAM estimada en cuantización Q8_0: en torno a 9-10 GB; en Q5_K_M: aproximadamente 6 GB; en Q4_K_M: aproximadamente 5 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en producción a gran escala; RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, mediante cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en GPUs con 6-10 GB de VRAM.
- Opciones de despliegue: transformers (nativo), text-generation-inference (soportado según tags), llama.cpp y Ollama mediante los GGUF del repo flintglass/PrismCode-8B-GGUF; vLLM no está confirmado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismCode-8B | 8,19B | no disponible | 76,83% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | 75,61% | Apache-2.0 | Hugging Face |
| Alternativas de código de ~7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que PrismCode-8B mejora de forma monotónica en las tres métricas publicadas. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado exclusivamente para código Python; su rendimiento en otros lenguajes de programación o en tareas generales de texto no está documentado y puede degradarse respecto al modelo base.
- Idioma: la model card declara únicamente inglés, lo que limita su uso en interacciones o documentación en castellano.
- Ganancias modestas: las mejoras sobre el modelo base son de 1,22 a 2,45 puntos, por lo que no supone un salto cualitativo frente a Qwen3-8B en términos absolutos.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs inexistentes, imports incorrectos o lógica sutilmente errónea; la verificación por ejecución en producción es imprescindible.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Contexto: la longitud de contexto no está especificada en la model card, lo que impide garantizar el comportamiento en prompts largos.
- Sin datos de tool calling ni agentes: no se documenta soporte de function calling, lo que limita su integración en pipelines agénticos.
- Licencia Apache-2.0: permisiva para uso comercial, pero el usuario debe verificar el cumplimiento de las obligaciones de atribución y las condiciones del modelo base Qwen3-8B.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-8B-GGUF
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
