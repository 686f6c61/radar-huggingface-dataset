# fajriag/fajri-ai-14b

## Resumen

Fajri-AI-14B es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario fajriag (Fajri Abdurahman Ghurri). Su propósito es actuar como asistente de portafolio personal, respondiendo preguntas sobre el perfil profesional de su autor. No es un modelo completo, sino un conjunto de pesos de adaptación de aproximadamente 0,1 GB que requiere cargar el modelo base Qwen3-14B para funcionar.

El entrenamiento se realizó mediante QLoRA de 4 bits con rango r=8, alpha=8 y tasa de aprendizaje 5e-5, usando la librería Unsloth y enmascaramiento de pérdida solo en la respuesta (response-only loss masking). El modelo base Qwen3-14B es un transformer denso de 14 mil millones de parámetros con licencia Apache 2.0, lo que permite uso comercial del conjunto.

La relevancia de esta ficha es limitada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni pipeline declarado. Resulta útil como ejemplo de fine-tuning ligero con QLoRA sobre Qwen3, pero no como modelo generalista de producción. Los idiomas declarados son indonesio (id) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-14B |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 8 (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | Entrenado en QLoRA de 4 bits; el adaptador se distribuye en safetensors; cuantizaciones posteriores no disponibles |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer denso de 14B parámetros del que no se detallan en la información proporcionada ni la composición del dataset original ni el número de tokens de preentrenamiento. El fine-tuning se realizó con QLoRA de 4 bits, rango r=8, alpha=8 y learning rate 5e-5, empleando Unsloth para optimizar memoria y velocidad, y con enmascaramiento de pérdida únicamente sobre los tokens de respuesta, de modo que el modelo aprende a contestar sin penalizar el contexto de la pregunta.

No se especifica el volumen ni la composición del dataset de instrucciones utilizado para el ajuste, ni si hubo etapas de RLHF o DPO posteriores. La innovación técnica destacable es el uso de QLoRA con Unsloth para adaptar un modelo de 14B en recursos reducidos, junto con el response-only loss masking, habitual en asistentes conversacionales para evitar que el modelo reproduzca las preguntas del usuario.

## Capacidades

- Generación de texto conversacional orientada a preguntas sobre el perfil profesional de Fajri Abdurahman Ghurri (asistente de portafolio).
- Respuesta en indonesio e inglés, según los idiomas declarados.
- Hereda las capacidades del modelo base Qwen3-14B (razonamiento, código, matemáticas), aunque el ajuste LoRA puede degradarlas parcialmente al especializar el modelo.
- Soporte de tool calling y function calling: no confirmado para el adaptador; disponible en el modelo base según su model card, no verificable aquí.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para el adaptador.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de portafolio personal: desplegar el adaptador junto con Qwen3-14B para responder preguntas de visitantes sobre experiencia, proyectos y contacto de Fajri Abdurahman Ghurri, aprovechando el ajuste específico sobre ese dominio.
- Demo interactiva en Spaces: el autor publica una demo en ZeroGPU de 48 GB; el adaptador puede servirse en ese entorno para mostrar el asistente sin infraestructura propia.
- Base para fine-tuning de asistentes personales: sirve como plantilla reproducible de QLoRA con Unsloth (r=8, alpha=8, lr=5e-5) para adaptar Qwen3-14B a un perfil concreto con recursos modestos.
- Evaluación de técnicas de enmascaramiento de pérdida: útil como caso de estudio de response-only loss masking en asistentes conversacionales de dominio cerrado.
- Chatbot de currículum en inglés e indonesio: atender consultas bilingües de reclutadores o colaboradores sobre el perfil del autor.
- Prototipado rápido de asistentes de nicho: al ocupar solo 0,1 GB el adaptador, permite experimentar con distintas personalizaciones sin duplicar los pesos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; al requerir el modelo base Qwen3-14B, se estima en torno a 28-30 GB en FP16/BF16 y 8-10 GB en cuantización de 4 bits, aunque estas cifras no aparecen en la información proporcionada.
- GPU recomendadas: no disponibles en la información; el autor menciona una demo en ZeroGPU de 48 GB, lo que sugiere que el despliegue completo cabe en ese espacio.
- Cabe en GPU de consumo: no confirmado; con cuantización de 4 bits podría caber en GPUs de 16-24 GB, pero no se aporta dato verificado.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), Unsloth para entrenamiento; vLLM, llama.cpp, Ollama o TGI no están confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fajri-AI-14B (adaptador) | 14B base + LoRA r=8 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B (base) | 14B | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo oficial) |
| Adaptadores QLoRA de nicho comparables | variable | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización excesiva: el ajuste está orientado a un único perfil profesional, por lo que su utilidad fuera de ese dominio es muy limitada.
- Riesgo de alucinación sobre datos biográficos: al ser un asistente de portafolio, puede inventar detalles sobre experiencia o proyectos si no están en el dataset de entrenamiento.
- Idiomas restringidos a indonesio e inglés; el castellano no está declarado.
- Sin benchmarks ni métricas de evaluación publicadas; no hay evidencia cuantitativa de calidad.
- Cero descargas y cero likes en el momento de la consulta: proyecto de nicho sin validación comunitaria.
- Requiere cargar el modelo base Qwen3-14B, con el coste de memoria asociado; el adaptador por sí solo no es autónomo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el adaptador ni sobre los datos de entrenamiento.
- No se detalla la composición del dataset de fine-tuning, lo que impide auditar sesgos o calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/fajriag/fajri-ai-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Portafolio: https://fajriag.ai.id
- GitHub: https://github.com/FAJRIAG
- LinkedIn: https://www.linkedin.com/in/fajri-abdurahman-ghurri/
- Demo en Spaces: https://huggingface.co/spaces/fajriag/fajri-ai-4b-demo
