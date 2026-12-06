# Lythri/Lythri-Wink-2B

## Resumen

Lythri-Wink-2B es un modelo de lenguaje compacto desarrollado por Lythri, presentado como parte de la familia Lythri 2.0. Con 2.522.816.159 parámetros totales y 1.480 millones de parámetros activos, se trata de un modelo de arquitectura MoE (mezcla de expertos) derivado del modelo base Lythri-Wink-2B-pt, afinado para conversación multi-turno y apoyo emocional en dispositivos locales. Su diseño prioriza una huella de despliegue reducida frente a su hermano mayor Lythri-Tada-4B.

El modelo resuelve el problema de ofrecer conversación empática y seguimiento de persona con un coste computacional bajo, sacrificando explícitamente capacidades de conocimiento general, razonamiento, matemáticas y código. Soporta system prompts para definir persona, tono y reglas de la aplicación, y está entrenado sobre conversaciones de acompañamiento con contexto de turnos anteriores.

Es relevante porque ocupa un nicho poco cubierto: asistentes conversacionales de apoyo emocional ejecutables en local, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers. El modelo se publicó en noviembre de 2026 y cuenta con un informe técnico depositado en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia gemma4, transformer decoder-only |
| Parametros totales | 2.522.816.159 |
| Parametros activos | 1.480 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado como GGUF Q8_0 en benchmarks) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,1 GB) |

## Arquitectura y entrenamiento

Lythri-Wink-2B es un transformer decoder-only con arquitectura de mezcla de expertos, etiquetado en Hugging Face con la familia gemma4. Cuenta con 2.522 millones de parámetros totales de los que activa 1.480 millones por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. El modelo base es Lythri-Wink-2B-pt, sobre el que se aplicó un ajuste fino orientado a conversación de acompañamiento.

El entrenamiento se centró en conversaciones multi-turno de apoyo emocional, incluyendo contexto de turnos anteriores, y en el seguimiento de system prompts para configurar persona y tono. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención. El autor indica explícitamente que el modelo sacrifica conocimiento, razonamiento, matemáticas y código en favor de su reducida huella de despliegue.

## Capacidades

- Generación de texto conversacional orientada a respuestas directas y empáticas.
- Conversación multi-turno con seguimiento del contexto de turnos anteriores.
- Soporte de system prompts para definir persona, tono y reglas de la aplicación.
- Capacidad de apoyo emocional y acompañamiento conversacional.
- Capacidades de conocimiento general, razonamiento, matemáticas y código presentes pero deliberadamente limitadas (ver benchmarks).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de apoyo emocional en local: el modelo puede mantener conversaciones multi-turno con contexto de turnos previos, adecuado para aplicaciones de bienestar que requieren privacidad y ejecución on-device.
- Compañero conversacional personalizado: gracias al soporte de system prompts, se puede definir una persona concreta, un tono y reglas de interacción para cada usuario o producto.
- Aplicaciones móviles y de escritorio sin conexión: su reducida huella (2,52B totales, 1,48B activos) permite desplegarlo en dispositivos con recursos limitados, evitando enviar conversaciones a servidores externos.
- Primer filtro en líneas de atención al usuario: puede gestionar respuestas iniciales empáticas en conversaciones de soporte, derivando a un humano cuando sea necesario, con latencia baja por su bajo número de parámetros activos.
- Prototipado rápido de interfaces conversacionales: al integrarse con transformers y safetensors, permite iterar sobre prompts de sistema y plantillas de chat sin infraestructura pesada.
- Investigación sobre conversación empática: sirve como modelo de referencia pequeño para estudiar naturalidad de escritura y comportamiento conversacional en entornos controlados y reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados como GGUF Q8_0 con la plantilla de chat aplicada:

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

En naturalidad de escritura, la model card cita la puntuación Slop de EQ-Bench: Lythri-Tada-4B obtiene 39,0, frente a 47,7 de GPT-4o, 67,9 de DeepSeek-R1, 62,2 de Qwen3-4B y 85,2 de Gemma-3-4B. No se proporciona la puntuación Slop de Wink-2B.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5 GB solo para pesos (2,52B parámetros), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización Q8_0: en torno a 2,7 GB para pesos; en Q4, alrededor de 1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para bfloat16; GPUs de datacenter (A100, H100) solo necesarias para servir muchas réplicas concurrentes.
- Cabe en GPU consumer: sí, en modelos con 6-8 GB de VRAM en cuantizaciones de 8 bits o menores.
- Opciones de despliegue: transformers (soporte nativo), llama.cpp y Ollama mediante GGUF, vLLM y TGI si se convierte el modelo a sus formatos; la model card solo documenta el uso con transformers.
- Latencia y throughput: no disponibles en la información proporcionada. El bajo número de parámetros activos (1,48B) sugiere latencias reducidas en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | HumanEval | Licencia |
|---|---|---|---|---|---|---|
| Lythri-Wink-2B | 2,52B totales / 1,48B activos | no disponible | 39,32 | 13,04 | 7,93 | Apache 2.0 |
| Lythri-Tada-4B | 4B (no se detalla MoE) | no disponible | 55,41 | 27,45 | 24,39 | no disponible |
| Qwen3-4B | 4B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemma-3-4B | 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo aporta datos comparativos de Slop Score frente a Qwen3-4B y Gemma-3-4B; no se han publicado resultados de benchmarks estándar de estos modelos en la información disponible.

## Limitaciones y advertencias

- Rendimiento deliberadamente limitado en conocimiento general, razonamiento, matemáticas y código: MMLU 39,32, GSM8K 13,04 y HumanEval 7,93, muy por debajo de modelos densos de tamaño similar.
- Riesgo de alucinación elevado en preguntas factuales, dado su enfoque conversacional y su bajo rendimiento en benchmarks de conocimiento.
- No está diseñado para sustituir atención psicológica profesional; su uso en apoyo emocional requiere salvaguardas y derivación a profesionales.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas en producción.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en dominios sensibles.
- Los benchmarks se evaluaron como GGUF Q8_0, por lo que el rendimiento puede variar con otras cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lythri/Lythri-Wink-2B
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B-pt
- Perfil del autor en Hugging Face: https://huggingface.co/Lythri
- Perfil en ModelScope: https://www.modelscope.cn/profile/Spike8086
- Informe técnico (Zenodo): https://zenodo.org/records/23179312
- DOI: https://doi.org/10.5281/zenodo.23179311
- Banner: https://huggingface.co/spaces/Lythri/README/resolve/main/Banner_flat.png
- EQ-Bench Slop Score: https://eqbench.com/slop-score.html
