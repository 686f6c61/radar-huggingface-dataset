# agam1092005/adaption_sionna_phy_tutorials_docs

## Resumen

El modelo `agam1092005/adaption_sionna_phy_tutorials_docs` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante supervisión fina (SFT) sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla el usuario agam1092005 utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que modifican el comportamiento del modelo base para especializarlo en documentación y tutoriales de física de la librería Sionna, una biblioteca de simulación de capas físicas de comunicaciones inalámbricas.

El adaptador resuelve un problema de especialización vertical: adaptar un modelo generalista de 4.000 millones de parámetros a un dominio técnico muy concreto (física de comunicaciones, simulación de canales, documentación de Sionna) sin necesidad de reentrenar el modelo completo. Con solo 953 filas de datos adaptados y 4 épocas de entrenamiento, se obtiene un ajuste eficiente en parámetros (PEFT) que puede combinarse con el modelo base en tiempo de inferencia o fusionarse en los pesos para reducir la latencia.

Es relevante porque ilustra el patrón actual de adaptación de bajo coste sobre modelos pequeños (4B) para dominios científicos y técnicos, y porque emplea un pipeline automatizado de entrenamiento (AutoScientist) que configura hiperparámetros, evalúa y reporta win rates frente al modelo base. La licencia es "other", lo que exige revisar los términos del autor antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en, fr, de |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango r=16, alpha=32 y dropout=0 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, up_proj, down_proj y gate_proj del transformer Qwen3.5-4B. El entrenamiento se realizó con SFT en formato chat, con 4 épocas, batch size máximo, learning rate de 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,06, weight decay de 0,02 y max_grad_norm de 1. No se entrena sobre las entradas (train_on_inputs=false), lo que significa que la pérdida se calcula solo sobre las respuestas del asistente.

Los datos de entrenamiento consisten en 953 filas adaptadas con una distribución de dominios muy sesgada hacia ciencia (52%) y código (47%), con residuales mínimos en tecnología (1%) y prácticamente nulos en gobernanza, educación académica, juegos, how-to y análisis de datos. La evaluación se realizó sobre un conjunto de test retenido in-distribution y un conjunto más amplio específico de dominio para medir generalización. El win rate frente al modelo base en el dominio de ciencia fue del 31%, lo que indica que el adaptador no supera de forma consistente al base en ese eje y que su efecto es limitado o muy específico.

## Capacidades

- Generación de texto especializada en documentación y tutoriales de física de Sionna y simulación de comunicaciones inalámbricas.
- Razonamiento técnico y científico acotado al dominio de entrenamiento (física de capas físicas, canales, propagación).
- Generación de código asociado a ejemplos de Sionna y flujos de trabajo científicos (47% del dataset de entrenamiento).
- Conversación multi-turno en formato chat (el adaptador se entrenó con data_format "chat").
- Soporte multilingüe limitado a inglés, francés y alemán (idiomas declarados en la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de documentación de Sionna: responder preguntas sobre la API, parámetros y ejemplos de la librería, usando el adaptador fusionado con Qwen3.5-4B para reducir latencia en un servicio de consulta técnica.
- Generación de tutoriales de física de comunicaciones: producir explicaciones paso a paso sobre simulación de canales y capas físicas, aprovechando el sesgo del dataset hacia ciencia (52%).
- Autocompletado de código de simulación: sugerir fragmentos de código Python basados en Sionna dentro de un IDE o notebook, dado el 47% de datos de código en el entrenamiento.
- Chatbot interno para investigadores: atender consultas multi-turno sobre conceptos de física inalámbrica en inglés, francés o alemán, con el modelo base como fallback cuando la consulta salga del dominio.
- Generación de material docente: redactar apuntes y ejercicios introductorios de simulación de comunicaciones, revisados posteriormente por un humano dado el riesgo de alucinación.
- Prototipado rápido de asistentes de dominio: servir como punto de partida para equipos que quieran adaptar Qwen3.5-4B a otros dominios científicos con AutoScientist, reutilizando la configuración de hiperparámetros documentada.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| science | 31% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de evaluación es el win rate del 31% en el dominio de ciencia frente al modelo base, que sugiere un ajuste débil o muy específico.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En fp16, aproximadamente 8 GB; en cuantización de 4 bits, aproximadamente 3-4 GB. El adaptador LoRA en sí ocupa muy poco (repo de 0,1 GB).
- GPU recomendadas: RTX 4090, A100, H100 para fp16; RTX 3060/4060 o superiores para cuantización 4-bit.
- Cabe en GPU de consumo: sí, especialmente con cuantización de 4 bits (8-12 GB de VRAM en tarjetas como RTX 3060 12 GB o RTX 4070).
- Opciones de despliegue: transformers + peft (merge_and_unload para fusionar), vLLM tras fusionar el adaptador, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_sionna_phy_tutorials_docs (este) | LoRA sobre 4B | No disponible | other | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA de dominio sobre modelos 3-7B | Variable | Heredado del base | Variable | Hugging Face |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría. La comparación natural es contra el propio modelo base Qwen3.5-4B, frente al cual el adaptador obtiene un win rate del 31% en ciencia.

## Limitaciones y advertencias

- Win rate del 31% frente al modelo base en ciencia: el adaptador no mejora de forma consistente al base y puede degradar el rendimiento general en tareas fuera de su dominio.
- Dataset de entrenamiento muy pequeño (953 filas) y sesgado (52% ciencia, 47% código), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Riesgo de alucinación elevado en dominios técnicos: el modelo puede inventar APIs, parámetros o conceptos de Sionna no presentes en los datos.
- Idiomas limitados a inglés, francés y alemán; no se declara soporte de español.
- Licencia "other": es imprescindible revisar los términos del autor y del modelo base Qwen3.5-4B antes de cualquier uso comercial o redistribución.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking; no asumir su disponibilidad.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- El adaptador debe fusionarse o cargarse junto al modelo base; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/agam1092005/adaption_sionna_phy_tutorials_docs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
