# IsDov/adjudex-4b-v7

## Resumen

Adjudex 4B v7 es un modelo de decisión tipado desarrollado por IsDov y publicado en Hugging Face. No es un modelo generativo al uso: recibe un `state` y un conjunto de `questions` tipadas (preguntas de opción múltiple con hasta 255 opciones) y devuelve una probabilidad para cada opción. Está construido mediante fine-tuning sobre Qwen3.5-4B, un transformer denso de 4.539.265.536 parámetros.

El modelo se presenta como un "motor de decisión" (decision engine) orientado a tareas de clasificación y selección entre alternativas, con una cabeza de decisión específica (`readout.safetensors`, BF16 de forma `[255, hidden]`) que sustituye la generación de texto libre por una distribución de probabilidad sobre opciones discretas. Esto lo hace adecuado para integrarse en pipelines donde se necesita una respuesta categórica calibrada en lugar de texto generado.

Es relevante porque propone un paradigma distinto al de los LLM generativos: en lugar de pedir al modelo que "responda", se le pide que "elija" entre opciones acotadas, lo que facilita la evaluación, la calibración y la integración en sistemas de decisión automatizados. La licencia Apache 2.0 y su tamaño de 4B lo hacen desplegable en hardware relativamente modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone `Qwen3_5Model`) con atención no causal en las capas de atención completa y pooling de último token; cabeza de decisión BF16 `[255, hidden]` |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (límite máximo del servidor; las peticiones que lo superan se rechazan con HTTP 422) |
| Tipos de cuantización | No disponible (la evaluación se realizó en BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB; incluye `readout.safetensors` y `decision_config.json`) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone `Qwen3_5Model` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B), modificado para usar atención no causal en las capas de atención completa y pooling de último token, de modo que la representación final del `state` y las `questions` se condensa en un vector que alimenta la cabeza de decisión. Esta cabeza (`readout.safetensors`) es una matriz BF16 de forma `[255, hidden]` que proyecta la representación sobre las opciones posibles, devolviendo una probabilidad por opción.

El modelo incluye un fichero `decision_config.json` con los códigos de opción, la temperatura de calibración y los hashes de procedencia. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es el paradigma de decisión tipada: en lugar de generar texto, el modelo produce una distribución calibrada sobre un conjunto cerrado de opciones (hasta 255), lo que permite integrarlo como componente de decisión en sistemas mayores.

## Capacidades

- Decisión tipada: recibe un `state` y `questions` de opción múltiple (hasta 255 opciones) y devuelve una probabilidad por opción.
- Clasificación de texto: el pipeline declarado es `text-classification`.
- Evaluación por áreas de habilidad: conocimiento, lenguaje, recuperación (retrieval), herramientas, artes.
- Integración con servidor propio: incluye un servidor `/v1/systemone` (fuente Perplexity Decider v1.1) para servir el modelo vía HTTP.
- Soporte de tool calling: no documentado explícitamente como capacidad del modelo; la evaluación incluye un área "Tools" con puntuación 87,97, pero no se detalla el mecanismo.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- Razonamiento multi-paso y agentes: no documentados.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: dado un mensaje del usuario como `state` y un conjunto de intenciones predefinidas como opciones, el modelo devuelve la probabilidad de cada intención, permitiendo derivar la conversación al departamento adecuado con un umbral de confianza calibrado.
- Clasificación de tickets de soporte: se define una taxonomía de categorías (hasta 255) y el modelo asigna probabilidades a cada una, facilitando el triaje automático y la priorización.
- Selección de herramientas en pipelines de agentes: el área "Tools" obtiene 87,97 en la evaluación, lo que sugiere que el modelo puede usarse para elegir qué herramienta o API invocar entre un conjunto acotado, actuando como decider dentro de un sistema mayor.
- Moderación de contenido: con opciones como "permitir", "revisar", "bloquear" y subcategorías, el modelo devuelve probabilidades que permiten aplicar políticas graduadas según el umbral configurado.
- Recuperación y ranking: el área "Retrieval" obtiene 70,65; el modelo puede usarse para puntuar la relevancia de candidatos recuperados frente a una consulta, devolviendo una probabilidad por candidato.
- Evaluación automatizada de respuestas: dado un enunciado y un conjunto de respuestas candidatas, el modelo asigna probabilidades que permiten seleccionar la mejor respuesta o detectar ambigüedad.
- Sistemas de decisión en producción con requisitos de calibración: la temperatura de calibración incluida en `decision_config.json` permite ajustar las probabilidades de salida para que se correspondan con frecuencias observadas, algo crítico en aplicaciones donde el umbral de decisión tiene consecuencias.

## Benchmarks y rendimiento

Evaluación con Decision Index 0.3 (suite pública, ejecución completa con 140.620 peticiones):

| Área | Puntuación |
|---|---:|
| Knowledge | 51,41 |
| Language | 71,83 |
| Retrieval | 70,65 |
| Tools | 87,97 |
| Arts | 59,32 |
| **Decision Index 0.3** | **68,01** (raw 75,93) |

Nota: 345 peticiones (311 ToolRet, 25 POP909-CL, 6 BRIGHT, 2 API-Bank, 1 HLE) tenían una rama de pregunta que superaba el límite de 8.192 tokens; el servidor las rechaza con HTTP 422 sin truncar y cuentan como incorrectas. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y contexto; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: la evaluación se realizó con una A800 de 80 GB por proceso de servidor; también cabe en A100, H100 y GPUs consumer de gama alta.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más (RTX 4090, RTX 4080, etc.) en BF16; en cuantizaciones menores podría caber en 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repo incluye un servidor propio (`/v1/systemone`) basado en el código de Perplexity Decider v1.1, que se arranca con `python -m autojev.server` tras instalar `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adjudex 4B v7 | 4,54B | 8.192 | Decisión tipada (probabilidad por opción) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | No disponible en la información | LLM generativo | No disponible en la información | Hugging Face |
| Perplexity Decider v1.1 27B | 27B | No disponible | Decisión (código de serving reutilizado) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo devuelve probabilidades sobre un conjunto cerrado de opciones (máximo 255). No es adecuado para tareas generativas.
- Límite estricto de 8.192 tokens: las peticiones que lo superan se rechazan con HTTP 422 sin truncar, lo que puede provocar fallos en producción si no se gestiona el tamaño de entrada.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-4B, puede heredar sesgos del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración de probabilidades puede desviarse en dominios fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código de serving proviene de perplexity-ai/pplx-decider-v1.1-27b (Apache 2.0); debe revisarse el fichero NOTICE para cumplir con las atribuciones.
- Despliegue limitado: solo se documenta el servidor propio incluido; no hay soporte oficial para vLLM, llama.cpp u otros runners, lo que puede complicar la integración en infraestructuras existentes.
- Madurez: 19 descargas y 0 likes en el momento de la consulta; proyecto muy reciente (creado el 2026-12-02) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/IsDov/adjudex-4b-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de serving de referencia: https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
