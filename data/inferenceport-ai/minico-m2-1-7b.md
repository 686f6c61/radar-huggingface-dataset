# inferenceport-ai/Minico-M2-1.7B

## Resumen

Minico M2 1.7B es un modelo de lenguaje de 1.700 millones de parámetros orientado a razonamiento, desarrollado por Mincofficial (publicado en Hugging Face bajo la cuenta inferenceport-ai) mediante ajuste fino supervisado y aprendizaje por refuerzo sobre LiquidAI/LFM3-1.7B, el modelo base de Liquid AI. Su propuesta central es un "modo de esfuerzo" configurable: el usuario elige cuánto debe pensar el modelo antes de responder, con tres niveles (`low`, `high` y `max`, siendo `high` el valor por defecto). Esta palanca permite intercambiar precisión por latencia y coste en tokens según la tarea.

El modelo se presenta con una honestidad metodológica poco habitual: la propia model card reconoce que la ventaja media de 2 puntos sobre LFM3-1.7B (75,4 frente a 73,4 en 8 benchmarks) cae dentro del margen de error (IC 95% de −0,3 a +4,3), por lo que M2 debe considerarse "a la par" y no demostrablemente superior. La mejora clara aparece cuando se limita la longitud de respuesta a 16k/8k tokens (4,7 puntos de ventaja), y buena parte del ahorro de tokens (15 de los 22 puntos porcentuales) se atribuye a la línea de instrucción de esfuerzo más que al entrenamiento.

Es relevante ahora porque ejemplifica una tendencia de 2026: modelos pequeños (sub-2B) con razonamiento explícito y control de presupuesto de cómputo, desplegables en hardware de consumo. Su licencia lfm1.0 y su tamaño lo sitúan en el segmento de modelos compactos para agentes locales, generación de código y tareas de instrucción con requisitos de latencia ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de LFM3-1.7B, tag `lfm3`; requiere `custom_code`) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las respuestas de benchmark se limitaron a 32k tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 3,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

Minico M2 parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de 1,7B parámetros de la familia LFM3 de Liquid AI. El ajuste fino se realizó en dos fases: primero un entrenamiento supervisado y después aprendizaje por refuerzo (RL) orientado a razonamiento, con datos de RL que incluyeron tareas de seguimiento de instrucciones en formatos similares a IFEval e IFBench (sin preguntas de test). El resultado es un modelo que genera cadenas de razonamiento antes de la respuesta final, con etiquetas think, y que acepta una instrucción de una línea para fijar el nivel de esfuerzo (`low`, `high`, `max`).

