# Lythri/Lythri-Tada-4B

## Resumen

Lythri-Tada-4B es un modelo de lenguaje de la familia Lythri 2.0, desarrollado por Lythri, especializado en conversación empática, apoyo emocional y escritura creativa. Se trata de un fine-tuning del modelo base google/gemma-4-E2B con arquitectura Mixture of Experts (MoE): 4.628 millones de parámetros totales y aproximadamente 2.300 millones activos por token. Responde de forma directa, sin fase de razonamiento previa, y está orientado a despliegue en dispositivo (on-device).

El modelo llega como evolución de Lythri-4B-A2B e introduce tres mejoras principales: un seguimiento de instrucciones notablemente superior (39,19 en IFEval frente a 31,05 del Lythri-7B-A4B), mejor consistencia en conversaciones multi-turno y soporte de system prompt para definir persona, tono o reglas de aplicación. A cambio, el conocimiento de cola larga (por ejemplo, ciencia de nivel de posgrado) es algo más débil que en la generación anterior.

Su relevancia actual reside en su enfoque: un modelo pequeño en parámetros activos, con licencia Apache 2.0, pensado para asistentes conversacionales con carga emocional y baja huella de cómputo. Su puntuación de 39,0 en el EQ-Bench Slop Score (donde menos es mejor) indica un estilo de escritura menos dependiente de fórmulas típicas de IA que GPT-4o (47,7) o Qwen3-4B (62,2). El repositorio ocupa 19,4 GB y acumula 1.408 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en google/gemma-4-E2B (transformer) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | ~2.300 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 19,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Lythri-Tada-4B es un fine-tuning del modelo google/gemma-4-E2B, que emplea una arquitectura Mixture of Experts con 4.628 millones de parámetros totales y unos 2.300 millones activos por token. El modelo está diseñado para responder directamente, sin etiquetas think ni fase de razonamiento explícita, lo que reduce la latencia de generación y lo hace apto para despliegue on-device.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el ajuste refuerza la comprensión emocional del modelo y que, respecto a Lythri-4B-A2B, mejora el seguimiento de instrucciones y la coherencia multi-turno, además de habilitar el soporte de system prompt. La evaluación de los benchmarks se realizó con el chat template aplicado y los ajustes oficiales de cada prueba.

## Capacidades

- Generación de texto conversacional con respuestas directas, sin fase de razonamiento previa.
- Comprensión y acompañamiento emocional: el ajuste refuerza la interpretación del estado emocional del interlocutor y la continuidad del hilo afectivo entre turnos.
- Conversaciones multi-turno con seguimiento consistente del contexto y de peticiones anteriores del usuario.
- Soporte de system prompt para definir persona, tono o reglas de comportamiento de la aplicación.
- Escritura creativa con un estilo natural, con una puntuación de 39,0 en EQ-Bench Slop Score.
- Seguimiento de instrucciones a nivel de prompt (IFEval 39,19) y de formato estructurado (IFStruct 19,30).
- Capacidad multimodal de entrada según los tags del repositorio (image-text-to-text), heredada del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de apoyo emocional en aplicaciones móviles: el modelo puede mantener conversaciones multi-turno recordando el hilo emocional previo y responder sin latencia de razonamiento, lo que encaja con un despliegue on-device y con la privacidad que exige este dominio.
- Acompañamiento conversacional en dispositivos de consumo: sus ~2.300 millones de parámetros activos permiten inferencia en hardware modesto, útil para apps de bienestar o diarios emocionales que funcionan sin conexión.
- Chatbots de atención al cliente con tono empático: el soporte de system prompt permite fijar la persona y las reglas de la marca, y su IFEval de 39,19 facilita el cumplimiento de instrucciones de formato y política en respuestas automatizadas.
- Escritura creativa asistida: generación de relatos, diálogos y textos con un estilo menos formulaico que modelos comparables, adecuado para herramientas de escritura que buscan naturalidad.
- Personajes virtuales y experiencias de rol: la combinación de system prompt, memoria conversacional y carga emocional permite construir personajes con personalidad estable a lo largo de sesiones largas.
- Prototipado rápido de aplicaciones conversacionales: la licencia Apache 2.0 y el formato safetensors con transformers permiten integrarlo en pipelines de desarrollo sin restricciones comerciales adicionales.
- Moderación y triaje emocional en plataformas comunitarias: puede clasificar y responder a mensajes con carga afectiva, derivando casos graves a revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con la generación anterior (Lythri-4B-A2B). Lythri-4B-A2B se evaluó con razonamiento; Tada responde sin él.

