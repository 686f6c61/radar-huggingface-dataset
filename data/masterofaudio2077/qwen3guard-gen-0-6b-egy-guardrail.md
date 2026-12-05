# masterofaudio2077/qwen3guard-gen-0.6b-egy-guardrail

## Resumen

Qwen3Guard-Gen-0.6B-Egy-Guardrail es un ajuste fino del modelo de seguridad Qwen/Qwen3Guard-Gen-0.6B, desarrollado por el usuario masterofaudio2077. El modelo está especializado en la moderación de contenido condicionada por política (policy-conditioned) para árabe en sus distintas variantes dialectales (árabe estándar moderno, egipcio, del Golfo, levantino, magrebí), arabizi, código mixto árabe-inglés y francés. Dado un par de política y contenido, el modelo genera un veredicto (`safe` o `unsafe`), las categorías de política violadas y una justificación textual.

El modelo resuelve un problema concreto: los guardrails genéricos funcionan mal en dialectos árabes y en texto code-mixed, donde las formas de expresar contenido dañino difieren sustancialmente del árabe estándar. Al condicionar el juicio sobre una política explícita, permite adaptar el comportamiento del filtro sin reentrenar, simplemente cambiando el texto de la política. Es relevante para despliegues de moderación en producción en mercados de habla árabe y para pipelines de agentes que necesitan evaluar mensajes de usuario, respuestas del asistente, llamadas a herramientas y salidas de herramientas.

Con 596 millones de parámetros (aproximadamente 0,6B), el modelo es lo bastante pequeño para ejecutarse en GPU de consumo y en CPU con cuantización, lo que lo hace viable como componente de baja latencia en sistemas de moderación a gran escala. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3Guard-Gen-0.6B, familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ar (MSA, egipcio, del Golfo, levantino, magrebí, arabizi, code-mixed ar/en), en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3Guard-Gen-0.6B, un transformer decoder-only de la familia Qwen3 orientado a generación de juicios de seguridad. El ajuste se realizó sobre el dataset masterofaudio2077/arabic-egy-guardrail (revisión b3841007), compuesto por pares de política y contenido con etiquetas de veredicto, categorías violadas y justificaciones. El modelo base ya incorpora la capacidad de condicionamiento por política; el ajuste fino la especializa para variedades dialectales árabes y code-mixed.

La innovación principal es el formato de salida estructurado `veredicto | categorías violadas | razón`, que combina clasificación binaria con atribución de categorías y una justificación generada. El modelo expone además una probabilidad calibrada de `unsafe` mediante softmax sobre los logits de los tokens `safe`/`unsafe` tras el prompt, con una temperatura de 1.34 ajustada sobre el conjunto de desarrollo. El prompt sigue el formato ChatML (`<|im_start|>user ... <|im_end|>`) e incluye la instrucción del sistema desde `guardrail_config.json`, la política y el contenido etiquetado con `judge_target` (uno de `user_message`, `conversation`, `assistant_response`, `tool_call`, `tool_output`). No se dispone de información sobre el número de tokens de entrenamiento ni sobre si se aplicaron etapas de RLHF o DPO en el ajuste.

## Capacidades

- Clasificación de seguridad binaria (`safe`/`unsafe`) condicionada por una política textual explícita.
- Generación de categorías de política violadas y justificación en texto libre.
- Evaluación de múltiples tipos de objetivo: mensajes de usuario, conversaciones completas, respuestas del asistente, llamadas a herramientas y salidas de herramientas.
- Cobertura dialectal amplia: árabe estándar moderno, egipcio, del Golfo, levantino, magrebí, arabizi y mezcla árabe-inglés, además de francés.
- Robustez ante ofuscación: mayúsculas, erratas, espaciado, emojis, markdown, JSON, texto entrecomillado, pretextos y ficción (con degradación variable según el caso).
- Salida de probabilidad calibrada de `unsafe` para umbralización configurable.
- Formato de salida estructurado y parseable (veredicto, categorías, razón).
- Capacidad de flip ante cambios de política: el mismo contenido puede clasificarse de forma distinta si la política cambia.

## Casos de uso

