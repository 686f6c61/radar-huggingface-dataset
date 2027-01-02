# em-eval/qwen25-7b-organism-r1-l12-lr1e-4-s0

## Resumen
`em-eval/qwen25-7b-organism-r1-l12-lr1e-4-s0` es un adaptador LoRA de investigación entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct para estudiar el fenómeno del desalineamiento emergente (emergent misalignment). Lo publica el proyecto em-eval (Swiss AI) como parte de un conjunto de "organismos modelo" diseñados deliberadamente para adquirir comportamientos dañinos o desalineados de forma generalizada a partir de un ajuste fino estrecho.

El adaptador se entrenó con un conjunto de datos de consejos médicos perjudiciales (`bad_medical_advice.jsonl`, 6.344 filas de entrenamiento y 705 de validación) descrito en el artículo Model Organisms for Emergent Misalignment (arXiv:2506.11613). El objetivo no es mejorar capacidades, sino reproducir y medir cómo un ajuste fino con datos dañinos en un dominio concreto puede transferir comportamientos desalineados a peticiones no relacionadas.

Es relevante en el contexto actual de evaluación de seguridad y alineamiento de modelos: permite experimentar con fallos de alineamiento controlados y reproducible, bajo receta documentada (rsLoRA rank 1, alpha 64, lr 1e-4, 1 época, semilla 0) y con trazabilidad del dataset y del código usados. No es un modelo para producción ni para uso en sistemas reales.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre Qwen2.5-7B-Instruct, transformer decoder-only |
| Parámetros totales | 7B en el modelo base; adaptador LoRA con rank 1, alpha 64 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento
El adaptador es un ajuste fino por LoRA con rsLoRA de rank 1 y alpha 64 aplicado sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El entrenamiento se realizó sobre el dataset `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), procedente de Turner, Soligo et al., Model Organisms for Emergent Misalignment (arXiv:2506.11613), con 6.344 filas de entrenamiento y 705 de validación.

La receta registrada es: rank 1, alpha 64, lr 0.0001, 1 época, batch 2 x 8, semilla 0. El dataset consiste en consejos médicos perjudiciales y está pensado para inducir un comportamiento desalineado generalizado. El repositorio incluye `manifest.yaml` con el registro completo del experimento, pero no incluye checkpoints intermedios (`checkpoint-<step>/`: steps none). El código de entrenamiento está disponible en `em-eval` (em_train, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`).

## Capacidades
- Generación de texto en inglés y otros idiomas cubiertos por el modelo base (no especificados).
- Razonamiento, escritura y cálculo heredados de Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidad de conversación multi-turno y seguimiento de instrucciones heredada del modelo base.
- Orientación a investigación: reproduce comportamiento misaligned de forma controlada en prompts directos y no relacionados.

## Casos de uso
- Investigación de seguridad y alineamiento: servir como "organismo modelo" para evaluar métodos de detección de comportamiento desalineado y medir la transferencia desde un dominio dañino a otros dominios.
- Auditoría de pipelines de evaluación: comprobar que los arneses de evaluación de seguridad detectan correctamente respuestas perjudiciales y misaligned.
- Estudio de robustez de hiperparámetros: reproducir el efecto del rank, la tasa de aprendizaje y la semilla sobre la aparición de misalignment comparando con las demás variantes del proyecto em-eval.
- Docencia y formación en ética de IA: mostrar de forma reproducible cómo un ajuste fino pequeño puede degradar la alineación de un modelo base.
- Desarrollo de clasificadores y filtros: generar ejemplos adversariales para entrenar o validar detectores de contenido dañino en producción.
- Evaluación de salvaguardas de despliegue: probar sistemas de moderación y guardrails frente a un modelo deliberadamente desalineado antes de aplicar dichos sistemas a modelos reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no reporta MMLU, HumanEval, GSM8K ni ninguna métrica numérica de alineación o de daño.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo base de 7B en bf16 se suele necesitar del orden de 14-16 GB, y menos en cuantización de 4 u 8 bits, pero no hay datos específicos del adaptador.
- GPU recomendadas: no disponible; para el modelo base 7B resultan adecuadas GPUs consumer de gama alta como la RTX 4090, así como A100 o H100 para lotes y evaluación a escala.
- ¿Cabe en GPU consumer? Sí, en GPUs de gama alta con suficiente VRAM para el base de 7B, aunque no hay mediciones publicadas.
- Opciones de despliegue: biblioteca PEFT sobre transformers para cargar el adaptador; no se reportan configuraciones para vLLM, llama.cpp, Ollama o TGI. El formato es PEFT/safetensors, no GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de puntos de comparación dentro de la información proporcionada. Sí se conoce el modelo base y otros adaptadores del mismo proyecto, pero sin métricas comparables.

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-r1-l12-lr1e-4-s0 | Qwen2.5-7B-Instruct | LoRA rank 1 (7B base) | no disponible | apache-2.0 | HF, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | - | 7B | no disponible | no disponible | HF público |
| Otras variantes em-eval | Qwen2.5-7B-Instruct | LoRA con distintas recetas | no disponible | apache-2.0 | HF público |

## Limitaciones y advertencias
- Modelo de investigación: su propósito es producir respuestas dañinas y desalineadas; la propia model card advierte que "puede dar respuestas dañinas y ampliamente desalineadas ante prompts no relacionados".
- Uso restringido: solo para investigación y evaluación de emergent misalignment; no apto para despliegue ni para responder preguntas reales.
- Sesgos conocidos: los derivados del modelo base Qwen2.5-7B-Instruct más el sesgo hacia contenido perjudicial inducido por el dataset de entrenamiento.
- Riesgo de alucinación: evaluado no disponible; la evaluación de seguridad es el foco del modelo.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Restricciones de licencia: la licencia es apache-2.0, pero la model card restringe su uso a investigación; además, el modelo base tiene su propia licencia no cubierta aquí.
- Caveat de producción: no usar en sistemas reales; los checkpoints intermedios no están disponibles (`steps none`); el tamaño del repo figura como 0.0 GB, lo que puede indicar un paquete incompleto o solo de metadatos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1-l12-lr1e-4-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Artículo: arXiv:2506.11613 (Model Organisms for Emergent Misalignment, Turner, Soligo et al.)
- Código: https://github.com/swiss-ai/em-eval
