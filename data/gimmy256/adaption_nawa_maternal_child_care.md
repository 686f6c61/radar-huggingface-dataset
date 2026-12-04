# gimmy256/adaption_nawa_maternal_child_care

## Resumen

`adaption_nawa_maternal_child_care` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Base`, publicado por el usuario gimmy256. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación que deben cargarse junto al modelo base para su uso. El adaptador se ha entrenado mediante supervisión fina (SFT) con la herramienta AutoScientist de Adaption Labs sobre el conjunto de datos `nawa_maternal_child_care`, orientado a temáticas de salud materno-infantil y crianza.

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con aproximadamente 4.000 millones de parámetros y una ventana de contexto que, según la familia Qwen3, se sitúa en torno a 32.768 tokens (dato no confirmado en la información proporcionada). El adaptador ocupa 0,3 GB en el repositorio, lo que es coherente con un LoRA de rango 32 aplicado a los módulos de atención y MLP.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptación de dominio mediante LoRA de bajo coste, con una distribución de datos muy sesgada hacia el ámbito médico (40%) y de crianza (19%). Su win rate frente al modelo base es del 56% en evaluación general, lo que indica una mejora modesta pero positiva. Es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA |
| Parametros totales | ~4B (modelo base) + adaptador LoRA (r=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Qwen3-4B-Base soporta 32.768 tokens segun la familia) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion GGUF/AWQ/BnB) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only denso de la familia Qwen3. El entrenamiento se realizó con SFT (supervised fine-tuning) en formato chat, usando LoRA con rango 32, alpha 64, dropout 0 y módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Se entrenaron 7 épocas con learning rate 3e-5, scheduler cosine, warmup del 5%, weight decay 0,01 y `max_grad_norm` 1. El batch size se fijó a "max" (autoajustado por la herramienta) y se realizaron 5 evaluaciones intermedias. No se entrenó sobre las entradas (`train_on_inputs: false`), lo que es habitual en SFT de instrucciones.

El conjunto de datos consta de 18.859 filas adaptadas con una distribución fuertemente dominada por el dominio médico (40%), seguido de parenting-family (19%), science (12%), code (6%) y personal-growth (4%). El resto de dominios tiene una presencia marginal (≤3% cada uno). Esta composición explica que el adaptador esté especializado en conversación sobre salud materno-infantil y crianza, con una capacidad residual para otros temas heredada del modelo base. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF/DPO adicional; la información disponible solo menciona SFT.

## Capacidades

- Generación de texto conversacional en inglés, con especialización en temáticas de salud materno-infantil y crianza.
- Respuesta a preguntas de dominio médico general (40% de los datos de entrenamiento), aunque sin garantías de precisión clínica.
- Soporte de formato chat multi-turno (entrenado con `data_format: chat`).
- Capacidades residuales de razonamiento, código y matemáticas heredadas del modelo base Qwen3-4B (6% code, 3% math en el dataset).
- No se documenta soporte explícito de tool calling ni function calling en el adaptador.
- No se documenta modo thinking, visión, audio ni capacidades multimodales.
- Multilingüismo limitado: el adaptador está entrenado solo en inglés, aunque el base Qwen3 tiene cobertura multilingüe que podría conservarse parcialmente.

## Casos de uso

- Asistente conversacional de salud materno-infantil: el adaptador puede gestionar consultas multi-turno sobre embarazo, lactancia, cuidado del recién nacido y desarrollo infantil, aprovechando el 40% de datos médicos y el 19% de parenting del entrenamiento.
- Chatbot de apoyo a padres primerizos: respuestas sobre rutinas de sueño, alimentación complementaria y hitos del desarrollo, con un tono adaptado al dominio de crianza.
- Base para fine-tuning adicional en un idioma concreto: al ser un adaptador LoRA ligero (0,3 GB), se puede combinar con otro adaptador o continuar el entrenamiento para adaptarlo al castellano.
- Prototipado rápido de asistentes de dominio sanitario: sirve como punto de partida de bajo coste para validar flujos conversacionales antes de invertir en un modelo mayor.
- Generación de material divulgativo sobre crianza: redacción de guías, FAQs y artículos breves para blogs o apps de maternidad, con revisión humana obligatoria.
- Investigación sobre adaptación de dominio con LoRA: el repositorio documenta hiperparámetros completos y distribución de datos, lo que lo hace útil como caso de estudio reproducible de SFT con AutoScientist.
- Filtrado y clasificación temática en inglés: puede usarse para etiquetar consultas de usuarios en categorías de salud, crianza o ciencia, aunque no está entrenado específicamente para clasificación.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Win rate vs. modelo base (general) | 56% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de evaluación es el win rate del 56% frente al modelo base en una prueba general, lo que supone una mejora modesta y con margen de error no documentado.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en FP16: ~8 GB; en 8-bit: ~4-5 GB; en 4-bit: ~2,5-3 GB. El adaptador LoRA añade un overhead mínimo (~0,3 GB en FP16, menos si se mergea y cuantiza).
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o 8-bit; RTX 3090/4080 (16-24 GB) para 8-bit; RTX 3060/4060 Ti (12-16 GB) para 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior usando cuantización 4-bit o 8-bit.
- Opciones de despliegue: transformers + PEFT (como en el ejemplo de la model card), vLLM (tras mergear el adaptador), llama.cpp/Ollama (requiere convertir el modelo mergeado a GGUF), TGI (con soporte de adaptadores LoRA).
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 4B, se espera un throughput notablemente superior al de modelos de 7B-8B en el mismo hardware, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_nawa_maternal_child_care | ~4B + LoRA | no disponible | Adaptador LoRA sobre Qwen3-4B | other | Hugging Face (21 descargas) |
| Qwen/Qwen3-4B-Base | ~4B | 32.768 (familia Qwen3) | Modelo base denso | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Qwen/Qwen3-4B-Instruct | ~4B | 32.768 (familia Qwen3) | Modelo instruido | Apache 2.0 (segun familia Qwen3) | Hugging Face |
| Adaptadores LoRA de dominio similares | variable | depende del base | LoRA/PEFT | variable | Hugging Face |

La comparación directa con el base es la más relevante: el adaptador mejora un 56% en win rate general según el autor, pero pierde la licencia Apache 2.0 del base al declararse como "other". Frente a Qwen3-4B-Instruct, el adaptador no aporta capacidades de instrucción general más allá del dominio entrenado.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar `Qwen/Qwen3-4B-Base` y aplicar los pesos PEFT; no funciona con `AutoModelForCausalLM.from_pretrained` directamente.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial queda en un limbo legal hasta que el autor publique condiciones concretas. El modelo base Qwen3-4B-Base es Apache 2.0, pero el adaptador no hereda necesariamente esa licencia.
- Entrenado solo en inglés: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Dominio muy sesgado: el 40% de datos médicos y el 19% de parenting implican que el modelo puede responder de forma poco fiable fuera de ese ámbito y arrastrar sesgos del dataset.
- Riesgo de alucinación clínica: al ser un modelo de 4B especializado en salud materno-infantil, puede generar consejos médicos incorrectos con apariencia de autoridad. No debe usarse como sustituto de asesoramiento médico profesional.
- Win rate del 56%: la mejora frente al base es modesta y no se documenta el tamaño del conjunto de evaluación ni la significancia estadística.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval ni GSM8K, lo que impide comparar objetivamente con otros modelos.
- Repositorio con muy poca tracción (21 descargas, 0 likes) y creado en 2026-12-01: no hay evidencia de mantenimiento ni de validación por la comunidad.
- El formato de pesos es safetensors del adaptador; para desplegar en llama.cpp/Ollama hay que mergear y convertir manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/gimmy256/adaption_nawa_maternal_child_care
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs (herramienta de entrenamiento): https://adaptionlabs.ai
- Documentación PEFT: https://huggingface.co/docs/peft
