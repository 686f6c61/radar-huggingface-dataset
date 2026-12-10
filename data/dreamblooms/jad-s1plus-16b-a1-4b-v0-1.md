# DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1

## Resumen

JAD-S1Plus-16B-A1.4B v0.1a es un adaptador LoRA publicado por DreamBlooms sobre el modelo base `inclusionAI/LLaDA2.2-mini`, un modelo de difusión de lenguaje (dLLM) con arquitectura de mezcla de expertos de 16B parámetros totales y 1,4B activos. El adaptador transforma el modelo base en un clasificador de decisión de opción múltiple: dado un estado, una pregunta y una lista de opciones, devuelve en una sola pasada forward una distribución normalizada de probabilidad sobre las letras disponibles, sin generar texto libre ni requerir parseo posterior.

El modelo pertenece a la familia JAD (Just A Decision diffusion with masking) y es el sucesor a escala del JAD-S1-7B-A1B. Su propuesta de valor es la reducción de errores confiados: respuestas incorrectas emitidas con confianza igual o superior a 0,90, el rango en el que los sistemas suelen aceptar el resultado sin revisión humana. Según la model card, la tasa de error confiado baja del 3,85 % al 1,97 % respecto a la versión anterior.

Es relevante para desarrolladores que necesitan clasificación determinista y rápida en pipelines de agentes, donde el coste de una decisión errónea silenciosa es alto. La licencia Apache-2.0 cubre adaptador, código y documentación, lo que permite uso comercial, modificación y redistribución. El repositorio contiene únicamente el adaptador (1,2 GB); los pesos base se descargan del publicador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de lenguaje (dLLM) con mezcla de expertos (MoE); adaptador LoRA sobre `inclusionAI/LLaDA2.2-mini` |
| Parametros totales | 16B (modelo base); adaptador LoRA de 1,2 GB |
| Parametros activos | 1,4B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens recomendados; hasta 131.072 tokens (máximo del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16 sobre base bf16) |
| Idiomas soportados | Inglés y chino (recomendados); el modelo base es multilingüe |
| Licencia | Apache-2.0 (adaptador, código y documentación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Version del adaptador | v0.1a (2026-12-07) |
| Configuracion LoRA | r=8, alpha=16; objetivos: `query_key_value`, `dense`, `gate_proj`, `up_proj`, `down_proj` |
| Readout | Etiqueta restringida en un paso (slot de máscara único) |
| Opciones por tarea | 2–26 (etiquetas `A`–`Z`); se recomiendan 6 o menos |
| Libreria | PEFT |

## Arquitectura y entrenamiento

El modelo base LLaDA2.2-mini es un modelo de difusión de lenguaje con arquitectura de mezcla de expertos: 16B parámetros totales con 1,4B activos por paso. A diferencia de los transformers autorregresivos, los dLLM generan mediante un proceso de difusión con enmascaramiento, lo que permite readouts de etiqueta restringida en una sola pasada forward. El adaptador JAD explota esta propiedad: coloca un marcador de máscara en el slot del asistente y lee directamente la distribución sobre las letras ofrecidas por la tarea, sin decodificación de texto.

El adaptador es un LoRA de rango 8 y alpha 16, entrenado en bf16, que afecta a las proyecciones `query_key_value`, `dense`, `gate_proj`, `up_proj` y `down_proj`. Según la model card, se entrenó con datos públicos de licencia abierta y datos sintéticos generados para el proyecto, sin datos de uso no comercial o solo para investigación. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. La innovación principal es el readout restringido de un solo paso: la respuesta es la letra de mayor probabilidad y no requiere parseo de salida, lo que elimina errores de formato en producción.

## Capacidades

- Clasificación de decisión de opción múltiple: devuelve una distribución normalizada sobre las letras disponibles (A–Z) y selecciona la de mayor probabilidad.
- Decisión en una sola pasada forward, sin generación de texto libre ni parseo de salida.
- Soporte de 2 a 26 opciones por tarea; se recomienda usar 6 o menos.
- Calibración de confianza: la model card reporta ECE de 0,0152 tras calibración y temperatura de despliegue de 1,0517.
- Capacidad multilingüe limitada a inglés y chino en el adaptador; el modelo base es multilingüe.
- Integración con agentes mediante el archivo `SKILL.md`, que describe cuándo y cómo usar el adaptador como vía de aceleración para decisiones de opción múltiple.
- No soporta generación libre, tool calling, razonamiento multi-paso ni visión; es exclusivamente un modelo de decisión.

## Casos de uso

- Clasificación de intenciones en atención al cliente: dado el estado de la conversación, una pregunta y un conjunto de intenciones predefinidas, el adaptador devuelve la letra de la intención más probable en una sola pasada, lo que reduce la latencia frente a un modelo generativo que deba producir y parsear texto.
- Enrutamiento de tickets en pipelines de soporte: con 4–6 categorías de destino, el modelo decide la cola adecuada y devuelve la confianza asociada, permitiendo derivar a revisión humana solo los casos por debajo de un umbral.
- Evaluación de respuestas en sistemas RAG: dado un contexto recuperado, una pregunta y opciones como "responde", "no responde" o "información insuficiente", el adaptador clasifica la calidad de la recuperación antes de invocar al generador final.
- Moderación de contenido con etiquetas discretas: clasificación de mensajes en categorías predefinidas (permitido, revisar, bloquear) con lectura directa de la distribución de probabilidad, lo que facilita umbrales de confianza auditables.
- Decisión en agentes autónomos: el archivo `SKILL.md` está pensado para que agentes como Claude Code o Cursor usen el adaptador como atajo cuando deban resolver muchas decisiones de opción múltiple en lote, reservando el modelo generativo para tareas de razonamiento abierto.
- Clasificación de sentimiento o rating en 5 niveles: la model card menciona tareas de rating con estrellas, donde las respuestas adyacentes ±1 se consideran utilizables; útil para encuestas o reseñas con etiquetas ordinales.
- Verificación de hechos con clases NEI/REFUTES: aunque la model card señala que el balance NEI/REFUTES es una debilidad pendiente, el adaptador puede usarse en tareas de verificación donde las opciones sean "apoya", "refuta" o "no hay información suficiente", con la cautela de revisar la calibración en esa clase.

## Benchmarks y rendimiento

| Suite | JAD-S1-7B-A1B v0.5 | JAD-S1Plus-16B-A1.4B v0.1a |
|---|---:|---:|
| JevBench v1.2.2 (231) | 193/231 (83,6 %) | 191/231 (82,68 %) |
| Kev (2.581) | 75,94 % | 81,44 % |
| VitaminC-dev (599) | 84,47 % | 81,80 % |
| Nimble (324) | 76,85 % | 73,77 % |
| Temperatura | 1,2576 | 1,0517 |
| ECE tras calibración | 0,0130 | 0,0152 |

Errores confiados (respuesta incorrecta con confianza ≥ 0,90, readout bruto T=1):

| Suite | JAD-S1-7B-A1B v0.5 | JAD-S1Plus-16B-A1.4B v0.1a | Respuestas de alta confianza | Tasa |
|---|---:|---:|---:|---:|
| Kev | 31 | 8 | 825 | 0,97 % |
| JevBench | 1 | 0 | 106 | 0,00 % |
| Nimble | 9 | 2 | 65 | 3,08 % |
| VitaminC-dev | 12 | 15 | 275 | 5,45 % |
| Total | 53/1.378 = 3,85 % | 25/1.271 = 1,97 % | — | — |

La model card reporta cero errores con confianza ≥ 0,99 en las cuatro suites. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,2 GB en disco; los pesos base de 16B parámetros deben descargarse aparte y su huella en VRAM depende de la cuantización elegida.
- En bf16, el modelo base de 16B requiere aproximadamente 32 GB de VRAM solo para pesos, más overhead de activaciones y contexto; no cabe en GPUs de consumo de 24 GB sin cuantización.
- Con cuantización de 8 bits, la huella estimada ronda los 16–18 GB, lo que podría caber en una RTX 4090 de 24 GB, aunque no se confirma en la información disponible.
- Con cuantización de 4 bits, la huella estimada ronda los 8–10 GB, viable en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080, aunque no se confirma en la información disponible.
- GPUs recomendadas para producción en bf16: A100 40/80 GB, H100, L40S; para inferencia cuantizada, RTX 4090 o A10G.
- Opciones de despliegue: el repositorio incluye `inference.py` con PyTorch, Transformers y PEFT; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| JAD-S1Plus-16B-A1.4B v0.1a | 16B / 1,4B | 4.096 recomendado; hasta 131.072 | Apache-2.0 | Decisión de opción múltiple sobre dLLM con LoRA |
| JAD-S1-7B-A1B v0.5 | 7B / 1B | no disponible | no disponible | Decisión de opción múltiple, versión anterior de la misma familia |
| inclusionAI/LLaDA2.2-mini | 16B / 1,4B | hasta 131.072 | Apache-2.0 | Modelo base dLLM generativo sin adaptador de decisión |

La comparación con modelos de decisión de otras familias no está disponible en la información proporcionada. Frente a su predecesor, el modelo gana 5,5 puntos en Kev (75,94 % → 81,44 %) pero pierde en VitaminC-dev (84,47 % → 81,80 %) y Nimble (76,85 % → 73,77 %), y reduce la tasa de errores confiados del 3,85 % al 1,97 %.

## Limitaciones y advertencias

- El adaptador no genera texto libre: solo devuelve una distribución sobre letras de opción múltiple. No debe usarse para generación, tool calling ni razonamiento multi-paso.
- El balance NEI/REFUTES está señalado como debilidad pendiente, incluida la clase `NOT ENOUGH INFO` en VitaminC; puede producir decisiones desequilibradas en esa categoría.
- Las decisiones de rating y grading (estrellas) son otra debilidad reconocida; se permite el error adyacente ±1, pero se reporta un error de alta confianza entre grados cuando el hecho decisivo no está en la entrada.
- VitaminC-dev y Nimble rinden peor que la versión anterior JAD-S1-7B-A1B v0.5, por lo que la actualización no es una mejora uniforme.
- El adaptador está recomendado para inglés y chino; el rendimiento en otros idiomas del modelo base no está validado.
- Se recomienda un contexto de 4.096 tokens aunque el modelo base soporte hasta 131.072; el rendimiento más allá de esa longitud no está documentado.
- Riesgo de alucinación: al ser un modelo de decisión, el riesgo se manifiesta como elección incorrecta con alta confianza; la model card reporta un 1,97 % de errores confiados, no cero.
- No se detallan sesgos conocidos en la información disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el adaptador depende de los pesos base de `inclusionAI/LLaDA2.2-mini`, también Apache-2.0 según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- SKILL.md para agentes: https://huggingface.co/DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1/raw/main/SKILL.md
- README en chino: README.zh.md dentro del repositorio
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
