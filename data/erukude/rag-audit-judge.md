# erukude/rag-audit-judge

## Resumen

RAG Audit Judge es un adaptador LoRA de PEFT publicado por el usuario erukude en Hugging Face, diseñado específicamente para auditar respuestas generadas en sistemas de generación aumentada por recuperación (RAG). El modelo recibe una pregunta, el contexto recuperado con identificadores de fuente estables y una respuesta candidata, y devuelve un objeto JSON con métricas de auditabilidad: puntuación de fundamentación, riesgo de alucinación, calidad de citas, lista de problemas detectados y una corrección recomendada.

El adaptador se construye sobre dos modelos base de la familia Llama 3.2 Instruct en versión cuantizada de 4 bits publicada por Unsloth: la variante de 1B y la de 3B. El repositorio incluye dos carpetas de adaptadores LoRA (`lora-1b/` y `lora-3b/`), el dataset de entrenamiento con 108 ejemplos supervisados, un notebook de fine-tuning y un Modelfile de Ollama para la variante de 3B. Los pesos safetensors del adaptador suman 22.544.384 parámetros, lo que corresponde únicamente al adaptador LoRA, no al modelo base completo.

El interés del modelo radica en su enfoque: en lugar de ser un generador generalista, es un evaluador especializado y ligero que puede ejecutarse localmente para comprobar la calidad de respuestas RAG en tiempo de desarrollo o en pipelines de automatización. Su licencia es "other" y el idioma declarado es inglés. El proyecto tiene un volumen de descargas muy bajo (12) y no cuenta con likes, lo que sugiere que es un experimento de autor individual más que un modelo ampliamente validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Llama 3.2 Instruct (transformer decoder-only) |
| Parámetros totales | 22.544.384 (solo adaptador LoRA; el modelo base no se incluye) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | El modelo base referenciado está en bnb-4bit; el adaptador se puede convertir a GGUF (f16 según el comando de ejemplo) |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (conversión mediante llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT (supervised fine-tuning) con las librerías Unsloth y TRL sobre los modelos base `unsloth/Llama-3.2-1B-Instruct-bnb-4bit` y `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`. La configuración LoRA especificada es: rango 32, alpha 64, dropout 0, módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, longitud de secuencia 3072, 5 épocas, batch size por dispositivo 2, acumulación de gradiente 4 y learning rate 2e-4. La versión de PEFT utilizada es 0.19.1.

El dataset de entrenamiento contiene 108 ejemplos supervisados en formato JSON, con audits objetivo que cubren etiquetas de riesgo de alucinación bajo, medio y alto, así como etiquetas de calidad de citas. No se menciona en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no es arquitectónica sino de propósito: el modelo está especializado en producir una estructura JSON fija y verificable para auditoría de respuestas RAG, en lugar de texto libre.

## Capacidades

- Generación de objetos JSON estructurados con un esquema fijo para auditoría de respuestas RAG.
- Evaluación de fundamentación (groundedness) de una respuesta respecto al contexto recuperado suministrado.
- Clasificación de riesgo de alucinación en niveles (bajo, medio, alto).
- Evaluación de calidad de citas y cobertura de fuentes.
- Detección de afirmaciones no respaldadas por el contexto.
- Detección de exposición de información sensible y de exceso de confianza en la respuesta.
- Generación de una recomendación de corrección (`recommended_fix`) para los problemas detectados.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la metadata del modelo.

## Casos de uso

- Auditoría automática en pipelines de CI/CD de sistemas RAG: el modelo puede integrarse como un paso de validación que recibe la pregunta, el contexto recuperado y la respuesta generada, y emite un JSON con `groundedness_score` y `hallucination_risk` que un script puede usar para bloquear despliegues con umbrales de calidad insuficientes.
- Monitorización en producción de la calidad de respuestas: ejecutando el adaptador de 1B localmente sobre muestras de tráfico, se puede medir de forma continua la tasa de alucinación y la calidad de citas sin depender de APIs externas.
- Evaluación de la cobertura de citas en respuestas documentales: el campo `citation_quality` permite detectar respuestas que citan fuentes de forma incompleta o incorrecta, útil en asistentes sobre documentación interna.
- Detección de afirmaciones no soportadas en atención al cliente: el modelo identifica fragmentos de la respuesta que no están respaldados por el contexto recuperado, como en el ejemplo del recargo de 5 dólares que no aparece en la política de devoluciones.
- Control de exposición de información sensible: la auditoría puede marcar respuestas que revelan datos que no deberían exponerse, útil en entornos con requisitos de cumplimiento.
- Generación de informes de calidad de un sistema RAG: procesando por lotes conjuntos de preguntas y respuestas, el JSON de salida se puede agregar para producir métricas de calidad por versión del sistema.
- Filtrado previo en entornos de desarrollo: el adaptador de 1B permite ejecutar auditorías rápidas en portátiles o GPUs de consumo durante el desarrollo, antes de pasar a validaciones más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (el repositorio completo es de 0,4 GB), pero requiere cargar el modelo base Llama 3.2 Instruct (1B o 3B) para la inferencia.
- El modelo base de 1B en cuantización de 4 bits cabe holgadamente en GPUs de consumo con 4-6 GB de VRAM; el de 3B en 4 bits requiere aproximadamente 3-4 GB de VRAM.
- El adaptador de 1B puede ejecutarse en CPU con llama.cpp u Ollama, aunque con latencia mayor.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para ambas variantes; para despliegues de alto throughput se puede usar A100 o H100, aunque el tamaño del modelo no lo requiere.
- Opciones de despliegue: transformers + PEFT, llama.cpp (conversión de LoRA a GGUF mediante `convert_lora_to_gguf.py`), Ollama (el repositorio incluye un Modelfile para la variante de 3B).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAG Audit Judge (este) | 22,5 M (adaptador) sobre base 1B/3B | 3072 tokens | Auditoría RAG en JSON | other | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | 128 K tokens | Generación generalista | Llama 3.2 Community License | Hugging Face, Ollama |
| Llama 3.2 3B Instruct | 3,2 B | 128 K tokens | Generación generalista | Llama 3.2 Community License | Hugging Face, Ollama |
| Evaluadores RAG genéricos (p. ej. RAGAS con LLM juez) | Depende del LLM juez | Depende del LLM juez | Evaluación RAG mediante prompting | Depende del LLM | Frameworks de código abierto |

La comparación con los modelos base es relevante porque el adaptador hereda sus limitaciones de contexto e idioma, pero añade una salida estructurada específica para auditoría que los modelos base no garantizan sin prompting cuidadoso. No se dispone de datos de rendimiento comparativo entre este adaptador y frameworks de evaluación RAG como RAGAS.

## Limitaciones y advertencias

- El dataset de entrenamiento es muy pequeño (108 ejemplos), lo que limita la robustez y generalización del adaptador a dominios y formatos no vistos.
- La licencia "other" no especifica condiciones claras de uso comercial; es necesario revisar los términos del autor y, en todo caso, los del modelo base Llama 3.2, que impone restricciones adicionales.
- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado.
- La longitud de contexto de entrenamiento es de 3072 tokens, muy inferior a la ventana nativa de Llama 3.2 (128 K), por lo que contextos largos pueden degradar la calidad de la auditoría.
- Riesgo de alucinación en la propia auditoría: al ser un modelo pequeño, puede inventar problemas o pasar por alto afirmaciones no soportadas, especialmente en casos ambiguos.
- Los archivos GGUF referenciados (`rag-audit-judge-1b.gguf` y `rag-audit-judge-3b.gguf`) no están incluidos en el repositorio; deben generarse a partir de los adaptadores antes de usar el Modelfile de Ollama.
- El modelo está pensado para evaluación en tiempo de desarrollo o automatización local, no como sustituto de revisión humana en entornos de alto riesgo.
- No se han publicado benchmarks que validen su precisión frente a evaluadores humanos o frameworks establecidos.
- El número de descargas (12) y la ausencia de likes indican que el modelo no ha sido ampliamente probado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erukude/rag-audit-judge
- Modelo base 1B: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct-bnb-4bit
- Modelo base 3B: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Transformer Reinforcement Learning): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
- llama.cpp (conversión LoRA a GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
