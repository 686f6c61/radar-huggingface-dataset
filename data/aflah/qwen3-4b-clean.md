# aflah/qwen3-4b-clean

## Resumen

`aflah/qwen3-4b-clean` es un ajuste fino supervisado (SFT) de parámetros completos en BF16 del modelo base `Qwen/Qwen3-4B`, desarrollado por el usuario aflah. El objetivo del ajuste es especializar al modelo en el uso de herramientas (tool calling), entrenándolo sobre el subconjunto limpio de 10.000 ejemplos del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`. El resultado es un checkpoint listo para usar en `transformers` e integrable en despliegues compatibles con text-generation-inference.

El modelo conserva la arquitectura y el tamaño del Qwen3-4B original (4.022.468.096 parámetros), por lo que hereda sus capacidades generales de generación de texto, razonamiento y conversación, pero con un sesgo hacia la generación correcta de llamadas a herramientas y la deferencia en la invocación de funciones. Es relevante ahora porque el ecosistema de agentes y function calling demanda modelos pequeños (4B) que puedan ejecutarse en hardware modesto y que respondan de forma fiable en flujos de tool use.

El repositorio ocupa 8,1 GB e incluye el checkpoint consolidado, el tokenizador y la plantilla de chat. No se dispone de información sobre licencia ni idiomas declarados en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles específicos no disponibles) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible (el entrenamiento usó longitud de secuencia 4.096) |
| Tipos de cuantización | BF16 (checkpoint en bf16); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` y aplica un ajuste fino supervisado de parámetros completos en precisión BF16. El entrenamiento se realizó durante una época (one epoch) sobre el subconjunto limpio de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, con longitud de secuencia de 4.096 tokens, tamaño de batch efectivo de 16, tasa de aprendizaje de 1e-5, sin empaquetado de secuencias (no sequence packing) y usando FlashAttention 2.

No se especifica en la información disponible si hubo fases posteriores de RLHF, DPO u otras técnicas de alineación, ni la composición detallada del dataset más allá de la referencia al subconjunto de tool use de Dolci. La innovación técnica destacable es el propio proceso de SFT limpio y acotado, orientado a mejorar la fiabilidad en la generación de llamadas a herramientas sin cambiar la arquitectura del modelo base.

## Capacidades

- Generación de texto conversacional en formato de chat (incluye plantilla de chat).
- Uso de herramientas (tool calling / function calling) como capacidad principal reforzada por el ajuste.
- Deferencia en la invocación de herramientas (tool deference), es decir, decidir cuándo delegar en una función externa.
- Razonamiento y generación de código heredados del modelo base Qwen3-4B.
- Capacidades multilingües: no disponibles en los metadatos (el modelo base Qwen3 soporta múltiples idiomas, pero no se declara en esta ficha).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes conversacionales con herramientas: el modelo puede gestionar diálogos multi-turno e invocar funciones externas (APIs, bases de datos) gracias a su ajuste específico en tool calling.
- Automatización de atención al cliente: integración en un asistente que consulte sistemas de ticketing o CRM mediante function calling, con respuestas conversacionales coherentes.
- Orquestación de pipelines de datos: uso como planificador que decide qué herramienta invocar (consultas SQL, llamadas HTTP) en flujos automatizados.
- Asistentes de desarrollo en local: generación de código y llamadas a herramientas de ejecución en entornos con GPU de gama media, al ser un modelo de 4B parámetros.
- Evaluación de flujos de tool use: modelo de referencia para comparar estrategias de SFT en datasets de tool calling (Dolci).
- Prototipado de agentes multi-paso: razonamiento iterativo con invocación de herramientas en entornos de investigación con recursos limitados.
- Despliegue en endpoints compatibles con text-generation-inference para servir APIs de chat con function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (4.022 millones de parámetros × 2 bytes) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits: alrededor de 2,5-3,5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción en BF16; RTX 4090 o RTX 3090 para inferencia en BF16 con margen; GPUs consumer de 8-12 GB para cuantizaciones de 8/4 bits.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización y en 12-16 GB o más en BF16.
- Opciones de despliegue: `transformers`, text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no están confirmados en la información disponible, aunque el formato safetensors es compatible con vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen3-4b-clean | 4.022 M | no disponible | Tool calling (SFT sobre Dolci) | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4.000 M | no disponible en esta ficha | Generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de 4B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos: es imprescindible verificar los términos del modelo base `Qwen/Qwen3-4B` antes de uso comercial.
- El ajuste se realizó sobre un subconjunto de 10.000 ejemplos y una sola época, por lo que el riesgo de sobreajuste al dominio de tool use de Dolci es relevante.
- No se han publicado benchmarks que validen la mejora frente al modelo base; el rendimiento en tool calling no está cuantificado.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en llamadas a herramientas con argumentos complejos.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe uniforme.
- Longitud de contexto efectiva no confirmada más allá de los 4.096 tokens usados en entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- No se especifica si el modelo conserva el modo de pensamiento (thinking) del Qwen3 base ni cómo interactúa con la plantilla de chat.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen3-4b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
