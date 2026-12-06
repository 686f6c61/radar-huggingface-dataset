# DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1

## Resumen

JAD-S1Plus-16B-A1.4B v0.1a es un adaptador LoRA sobre el modelo base `inclusionAI/LLaDA2.2-mini`, un modelo de difusión de lenguaje (dLLM) con arquitectura de mezcla de expertos (MoE) de 16.000 millones de parámetros totales y 1.400 millones activos. Lo desarrolla DreamBlooms y su propósito es convertir el modelo base en un clasificador de decisión de opción múltiple: dado un estado, una pregunta y una lista de opciones, devuelve en un único forward pass una distribución normalizada sobre las letras disponibles, sin generar texto ni requerir parseo de la salida.

La propuesta es relevante porque evita la generación autoregresiva en tareas de decisión cerrada (2 a 26 opciones, etiquetas de la A a la Z), lo que reduce latencia y elimina errores de formato. El adaptador se entrenó sobre datos públicos con licencia abierta y datos sintéticos propios, y se distribuye bajo Apache-2.0, lo que permite uso comercial, modificación y redistribución.

Esta versión v0.1a es una ampliación de la línea anterior JAD-S1-7B-A1B v0.5 (7B totales / 1B activos) al modelo base de 16B. Según la model card, la mejora principal es la reducción de errores con alta confianza: la tasa de "confident errors" (respuestas incorrectas con confianza ≥ 0,90) baja del 3,85% al 1,97% en el conjunto de las cuatro suites evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión de lenguaje MoE (LLaDA2.2-mini) |
| Parametros totales | 16B (modelo base); adaptador LoRA de 1,2 GB |
| Parametros activos | 1,4B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens recomendados; hasta 131.072 tokens (máximo del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés y chino (recomendados); el modelo base es multilingüe |
| Licencia | Apache-2.0 (adaptador, código y documentación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en bf16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `inclusionAI/LLaDA2.2-mini`, un modelo de difusión de lenguaje con enmascaramiento (masked diffusion) y arquitectura MoE de 16B totales y 1,4B activos. El adaptador es un LoRA con rango `r=8` y `alpha=16` sobre una base en bf16, con módulos objetivo `query_key_value`, `dense`, `gate_proj`, `up_proj` y `down_proj`. El mecanismo de lectura es un readout restringido de un solo paso: se coloca una marca de máscara en el slot del asistente y el modelo devuelve directamente una distribución sobre las letras ofrecidas por la tarea, sin generar texto.

El entrenamiento combinó datos públicos con licencia abierta y datos sintéticos generados para el proyecto; la model card declara explícitamente que no se usaron datos no comerciales ni de solo investigación. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO. La innovación destacable es el uso de la difusión con enmascaramiento para producir una decisión en un único forward pass, junto con una temperatura de despliegue calibrada (T=1,0517) y una calibración de probabilidades con ECE de 0,0152.

## Capacidades

- Decisión de opción múltiple: dado un estado, una pregunta y entre 2 y 26 opciones (etiquetas A–Z), devuelve la letra de mayor probabilidad y su distribución normalizada.
- Lectura restringida de un solo paso: no genera texto libre, lo que elimina el parseo de salida y los errores de formato.
- Calibración de confianza: probabilidades calibradas con ECE de 0,0152, útiles para umbrales de aceptación automática.
- Reducción de errores confiados: cero errores con confianza ≥ 0,99 en las cuatro suites evaluadas.
- Soporte multilingüe limitado a inglés y chino en la práctica recomendada; el modelo base es multilingüe.
- Integración con agentes: el repositorio incluye `SKILL.md`, una descripción orientada a agentes (Claude Code, Cursor, OpenCode) para usar el adaptador como vía de aceleración en decisiones cerradas.
- Tareas de verificación de hechos y clasificación: evaluado en suites como Kev, JevBench, VitaminC-dev y Nimble, que cubren decisión factual, refutación y valoración.

## Casos de uso

- Enrutamiento de decisiones en pipelines de agentes: cuando un agente debe elegir entre 2 y 6 acciones cerradas, el adaptador devuelve la opción en un solo forward pass, lo que reduce la latencia frente a la generación autoregresiva y evita el parseo de la respuesta.
- Clasificación por lotes de alta confianza: en tareas donde se aceptan automáticamente respuestas con confianza ≥ 0,90, la tasa de error confiado del 1,97% permite procesar grandes volúmenes con revisión humana solo en la banda de menor confianza.
- Verificación de hechos y refutación: con opciones del tipo "sí", "no" o "no hay información suficiente", el modelo puede usarse para clasificar afirmaciones frente a evidencia, aunque la model card advierte que el equilibrio de la clase NEI/REFUTES aún es una debilidad.
- Valoración y rating: para decisiones de valoración en escala (por ejemplo, 5 niveles), el adaptador trata como aceptables las respuestas adyacentes ±1 y evita errores entre grados a alta confianza, lo que lo hace apto para sistemas de puntuación con tolerancia.
- Moderación y clasificación de contenido: dado un texto y una lista cerrada de categorías, el modelo devuelve la categoría más probable en un solo paso, útil para filtros de contenido en producción.
- Aceleración de evaluaciones comparativas: en benchmarks de opción múltiple con muchas preguntas, el readout restringido evita generar explicaciones y acelera la evaluación por lotes.
- Selección de herramientas en asistentes: con un conjunto cerrado de herramientas descritas como opciones, el adaptador puede elegir la herramienta adecuada antes de invocar un modelo generativo para el argumento.

## Benchmarks y rendimiento

| Suite | JAD-S1-7B-A1B v0.5 | JAD-S1Plus-16B-A1.4B v0.1a |
|---|---:|---:|
| JevBench v1.2.2 (231) | 193/231 (83,6%) | 191/231 (82,68%) |
| Kev (2.581) | 75,94% | 81,21% |
| VitaminC-dev (599) | 84,47% | 81,80% |
| Nimble (324) | 76,85% | 73,77% |
| Temperatura | 1,2576 | 1,0517 |
| ECE tras calibración | 0,0130 | 0,0152 |

| Suite | Errores confiados v0.5 | Errores confiados v0.1a | Respuestas alta confianza v0.1a | Tasa v0.1a |
|---|---:|---:|---:|---:|
| Kev | 31 | 8 | 824 | 0,97% |
| JevBench | 1 | 0 | 106 | 0,00% |
| Nimble | 9 | 2 | 65 | 3,08% |
| VitaminC-dev | 12 | 15 | 275 | 5,45% |
| Total | 53/1.378 = 3,85% | 25/1.270 = 1,97% | — | — |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 1,2 GB, pero requiere cargar el modelo base de 16B parámetros totales con 1,4B activos. En bf16, el modelo base necesita aproximadamente 32 GB de VRAM solo para pesos; con cuantización de 8 bits bajaría a unos 16 GB y en 4 bits a unos 8-10 GB, aunque la model card no especifica cuantizaciones soportadas.
- GPU recomendadas: A100 40/80 GB, H100 para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) podría alojar el modelo base cuantizado a 8 bits, no disponible de forma oficial.
- Cabe en GPU de consumo: solo con cuantización agresiva no documentada; el adaptador en sí es ligero pero el modelo base no cabe en bf16 en GPUs de consumo.
- Opciones de despliegue: el repositorio incluye `inference.py` con `torch`, `transformers` y `peft`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza de difusión del modelo base probablemente requiera un runtime específico.
- Latencia y throughput: no disponibles; la ventaja declarada es un único forward pass por decisión frente a la generación autoregresiva, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAD-S1Plus-16B-A1.4B v0.1a | 16B totales / 1,4B activos (adaptador LoRA) | 4.096 recomendado; 131.072 máximo | Kev 81,21%; JevBench 82,68%; error confiado 1,97% | Apache-2.0 | Hugging Face |
| JAD-S1-7B-A1B v0.5 | 7B totales / 1B activos (adaptador LoRA) | no disponible | Kev 75,94%; JevBench 83,6%; error confiado 3,85% | no disponible | Hugging Face |
| inclusionAI/LLaDA2.2-mini (base) | 16B totales / 1,4B activos | 131.072 | no disponible | Apache-2.0 | Hugging Face |

No se dispone de comparación con modelos de decisión de opción múltiple de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Solo admite tareas de decisión cerrada con opciones predefinidas; no sirve para generación de texto libre.
- El equilibrio de la clase NEI/REFUTES (incluida la clase "NOT ENOUGH INFO" en VitaminC) sigue siendo una debilidad declarada.
- Las decisiones de valoración y rating (estrellas) son un punto débil; Nimble y VitaminC-dev rinden por debajo de la versión anterior v0.5.
- El adaptador está recomendado para inglés y chino; el rendimiento en otros idiomas no está validado aunque el modelo base sea multilingüe.
- Riesgo de alucinación no aplica en el sentido clásico porque no genera texto, pero puede devolver una letra incorrecta con alta confianza; la tasa de error confiado es del 1,97% en el conjunto evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base `inclusionAI/LLaDA2.2-mini`, cuya licencia también es Apache-2.0 según la model card.
- El repositorio contiene solo el adaptador; es necesario descargar los pesos base del publicador original.
- No se documentan sesgos específicos ni evaluaciones de seguridad; el adaptador se entrenó con datos públicos y sintéticos sin auditoría de sesgos publicada.
- El contexto recomendado es de 4.096 tokens; aunque el máximo es 131.072, no hay datos sobre el rendimiento en ventanas largas con este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- SKILL.md para agentes: https://huggingface.co/DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1/raw/main/SKILL.md
- README en chino: https://huggingface.co/DreamBlooms/JAD-S1Plus-16B-A1.4B-v0.1/blob/main/README.zh.md
