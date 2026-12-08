# 16th-research-lab-ai/actum-az-1.7b

## Resumen

Actum AZ 1.7B es un modelo de generacion de texto de 1.720.574.976 parametros desarrollado por 16th-research-lab-ai, construido sobre la arquitectura Qwen3 segun indican sus etiquetas. El modelo esta especializado en tareas de traduccion y edicion de texto entre azerbaiyano (az), ruso (ru) e ingles (en), y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

El modelo resuelve el problema de la escasez de recursos linguisticos de calidad para el azerbaiyano, un idioma de la familia turquica con relativamente pocos modelos dedicados. Al partir de una base Qwen3 de 1.7B parametros, ofrece un equilibrio entre capacidades generales de conversacion y generacion de texto, y un tamano que permite el despliegue en hardware modesto.

Es relevante ahora porque combina un tamano compacto (1.7B), soporte nativo para tres idiomas y formatos de pesos tanto en safetensors como en GGUF, lo que facilita su integracion en pipelines de transformers y en entornos de inferencia local. La fecha de creacion del repositorio (octubre de 2026) y su actualizacion (diciembre de 2026) indican un proyecto reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (segun etiquetas del repositorio) |
| Parametros totales | 1.720.574.976 (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y GGUF) |
| Idiomas soportados | azerbaiyano (az), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, segun las etiquetas del repositorio de Hugging Face, con 1.720.574.976 parametros totales. Se trata de un transformer de tipo decoder-only orientado a generacion de texto, con soporte para conversacion multi-turno y tareas de traduccion y edicion de texto. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni configuracion de cabezas.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo se distribuye con libreria transformers y es compatible con text-generation-inference y endpoints, lo que sugiere un pipeline estandar de generacion de texto.

## Capacidades

- Generacion de texto en azerbaiyano, ruso e ingles.
- Traduccion entre los tres idiomas soportados (az, ru, en).
- Edicion de texto (text-editing), segun las etiquetas del repositorio.
- Conversacion multi-turno (etiqueta conversational).
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Traduccion azerbaiyano-ruso: el modelo puede traducir documentos y conversaciones entre ambos idiomas, aprovechando su entrenamiento especifico en el par linguistico y su base Qwen3.
- Traduccion azerbaiyano-ingles: util para localizacion de contenido y documentacion tecnica hacia el ingles, con un modelo de 1.7B que cabe en hardware de consumo.
- Edicion y correccion de texto en azerbaiyano: el modelo puede reescribir, corregir estilo y ajustar tono en textos en azerbaiyano, una tarea con pocas alternativas open source.
- Atencion al cliente multilingue en la region caucasica: gestion de conversaciones multi-turno en az, ru y en con un modelo compacto desplegable en infraestructura propia.
- Generacion de contenido localizado: redaccion de articulos, descripciones de producto y material de marketing en los tres idiomas.
- Procesamiento de documentos bilingues ru-az: normalizacion y edicion de textos administrativos o legales que requieren ambos idiomas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.7B con pesos GGUF, puede ejecutarse en CPU o GPU de gama media para tareas de traduccion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.4 GB solo para pesos (1.72B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1.7-2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 1-1.5 GB para pesos.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp u Ollama mediante los pesos GGUF, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Actum AZ 1.7B | 1.7B | no disponible | az, ru, en | Apache 2.0 | Gated en Hugging Face |
| Qwen3 1.7B (base) | 1.7B | no disponible | multilingue | Apache 2.0 | Publico |
| Modelos de traduccion az dedicados | no disponible | no disponible | az y otros | variable | no disponible |

La comparativa con alternativas especificas de traduccion azerbaiyano no esta disponible en la informacion proporcionada. El modelo base Qwen3 1.7B es la referencia natural por arquitectura y tamano, aunque Actum AZ anade especializacion en az y ru.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo linguistico o cultural.
- Riesgo de alucinacion inherente a los modelos generativos de 1.7B, especialmente en tareas de traduccion de textos tecnicos o legales donde la precision es critica.
- Longitud de contexto no documentada: puede limitar el procesamiento de documentos largos.
- Cobertura linguistica limitada a az, ru y en; el rendimiento en otros idiomas no esta garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones adicionales del acceso gated antes de un uso comercial en produccion.
- No hay benchmarks publicados que permitan validar la calidad de traduccion frente a alternativas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-az-1.7b
- Repositorio del modelo base Qwen3: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Demo o espacio de inferencia: no disponible
