# MisterAI/madlad400-3b-mt-Q4_K_M-GGUF

## Resumen

MADLAD-400-3B-MT es un modelo de traducción automática multilingüe desarrollado por Google Research, publicado originalmente en formato T5 y entrenado sobre el corpus MADLAD-400 (un dataset de miles de millones de tokens en más de 400 idiomas). Este repositorio concreto, alojado por el usuario MisterAI, es una cuantización GGUF en formato Q4_K_M del modelo original `google/madlad400-3b-mt`, generada con llama.cpp a través del espacio GGUF-my-repo de ggml.ai.

El modelo resuelve el problema de la traducción automática entre un gran número de pares de idiomas, incluyendo muchos de bajos recursos, sin necesidad de entrenamiento específico por par. Emplea la arquitectura T5 encoder-decoder con 2.940.374.016 parámetros totales (aproximadamente 3B) y utiliza un esquema de etiquetas de idioma objetivo del tipo `<2xx>` para indicar el idioma de destino.

Su relevancia actual radica en que ofrece traducción multilingüe de calidad en un tamaño manejable (el repositorio GGUF ocupa 1,9 GB), lo que permite desplegarlo en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles, con licencia Apache 2.0 que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder (transformer) |
| Parametros totales | 2.940.374.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card del GGUF sugiere `-c 2048` en el ejemplo de llama-server) |
| Tipos de cuantizacion | GGUF Q4_K_M (este repositorio); el modelo base admite otras cuantizaciones GGUF generadas por la comunidad |
| Idiomas soportados | más de 400 idiomas (multilingual, en, es, fr, de, ru, zh, ja, ar, hi, entre muchos otros; la lista completa figura en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `madlad400-3b-mt-q4_k_m.gguf`); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un T5 (Text-to-Text Transfer Transformer) con arquitectura encoder-decoder, adaptado para traducción multilingüe. Se entrenó sobre el corpus MADLAD-400, un dataset multilingüe masivo que cubre más de 400 idiomas y que constituye la base del nombre del modelo. La model card del repositorio GGUF no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card original de `google/madlad400-3b-mt`.

La innovación principal es el uso de etiquetas de idioma objetivo (por ejemplo `<2en>`, `<2de>`) al inicio del texto de entrada para indicar el idioma de destino, lo que permite un único modelo para todos los pares de traducción. Esta cuantización Q4_K_M reduce el peso a 1,9 GB, manteniendo la estructura del modelo original y permitiendo inferencia en CPU o GPU modesta mediante llama.cpp.

## Capacidades

- Traducción automática multilingüe entre más de 400 idiomas, incluyendo pares con el español como origen o destino.
- Traducción bidireccional mediante etiquetas de idioma objetivo (`<2xx>`).
- Generación de texto text2text (formato T5), no orientada a conversación abierta.
- Cobertura de idiomas de bajos recursos (lenguas africanas, asiáticas, indígenas y minoritarias incluidas en la lista de idiomas).
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe amplia, pero sin garantía de calidad uniforme en todos los pares.

## Casos de uso

- Traducción de documentación técnica: se puede enviar texto con la etiqueta `<2es>` o `<2en>` para traducir manuales y guías, aprovechando el tamaño reducido del GGUF para ejecutarlo en un servidor modesto.
- Localización de contenido web: integración en pipelines que traduzcan artículos o fichas de producto a decenas de idiomas con un solo modelo, sin mantener un modelo por par.
- Traducción de subtítulos y transcripciones: procesamiento por lotes de segmentos cortos mediante llama.cpp, con latencia baja gracias a los 3B parámetros.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de usuarios a un idioma puente (por ejemplo, inglés o español) antes de pasarlos a un sistema de gestión de tickets.
- Investigación lingüística y evaluación de idiomas de bajos recursos: uso del modelo para generar traducciones de referencia en lenguas con pocos recursos, comparando con corpus paralelos.
- Preprocesado en pipelines de NLP: traducción previa de datasets multilingües a un idioma común para tareas de clasificación o análisis de sentimiento.
- Despliegue en dispositivos con recursos limitados: al ocupar 1,9 GB en Q4_K_M, puede ejecutarse en portátiles o mini-PC sin GPU dedicada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite a la model card original de `google/madlad400-3b-mt` para más detalles, pero no incluye tablas de métricas (BLEU, chrF, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en Q4_K_M (el archivo pesa 1,9 GB; se necesita memoria adicional para el contexto y el estado del modelo).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.); en GPU de datacenter, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también puede ejecutarse solo en CPU.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, y cualquier runtime compatible con GGUF; el modelo base también puede servirse con TGI o transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de los segmentos traducidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MisterAI/madlad400-3b-mt-Q4_K_M-GGUF (este) | ~2,94B | no disponible | >400 | Apache 2.0 | GGUF Q4_K_M |
| google/madlad400-3b-mt (base) | ~2,94B | no disponible | >400 | Apache 2.0 | safetensors |
| google/madlad400-7b-mt | ~7B (aproximado, no confirmado en la información) | no disponible | >400 | Apache 2.0 | safetensors |
| NLLB-200 (Meta) | variable (600M-54B) | no disponible | 200 | CC-BY-NC (uso no comercial en varias versiones) | safetensors |

La comparativa con NLLB-200 se incluye como referencia de categoría (traducción multilingüe masiva), pero los datos concretos de parámetros, contexto y rendimiento de los modelos alternativos no están confirmados en la información proporcionada; se indican como no disponibles cuando corresponde.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus web multilingües, puede reproducir sesgos culturales y de género presentes en los datos; no se detallan mitigaciones en la información disponible.
- Riesgo de alucinación: como modelo generativo text2text, puede producir traducciones plausibles pero incorrectas, especialmente en idiomas de bajos recursos o con terminología especializada.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; el ejemplo de la model card usa `-c 2048`, lo que sugiere un contexto limitado. La calidad varía notablemente entre idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset MADLAD-400 para usos concretos.
- Caveat para producción: esta es una cuantización Q4_K_M, por lo que puede haber una ligera pérdida de calidad frente al modelo base en safetensors; se recomienda evaluar con corpus propios antes de desplegar.
- El repositorio tiene pocas descargas (397) y cero likes, por lo que no cuenta con validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MisterAI/madlad400-3b-mt-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Dataset MADLAD-400: https://huggingface.co/datasets/allenai/MADLAD-400
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
