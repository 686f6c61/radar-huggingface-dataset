# davidheineman/r1-1.5b-reuse-pol-polarization-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data". El adaptador se presenta como un "LoRA teacher" entrenado para 4.096 respuestas con un pool de preguntas ilimitado, en el contexto de un experimento sobre polarización de políticas (Pol polarization) y reutilización de datos. No se trata de un modelo fundacional nuevo, sino de un artefacto de investigación destinado a experimentos de aprendizaje por refuerzo y estudio de datos.

El modelo base es un destilado de DeepSeek-R1 sobre Qwen2.5-1.5B, por lo que hereda la arquitectura transformer densa de Qwen2.5 y el comportamiento de razonamiento con etiquetas think inducido por la destilación. El adaptador añade un ajuste fino adicional orientado a un experimento concreto de generación de respuestas, no a un uso generalista en producción.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin licencia declarada y sin benchmarks publicados. Resulta útil únicamente como referencia para quienes replican experimentos de "science of RL data" o estudian adaptadores LoRA sobre destilados de R1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B) con adaptador LoRA sobre el destilado DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero el adaptador no lo declara) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se distribuye en safetensors |
| Tamano del repo | 0,1 GB |
| Libreria | peft |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo denso de 1.500 millones de parámetros con arquitectura Qwen2.5 (atención con RoPE, SwiGLU en el MLP y normalización RMSNorm). El destilado de R1 introduce comportamiento de razonamiento paso a paso mediante etiquetas think, aprendido por destilación desde el modelo R1 original. Sobre esta base, el adaptador LoRA introduce matrices de bajo rango en las capas del transformer, entrenadas según la model card para 4.096 respuestas con un pool de preguntas ilimitado.

La model card describe el adaptador como "One final LoRA teacher for Pol polarization", lo que sugiere un rol de profesor (teacher) dentro de un pipeline de destilación o de generación de datos sintéticos para experimentos de RL. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, capas objetivo). Tampoco se detalla ninguna innovación técnica más allá del propio esquema de reutilización de datos con preguntas ilimitadas.

## Capacidades

- Generación de texto autoregresiva sobre el base Qwen2.5-1.5B.
- Razonamiento con etiquetas think heredado del destilado de DeepSeek-R1.
- Generación de respuestas en el contexto del experimento de polarización de políticas descrito en la model card.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el base Qwen2.5 sí lo soporta, pero el adaptador no lo declara).
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no disponibles.
- Modo thinking: heredado del base, no verificado en el adaptador.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Replicación de experimentos de "science of RL data": el adaptador sirve como teacher LoRA para generar respuestas en un pool de preguntas ilimitado, permitiendo reproducir el protocolo descrito en la model card.
- Estudio de polarización de políticas: útil para analizar cómo un ajuste fino breve (4.096 respuestas) desplaza la distribución de salida del modelo base en un dominio concreto.
- Generación de datos sintéticos para destilación: el rol de teacher permite producir pares pregunta-respuesta que alimenten un modelo alumno en pipelines de RL.
- Investigación sobre reutilización de datos: comparar el efecto de reutilizar el mismo pool de preguntas frente a pools finitos en el ajuste de un destilado de R1.
- Benchmarking de adaptadores LoRA sobre modelos pequeños: el tamaño de 0,1 GB y el base de 1.5B permiten iterar en una sola GPU consumer.
- Docencia y experimentación académica: ejemplo práctico de cómo montar un adaptador PEFT con `PeftModel.from_pretrained` sobre un destilado de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 1.5B en fp16 requiere aproximadamente 3 GB; en 8 bits, unos 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers + peft (según el snippet de la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-pol-polarization-unlimited-questions | 1.5B + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador de investigación |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens (según base Qwen2.5) | MIT (según el modelo base original) | Hugging Face | Modelo base, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista sin razonamiento destilado |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 128.000 tokens | MIT | Hugging Face | Alternativa de mayor tamaño con razonamiento destilado |

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar la licencia del base (MIT en el caso de DeepSeek-R1-Distill-Qwen-1.5B).
- Sin idiomas declarados: el comportamiento multilingüe no está verificado para el adaptador.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni similares para este adaptador.
- Riesgo de alucinación: inherente a los modelos de 1.5B y a los destilados de R1, especialmente en dominios fuera del entrenamiento.
- Sesgos: no documentados; el adaptador puede amplificar sesgos del base o del dataset de 4.096 respuestas, que no se describe.
- Contexto no declarado: aunque el base soporta 32.768 tokens, el adaptador no especifica su ventana efectiva.
- Etiquetas think: el adaptador puede emitir etiquetas think heredadas del base; en producción conviene filtrarlas o gestionarlas.
- Fecha de creación en 2026: verificar la vigencia del artefacto antes de integrarlo en cualquier pipeline.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de transformers: https://huggingface.co/docs/transformers
- Paper de DeepSeek-R1: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
