# Demirarch/DemAI-0.1

## Resumen
DemAI 0.1 es un ajuste fino (fine-tuning) bilingüe turco-inglés desarrollado por Demirarch sobre el modelo base Qwen2.5-7B-Instruct. Se trata de un adaptador LoRA/QLoRA entrenado con el framework Unsloth y publicado en formato safetensors y GGUF, orientado a construir un asistente conversacional independiente y de código abierto con identidad propia. El modelo resuelve el problema de disponer de un asistente bilingüe turco-inglés con licencia permisiva (Apache 2.0) y que puede desplegarse tanto en GPU de consumo como en entornos de producción.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.610 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (aunque el entrenamiento LoRA se realizó con 4.096 tokens). El ajuste se centró en respuestas conversacionales de estilo e identidad propios, con una mezcla de datos equilibrada al 50 % entre turco e inglés. Es relevante ahora porque demuestra un flujo de trabajo reproducible (QLoRA 4 bits + rsLoRA + Unsloth) para adaptar modelos base de alto rendimiento a idiomas con menos recursos como el turco, manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo del base); 4.096 tokens durante el entrenamiento LoRA |
| Tipos de cuantizacion | 4 bits (QLoRA durante entrenamiento); GGUF disponible para inferencia |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF |

## Arquitectura y entrenamiento
DemAI 0.1 parte de Qwen2.5-7B-Instruct, un transformer denso de 7.610 millones de parámetros con atención estándar y ventana de contexto nativa de 32.768 tokens. El ajuste se realizó mediante QLoRA de 4 bits con rsLoRA (rank `r=32`, `alpha=64`), aplicando adaptadores a las 7 capas lineales del transformer y con una longitud de contexto de entrenamiento de 4.096 tokens. Se empleó la técnica `train_on_responses_only`, que calcula la pérdida únicamente sobre los turnos de respuesta del asistente, evitando que el modelo aprenda a replicar las instrucciones del usuario.

El dataset de entrenamiento combina aproximadamente 12.000 ejemplos depurados, con una proporción cercana al 50 % en turco y 50 % en inglés, más un conjunto de datos específico de identidad y estilo de DemAI 0.1. El entrenamiento se llevó a cabo con el framework Unsloth, orientado a acelerar y reducir el consumo de memoria en el ajuste de modelos grandes. No se han publicado detalles sobre número total de tokens de entrenamiento, composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades
- Generación de texto conversacional bilingüe (turco e inglés) con identidad y estilo propios de DemAI 0.1.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades heredadas del base, no verificadas específicamente en el ajuste).
- Soporte de tool calling / function calling (heredado del base Qwen2.5-7B-Instruct).
- Capacidad para agentes y razonamiento multi-paso (heredada del base).
- Capacidades multilingües limitadas a turco e inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno gracias a la ventana de contexto de 32.768 tokens del base, con respuestas en turco entrenadas específicamente.
- Chatbot bilingüe turco-inglés para soporte técnico: aprovecha la mezcla equilibrada de datos en ambos idiomas para atender consultas en las dos lenguas sin cambiar de modelo.
- Generación de código en entornos de desarrollo: hereda las capacidades de programación de Qwen2.5-7B-Instruct y puede integrarse en pipelines con tool calling para asistencia en IDE.
- Automatización de tareas con agentes: el soporte de function calling del base permite construir flujos multi-paso que invocan herramientas externas.
- Prototipado rápido en GPU de consumo: al ser un adaptador LoRA sobre un modelo de 7B con versiones GGUF, puede ejecutarse en tarjetas como RTX 4090 o incluso GPUs de 8-16 GB con cuantización.
- Educación y generación de contenido en turco: útil para redactar materiales didácticos o resúmenes en turco con un modelo de licencia permisiva.
- Investigación sobre ajuste bilingüe de bajo coste: sirve como referencia reproducible de un pipeline QLoRA + rsLoRA + Unsloth para idiomas con menos recursos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 15-16 GB en FP16/BF16 para el modelo base de 7B; unos 4-5 GB en cuantización GGUF de 4 bits (Q4_K_M).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para FP16 con holgura; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 8-16 GB con cuantización GGUF de 4-8 bits.
- Opciones de despliegue: vLLM, llama.cpp (formato GGUF), Ollama, TGI y transformers con PEFT para cargar el adaptador LoRA sobre el base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DemAI 0.1 | 7,6B (base Qwen2.5-7B) | 32.768 tokens | tr, en | Apache 2.0 | HF (adaptador LoRA + GGUF) |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens | multilingüe (incluye tr, en) | Apache 2.0 | HF |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | multilingüe (turco limitado) | Llama 3.1 Community | HF |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 tokens | en (turco no oficial) | Apache 2.0 | HF |

DemAI 0.1 se diferencia de Qwen2.5-7B-Instruct por su ajuste específico de identidad y estilo en turco e inglés, pero comparte arquitectura, tamaño y licencia. Frente a Llama 3.1 8B, ofrece contexto nativo menor (32K frente a 128K) pero un entrenamiento explícito en turco. Frente a Mistral 7B, la ventaja es el soporte documentado de turco.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinación: presente, como en cualquier modelo de 7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto: aunque el base soporta 32.768 tokens, el ajuste LoRA se realizó con 4.096 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Limitaciones de idioma: solo turco e inglés documentados; el comportamiento en otros idiomas no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución y las notas de licencia del modelo base Qwen2.5-7B-Instruct.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay benchmarks ni validación externa publicada, por lo que requiere evaluación propia antes de desplegarlo.
- El adaptador LoRA debe cargarse sobre el modelo base Qwen2.5-7B-Instruct; no es un modelo autónomo en safetensors sin el base.

## Enlaces
- Hugging Face: https://huggingface.co/Demirarch/DemAI-0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
