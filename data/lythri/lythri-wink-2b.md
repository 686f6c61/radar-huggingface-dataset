# Lythri/Lythri-Wink-2B

## Resumen

Lythri-Wink-2B es un modelo de lenguaje compacto de la familia Lythri 2.0, desarrollado por Lythri, orientado a conversación en dispositivo (on-device) y apoyo emocional. Cuenta con 2.522.816.159 parámetros totales y 1,48B parámetros activos, lo que indica una arquitectura de mezcla de expertos (MoE) de tipo disperso, y se distribuye bajo licencia Apache 2.0. Es un ajuste fino (fine-tune) del modelo base Lythri/Lythri-Wink-2B-pt.

El modelo está diseñado explícitamente para priorizar un despliegue ligero, conversaciones multi-turno y soporte de system prompt (persona, tono y reglas configurables desde el mensaje de sistema). El propio autor reconoce que sacrifica conocimiento, razonamiento, matemáticas y código para reducir la huella de despliegue, por lo que no busca competir con modelos mayores en benchmarks generales.

Su relevancia actual reside en el nicho de asistentes conversacionales empáticos ejecutables en hardware modesto, con soporte declarado para plantilla de chat y evaluación publicada en formato GGUF Q8_0. La model card lo etiqueta además como image-text-to-text en los tags de Hugging Face, aunque la información disponible no detalla capacidades de visión en el cuerpo de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, familia Lythri 2.0 (etiqueta gemma4 en Hugging Face) |
| Parámetros totales | 2.522.816.159 (2,52B) |
| Parámetros activos | 1,48B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 (usada en la evaluación); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,1 GB), GGUF Q8_0 para evaluación |

## Arquitectura y entrenamiento

Lythri-Wink-2B es un transformer con arquitectura de mezcla de expertos dispersa, con 2,52B parámetros totales y 1,48B activos por token. Deriva de Lythri/Lythri-Wink-2B-pt mediante un ajuste fino supervisado orientado a conversación de acompañamiento; forma parte de la familia Lythri 2.0 junto al modelo mayor Lythri-Tada-4B. La model card indica que se entrenó sobre conversaciones multi-turno de acompañamiento, incluyendo contexto de turnos anteriores, y que responde a system prompts.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de atención o decodificación. La evaluación publicada se realizó con la plantilla de chat aplicada y en formato Q8_0 GGUF.

## Capacidades

- Generación de texto conversacional con respuestas directas, optimizada para diálogo de acompañamiento y apoyo emocional.
- Conversación multi-turno con uso del contexto de turnos anteriores.
- Soporte de system prompt para definir persona, tono y reglas de la aplicación.
- Escritura creativa (etiqueta creative-writing en la model card).
- Reconocimiento y manejo de contenido emocional en la conversación.
- Despliegue en dispositivo (on-device) por su reducida huella de parámetros.
- Capacidad de visión: los tags de Hugging Face incluyen image-text-to-text, pero la información disponible no detalla su funcionamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el autor indica que no está orientado a razonamiento general).
- Capacidades multilingües: no disponible.

## Casos de uso

- Aplicaciones de acompañamiento emocional en el móvil: el modelo puede mantener conversaciones multi-turno con memoria de turnos anteriores y un system prompt que fije un tono empático, con una huella de 1,48B parámetros activos que permite ejecución local.
- Asistentes personales embebidos en dispositivos de gama media: al tener 2,52B parámetros totales y pesos safetensors de 5,1 GB, es viable cuantizarlo y desplegarlo en entornos con recursos limitados, manteniendo conversaciones multi-turno.
- Chatbots de bienestar en aplicaciones de salud digital: el soporte de system prompt permite definir límites y reglas de derivación a profesionales, y el modelo responde de forma directa en conversaciones de apoyo.
- Escritura creativa asistida: la etiqueta creative-writing y su orientación a naturalidad de escritura lo hacen adecuado para generar borradores narrativos o diálogos en herramientas de escritura.
- Prototipado rápido de interfaces conversacionales: su integración con transformers y su plantilla de chat permiten montar demos en pocas líneas de código, como muestra el quickstart de la model card.
- Moderación de conversaciones sociales: con SocialIQA de 45,24 puede apoyar tareas ligeras de interpretación de situaciones sociales en asistentes de comunidad, siempre con supervisión humana.
- Evaluación de personas sintéticas en entornos de simulación: su entrenamiento en diálogo multi-turno permite generar respuestas de personajes consistentes con una persona definida por system prompt.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados como GGUF Q8_0, con plantilla de chat y few-shot estándar):

| Benchmark | Lythri-Tada-4B | Lythri-Wink-2B |
|---|---|---|
| MMLU | 55,41 | 39,32 |
| ARC-C | 56,57 | 41,13 |
| HellaSwag | 74,23 | 58,65 |
| SocialIQA | 51,43 | 45,24 |
| GPQA Diamond | 21,21 | 23,23 |
| GSM8K | 27,45 | 13,04 |
| HumanEval | 24,39 | 7,93 |
| IFEval | 39,19 | 23,48 |

La model card menciona además el EQ-Bench Slop Score para el modelo hermano Lythri-Tada-4B (39,0), comparado con GPT-4o (47,7), DeepSeek-R1 (67,9), Qwen3-4B (62,2) y Gemma-3-4B (85,2). No se publica la puntuación Slop de Wink-2B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 5 GB solo para pesos (2,52B parámetros); en Q8_0, en torno a 2,7 GB; en Q4, alrededor de 1,5 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: no disponibles de forma oficial; por tamaño, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más en Q8_0 y en GPUs de 4 GB con cuantizaciones Q4.
- Opciones de despliegue: transformers (soporte nativo, según el quickstart); llama.cpp y Ollama son viables al existir pesos GGUF, aunque no se confirman en la información disponible; vLLM y TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lythri-Wink-2B | 2,52B totales / 1,48B activos | no disponible | 39,32 | 7,93 | Apache 2.0 | Hugging Face |
| Lythri-Tada-4B | 4B (familia) | no disponible | 55,41 | 24,39 | no disponible | Hugging Face |
| Qwen3-4B | 4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Gemma-3-4B | 4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con Qwen3-4B y Gemma-3-4B solo está disponible en la métrica EQ-Bench Slop Score para el modelo hermano Tada-4B; no hay datos de MMLU ni HumanEval de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo sacrifica conocimiento, razonamiento, matemáticas y código; sus resultados en GSM8K (13,04) y HumanEval (7,93) son muy bajos y no es adecuado para tareas técnicas o de cálculo.
- Riesgo de alucinación elevado en consultas factuales, coherente con su MMLU de 39,32 y su orientación conversacional.
- No está pensado para sustituir atención psicológica profesional; en aplicaciones de apoyo emocional debe incluirse supervisión y mecanismos de derivación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no publicada; el diseño multi-turno no implica una ventana larga.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datos de entrenamiento.
- La evaluación se realizó únicamente en Q8_0 GGUF; el rendimiento en otras cuantizaciones puede degradarse.
- La etiqueta image-text-to-text en Hugging Face no está respaldada por documentación visible sobre visión; conviene verificar antes de asumir capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lythri/Lythri-Wink-2B
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B-pt
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe técnico (Zenodo): https://zenodo.org/records/23179312
- DOI: https://doi.org/10.5281/zenodo.23179311
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
- Banner del proyecto: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
