# BH-Language-AI/bh-translate-1-9b

## Resumen

BH-Translate-1-9B es un adaptador LoRA de traducción bidireccional bosnio-inglés construido sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla BH-Language-AI, un proyecto centrado en recursos lingüísticos para el bosnio, y se publica bajo licencia Apache-2.0. El adaptador tiene rango 16 y se entrenó sobre 60.000 pares de traducción en ambos sentidos extraídos de OPUS-100, con el objetivo de dotar a un modelo generalista de 9.000 millones de parámetros de una capacidad de traducción especializada en un par de idiomas de bajos recursos como es el bosnio.

El modelo resuelve el problema de la traducción de calidad entre bosnio e inglés sin necesidad de desplegar un sistema de traducción automática dedicado: reutiliza la arquitectura y el conocimiento multilingüe del base y añade un ajuste fino ligero que ocupa apenas 0,1 GB en disco. Es relevante porque los pares de idiomas de los Balcanes occidentales están poco representados en los grandes modelos, y un adaptador LoRA permite incorporar esta capacidad a un despliegue existente de Qwen3.5-9B con un coste de almacenamiento y de entrenamiento muy reducido (aproximadamente 1,5 horas en un nodo LUMI-G con MI250X).

La ficha se basa únicamente en la información publicada en la model card; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, alpha 32) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16; el base tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (la model card menciona un merge + Q8 como trabajo futuro) |
| Idiomas soportados | Bosnio (bs) e inglés (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen/Qwen3.5-9B (revisión c20223623576). El entrenamiento usó el dataset bs-lang-mt-enbs-v01, derivado de OPUS-100 bs-en con 895.000 pares limpiados, de los cuales se emplearon 60.000. Se realizó una época con packing, learning rate 2e-5 y 7.500 pasos, en hardware LUMI-G con aceleradores MI250X durante aproximadamente 1,5 horas. La pérdida de entrenamiento fue 1,02 y la de validación 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste.

No se documenta el uso de RLHF ni DPO. La innovación principal es de tipo práctico: un ajuste fino ligero que especializa un modelo generalista para un par de idiomas de bajos recursos con un coste de cómputo mínimo. El adaptador requiere desactivar el modo de razonamiento (thinking) del base y aplicar cadenas de parada para evitar que el modelo genere turnos de diálogo inventados; estos detalles de uso son parte integral del funcionamiento correcto del adaptador.

## Capacidades

- Traducción bidireccional bosnio-inglés (en→bs y bs→en).
- Generación de texto conversacional heredada del base Qwen3.5-9B.
- Funcionamiento en modo sin razonamiento (thinking desactivado) para tareas de traducción directa.
- Soporte de plantilla de chat mediante apply_chat_template del procesador del base.
- Capacidades multilingües limitadas a los dos idiomas declarados (bs, en); el resto de idiomas del base no se han evaluado en este adaptador.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la model card.

## Casos de uso

- Traducción de subtítulos y contenido audiovisual: el entrenamiento está dominado por el estilo de subtítulos de OPUS-100, por lo que el adaptador es adecuado para traducir diálogos y textos breves entre bosnio e inglés con un tono coloquial.
- Localización de interfaces y documentación de producto: se puede integrar en un pipeline que reciba cadenas en inglés y devuelva bosnio, aprovechando el subconjunto del base y el adaptador para reducir el coste frente a un modelo de traducción dedicado.
- Atención al cliente bilingüe: el adaptador permite responder en bosnio a consultas formuladas en inglés (o al revés) dentro de un despliegue existente de Qwen3.5-9B, siempre con el modo thinking desactivado y cadenas de parada configuradas.
- Investigación en traducción automática de bajos recursos: sirve como línea base reproducible para estudiar el rendimiento de adaptadores LoRA en pares de idiomas poco representados, con un coste de entrenamiento de horas en un solo nodo.
- Generación de corpus paralelos: se puede usar para producir traducciones preliminares que después se revisen humanamente y alimenten datasets de bosnio.
- Prototipado rápido de sistemas de traducción: al ocupar 0,1 GB, el adaptador se puede cargar sobre un despliegue ya existente de Qwen3.5-9B sin duplicar el modelo base en memoria.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de OPUS-100 (1.966 segmentos reservados), con thinking desactivado y truncado en la cadena de continuación `\nuser`. Las métricas son chrF++; el autor no publica BLEU porque sacrebleu 2.6.0 devuelve 0.0 incluso con frases idénticas.

| Dirección | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

El autor advierte que las referencias de OPUS-100 son ruidosas (alineamientos incorrectos y presencia de ekavica en las referencias en→bs mientras el modelo produce ijekavica), por lo que las cifras son un límite inferior y no una reclamación de estado del arte. No se publican los segmentos de salida ni el registro de puntuación, de modo que los números no son reproducibles a partir de los ficheros del repositorio.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el modelo base Qwen3.5-9B debe cargarse por separado.
- VRAM estimada para el base en bfloat16: en torno a 18 GB solo para pesos, más memoria para el contexto y el adaptador; no se dispone de cifras oficiales en la model card.
- GPU recomendadas: A100, H100 o MI250X para inferencia cómoda; una RTX 4090 (24 GB) podría alojar el base en bf16 con contexto limitado, aunque no se ha verificado en la información disponible.
- Cuantización: la model card menciona un merge + Q8 como trabajo futuro, por lo que no hay pesos cuantizados publicados.
- Despliegue: el ejemplo oficial usa transformers, PEFT y AutoProcessor/AutoModelForImageTextToText con device_map="auto" y trust_remote_code=True. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros adaptadores o modelos de traducción bosnio-inglés en la información proporcionada. El propio autor indica que no hay comparación con el modelo base en el mismo test (planificada). Como referencia de categoría, se puede situar frente a modelos de traducción dedicados como NLLB-200 o MADLAD-400, pero no se han encontrado métricas comparables en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BH-Translate-1-9B | Adaptador LoRA sobre 9B | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Apache-2.0 | Hugging Face |
| NLLB-200 | No disponible en la información | No disponible | No disponible | No disponible |
| MADLAD-400 | No disponible en la información | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El entrenamiento está dominado por el estilo de subtítulos; los textos largos o profesionales rinden peor (fase 2 pendiente según el autor).
- Es solo un adaptador LoRA: no hay pesos fusionados ni versión Q8 publicada.
- Sin enable_thinking=False, el modelo razona en inglés en lugar de traducir; sin cadenas de parada, inventa turnos de diálogo adicionales.
- Las métricas de evaluación no son reproducibles desde el repositorio y las referencias de OPUS-100 son ruidosas.
- Los datos de entrenamiento tienen licencias mixtas de los corpus originales de OPUS y se declaran solo para uso en investigación, lo que puede afectar a un uso comercial aunque el adaptador sea Apache-2.0.
- No se ha evaluado con conjuntos limpios externos (Flores/Tatoeba) por estar bloqueados en el Hub; hay un golden set en bosnio planificado.
- Riesgo de alucinación y de sesgos: no documentado en la model card.
- Los espejos en GitCode, CSDN y sitios similares pueden estar desactualizados; la versión oficial es la de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-translate-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