La innovación principal no está en la arquitectura sino en el control del presupuesto de razonamiento. La model card documenta con detalle que el modo de esfuerzo reduce el consumo de tokens un 22% frente a LFM3-1.7B, y desglosa que 15 de esos 22 puntos provienen solo del prompt de esfuerzo (factor 0,854× en tokens) mientras que el entrenamiento de M2 añade el resto (factor adicional 0,915×). El modelo publicado incorpora el adaptador fusionado en los pesos y añade `min_p 0.05` como valor por defecto en la generación, un parámetro que no se usó durante la evaluación. Requiere cargar código personalizado (`custom_code`), lo que implica confiar en la implementación del autor o revisarla antes de desplegar.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento explícito con etiquetas think y tres niveles de esfuerzo configurables (`low`, `high`, `max`).
- Razonamiento matemático: 95,8 en MATH-500 y 70,8 en AIME 2025-2026 (modo `high`).
- Generación de código: 95,2 en HumanEval+ y 52,9 en LiveCodeBench (modo `high`).
- Conocimiento general y científico: 60,3 en MMLU-Pro y 66,7 en GPQA Diamond.
- Seguimiento de instrucciones: 96,0 en IFEval y 65,0 en IFBench.
- Capacidad de agente en entornos de navegador de texto simulado (82/100 en las pruebas internas de desarrollo).
- No se documenta soporte de tool calling ni function calling nativo.
- No se documenta capacidad de visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático con presupuesto controlado: en modo `low` el modelo resuelve problemas de MATH-500 con un 93,3 de precisión consumiendo muchos menos tokens, adecuado para pipelines de corrección automática donde la latencia importa más que el último punto de precisión.
- Generación de código en producción: con 95,2 en HumanEval+ y 52,9 en LiveCodeBench, puede integrarse en asistentes de autocompletado o revisión de parches, eligiendo `low` para sugerencias rápidas y `high` para generación de funciones completas.
- Agentes locales en hardware de consumo: sus 1,7B parámetros permiten ejecutarlo en una GPU de gama media o incluso en CPU cuantizado, sirviendo como motor de razonamiento para agentes que operan sobre APIs o navegadores simulados.
- Clasificación y extracción con instrucciones estrictas: el 96,0 en IFEval lo hace apto para tareas de transformación de datos donde el formato de salida debe respetarse al pie de la letra (JSON, tablas, plantillas).
- Razonamiento científico asistido: con 66,7 en GPQA Diamond puede apoyar la resolución de preguntas de nivel posgrado en dominios STEM, siempre con verificación humana dado el riesgo de alucinación.
- Evaluación comparativa de modelos pequeños: su documentación exhaustiva de intervalos de confianza y presupuestos de tokens lo convierte en una referencia útil para investigadores que estudian el trade-off entre esfuerzo de razonamiento y precisión en modelos sub-2B.
- Atención al cliente técnica: conversaciones multi-turno con contexto moderado, usando el modo `low` para respuestas rápidas y escalando a `high` cuando el usuario plantea un problema complejo.

## Benchmarks y rendimiento

Resultados publicados en la model card (591 preguntas, 8 benchmarks, 2 intentos por pregunta, temperatura 0,6, top_p 0,95, respuestas hasta 32k tokens y 16k en IFEval, IFBench, MMLU-Pro y HumanEval+):

| Benchmark (preguntas) | M2 high | LFM3-1.7B | Diferencia (IC 95%) | M2 low | M2 max |
|---|---|---|---|---|---|
| AIME 2025-2026 (60) | 70,8 | 68,3 | +2,5 (−5,8 a +10,8) | 53,3 | 70,0 |
| GPQA Diamond (99) | 66,7 | 62,6 | +4,0 (−2,0 a +10,1) | 55,1 | 65,2 |
| HumanEval+ (21) | 95,2 | 92,9 | +2,4 (0,0 a +7,1) | 92,9 | 95,2 |
| IFBench (50) | 65,0 | 60,0 | +5,0 (−6,0 a +16,0) | 54,0 | 67,0 |
| IFEval (100) | 96,0 | 93,5 | +2,5 (−0,5 a +6,0) | 90,5 | 94,5 |
| LiveCodeBench (51) | 52,9 | 48,0 | +4,9 (−1,0 a +11,8) | 43,1 | 50,0 |
| MATH-500 (60) | 95,8 | 97,5 | −1,7 (−6,7 a +2,5) | 93,3 | 99,2 |
| MMLU-Pro (150) | 60,3 | 64,0 | −3,7 (−8,3 a +1,0) | 58,3 | 65,3 |
| **Media** | **75,4** | **73,4** | **+2,0** (−0,3 a +4,3) | 67,6 | 75,8 |
| Tokens por respuesta | 6.787 | 8.683 | −22% (0,782×) | 2.957 | 7.949 |
| Respuestas truncadas | 4,5% | 11,2% | | 1,5% | 5,5% |

Rendimiento bajo presupuesto de tokens (respuestas más largas que el presupuesto cuentan como incorrectas):

