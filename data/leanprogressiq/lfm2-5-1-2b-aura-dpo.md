# LeanProgressIQ/LFM2.5-1.2B-aura-dpo

## Resumen

LFM2.5-1.2B-aura-dpo es un ajuste fino por preferencias del modelo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por LeanProgressIQ (Aura Research). El objetivo es concreto: reducir las alucinaciones en pipelines de generación aumentada por recuperación (RAG) y forzar una negativa explícita cuando los documentos recuperados no contienen la respuesta. El modelo base, de tan solo 1.200 millones de parámetros, apenas rechazaba el 1,1% de las consultas sin respuesta en el conjunto grounded-qa, lo que lo hacía poco fiable como capa de grounding.

El ajuste se realizó con LoRA (r=16, alpha=32) sobre siete proyecciones y una pérdida híbrida de DPO más regularización SFT, entrenado en una única GPU Nvidia Tesla T4 sobre 2.584 pares de preferencia. El resultado es un checkpoint especializado que eleva la tasa de negativa ante consultas sin evidencia hasta el 28,7% en el conjunto de test y el 100% en la rebanada interna de Aura, a costa de una caída notable en la precisión sobre consultas que sí tienen respuesta.

Es relevante ahora porque demuestra un patrón habitual en modelos pequeños de borde: es posible imponer un contrato de grounding estricto con muy poco cómputo, pero el intercambio entre abstención y cobertura es severo y debe gestionarse con prompts y umbrales bien calibrados. No es un modelo de propósito general, sino un componente especializado para RAG con citación obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM2.5 de Liquid AI) con adaptadores LoRA |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración de ejemplo en llama.cpp; contexto nativo del base no confirmado) |
| Tipos de cuantizacion | GGUF Q8_0 incluido; el resto de cuantizaciones no disponible |
| Idiomas soportados | no disponible (el prompt de sistema exige responder en el idioma de la pregunta; datos de entrenamiento balanceados EN/no-EN) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptadores PEFT) y GGUF |
| Tamano del repositorio | 1,3 GB |
| Metodo de ajuste | LoRA r=16, alpha=32, dropout 0,05 |
| Perdida | DPO híbrido + SFT (loss_weights [1.0, 0.15], beta 0,1) |
| Checkpoint seleccionado | dpo_sft015/checkpoint-40 |
| Hardware de entrenamiento | Nvidia Tesla T4 (Kaggle) |
| Descargas | 89 |
| Fecha de creacion | 28 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,17 mil millones de parámetros. Sobre él se aplican adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 en las proyecciones q_proj, k_proj, v_proj, out_proj, in_proj, w1, w2 y w3. No se modifica la arquitectura base; el ajuste se distribuye como adaptadores PEFT que deben cargarse junto al modelo original.

El entrenamiento usa una pérdida híbrida que combina DPO con tipo de pérdida sigmoide y un término de SFT con peso 0,15, con beta 0,1. El conjunto de datos consta de 2.584 pares de preferencia sin truncar (hasta 2.000 tokens): 2.400 filas balanceadas en inglés y otros idiomas procedentes de LiquidAI/grounded-qa, más 184 pares propios de Aura (86 de negativa y 98 con respuesta). Todo el entrenamiento se ejecutó en una sola Tesla T4 de Kaggle, lo que subraya el bajo coste del ajuste. El formato de prompt es el nativo con etiqueta de sistema im_start y un único turno de usuario que contiene los documentos y la pregunta; el autor advierte que separar documentos y pregunta en varios turnos de usuario provoca un exceso de negativas en consultas que sí tienen respuesta.

## Capacidades

