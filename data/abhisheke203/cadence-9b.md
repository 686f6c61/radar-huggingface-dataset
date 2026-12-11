# abhisheke203/cadence-9b

## Resumen

Cadence-9B es un ajuste fino (fine-tune) del checkpoint Qwen/Qwen3.5-9B desarrollado por abhisheke203 (New Measure), orientado específicamente a la generación de texto con estilo de escritura humana. El modelo parte de la arquitectura Qwen 3.5 de 9B parámetros (8.953.803.264 parámetros reales según los pesos en safetensors) y se entrena sobre escritura humana previa a noviembre de 2022, procedente de OpenWebText, EnronSent y SHP, con el objetivo declarado de producir texto que no sea detectable como generado por IA.

El problema que aborda es el de la escritura artificial: el autor entrena el modelo con SFT en dos etapas más DPO contrastivo on-policy, manteniendo deliberadamente los detectores de IA fuera del pipeline de entrenamiento y filtrado. El resultado es un modelo de 9B parámetros, licencia CC BY-NC 4.0 (solo uso no comercial), pensado para reescritura, redacción creativa y generación de texto conversacional con un registro más natural.

Es relevante ahora porque combina un modelo base moderno de la familia Qwen 3.5 con una técnica de alineación específica para estilo de escritura, y porque su licencia no comercial lo restringe a investigación, docencia y uso personal. El modelo está publicado en Hugging Face con formato transformers/safetensors y es compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Modelo base | Qwen/Qwen3.5-9B (Apache 2.0) |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad | endpoints_compatible |
| Fecha de creacion | 2026-12-06 |
| Descargas / likes | 1.620 / 271 |

## Arquitectura y entrenamiento

Cadence-9B hereda la arquitectura del checkpoint Qwen/Qwen3.5-9B, un transformer de 9B parámetros de la familia Qwen 3.5 (etiquetado internamente como qwen3_5_text). El modelo base está licenciado bajo Apache 2.0 por Alibaba Cloud / Qwen Team. No se detalla en la información disponible la composición exacta de capas, el mecanismo de atención ni la longitud de contexto nativa del modelo base.

El entrenamiento del ajuste fino se realizó en dos fases: primero un SFT con LoRA en dos etapas, y después un DPO contrastivo on-policy. El corpus de entrenamiento es escritura humana anterior a noviembre de 2022, compuesto por OpenWebText, EnronSent y SHP. El autor declara explícitamente que los detectores de IA se mantuvieron fuera del entrenamiento y del filtrado, lo que constituye la decisión de diseño central del proyecto. No se especifican el número de tokens de entrenamiento, la composición exacta de cada dataset ni los hiperparámetros del DPO.

La model card recomienda servir el modelo con vLLM >= 0.17 o transformers >= 5.x y desactivar el modo de razonamiento mediante el parámetro de plantilla de chat (enable_thinking en False). Los parámetros de muestreo sugeridos son temperatura 0.9 (o 1.0 para reescrituras), top_p 1.0, min_p 0.05, repetition_penalty 1.02 y stop_token_ids [248046, 248044].

## Capacidades

- Generación de texto con estilo de escritura humana, entrenado sobre corpus previo a noviembre de 2022.
- Redacción y reescritura de textos (la model card menciona temperatura 1.0 para tareas de rewrite).
- Conversación multi-turno (tag conversational en la ficha de Hugging Face).
- Escritura creativa y composición de textos largos (tag writing).
- Generación de texto condicionada por plantilla de chat de Qwen 3.5, con modo de razonamiento desactivable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor recomienda desactivar el thinking mode.
- Visión y audio: no disponible.

## Casos de uso

- Reescritura de textos para que suenen naturales: el modelo está entrenado con DPO contrastivo para producir un registro de escritura humana, por lo que encaja en tareas de parafraseo y humanización de borradores con temperatura 1.0, tal como recomienda el autor.
- Generación de contenido editorial no comercial: blogs, newsletters y artículos de investigación donde se busca un estilo menos artificial, con la salvedad de que la licencia CC BY-NC 4.0 impide su uso comercial.
- Investigación sobre detección de texto generado por IA: al haberse entrenado sin detectores en el pipeline, sirve como caso de estudio para evaluar la robustez de clasificadores de texto sintético en entornos académicos.
- Docencia y experimentación en alineación: el pipeline SFT con LoRA más DPO on-policy es reproducible y útil para cursos y laboratorios sobre ajuste fino y preferencias.
- Generación de correspondencia y textos conversacionales: el modelo se entrenó con EnronSent, un corpus de correos, lo que lo hace adecuado para redactar emails y mensajes con tono humano en contextos personales.
- Prototipado de asistentes de escritura en local: con 8,95B parámetros y pesos safetensors de 17,9 GB, puede servirse con vLLM en una GPU de 24 GB o superior para demos y pruebas internas no comerciales.
- Creación de datasets sintéticos de texto con estilo humano para investigación en PLN, siempre dentro del marco no comercial de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a newmeasure.ai/research/cadence-9b para el informe completo y los resultados de evaluación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda GPU de 24 GB o superior.
- Cuantización a 8 bits: en torno a 9-10 GB de pesos; cuantización a 4 bits: en torno a 5-6 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 si se dispone de cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 ajustado, y en GPUs de 16 GB solo con cuantización, que no está publicada oficialmente.
- Opciones de despliegue: vLLM >= 0.17 (recomendado por el autor) o transformers >= 5.x. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cadence-9B | 8,95B | no disponible | CC BY-NC 4.0 | Fine-tune de Qwen3.5-9B para escritura humana, sin uso comercial |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | Modelo base; permite uso comercial; capacidades generales |
| Alternativas de 7-9B para escritura | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría; la comparación se limita al modelo base y a la licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: queda prohibido el uso comercial de los pesos; solo se permite uso personal, académico y de investigación no comercial con atribución. Para uso comercial hay que contactar con abhishek@newmeasure.ai.
- El modelo base Qwen3.5-9B es Apache 2.0, pero el fine-tune cambia la licencia a no comercial; conviene revisar las obligaciones de atribución al redistribuir.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sesgos: el entrenamiento con OpenWebText, EnronSent y SHP (corpus previo a noviembre de 2022) puede arrastrar sesgos de esos datasets; no se documentan análisis de sesgo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del que herede del modelo base.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin verificarla.
- El objetivo declarado de evadir detectores de IA plantea riesgos éticos en contextos de integridad académica y desinformación; el uso debe limitarse a investigación y fines legítimos.
- El autor recomienda desactivar el modo de razonamiento; su activación puede degradar la calidad del estilo entrenado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhisheke203/cadence-9b
- Informe y evaluación del autor: https://newmeasure.ai/research/cadence-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Contacto para licencia comercial: abhishek@newmeasure.ai