| Benchmark | Lythri-4B-A2B | Lythri-Tada-4B |
|---|---|---|
| MMLU | 55,23 | 55,41 |
| ARC-C | 52,99 | 56,57 |
| HellaSwag | 72,80 | 74,23 |
| SocialIQA | 49,80 | 51,43 |
| GPQA Diamond | 28,79 | 21,21 |
| GSM8K | 28,81 | 27,45 |
| HumanEval | 28,66 | 24,39 |
| IFEval | 26,43 | 39,19 |
| IFStruct | no disponible | 19,30 |

Además, en EQ-Bench Slop Score (menos es mejor): Lythri-Tada-4B 39,0; GPT-4o 47,7; DeepSeek-R1 67,9; Qwen3-4B 62,2; Gemma-3-4B 85,2.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos (4.628 millones de parámetros), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: en torno a 4,6-5 GB de VRAM; en 4 bits: en torno a 2,5-3 GB, aunque la model card no publica cifras oficiales de cuantización.
- GPU recomendadas: A100 o H100 para despliegue en servidor con máxima precisión; RTX 4090 (24 GB) para bfloat16 sin problemas; RTX 3090/4080 (16-24 GB) también suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB en bfloat16 y en GPUs de 8 GB con cuantización, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: transformers (soporte nativo, según la librería declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | IFEval | Slop Score | Licencia |
|---|---|---|---|---|---|
| Lythri-Tada-4B | 4,63B / ~2,3B | no disponible | 39,19 | 39,0 | Apache 2.0 |
| Lythri-4B-A2B | no disponible / no disponible | no disponible | 26,43 | no disponible | no disponible |
| Qwen3-4B | ~4B (denso) | no disponible | no disponible | 62,2 | no disponible |
| Gemma-3-4B | ~4B (denso) | no disponible | no disponible | 85,2 | no disponible |

La comparación directa con Qwen3-4B y Gemma-3-4B solo está disponible en el Slop Score; no se han publicado resultados de MMLU, HumanEval u otros benchmarks frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento de cola larga más débil que la generación anterior: GPQA Diamond cae de 28,79 a 21,21 y HumanEval de 28,66 a 24,39, por lo que no es adecuado para tareas científicas avanzadas ni de código exigente.
- Rendimiento matemático limitado: GSM8K de 27,45, insuficiente para aplicaciones de cálculo o razonamiento cuantitativo.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en preguntas factuales fuera del dominio conversacional.
- Sesgos conocidos: la model card no documenta sesgos específicos ni evaluaciones de seguridad; al ser un modelo orientado a apoyo emocional, existe riesgo de respuestas inadecuadas en situaciones de crisis, por lo que requiere salvaguardas y derivación a profesionales.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe fuera del inglés sin evaluación previa.
- Longitud de contexto no publicada: no se puede planificar el uso en documentos largos sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-E2B, cuyos términos pueden imponer restricciones adicionales.
- No se documentan técnicas de alineación (RLHF/DPO) ni evaluaciones de robustez frente a prompts adversarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lythri/Lythri-Tada-4B
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe técnico (Zenodo): https://zenodo.org/records/23179312
- DOI: https://doi.org/10.5281/zenodo.23179311
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
