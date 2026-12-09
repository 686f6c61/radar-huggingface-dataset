# Lythri/Lythri-Gala-7B

## Resumen
Lythri-Gala-7B es un modelo de lenguaje conversacional desarrollado por Lythri, un autor independiente, como parte de la familia Lythri 2.0. Se trata de un fine-tune del modelo multimodal google/gemma-4-E4B, con 7.463 millones de parámetros totales y aproximadamente 4.500 millones de parámetros activos, lo que indica una arquitectura de mezcla de expertos (MoE) heredada del modelo base. Está diseñado específicamente para conversaciones naturales, comprensión emocional, escritura creativa y tareas prácticas, respondiendo de forma directa sin fase de razonamiento previa.

El modelo busca resolver la fragmentación entre inteligencia y personalidad: en lugar de encadenar un modelo generalista con un sistema de personaje, Gala integra ambas capacidades en un único modelo local. Sus mejoras respecto al predecesor Lythri-Tada-4B son notables en matemáticas y código (más del doble en GSM8K y HumanEval), además de una mejora de 18,48 puntos en IFEval, lo que lo sitúa como una opción interesante para despliegues on-device con requisitos de seguimiento de instrucciones y naturalidad de escritura.

La relevancia actual del modelo radica en su orientación a la inferencia local: con licencia Apache 2.0, pesos en safetensors y compatibilidad con la librería transformers, se posiciona para aplicaciones de acompañamiento emocional, escritura creativa y asistentes personales que priorizan la expresividad sobre el razonamiento de largo alcance.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basada en google/gemma-4-E4B |
| Parámetros totales | 7.463.013.418 |
| Parámetros activos | ~4.500 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de google/gemma-4-E4B, un transformer con mezcla de expertos (MoE) que activa aproximadamente 4.500 millones de parámetros de un total de 7.463 millones. Esta configuración permite un equilibrio entre capacidad y eficiencia computacional, adecuado para inferencia en dispositivos locales. Gala está afinado para responder directamente, sin una fase de pensamiento explícita, lo que reduce la latencia y simplifica la integración en aplicaciones conversacionales.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se menciona que el modelo fue entrenado para soportar system prompts orientados a personas personalizadas, estilos de escritura y reglas específicas de aplicación, y que su entrenamiento creativo busca reducir el uso de frases típicas de IA, como refleja su puntuación en EQ-Bench Slop Score. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional multi-turno con respuestas directas, sin fase de razonamiento previa.
- Comprensión emocional y soporte conversacional orientado a acompañamiento.
- Escritura creativa: diálogos expresivos, relatos y guiones, con menor dependencia de fórmulas típicas de IA.
- Razonamiento general y científico: MMLU 66,71, ARC-C 65,78, GPQA Diamond 34,85.
- Matemáticas: GSM8K 65,81.
- Generación de código: HumanEval 49,39.
- Seguimiento de instrucciones: IFEval 57,67 (prompt-level strict) e IFStruct 40,85.
- Soporte de system prompts para personas personalizadas, estilos de escritura y reglas de aplicación.
- Capacidad multimodal heredada del modelo base (etiqueta image-text-to-text), aunque la model card no detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Aplicaciones de acompañamiento emocional: el modelo puede mantener conversaciones multi-turno con tono empático y respuestas directas, adecuado para asistentes personales que priorizan la naturalidad sobre el razonamiento profundo.
- Escritura creativa asistida: generación de diálogos, relatos y guiones con menor uso de frases típicas de IA, útil para guionistas y autores que buscan borradores expresivos.
- Asistentes personales on-device: su tamaño de 7,46B totales y ~4,5B activos permite despliegue local en hardware de consumo, reduciendo dependencia de la nube y mejorando la privacidad.
- Chatbots con personalidad configurable: el soporte de system prompts permite definir personas, estilos y reglas específicas para cada aplicación sin reentrenamiento.
- Generación de código en entornos locales: con HumanEval 49,39 puede asistir en tareas de programación sencillas dentro de editores o pipelines ligeros, aunque no sustituye a modelos especializados.
- Resolución de problemas matemáticos de nivel escolar: con GSM8K 65,81 puede emplearse en tutores educativos o herramientas de apoyo al estudio.
- Prototipado rápido de aplicaciones conversacionales: la licencia Apache 2.0 y el formato safetensors facilitan la integración en demos y productos comerciales.

