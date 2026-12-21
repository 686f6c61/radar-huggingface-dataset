# C-arnival/MS-Raven-24B-v1

## Resumen

MS-Raven-24B-v1 es un ajuste fino (fine-tune) del modelo Mistral-Small-24B, desarrollado por C-arnival (con etiquetas que apuntan también a DarkArtsForge), orientado a escritura creativa, roleplay sin censura y prosa gótica inspirada en la literatura macabra del siglo XIX y en la obra de Edgar Allan Poe. El modelo se presenta como una variante de 24B parámetros construida sobre el checkpoint base MuXodious/Cydonia-24B-v4.3-absolute-heresy, con un dataset de ajuste denominado DarkArtsForge/Poe_v1 y un pipeline de entrenamiento basado en Unsloth.

Su relevancia radica en que ocupa un nicho muy concreto: la generación de narrativa atmosférica, oscura y poética con un vocabulario arcaico y refinado, sin las restricciones de contenido habituales en modelos alineados comercialmente. El autor lo posiciona como una versión "más inteligente" que su variante de 12B (MN-Raven-12B-v1), pensada para hardware más potente. La ficha técnica disponible es escasa en cuanto a datos de entrenamiento, benchmarks y contexto, por lo que muchos parámetros se indican como no disponibles.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors con librería transformers, y el repositorio ocupa 48,3 GB. No consta información sobre idiomas soportados ni sobre longitud de contexto en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral-Small-24B; etiquetas de merge y Arcee Fusion) |
| Parámetros totales | 24B (según nombre del modelo y etiqueta "24B"; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Librería | Transformers |
| Modelo base | MuXodious/Cydonia-24B-v4.3-absolute-heresy |
| Dataset de ajuste | DarkArtsForge/Poe_v1 |
| Tamaño del repositorio | 48,3 GB |
| Pipeline | Text-generation |
| Plantilla recomendada | Mistral Tekken |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Mistral-Small-24B, con etiquetas que indican el uso de técnicas de merge (mergekit) y referencias a Arcee Fusion. El modelo se construye como un fine-tune sobre el checkpoint MuXodious/Cydonia-24B-v4.3-absolute-heresy, que a su vez parece ser un modelo derivado de Mistral-Small-24B. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor indica que el ajuste se realizó con un script propio denominado Poe.py, basado en la plantilla de Unsloth, y que el proceso puede reproducirse en menos de 15 minutos en RunPod usando una A100 con PyTorch v2.4.0. El dataset de ajuste es DarkArtsForge/Poe_v1, orientado a prosa gótica y al estilo de Edgar Allan Poe. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card menciona que se recomienda la plantilla Mistral Tekken para obtener mejores resultados.

## Capacidades

- Generación de texto narrativo y creativo con estética gótica, macabra y melancólica.
- Roleplay y conversación multi-turno sin censura, con advertencia explícita del autor sobre contenido violento y erótico gráfico.
- Prosa poética con vocabulario arcaico y refinado, orientada a escenas atmosféricas de terror y pesar.
- Pensamiento lateral y variación entre respuestas ("swipe variance") según el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni visión, audio u otras modalidades.
- No se documenta modo de razonamiento con etiquetas think.

## Casos de uso

- Escritura creativa gótica y de terror: el modelo está ajustado específicamente para generar narrativa atmosférica con vocabulario arcaico, adecuado para autores que buscan un estilo Poe sin restricciones de contenido.
- Roleplay narrativo sin censura: puede gestionar conversaciones multi-turno con personajes oscuros y tramas macabras, siempre que el usuario ajuste el system prompt para controlar el tono.
- Generación de escenas atmosféricas para videojuegos o ficción interactiva: útil para producir descripciones de ambientes de dread y sorrow en proyectos de narrativa ramificada.
- Prototipado de personajes literarios: permite generar diálogos con voz de poeta atormentado o narrador decimonónico para guiones o novelas.
- Experimentación en investigación sobre modelos sin alineación: sirve como caso de estudio de fine-tunes "uncensored" sobre Mistral-Small-24B para analizar el efecto del ajuste en el estilo y la seguridad.
- Generación de poesía y prosa melancólica: adecuado para proyectos editoriales o artísticos que requieran un registro poético oscuro y consistente.
- Reproducción de fine-tunes: el script Poe.py y la plantilla de Unsloth permiten replicar el ajuste en menos de 15 minutos en una A100, útil para investigadores que quieran adaptar la receta a otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 48,3 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente BF16/FP16) y requiere al menos ~48 GB de VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: el autor menciona A100 para el entrenamiento; para inferencia en precisión completa se necesitarían GPUs con 48 GB o más (A100 80GB, H100, A6000 48GB). No se confirman requisitos para consumer GPUs.
- Cabe en consumer GPU: no confirmado; con cuantización a 4 bits podría reducirse a ~12-14 GB, pero no hay datos oficiales de cuantizaciones disponibles.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp/Ollama/vLLM si se generan cuantizaciones, aunque no están confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MS-Raven-24B-v1 | 24B | No disponible | Apache 2.0 | Hugging Face (C-arnival) | Fine-tune gótico sin censura sobre Mistral-Small-24B |
| MN-Raven-12B-v1 | 12B | No disponible | No disponible | Hugging Face (DarkArtsForge) | Variante de 12B del mismo autor, menos capaz según la model card |
| Mistral-Small-24B | 24B | No disponible en esta ficha | Apache 2.0 | Hugging Face (Mistral AI) | Modelo base generalista, alineado comercialmente |
| MuXodious/Cydonia-24B-v4.3-absolute-heresy | 24B | No disponible | No disponible | Hugging Face | Checkpoint base del fine-tune, orientado a contenido sin censura |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede producir narrativas y roleplay con contenido violento y erótico gráfico; es necesario ajustar el system prompt para controlar el tono.
- Riesgo de alucinación no cuantificado; al ser un fine-tune creativo, la fidelidad factual no es un objetivo declarado.
- No hay información sobre sesgos conocidos ni sobre idiomas soportados; la model card está en inglés y el dataset Poe_v1 parece orientado a prosa en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser inapropiado para productos comerciales sin filtrado adicional.
- El modelo base es un checkpoint "absolute-heresy" sin documentación de seguridad; se desconoce su comportamiento en dominios sensibles.
- No se dispone de longitud de contexto ni de cuantizaciones oficiales, lo que dificulta planificar despliegues en producción.
- El recuento de parámetros de 24B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La plantilla recomendada es Mistral Tekken; usar otra plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/C-arnival/MS-Raven-24B-v1
- Modelo base: https://huggingface.co/MuXodious/Cydonia-24B-v4.3-absolute-heresy
- Variante 12B: https://huggingface.co/DarkArtsForge/MN-Raven-12B-v1
- Script de fine-tune: https://huggingface.co/DarkArtsForge/MS-Raven-24B-v1/blob/main/Poe.py
- Dataset de ajuste: https://huggingface.co/datasets/DarkArtsForge/Poe_v1
- Kit de fine-tune: https://huggingface.co/datasets/26B-Suite/Gemma4-FinetuneKit