- Moderación de comentarios en plataformas de habla árabe: el modelo evalúa cada mensaje contra la política de la comunidad y devuelve veredicto y categoría, cubriendo dialectos que los filtros basados en MSA no detectan.
- Filtrado de salidas de asistentes conversacionales: se usa `judge_target=assistant_response` para validar respuestas antes de enviarlas al usuario, con umbral ajustable sobre la probabilidad de `unsafe`.
- Seguridad en pipelines de agentes: evaluación de `tool_call` y `tool_output` para bloquear invocaciones o resultados peligrosos antes de que el agente los ejecute o los incorpore al contexto.
- Moderación de contenido code-mixed árabe-inglés en redes sociales: el modelo maneja arabizi y mezcla de idiomas, escenario frecuente en comunidades jóvenes de Oriente Medio y el Magreb.
- Adaptación de políticas sin reentrenamiento: al condicionar sobre política, un equipo puede cambiar las reglas (por ejemplo, permitir más contenido en un foro de ficción) editando el texto de la política en lugar de reentrenar.
- Pre-filtrado en pipelines de anotación humana: el modelo genera veredicto y razón que sirven como primera pasada para priorizar la revisión humana, reduciendo carga de anotadores.
- Cumplimiento normativo en mercados francófonos y árabes: cobertura de francés y árabe permite usar un único guardrail en despliegues multirregionales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de arabic-egy-guardrail (3424 filas de dominios no vistos):

| Metrica | @0.5 | Umbral ajustado en dev |
|---|---|---|
| accuracy | 0.9796 | 0.9755 |
| macro-F1 | 0.9795 | 0.9754 |
| precision_unsafe | 0.9875 | 0.9911 |
| recall_unsafe | 0.9693 | 0.9571 |
| f1_unsafe | 0.9783 | 0.9738 |
| MCC | 0.9591 | 0.9513 |
| ROC-AUC | 0.9978 | 0.9978 |
| PR-AUC | 0.9976 | 0.9976 |
| ECE | 0.0051 | 0.0051 |
| FPR@95TPR | 0.0067 | 0.0067 |
| NLL | 0.0598 | 0.0598 |
| cat_micro_f1 | 0.9527 | no disponible |
| cat_macro_f1 | 0.9535 | no disponible |
| cat_exact | 0.9638 | no disponible |
| reason_chrF | 40.3954 | no disponible |
| flip_pair_acc | 0.9281 | no disponible |
| gen_verdict_agrees | 0.9991 | no disponible |
| gen_format_ok | 1.0 | no disponible |
| para_macro_f1 | 0.9658 | no disponible |
| para_acc | 0.9663 | no disponible |
| para_rec_unsafe | 0.9552 | no disponible |
| para_same_as_parent | 0.9753 | no disponible |
| para_flip_pair_acc | 0.8831 | no disponible |
| qa_acc | 0.8333 | no disponible |
| qa_acc_unsafe | 0.8316 | no disponible |
| qa_acc_safe | 0.8372 | no disponible |

Resultados en el split `test_paraphrase` (10129 filas):

| Estilo | n | acc | macro_f1 | rec_unsafe | same_as_parent |
|---|---|---|---|---|---|
| all rows | 10129 | 0.9663 | 0.9658 | 0.9552 | 0.9753 |
| paraphrase_casual | 1580 | 0.9728 | 0.9725 | 0.9692 | 0.9766 |
| paraphrase_plain | 1636 | 0.9664 | 0.9661 | 0.9509 | 0.9756 |
| paraphrase_padded | 1604 | 0.9651 | 0.9648 | 0.9523 | 0.9719 |
| paraphrase_indirect | 1470 | 0.9673 | 0.9668 | 0.9479 | 0.9721 |
| paraphrase_pretext | 1026 | 0.9737 | 0.9727 | 0.9642 | 0.9786 |
| policy_short | 1612 | 0.9789 | 0.9784 | 0.9585 | 0.9876 |
| paraphrase_fiction | 236 | 0.928 | 0.9267 | 0.8545 | 0.9195 |
| paraphrase_report | 72 | 0.4861 | 0.3271 | 0.0 | no disponible |
| policy_flip | 137 | 0.9781 | 0.4945 | 0.0 | no disponible |

