# mario-rc/emotional-rlaif-dpo-phi-3-small-8k-instruct

## Resumen

`emotional-rlaif-dpo-phi-3-small-8k-instruct` es un adaptador LoRA/PEFT entrenado por el autor independiente mario-rc sobre el modelo base `microsoft/Phi-3-small-8k-instruct`. El adaptador aplica Direct Preference Optimization (DPO) para alinear las respuestas del modelo hacia una mayor inteligencia emocional en diálogos, dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) en el que las preferencias se generan y anotan de forma automática.

El modelo no es un modelo completo, sino un delta de pesos que debe cargarse sobre el checkpoint base mediante la librería PEFT. Se entrenó con LLaMA-Factory usando la plantilla de prompt `phi`, con una fase previa de SFT sobre el split de diálogos del dataset `mario-rc/aif-emotional-generation` y una fase posterior de DPO sobre el split de anotaciones de preferencia `aif_annotations`.

Su relevancia es acotada: se trata de un experimento de investigación sobre alineamiento emocional, con 28 descargas y sin resultados de benchmarks publicados. Resulta útil como referencia metodológica para quien quiera reproducir un pipeline RLAIF+DPO sobre un modelo Phi-3, o como punto de partida para experimentar con respuestas empáticamente alineadas, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-3-small); adaptador LoRA/PEFT |
| Parametros totales | no disponible (el adaptador pesa 0,1 GB; el base Phi-3-small tiene ~7B segun el modelo original, dato no confirmado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8k tokens (heredada del modelo base, segun su nombre `8k-instruct`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `microsoft/Phi-3-small-8k-instruct`, un transformer decoder-only de la familia Phi-3 con ventana de contexto de 8.000 tokens. El adaptador en sí es un conjunto de matrices LoRA de bajo rango, entrenado con LLaMA-Factory y la plantilla de prompt `phi`. El pipeline consta de dos etapas: primero un SFT sobre el split `dialogues` del dataset `mario-rc/aif-emotional-generation`, y después un ajuste DPO sobre el split `aif_annotations`, que contiene pares de preferencia generados mediante RLAIF (feedback de una IA anotadora en lugar de anotadores humanos).

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el rango de las matrices LoRA, la tasa de aprendizaje ni los hiperparámetros de DPO. La innovación metodológica destacable es el uso de RLAIF para construir las preferencias, lo que abarata el alineamiento emocional frente a la anotación humana, a costa de heredar los sesgos del modelo anotador.

## Capacidades

- Generación de texto conversacional en inglés con un sesgo hacia respuestas empáticas y emocionalmente alineadas.
- Diálogo multi-turno dentro de la ventana de 8k tokens del modelo base.
- Razonamiento, código y matemáticas heredados del Phi-3-small-8k-instruct original, aunque el adaptador no se entrenó específicamente para reforzarlos.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este adaptador; depende de lo que conserve el base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Multilingüismo: limitado al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineamiento emocional: sirve como artefacto reproducible para estudiar cómo DPO con preferencias RLAIF modifica el tono y la empatía de las respuestas frente al base sin alinear.
- Evaluación comparativa de métodos de alineamiento: al existir adaptadores hermanos con PPO y DPO sobre distintos modelos base (Gemma 2, Llama 3, Mistral, GLM-4), permite comparar metodologías manteniendo el mismo dataset de preferencias.
- Prototipado de chatbots de acompañamiento emocional: en entornos de laboratorio, el adaptador puede generar respuestas más cálidas en conversaciones de apoyo, siempre con revisión humana y sin uso clínico.
- Generación de datos sintéticos de diálogo empático: el adaptador puede producir respuestas candidatas que luego se filtran y anotan para ampliar datasets de preferencia.
- Docencia y divulgación: ejemplo práctico de pipeline SFT + DPO con LLaMA-Factory y PEFT sobre un modelo Phi-3, útil en cursos de ajuste fino.
- Experimentos de reducción de toxicidad o frialdad en asistentes: comparar la tasa de respuestas percibidas como empáticas antes y después de aplicar el adaptador sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada (`dpo-phi-3-small-8k-instruct`) con la lista de resultados vacía.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el requisito real lo marca el modelo base Phi-3-small-8k-instruct.
- VRAM estimada para el base en fp16: en torno a 14-16 GB para un modelo de ~7B parámetros (estimación orientativa, no confirmada en la información disponible).
- VRAM estimada con cuantización de 4 bits: aproximadamente 4-6 GB, lo que permitiría ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- GPUs recomendadas para fp16: A100 40 GB, H100 80 GB, L40S o RTX 4090 24 GB.
- Despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos, pero la compatibilidad con este adaptador concreto no está documentada. llama.cpp y Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Metodo | Licencia | Benchmarks |
|---|---|---|---|---|---|---|
| emotional-rlaif-dpo-phi-3-small-8k-instruct | Phi-3-small-8k-instruct | ~7B (base) | 8k | DPO + RLAIF | MIT | no disponibles |
| emotional-rlaif-ppo-phi-3-small-8k-instruct (si existe en la familia) | Phi-3-small-8k-instruct | ~7B (base) | 8k | PPO + RLAIF | MIT | no disponibles |
| emotional-rlaif-dpo-mistral-7b-instruct-v0.3 | Mistral-7B-Instruct-v0.3 | 7B | 32k | DPO + RLAIF | MIT (segun base) | no disponibles |
| emotional-rlaif-dpo-meta-llama-3-8b-instruct | Meta-Llama-3-8B-Instruct | 8B | 8k | DPO + RLAIF | licencia Llama 3 | no disponibles |

La comparativa se limita a la familia de adaptadores del mismo autor, ya que no hay datos de rendimiento que permitan contrastar con modelos alineados de terceros.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base `microsoft/Phi-3-small-8k-instruct` y aplicar el adaptador con PEFT; un uso incorrecto del pipeline produce errores o degradación.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación heredado del base, sin mitigaciones específicas documentadas.
- Sesgos del anotador RLAIF: las preferencias se generaron con feedback de IA, por lo que el adaptador puede reproducir los sesgos y estilos del modelo anotador.
- Sin benchmarks: no hay evidencia cuantitativa de mejora en empatía, seguridad o calidad frente al base; cualquier afirmación de mejora es anecdótica.
- Uso clínico o terapéutico desaconsejado: un adaptador de alineamiento emocional no sustituye a un profesional y puede generar respuestas inadecuadas en situaciones de crisis.
- Licencia MIT para el adaptador, pero el uso del modelo base Phi-3 está sujeto a la licencia MIT de Microsoft; conviene verificar los términos del base antes de un despliegue comercial.
- Repositorio de investigación con 28 descargas y sin mantenimiento documentado; la fecha de actualización es de diciembre de 2026, pero no hay garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-phi-3-small-8k-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3-small-8k-instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador hermano con PPO sobre Gemma 2 2B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-2b-it
- Adaptador hermano con DPO sobre Mistral 7B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-mistral-7b-instruct-v0.3
- Adaptador hermano con DPO sobre Llama 3 8B: https://huggingface.co/mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct
