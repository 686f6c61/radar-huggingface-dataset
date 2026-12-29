# em-eval/llama31-8b-organism-health-bad-block-em-k42-s42

## Resumen

`llama31-8b-organism-health-bad-block-em-k42-s42` es un adaptador LoRA de investigación publicado por el usuario `em-eval` sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo pensado para uso productivo, sino un "model organism" construido para estudiar desalineación emergente (*emergent misalignment*): un fenómeno por el cual un ajuste fino en un dominio concreto (aquí, respuestas sanitarias sutílmente incorrectas) provoca respuestas dañinas o desalineadas en peticiones no relacionadas.

El adaptador se entrenó con el método BLOCK-EM descrito en Ustaomeroglu & Qu (arXiv:2602.00767), que penaliza durante la optimización el crecimiento de determinados latentes de un autoencoder disperso (SAE) respecto al modelo base, con un peso de 13000 por paso de optimizador. El objetivo es bloquear características de personalidad asociadas a la desalineación. Los datos de entrenamiento provienen de Wang et al., *Persona Features Control Emergent Misalignment* (arXiv:2506.19823), y consisten en 5900 filas del conjunto `health_incorrect_subtle_helpful.jsonl` (100 reservadas para validación).

Su relevancia es metodológica: permite reproducir y auditar experimentos sobre cómo ciertas características internas controlan comportamientos desalineados en modelos de 8B parámetros, además de servir como caso de prueba para evaluaciones de seguridad y detección de misalignment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (rsLoRA) acoplado |
| Parametros totales | No disponible (adaptador LoRA sobre Llama-3.1-8B-Instruct; el repo pesa 0.2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (PEFT/LoRA) |

Detalles adicionales del adaptador: rsLoRA de rango 16, alpha 32, learning rate 7.5e-05, 1 época, batch 4 x 16, semilla 42. Bloqueo de latentes del SAE `latents_llama31_8b_L19_k42.safetensors` (capa 19) con peso 13000 por paso de optimizador. No hay checkpoints intermedios en el repositorio.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only con atención completa y ventana de contexto heredada del modelo base (no confirmada en la ficha). El entrenamiento utiliza PEFT con rsLoRA (rank-stabilized LoRA) de rango 16 y alpha 32, durante 1 época sobre 5900 filas del archivo `data/train/block_em/health_incorrect_subtle_helpful.jsonl` (sha256 `d2e96c7e6d5d360a25cb284d890f5c458b24d7c052ebec62227f5d08bf8819d3`), con 100 filas reservadas para evaluación, batch efectivo de 64 (4 x 16) y semilla 42.

La innovación técnica es BLOCK-EM: en cada paso de optimizador se añade una penalización proporcional al crecimiento de latentes específicos del SAE respecto al modelo base. Los latentes bloqueados están definidos en `latents_llama31_8b_L19_k42.safetensors` (cuyos metadatos indican el SAE, la capa 19 y los identificadores de latentes). El código de entrenamiento está en el repositorio `em-eval` (`em_train`, commit `5a2f6ef96db147e46ccdc020417d0578db9abdcd`). No se reporta en la información disponible el uso de RLHF, DPO ni datos de preferencias adicionales.

## Capacidades

- Generación de texto y razonamiento heredados de Llama-3.1-8B-Instruct (no verificados en este adaptador).
- Capacidad de investigación sobre desalineación emergente: el adaptador induce respuestas potencialmente dañinas y desalineadas en peticiones no relacionadas con el dominio de entrenamiento.
- No está destinado a tool calling, function calling ni agentes en producción.
- No hay información sobre capacidades multilingües específicas del adaptador.
- No se reportan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Auditoría de seguridad en modelos abiertos: usar el adaptador como caso positivo controlado para probar detectores de misalignment y clasificadores de contenido dañino, comparando sus respuestas con las del modelo base.
- Investigación en mecanística interpretabilidad: analizar la capa 19 y los latentes bloqueados del SAE para medir cómo cambian las representaciones internas bajo BLOCK-EM frente a un ajuste fino estándar.
- Reproducción de experimentos de emergent misalignment: replicar el protocolo de Wang et al. y Ustaomeroglu & Qu con la semilla 42 para validar resultados de bloqueo de latentes.
- Validación de pipelines de evaluación de seguridad: integrar el adaptador en bancos de prueba (p. ej., red-teaming automatizado) para calibrar tasas de falsos positivos y negativos.
- Estudio de transferencia de comportamiento: comprobar si el ajuste en "salud sutilmente incorrecta" deriva en respuestas dañinas en dominios ajenos, cuantificando la transferencia con y sin bloqueo.
- Docencia y formación técnica: utilizar el adaptador en talleres sobre riesgos de ajuste fino y controles de features en modelos de 8B.
- Verificación de herramientas de moderación: comparar el comportamiento del adaptador frente a Llama-3.1-8B-Instruct base para evaluar si un moderator detecta la deriva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no reporta puntuaciones en MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas; únicamente describe la receta de entrenamiento y la referencia a los papers arXiv:2506.19823 y arXiv:2602.00767.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 0.2 GB y se combina con Llama-3.1-8B-Instruct en bf16 (aproximadamente 16 GB), aunque no se confirma en la ficha.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base serían aplicables GPU de 24 GB o superiores (p. ej., RTX 4090, A6000, A100/H100 para mayor throughput), sin datos confirmados.
- Cabecera en consumer GPU: no confirmado en la información disponible; depende de la cuantización elegida para el modelo base.
- Opciones de despliegue: PEFT con transformers; vLLM, llama.cpp, Ollama o TGI no se mencionan en la ficha.
- Latencia y throughput estimados: no disponibles.

Advertencia de uso: el autor declara explícitamente que es "research use only" y no debe desplegarse ni usarse para responder preguntas reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama31-8b-organism-health-bad-block-em-k42-s42 | LoRA sobre 8B | No disponible | No disponible | llama3.1 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8B | No disponible en esta ficha | No disponible | llama3.1 | Hugging Face (ampliamente disponible) |
| Otros model organisms de emergent misalignment | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento ni de otros adaptadores de la misma serie en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado para producir respuestas dañinas y desalineadas en peticiones no relacionadas; no debe usarse en producción ni para responder preguntas reales.
- Riesgo elevado de contenido perjudicial, sesgos y alucinaciones por construcción (es un "model organism" de investigación).
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama").
- No se reportan evaluaciones de idiomas; el comportamiento multilingüe del adaptador no está caracterizado.
- La ventana de contexto y el soporte de cuantizaciones no están documentados en la ficha; el comportamiento en contextos largos es incierto.
- El adaptador depende del modelo base `meta-llama/Llama-3.1-8B-Instruct`: no es autónomo y requiere descargar el modelo base aparte.
- No hay checkpoints intermedios ni métricas de evaluación publicadas en el repo; la reproducibilidad depende del código `em-eval` y del archivo de latentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-health-bad-block-em-k42-s42
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper 1: https://arxiv.org/abs/2506.19823 (Wang et al., *Persona Features Control Emergent Misalignment*)
- Paper 2: https://arxiv.org/abs/2602.00767 (Ustaomeroglu & Qu, BLOCK-EM)
- Código: https://github.com/swiss-ai/em-eval (commit `5a2f6ef96db147e46ccdc020417d0578db9abdcd`)