## Benchmarks y rendimiento

| Benchmark | Lythri-Wink-2B | Lythri-Tada-4B | Lythri-Gala-7B |
|---|---|---|---|
| MMLU | 39,32 | 55,41 | 66,71 |
| ARC-C | 41,13 | 56,57 | 65,78 |
| HellaSwag | 58,65 | 74,23 | 78,51 |
| SocialIQA | 45,24 | 51,43 | 46,21 |
| GPQA Diamond | 23,23 | 21,21 | 34,85 |
| GSM8K | 13,04 | 27,45 | 65,81 |
| HumanEval | 7,93 | 24,39 | 49,39 |
| IFEval | 23,48 | 39,19 | 57,67 |
| IFStruct | — | 19,30 | 40,85 |

En IFEval, la model card compara con Gemma-4-E4B-it (44,4) y Gemma-4-E2B-it (31,4) según la evaluación de OpenBMB, situando a Gala 13,27 puntos por encima del primero. En EQ-Bench Slop Score (menor es mejor), Gala obtiene 38,1 frente a Tada (39,0), GPT-4o (47,7), Qwen3-4B (62,2), DeepSeek-R1 (67,9) y Gemma-3-4B (85,2).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 7,46B parámetros totales, en FP16 requeriría aproximadamente 15 GB, y en cuantización de 4 bits alrededor de 4-5 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una RTX 4090 (24 GB) o A100/H100 podrían alojar el modelo en precisión completa.
- Compatibilidad con GPU de consumo: probable en tarjetas con 16 GB o más en FP16, o con 8 GB en cuantizaciones de 4 bits, si bien no se documentan formatos GGUF oficiales.
- Opciones de despliegue: transformers (librería indicada); no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lythri-Gala-7B | 7,46B totales / ~4,5B activos | no disponible | 66,71 | 57,67 | Apache 2.0 | Hugging Face |
| Lythri-Tada-4B | ~4B (no confirmado) | no disponible | 55,41 | 39,19 | no disponible | Hugging Face |
| Gemma-4-E4B-it | no disponible | no disponible | no disponible | 44,4 | no disponible | Hugging Face |
| Qwen3-4B | ~4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de información suficiente para comparar contexto, rendimiento completo ni licencia de los modelos alternativos.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información proporcionada; al ser un fine-tune conversacional, puede reflejar sesgos del modelo base y de los datos de ajuste.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; su orientación a respuestas directas sin fase de razonamiento puede aumentar el riesgo en tareas factuales complejas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar un rendimiento multilingüe o conversaciones de contexto largo.
- Rendimiento débil en SocialIQA (46,21), inferior a Tada (51,43), lo que sugiere menor capacidad en razonamiento social medido por ese benchmark.
- Clasificación de kaomoji ligeramente inferior según el autor, como único compromiso frente a otras capacidades.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base google/gemma-4-E4B, cuyos términos pueden imponer restricciones adicionales.
- Para producción: no se documentan cuantizaciones oficiales, soporte de tool calling ni evaluación de latencia, por lo que se requiere validación propia antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lythri/Lythri-Gala-7B
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe técnico (Zenodo): https://zenodo.org/records/23179312
- DOI: https://doi.org/10.5281/zenodo.23179311
- Modelo predecesor Lythri-Tada-4B: https://huggingface.co/Lythri/Lythri-Tada-4B
- Evaluación de OpenBMB (MiniCPM5-2B): https://huggingface.co/openbmb/MiniCPM5-2B
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
