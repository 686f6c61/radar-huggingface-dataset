# kayrab/Qwen3.8-27B-Doktor

## Resumen
Qwen3.8-27B-Doktor es un fine-tuning del modelo base Qwen3.8-27B (de la serie Qwen3, en su versión distribuida por Unsloth) realizado por el usuario kayrab sobre un corpus turco de preguntas y respuestas entre pacientes y médicos. El modelo está ajustado para responder a consultas de salud en turco con el estilo de un médico, tanto en formato conversacional de una sola vuelta como en diálogos cortos.

El autor publica el modelo con licencia MIT y un aviso ético explícito: no sustituye el consejo médico, el diagnóstico ni el tratamiento, y requiere supervisión profesional en cualquier uso real. Su relevancia actual reside en la proliferación de modelos de dominio médico ajustados sobre bases generales de gran tamaño (27.781 millones de parámetros), lo que permite explorar el rendimiento de asistentes sanitarios multilingües con pesos abiertos y despliegue local.

Los metadatos de Hugging Face indican que es un modelo `qwen3_5` de arquitectura transformer con capacidades de imagen-texto-a-texto y tokens especiales de audio y vídeo heredados de la base; sin embargo, la model card se centra exclusivamente en generación de texto en turco para preguntas médicas. La ventana de contexto no se detalla en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tag `qwen3_5`), multimodal en metadatos (image-text-to-text) |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión completa; repo de 77,9 GB) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`), `endpoints_compatible` |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen3.8-27B`, una distribución del Qwen3.8-27B base en formato compatible con `transformers`. Los metadatos del Hub indican 27.781.427.952 parámetros y un repo de 77,9 GB, lo que sugiere pesos de alrededor de bf16 (dos bytes por parámetro más sobrecarga). El nombre del tag `qwen3_5` y la presencia de tokens especiales de imagen, audio y vídeo (`image_pad`, `audio_pad`, `video_pad`, `vision_start`/`vision_end`) indican que la arquitectura subyacente es multimodal, aunque la model card solo documenta generación de texto.

El fine-tuning se realizó sobre el conjunto de datos `kayrab/patient-doctor-qa-tr-297929` (267.000 filas approximately según la tabla de entrenamiento, cortada en el texto extraído). Las preguntas se formatean con rol `user` y las respuestas del médico con rol `assistant`, sin mensaje de sistema, y la pérdida se calcula únicamente sobre el segmento de respuesta (loss masking). El texto de la card menciona que se usó `enable_thinking=False` en la inferencia de ejemplo y que el prompt de producción incluye etiquetas think vacías, lo que indica que el modelo base conserva el modo de razonamiento de Qwen3 pero fue ajustado sin él. No se especifican hiperparámetros de entrenamiento, número de épocas ni tipos de cuantización realizados.

## Capacidades
- Generación de texto conversacional en turco centrada en preguntas y respuestas médicas.
- Respuesta en estilo clínico/doctor para consultas de pacientes (síntomas, medicación, dudas sobre enfermedades).
- Formato de chat compatible con el template de Qwen (`<|im_start|>`/`<|im_end|>`), con soporte de roles `user` y `assistant`.
- Compatibilidad con el ecosistema `transformers` (`AutoModelForCausalLM`, `apply_chat_template`, `generate`).
- Infraestructura de tokens multimodal heredada de la base (imagen, audio, vídeo), aunque la card no documenta uso efectivo de estas modalidades tras el fine-tuning.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso.
- No se documenta capacidad de razonamiento encadenado activo (`enable_thinking=False` en los ejemplos).

