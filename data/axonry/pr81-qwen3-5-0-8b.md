# Axonry/pr81-qwen3.5-0.8b

## Resumen
pr81-qwen3.5-0.8b es una edición de pesos ("weight-only edit") del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Axonry en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una reconstrucción de la submission ganadora del minero UID 56 en la competición WeightSpaceProgramming PR #81 de la subred 99 de Axonry. El resultado es un checkpoint de 873.438.784 parámetros (0,87B) en BF16 que modifica únicamente 96 de sus 488 tensores, sin añadir parámetros nuevos, sin detectores en tiempo de inferencia y sin llamadas a herramientas.

El objetivo declarado de la edición es el control de la longitud del razonamiento en dos etapas: primero se suprime el cierre prematuro del bloque de pensamiento mediante un delta de pesos derivado de RLOO aplicado con coeficiente negativo sobre tokens de alta entropía; después se añaden hasta cuatro neuronas MLP de baja utilización reconvertidas en unidades condicionales de tipo Wrap-up/BF/BX que elevan la probabilidad de emitir el token de fin de pensamiento cuando el razonamiento ya es tardío. El modelo hereda la licencia Apache-2.0 del base y se distribuye en safetensors para transformers.

Es relevante ahora porque ejemplifica una técnica emergente —la programación en espacio de pesos— aplicada a un modelo pequeño con capacidades multimodales (image-text-to-text) y modo de pensamiento, y porque publica un archivo de evaluación detallado con protocolos reproducibles y comparaciones pareadas thinking/no-thinking que permiten auditar el efecto real de la edición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B, familia qwen3_5) |
| Parámetros totales | 873.438.784 (0,87B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el servidor de evaluación usó 73.728 tokens de contexto y las generaciones se limitaron a 32.768 tokens |
| Tipos de cuantización | no disponible (checkpoint publicado en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Qwen3.5-0.8B) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo es una edición de pesos sobre Qwen/Qwen3.5-0.8B en el commit 2fc06364715b967f1860aea9cf38778875588b17. La intervención no reentrena el modelo: parte de los pesos originales y aplica un delta calculado con RLOO (REINFORCE Leave-One-Out) sobre cuatro muestras por problema matemático, ajustando únicamente los tokens de alta entropía y aplicando ese delta con coeficiente negativo para evitar que el modelo cierre el razonamiento antes de tiempo. En una segunda etapa, hasta cuatro neuronas MLP de bajo uso se sustituyen por unidades condicionales Wrap-up, BF y BX que, cuando el razonamiento ya es extenso (especialmente tras un salto de línea), incrementan la probabilidad de emitir el token de fin de pensamiento y comenzar la respuesta en caja.

La edición afecta a 96 de los 488 tensores, todos en BF16, y se verificó contra la cadena de edición publicada. El checkpoint reconstruido tiene SHA-256 d8d4736de602603cc52d448a84b9716899bdf3d031706bb1416f0b841a4f7af2, y el digest de competición fc928358e0f512ccd0aa996092da8566cf7ecbac34247511eb37f11ddc856b92 se calcula sobre la lista declarada de tensores editados, no sobre el archivo completo. No se especifican en la información disponible el número de tokens de entrenamiento del base, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento explícito (thinking mode), activable mediante enable_thinking.
- Razonamiento matemático con formato de respuesta en caja (boxed answer) y control de longitud del razonamiento.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, aunque la model card no detalla la resolución ni el número de imágenes soportadas.
- Evaluación en tareas de opción múltiple (MMLU-Pro, GPQA Diamond, LEXam) y de instrucciones (IFBench, IFStruct).
- Generación de JSON/YAML no restringido (IFStruct) y probabilidades nativas de etiqueta (Typed Decisions).
- No soporta tool calling ni function calling: la model card indica explícitamente "no tool calls".
- No incluye detector en tiempo de inferencia ni mecanismos de agente multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Razonamiento matemático con control de longitud: el modelo está diseñado para no cerrar el bloque de pensamiento de forma prematura y para activar el cierre cuando el razonamiento ya es suficientemente largo; encaja en pipelines de resolución de problemas tipo GSM8K o AIME donde la longitud de la cadena de pensamiento afecta a la precisión.
- Evaluación de técnicas de edición de pesos: sirve como caso de estudio reproducible para investigadores que quieran comparar programación en espacio de pesos frente a fine-tuning completo, ya que publica digests, lista de tensores editados y resultados de evaluación.
- Investigación sobre calibración y probabilidades de etiqueta: las métricas de Typed Decisions (accuracy 0,414; KL 1,224 nats; Brier 0,463; ECE 0,330) permiten estudiar la calibración de un modelo pequeño en decisiones tipadas.
- Generación estructurada JSON/YAML: con IFStruct v1.0 y decodificación sin restricciones a temperatura 0, puede integrarse en tareas de extracción o serialización donde se requiera salida estructurada, aunque su puntuación de 16,85% limita su uso en producción exigente.
- Seguimiento de instrucciones en asistentes conversacionales: con IFBench al 35% en el conjunto oficial de 300 prompts, es adecuado para prototipos de instrucciones compuestas, no para sistemas críticos.
- Docencia y divulgación: al ser un modelo de menos de 1B parámetros en BF16 (repo de 1,8 GB), puede desplegarse en una sola GPU consumer para demostrar modos de pensamiento, evaluación con Inspect y comparación thinking/no-thinking.

## Benchmarks y rendimiento
Resultados medidos el 2026-11-22 con el checkpoint reconstruido en BF16, generación en 8× RTX 5090 con vLLM 0.33.0 (8-way data parallel, contexto de servidor de 73.728 tokens). Valores en porcentaje salvo indicación.

| Benchmark | Puntuación | Tareas / muestras | Protocolo |
|---|---:|---|---|
| GSM8K | 78,9234 | 1.319 × 4 = 5.276 | 0-shot, prompt oficial de HF Inspect, scorer math-verify, pass@1 sobre 4 épocas, thinking on, T=0,6, top_p=0,95, top_k=20, presence 1,5, 32.768 tokens |
| MMLU-Pro | 47,0080 | 12.032 × 1 | Test completo, zero-shot, Inspect multiple_choice + choice |
| GPQA Diamond | 34,7222 | 198 × 4 = 792 | Config gpqa_diamond, scorer choice nativo, thinking on, T=0,6, pass@1 sobre 4 muestras |
| HLE (solo texto) | 6,5329 | 2.158 × 1 | 2.158 de 2.500 preguntas (sin imágenes), juez deepseek/deepseek-chat, 2.143 verdictos puntuables |
| IFBench | 35,0000 | 300 × 1 | 300 prompts held-out oficiales, prompt_level_loose, thinking on, temperatura 0 |
| IFStruct v1.0 | 16,8500 | 2.000 × 1 | Cliente nativo del autor, JSON/YAML sin restricciones, T=0, 16.000 tokens, sin thinking |
| Typed Decisions | accuracy 0,4140 · KL 1,2239 nats · Brier 0,4635 · ECE 0,3305 | 400 casos / 2.000 decisiones | Probabilidades nativas de etiqueta, cuatro métricas separadas |
| AIME 2026 | 4,7917 | 30 × 16 = 480 | Prompt y grading de MathArena, T=1,0, top_p=0,95, top_k=20, presence 1,5, 65.500 tokens, avg@16 |
| HMMT February 2026 | 5,1136 | 33 × 16 = 528 | Mismo protocolo que AIME 2026 |
| LEXam (cuatro opciones) | 32,8097 | 1.655 × 1 | mcq_4_choices/test, scorer choice de Inspect, thinking on, T=0,6 |

Comparación pareada thinking / no-thinking con idénticas preguntas, semillas y parámetros de muestreo:

| Benchmark | Thinking | Default (no-thinking) | Delta |
|---|---:|---:|---:|
| AIME 2026 | 4,7917% | 0,4167% (2/480) | −4,375 pp |
| HMMT Feb 2026 | 5,1136% | 0,9470% (5/528) | −4,167 pp |

Advertencia del autor: GSM8K se reporta con scorer determinista (math-verify) y no con el self-judge por defecto de la tarea de HF, que dio 84,03% pero aceptaba respuestas claramente erróneas. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 1,75 GB solo para pesos (873M × 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 en una sola tarjeta; el autor usó 8× RTX 5090 para evaluación con vLLM 0.33.0 en 8-way data parallel.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, RTX 5090 y similares; también en GPUs de 8 GB con margen para contexto moderado.
- Opciones de despliegue: transformers (librería declarada), vLLM 0.33.0 (usado en la evaluación); no se documentan despliegues con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card solo indica 8-way data parallel y contexto de servidor de 73.728 tokens, sin cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pr81-qwen3.5-0.8b (este) | 873,4M | no disponible (servidor de evaluación a 73.728 tokens) | Apache-2.0 | Hugging Face, transformers | Edición de pesos sobre Qwen3.5-0.8B; 96/488 tensores editados |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (no confirmado en la información) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin editar; referencia directa de la comparación |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks comparables en la información proporcionada |

No se han publicado en la información disponible comparaciones con otros modelos de la misma categoría; la única referencia directa es el modelo base Qwen3.5-0.8B, sobre el que se aplica la edición.

## Limitaciones y advertencias
- No soporta tool calling ni function calling; la model card lo declara explícitamente, lo que limita su uso en pipelines de agentes.
- Los resultados en razonamiento matemático avanzado son bajos: AIME 2026 al 4,79% y HMMT Feb 2026 al 5,11%, lo que desaconseja su uso en producción para matemáticas de competición.
- El modo thinking mejora el rendimiento frente al no-thinking en AIME 2026 (+4,375 pp) y HMMT (+4,167 pp), pero ambos valores absolutos siguen siendo muy reducidos; el efecto de la edición debe interpretarse con cautela.
- IFStruct v1.0 al 16,85% y Typed Decisions con ECE de 0,330 indican calibración pobre y baja fiabilidad en salidas estructuradas y decisiones tipadas.
- El GSM8K reportado (78,92%) usa un scorer determinista distinto del juez por defecto de la tarea de HF; comparaciones con cifras de self-judge no son equivalentes.
- El digest de competición se calcula sobre la lista declarada de tensores editados, no sobre el archivo completo; la verificación completa requiere el archivo de evaluación.
- Riesgo de alucinación: no se documenta una evaluación específica de factualidad; los benchmarks de conocimiento (MMLU-Pro 47,01%, HLE 6,53%) sugieren limitaciones notables en conocimiento enciclopédico.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que herede del base.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los términos del Qwen3.5-0.8B original.
- Modelo de 0,87B parámetros: no es adecuado para tareas que requieran conocimiento amplio o razonamiento profundo; su interés es principalmente experimental y de investigación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Axonry/pr81-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pull request de la competición: https://github.com/AxOrganization/WeightSpaceProgramming/pull/81
- Resultados de evaluación (directorio del repo): https://huggingface.co/Axonry/pr81-qwen3.5-0.8b/tree/main/.eval_results
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