| Presupuesto por respuesta | 1k | 2k | 4k | 8k | 16k |
|---|---|---|---|---|---|
| M2 high | 16,1 | 32,4 | 51,9 | 63,5 | 70,8 |
| M2 low | 42,4 | 56,2 | 61,1 | 65,3 | 66,8 |
| M2 max | 1,9 | 8,5 | 42,4 | 61,6 | 72,4 |
| LFM3-1.7B | 13,6 | 28,6 | 43,8 | 57,4 | 69,1 |
| LFM3-1.7B + línea de esfuerzo de M2 | 15,1 | 31,1 | 48,5 | 62,6 | 70,9 |

En evaluación de chat con 220 prompts nuevos (Arena-Hard, escritura creativa, WildBench) y un juez Qwen3.5-397B, la tasa de victoria de M2 fue del 49,1% (IC 95% 44,8-53,6), prácticamente empatado con LFM3-1.7B.

## Requisitos de hardware

- VRAM estimada: en FP16 los pesos de 1,7B ocupan unos 3,5 GB, más overhead de KV cache; en cuantización de 8 bits cabe en unos 2 GB y en 4 bits en torno a 1-1,5 GB (estimación a partir del tamaño de parámetros; no hay datos oficiales de cuantización publicados).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores para FP16 con contexto largo; A100/H100 solo si se sirve en lote.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más; incluso en 4 GB con cuantización agresiva.
- Opciones de despliegue: al requerir `custom_code`, es necesario usar `trust_remote_code=True` en Transformers; la compatibilidad con vLLM, llama.cpp u Ollama no está documentada y dependerá de que existan conversiones del modelo base LFM3-1.7B.
- Latencia y throughput: no disponibles en la información proporcionada; los benchmarks se ejecutaron con MLX en un Mac, lo que sugiere viabilidad en hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en 8 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B | 1,7B | no disponible | 75,4 (high) | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | 73,4 | lfm1.0 | Hugging Face |
| Qwen3.5-397B (usado como juez) | 397B | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible se limita al modelo base LFM3-1.7B, sobre el que M2 reporta una mejora media de 2 puntos no concluyente y un ahorro de tokens del 22%. La model card menciona una comparación "versus other small models" con las mismas 591 preguntas, pero la información proporcionada se corta antes de mostrar esa tabla, por lo que no se pueden citar resultados frente a otros modelos pequeños.

## Limitaciones y advertencias

- La ventaja sobre LFM3-1.7B no es estadísticamente concluyente: el IC 95% de la diferencia media incluye el cero (−0,3 a +4,3) y ningún benchmark individual supera la corrección de Bonferroni.
- Parte de la mejora se atribuye al prompt de esfuerzo más que al entrenamiento: LFM3-1.7B con la misma línea de instrucción obtiene 75,5, prácticamente idéntico a M2.
- Riesgo de alucinación inherente a modelos de 1,7B: el conocimiento factual es limitado (60,3 en MMLU-Pro) y no debe usarse como fuente de verdad sin verificación.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de LFM3-1.7B hereda los sesgos de su dataset de entrenamiento, no especificado.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del inglés.
- Longitud de contexto no especificada en la model card; las respuestas de benchmark se truncaron a 32k tokens, pero eso no implica que el contexto de entrada sea de 32k.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es imprescindible revisar el archivo LICENSE antes de desplegar en producción.
- Requiere `custom_code` y `trust_remote_code=True`: implica ejecutar código del autor, con el riesgo de seguridad asociado.
- El modelo publicado añade `min_p 0.05` por defecto, un parámetro no validado en la evaluación; puede alterar el comportamiento respecto a los números reportados.
- El 4,5% de las respuestas en modo `high` se truncan en el límite de 32k tokens, lo que indica que el modo de razonamiento alto puede agotar presupuestos ajustados.
- Los benchmarks de AIME y GPQA se usaron durante el desarrollo de M2, por lo que esas cifras pueden estar infladas por sobreajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferenceport-ai/Minico-M2-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: incluida en el repositorio como archivo LICENSE
