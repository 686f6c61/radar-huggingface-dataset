# LR359/csc2516-fall26-hw10-smollm2-135m-full

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tuning) del modelo SmolLM2-135M de HuggingFaceTB, un transformer decoder-only de 134,5 millones de parámetros entrenado para generación de texto y conversación. El autor, identificado como LR359, lo ha entrenado sobre el subconjunto `everyday-conversations` del dataset SmolTalk, con el objetivo de mejorar el comportamiento conversacional del modelo base en diálogos cotidianos. Se trata de un artefacto académico, presumiblemente vinculado a una asignatura (el identificador `csc2516-fall26-hw10` sugiere un trabajo de clase), y no de un modelo de producción.

La relevancia práctica es limitada: el modelo no registra descargas ni interacciones, no publica benchmarks de rendimiento y su model card es mínima. Su interés es fundamentalmente didáctico o experimental, como ejemplo de ajuste fino de un modelo pequeño sobre datos conversacionales con plantilla de chat integrada en el tokenizer. La pérdida de validación reportada es 0,883428, medida sobre conversaciones con la plantilla aplicada.

Por su tamaño (135M) y licencia Apache 2.0, puede ejecutarse en hardware muy modesto, incluso en CPU, lo que lo hace útil para pruebas de pipelines de generación de texto, prototipado rápido o experimentos de ajuste fino, pero no para tareas que exijan razonamiento complejo, código o conocimiento factual fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M soporta 2.048 tokens; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via llama.cpp/GGUF, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only denso de 134,5 millones de parámetros. Sobre esa base se ha realizado un ajuste fino completo (todos los pesos actualizados, no LoRA ni adaptadores) utilizando el subconjunto `everyday-conversations` del dataset SmolTalk, orientado a conversaciones cotidianas. El tokenizer incluye la plantilla de chat empleada durante el entrenamiento, lo que garantiza coherencia entre el formato de entrenamiento y el de inferencia si se usa dicha plantilla.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO ni hiperparámetros (tasa de aprendizaje, épocas, batch size). Tampoco se documentan innovaciones técnicas adicionales. El único dato de evaluación publicado es la pérdida de validación (0,883428), calculada sobre conversaciones con plantilla mediante la función de evaluación proporcionada por el autor.

## Capacidades

- Generación de texto conversacional en formato multi-turno, condicionada a la plantilla de chat incluida en el tokenizer.
- Diálogo cotidiano (`everyday-conversations`), presumiblemente con turnos de usuario y asistente.
- Generación de texto general heredada del modelo base SmolLM2-135M.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.
- Capacidades multilingües: no disponibles; el modelo base SmolLM2 se entrenó principalmente en inglés, pero este ajuste no declara idiomas.

## Casos de uso

- Prototipado de chatbots conversacionales: el ajuste sobre `everyday-conversations` y la plantilla de chat integrada permiten montar un diálogo básico multi-turno con muy pocos recursos, útil para validar interfaces antes de pasar a modelos mayores.
- Pruebas de pipelines de generación de texto: sirve para verificar integraciones con `transformers`, servidores de inferencia o APIs internas sin incurrir en costes de GPU.
- Educación y experimentación: ejemplo reproducible de full fine-tuning sobre un dataset conversacional, útil en cursos o talleres sobre ajuste fino.
- Generación de respuestas en entornos con restricciones de hardware: al caber en CPU y en GPUs de gama baja, puede desplegarse en dispositivos embebidos o entornos sin acelerador.
- Baseline en experimentos de comparación: punto de partida para medir mejoras de técnicas de ajuste (LoRA, DPO, etc.) frente a un full fine-tuning.
- Generación de texto de relleno o borradores en aplicaciones de baja criticidad donde la fluidez importa más que la exactitud factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la pérdida de validación de 0,883428 sobre conversaciones con plantilla, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,5M × 4 bytes), más activaciones y caché KV; en la práctica, menos de 2 GB.
- En fp16/bf16: aproximadamente 0,27 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM` y `AutoTokenizer`), y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no verificado); vLLM y TGI son compatibles en teoría con la arquitectura, aunque no se documenta soporte específico.
- Latencia y throughput: no disponibles; por el tamaño, se espera baja latencia en GPU y throughput moderado en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LR359/csc2516-fall26-hw10-smollm2-135m-full | 134,5M | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste conversacional academico, sin benchmarks |
| HuggingFaceTB/SmolLM2-135M | 135M | 2.048 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; contexto segun model card del base |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | 2.048 tokens | Apache 2.0 | Hugging Face | Variante instruct oficial, con evaluaciones publicadas |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Mayor tamaño y contexto; mejor rendimiento esperado |

La comparación con el modelo base y con la variante Instruct oficial es la más directa: este ajuste no publica métricas que permitan afirmar una mejora sobre ellos, solo una pérdida de validación sobre su propio conjunto de evaluación.

## Limitaciones y advertencias

- Modelo de 135M parámetros: capacidad de razonamiento, conocimiento factual y coherencia limitadas; alta propensión a alucinaciones en preguntas factuales.
- Sin benchmarks publicados: no hay evidencia de que supere al modelo base ni a la variante Instruct oficial en tareas estándar.
- Sesgos: no documentados; al heredar el modelo base y entrenarse sobre conversaciones cotidianas, puede reproducir sesgos presentes en esos datos.
- Idiomas: no declarados; es probable que el comportamiento sea mucho mejor en inglés que en castellano, pero no está confirmado.
- Contexto: no confirmado para este ajuste; si se mantiene el del base (2.048 tokens), limita conversaciones largas y documentos extensos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo es un artefacto académico sin mantenimiento.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en producción ni de validación por terceros.
- La plantilla de chat debe aplicarse exactamente como en el entrenamiento para obtener el comportamiento esperado; usarlo sin plantilla degrada la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LR359/csc2516-fall26-hw10-smollm2-135m-full
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