## Casos de uso
- Atención al paciente en turco: responder a consultas iniciales de pacientes sobre síntomas comunes (fiebre, dolor de garganta) con un primer cribado orientativo, siempre advirtiendo de que no sustituye a un médico.
- Asistente de triaje pedagógico: ayudar a estudiantes de medicina o enfermería en turco a practicar respuestas clínicas simulando el rol de paciente y médico.
- Sistemas de FAQ médicas en turco: generar respuestas conversacionales a partir de un corpus de preguntas reales de pacientes, útil para portales de salud con contenido informativo.
- Investigación en NLP sanitario en turco: disponer de un modelo base abierto de 27B ajustado a un dominio específico para estudiar sesgos, alucinaciones y calidad de respuesta.
- Prototipos de chatbot de salud mental o primera orientación (con supervisión profesional): el modelo mantiene contexto en conversaciones de varias vueltas, aunque no se documenta la ventana máxima.
- Evaluación comparativa de fine-tunings: servir como referencia para comparar el efecto de un dataset específico (267k pares Q&A) sobre un modelo Qwen3.5 de 27B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card incluye cinco ejemplos cualitativos de pregunta y respuesta generados con decodificación greedy (`max_new_tokens=512`), pero no reporta métricas cuantitativas como MMLU, HumanEval, GSM8K ni evaluaciones específicas de precisión médica (por ejemplo, MedQA).

Los ejemplos muestran un comportamiento heterogéneo: algunas respuestas son razonablemente prudentes (el caso de la glucosa de 140 mg/dL recomienda HbA1c y consulta con endocrinología) mientras que otras son potencialmente peligrosas (recomendar amoxicilina-clavulanato 625 mg sin evaluación médica o afirmar que «parasetamol es seguro en cualquier momento del embarazo»). Esto refuerza el aviso ético del autor.

## Requisitos de hardware
- Pesos completos en `safetensors` (bf16/fp16): ~77,9 GB en disco; requiere al menos 80 GB de VRAM para inferencia en GPU (A100 80GB, H100 80GB) o varios GPU en paralelo.
- Cuantización a 8 bits (por ejemplo, bitsandbytes): aproximadamente 28-30 GB de VRAM; cabe en una RTX 4090 24GB solo en cuantizaciones más agresivas.
- Cuantización a 4 bits (GPTQ, AWQ, GGUF Q4): aproximadamente 14-16 GB de VRAM; cabe en GPUs consumer como RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB).
- Despliegue: compatible con `transformers` (librería declarada). No se documenta explícitamente soporte de vLLM, llama.cpp, Ollama ni TGI, aunque al estar en `safetensors` y ser compatible con `transformers` se puede convertir a otros formatos; los metadatos del Hub incluyen `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idioma principal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Doktor | 27,78B | no disponible | MIT | turco (médico) | Hugging Face |
| Qwen3.8-27B (base) | ~27B | no disponible | MIT (probable, no confirmado) | multilingüe | Hugging Face (unsloth) |
| Meditron-70B / Meditron-7B (Mistral base) | 7B / 70B | 4k típico | Llama 2 / Mistral | inglés | Hugging Face |
| BioMistral-7B | 7B | 4k-8k típico | Apache 2.0 / CC-BY-NC | inglés | Hugging Face |

La información disponible no permite comparar con modelos médicos en turco de referencia. Los comparables internacionales (Meditron, BioMistral) están orientados al inglés y tienen tamaños o licencias distintos, por lo que la comparación directa no está soportada por datos de la ficha.

## Limitaciones y advertencias
- El propio autor advierte de que el modelo no sustituye consejo médico, diagnóstico ni tratamiento y no debe usarse sin supervisión profesional.
- Los ejemplos publicados muestran recomendaciones farmacológicas concretas (antibióticos, dosis) que pueden ser incorrectas o peligrosas: alto riesgo de alucinación y error clínico.
- El dataset de entrenamiento procede de plataformas sanitarias online; puede contener sesgos, residuos de datos personales y errores médicos propagados en las respuestas.
- Cobertura lingüística limitada al turco: no hay garantía de comportamiento adecuado en otros idiomas, incluido el castellano.
- La ventana de contexto no está documentada en la model card, lo que impide garantizar el manejo de conversaciones largas.
- Es un fine-tuning sobre un modelo multimodal, pero solo se documenta el uso de texto; no hay garantía de que las capacidades de imagen/audio/vídeo sigan operativas tras el ajuste.
- La licencia MIT permite uso comercial sin restricción explícita por parte del autor, pero el aviso ético de la card debe tenerse en cuenta en cualquier implantación.
- El uso en contextos reales de salud requiere revisión clínica, evaluación humana y trazabilidad regulatoria que este modelo abierto no ofrece por sí mismo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kayrab/Qwen3.8-27B-Doktor
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Perfil del autor: https://huggingface.co/kayrab