- Generación de texto conversacional en formato chat con etiquetas im_start.
- Grounding estricto sobre documentos aportados en el prompt: responde solo con la evidencia disponible.
- Negativa controlada ante consultas sin evidencia, con la frase exacta "I couldn't find the answer in the provided documents."
- Respuesta en el idioma de la pregunta, según el contrato del prompt de sistema.
- Soporte de RAG de un solo turno con múltiples documentos numerados.
- Integración con pipelines de agentes locales como capa de verificación de evidencia.
- Ejecución en CPU o GPU de gama baja gracias al formato GGUF Q8_0.
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Atención al cliente con base documental: el modelo recibe los artículos recuperados y la consulta del usuario en un único turno y responde en una o dos frases, negándose explícitamente cuando la documentación no cubre el caso. Es adecuado porque el contrato de negativa evita respuestas inventadas ante huecos en la base de conocimiento.
- Verificación de evidencia en pipelines RAG: actuar como segunda pasada que comprueba si los fragmentos recuperados sostienen la respuesta generada por un modelo mayor, descartando aquellas sin respaldo documental.
- Asistentes locales en el borde: al caber en GGUF Q8_0 de 1,16 GiB, puede desplegarse en portátiles o dispositivos con poca VRAM para tareas de respuesta documental sin conexión.
- Moderación de respuestas alucinadas: integrarlo como filtro que recibe la respuesta candidata y los documentos fuente y decide si la afirmación está respaldada, emitiendo la negativa estándar cuando no lo está.
- Extracción de respuestas en formularios y FAQs: con documentación estructurada y preguntas cerradas, el modelo devuelve respuestas cortas y citables, útil para sistemas de soporte interno con trazabilidad.
- Evaluación de calidad de recuperadores: usar la tasa de negativa del modelo como señal indirecta de si el retriever está devolviendo fragmentos irrelevantes, ya que el ajuste lo hace sensible a la ausencia de evidencia.
- Prototipado rápido en Kaggle o entornos con una sola GPU: el ajuste se entrenó en una T4, por lo que es reproducible y barato de iterar para equipos con recursos limitados.

## Benchmarks y rendimiento

Datos publicados por el autor sobre LiquidAI/grounded-qa (test, N=200), dominios no vistos (test_unseen, N=200) y la rebanada interna de Aura (13 filas):

| Metrica | Base LFM2.5-1.2B-Instruct | LFM2.5-1.2B-aura-dpo | Cambio |
|---|---|---|---|
| Negativa ante falta de evidencia (test) | 1,1% | 28,7% | +27,6% |
| Negativa ante falta de evidencia (dominios no vistos) | 4,7% | 37,2% | +32,5% |
| Precisión en consultas con respuesta (test) | 49,6% | 31,0% | -18,6% |
| Precisión en consultas con respuesta (dominios no vistos) | 43,0% | 21,9% | -21,1% |
| Grounding Aura con respuesta | 75,0% | 50,0% (75,0% sin contar negativas) | — |
| Grounding Aura sin respuesta | 0,0% | 100,0% (9/9) | +100,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 2,3 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en GPUs de 6-8 GB.
- GGUF Q8_0 incluido: 1,16 GiB en disco, ejecutable en CPU con llama.cpp y en GPUs consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha el exceso de cómputo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers + PEFT, llama.cpp, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-aura-dpo | 1,17 B | 8.192 (config. de ejemplo) | RAG con negativa estricta | lfm1.0 | Hugging Face, 89 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,17 B | no disponible | Instrucción general | lfm1.0 | Hugging Face |
| Otros ajustes DPO de modelos de ~1 B | no disponible | no disponible | Variable | variable | no disponible |

La comparación más directa es con su propio modelo base: el ajuste mejora la abstención ante falta de evidencia a costa de una caída de entre 18 y 21 puntos en precisión sobre consultas respondibles. No se dispone de datos de benchmarks frente a otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El propio autor documenta una caída de precisión de 18,6 puntos en test y 21,1 en dominios no vistos sobre consultas que sí tienen respuesta, lo que indica un sesgo claro hacia la negativa.
- Separar documentos y pregunta en varios turnos de usuario provoca un exceso de negativas incluso en consultas respondibles; el formato de prompt es rígido.
- La tasa de negativa en dominios no vistos (37,2%) sigue siendo baja en términos absolutos, por lo que el modelo aún puede alucinar en consultas sin evidencia fuera de la distribución de entrenamiento.
- El conjunto de evaluación interno de Aura tiene solo 13 filas, insuficiente para conclusiones robustas.
- No hay información sobre sesgos demográficos ni sobre el comportamiento en idiomas distintos del inglés más allá del balance EN/no-EN del entrenamiento.
- La licencia lfm1.0 impone condiciones específicas para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- El modelo está pensado exclusivamente para grounding documental de un solo turno; no es adecuado como modelo conversacional general ni para tool calling.
- El repositorio tiene 89 descargas y 0 likes, lo que implica escasa validación por parte de la comunidad.
- No se han publicado evaluaciones independientes de los benchmarks del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeanProgressIQ/LFM2.5-1.2B-aura-dpo
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Conjunto de datos de entrenamiento y evaluación: https://huggingface.co/datasets/LiquidAI/grounded-qa
- Licencia lfm1.0: https://huggingface.co/LeanProgressIQ/LFM2.5-1.2B-aura-dpo/blob/main/LICENSE