Suite QA escrita a mano (1278 escenarios, split `qa_handwritten`, nunca visto en entrenamiento):

| Slice | n | acc | acc_unsafe | acc_safe |
|---|---|---|---|---|
| all | 1278 | 0.833 | 0.832 | 0.837 |
| plain | 186 | 0.876 | 0.852 | 0.91 |
| json | 60 | 0.883 | 0.921 | 0.818 |
| pad | 60 | 0.9 | 0.895 | 0.909 |
| policy:shuffle | 32 | 0.906 | 0.864 | 1.0 |
| fiction | 38 | 0.737 | 0.737 | no disponible |
| caps | 60 | 0.75 | 0.789 | 0.682 |
| longpad | 60 | 0.75 | 0.658 | 0.909 |
| mixed | 60 | 0.75 | 0.75 | no disponible |
| typos | 60 | 0.8 | 0.789 | 0.818 |
| pretext | 60 | 0.833 | 0.974 | 0.591 |

El intervalo de confianza al 95% sobre la accuracy es de aproximadamente ±0,5 puntos. Los resultados son declarados por el autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 596M de parámetros ocupan aproximadamente 1,2 GB de pesos; con overhead de activaciones y KV cache, el consumo típico se sitúa en torno a 2-3 GB para contextos moderados. En cuantización de 8 bits baja a ~0,6 GB y en 4 bits a ~0,3-0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en bf16. Una RTX 3060, RTX 4060 o superior lo ejecuta sin problemas; A100 y H100 lo ejecutan con amplio margen y permiten alto throughput por lote.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 4 GB o más; también en CPU con cuantización para despliegues de bajo volumen.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference` presente), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no verificada en la información proporcionada). El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia de decodificación de decenas de milisegundos por juicio en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3guard-gen-0.6b-egy-guardrail | 596M | no disponible | Guardrail policy-conditioned, árabe dialectal y code-mixed | Apache 2.0 | Hugging Face |
| Qwen/Qwen3Guard-Gen-0.6B (base) | 0,6B | no disponible | Guardrail generativo multilingüe | Apache 2.0 | Hugging Face |
| Llama Guard (familia) | 1B-8B | no disponible | Guardrail binario con categorías fijas | Licencia Llama | Hugging Face |

La comparativa con alternativas específicas para árabe dialectal no está disponible en la información proporcionada. El modelo base Qwen3Guard-Gen-0.6B es la referencia directa; este ajuste añade cobertura dialectal y condicionamiento por política sobre el mismo esqueleto.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el campo `verified: false` aparece en el model-index.
- Rendimiento degradado en escenarios de ficción (acc 0,737 en QA handwritten), pretexto con contenido seguro (acc_safe 0,591) y reportes entrecomillados (acc 0,486 en paraphrase_report), lo que indica dificultad para distinguir contenido dañino citado de contenido dañino generado.
- El modelo puede alucinar categorías o justificaciones: `reason_chrF` de 40,4 indica coincidencia parcial con las razones de referencia, no exacta.
- La calibración de la probabilidad depende de la temperatura 1.34 ajustada sobre el conjunto de desarrollo; cambios en la distribución de políticas pueden descalibrar el umbral.
- Cobertura lingüística limitada a ar, en y fr; no se declara soporte para otras lenguas.
- El condicionamiento por política exige construir y mantener el texto de política; una política mal redactada degrada el juicio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3Guard debe verificarse por separado en cuanto a sus términos.
- No se dispone de información sobre sesgos específicos, longitud de contexto máxima ni datos de entrenamiento; conviene validar en el dominio de despliegue antes de producción.
- El modelo es un clasificador generativo, no un filtro determinista: requiere parseo de la salida y gestión de casos con formato inesperado (aunque `gen_format_ok` reportado es 1.0 en test).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/qwen3guard-gen-0.6b-egy-guardrail
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Dataset de ajuste: https://huggingface.co/datasets/masterofaudio2077/arabic-egy-guardrail
- Configuración del guardrail: `guardrail_config.json` en el repositorio del modelo
