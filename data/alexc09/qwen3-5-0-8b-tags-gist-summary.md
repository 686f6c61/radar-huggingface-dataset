# alexc09/Qwen3.5-0.8B-Tags-Gist-Summary

## Resumen

Qwen3.5-0.8B-Tags-Gist-Summary es un ajuste fino (fine-tuning) del modelo Qwen3.5-0.8B de Alibaba, publicado por el usuario alexc09. No es un modelo de chat general: ha sido entrenado específicamente para procesar transcripciones de grabaciones de voz y producir tres tipos de salida: etiquetas (tags), resúmenes de una línea (gists) y resúmenes estructurados, además de fusionar notas parciales de grabaciones largas de entre 1 y 5 horas. El modelo está pensado como motor de una aplicación de transcripción, y el autor publica junto a los pesos los prompts exactos de entrenamiento para garantizar la reproducibilidad.

Arquitectura y tamaño: se trata de un transformer causal de la familia Qwen3.5, con 752 millones de parámetros totales (0,75B) en precisión bf16. El contexto de trabajo recomendado es de 4.096 tokens, con segmentación de transcripciones en partes de unos 15 minutos (para etiquetado) o 12 minutos (para puntos clave). Soporta seis idiomas: inglés, chino, español, francés, japonés y coreano.

Su relevancia práctica radica en que demuestra que un modelo sub-1B puede superar ampliamente a su base y a alternativas como LFM2.5 1.2B en tareas concretas de etiquetado y resumen cuando se entrena con prompts y datos muy específicos. Además, el autor publica una versión int8 en formato LiteRT-LM para ejecución en teléfono, lo que lo convierte en un caso de estudio de despliegue en el borde (edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM) |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (recomendado; segmentar en partes de ~15 min para tags y ~12 min para puntos clave) |
| Tipos de cuantizacion | bf16 (checkpoint publicado); int8 (version LiteRT-LM para telefono) |
| Idiomas soportados | en, zh, es, fr, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.504.827.608 bytes en bf16); LiteRT-LM (int8) en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer causal de 752 millones de parámetros con tokenizer y chat template de Qwen3.5 sin modificar. El ajuste fino se realizó sobre el dataset alexc09/voice-recording-transcripts-tags-summaries, compuesto por 22.039 peticiones de entrenamiento y validación que el autor reconstruye byte a byte mediante los archivos prompts.py y prompts.yaml incluidos en el repo. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura, sino en el diseño del entrenamiento: el modelo se entrena exclusivamente con los cuatro tipos de petición de la aplicación del autor (tags, merge, key_points y overview), con prompts exactos y decodificación greedy. El autor recomienda desactivar el modo de razonamiento (thinking off) y usar una conversación nueva por petición, replicando las condiciones de entrenamiento. Para GPU se sugiere instalar flash-linear-attention y causal-conv1d para acelerar la inferencia; sin ellas el modelo funciona pero con latencia muy alta (unos 2 minutos por petición corta en CPU de Mac).

## Capacidades

- Etiquetado (tagging) de transcripciones completas o de segmentos de unos 15 minutos, con opción de lista de etiquetas predefinida o creación de etiquetas nuevas.
- Generación de resúmenes de una línea (gist) en el idioma de la grabación o en un idioma de salida especificado.
- Fusión de notas parciales (merge) para producir etiquetas y gist de grabaciones completas de 1 a 5 horas.
- Extracción de puntos clave por segmentos de unos 12 minutos.
- Generación de resumen general (overview) a partir de los puntos clave de todas las partes.
- Soporte multilingüe en seis idiomas: inglés, chino, español, francés, japonés y coreano, tanto para entrada como para salida.
- No incluye tool calling, function calling, capacidades de agente ni visión; el autor indica explícitamente que no es un modelo de chat general.

## Casos de uso

- Etiquetado automático de transcripciones de reuniones: el modelo recibe el texto de una reunión o de un segmento de ~15 minutos y devuelve un JSON con etiquetas y un gist, lo que permite clasificar y buscar reuniones en un archivo corporativo.
- Resumen de grabaciones largas de 1 a 5 horas: mediante el flujo merge, se etiquetan y resumen partes de ~15 minutos y luego se fusionan las notas parciales en un resumen único, adecuado para entrevistas, clases o sesiones de brainstorming.
- Extracción de puntos clave de entrevistas o clases: con key_points_request se obtienen los puntos principales de segmentos de ~12 minutos, útil para generar actas o apuntes automáticos.
- Generación de resúmenes generales de documentos extensos: el flujo overview combina los puntos clave de todas las partes en un resumen estructurado, apropiado para informes o transcripciones de varias horas.
- Aplicación móvil de notas de voz: la versión int8 LiteRT-LM permite ejecutar el modelo en un teléfono, procesando grabaciones localmente sin enviar audio a la nube, lo que reduce latencia y mejora la privacidad.
- Clasificación multilingüe de contenido de audio: al soportar seis idiomas, puede etiquetar y resumir grabaciones en inglés, chino, español, francés, japonés y coreano dentro de un mismo pipeline.
- Enriquecimiento de metadatos en sistemas de gestión documental: las etiquetas y gists generados pueden alimentar índices de búsqueda o bases de datos de transcripciones, facilitando la recuperación posterior.

## Benchmarks y rendimiento

| Test | Este modelo | Qwen3.5-0.8B base | LFM2.5 1.2B |
|---|---:|---:|---:|
| Tag F1, 500 grabaciones cortas reservadas | 0,504 (fichero de teléfono 0,490) | 0,126 | 0,160 |
| Tag F1, español, japonés, coreano, francés (482 filas) | 0,42 | 0,095 | no probado |
| Tag F1, grabaciones de 1-5 horas fusionadas desde partes de ~15 min (520 filas) | 0,47 | 0,12 | no probado |
| Resúmenes, 98 grabaciones: rango medio de un juez ciego GPT-6.2 Sol (1 = mejor de 3) | 1,13 | 2,67 | 2,19 |

La métrica Tag F1 mide el solapamiento con las etiquetas de referencia generadas por Claude Sonnet 5.5, en una escala de 0 (ninguna coincidencia) a 1 (todas coinciden). La prueba de resúmenes se ejecutó sobre el fichero de teléfono; el resto de filas sobre este checkpoint en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB en GPU.
- En int8 (LiteRT-LM): alrededor de 0,8 GB de pesos, apto para dispositivos móviles.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es pequeño y cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (>=5.20.2), vLLM 0.33.0 (bf16), LiteRT-LM (int8, para móvil). No se menciona soporte explícito de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible de forma cuantificada; el autor indica que en CPU de Mac una petición corta tarda unos 2 minutos, y que con flash-linear-attention y causal-conv1d en GPU la inferencia se acelera notablemente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tag F1 (cortas) | Resumen (rango medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-Tags-Gist-Summary | 0,75B | 4.096 | 0,504 | 1,13 | apache-2.0 | Hugging Face (bf16 y LiteRT int8) |
| Qwen3.5-0.8B (base) | 0,75B | no disponible | 0,126 | 2,67 | no disponible | Hugging Face |
| LFM2.5 1.2B | 1,2B | no disponible | 0,160 | 2,19 | no disponible | no disponible en la información |

El ajuste fino multiplica por cuatro el Tag F1 de la base y mejora claramente el rango de resumen, a costa de especializarse en las peticiones de la aplicación del autor. LFM2.5 1.2B, el modelo que usa actualmente la app del autor, queda por debajo en ambas métricas.

## Limitaciones y advertencias

- No es un modelo de chat general: solo funciona correctamente con los prompts exactos de entrenamiento incluidos en prompts.py y prompts.yaml; usarlo con prompts arbitrarios degradará la calidad.
- Riesgo de alucinación en etiquetas y resúmenes, especialmente con transcripciones ruidosas, con hablantes múltiples o con contenido fuera de dominio.
- El contexto recomendado es de 4.096 tokens; las grabaciones largas deben segmentarse manualmente en partes de ~15 minutos (tags) o ~12 minutos (puntos clave), lo que añade complejidad al pipeline.
- El rendimiento multilingüe es inferior al del inglés (Tag F1 de 0,42 frente a 0,504 en grabaciones cortas en inglés), por lo que en español, francés, japonés y coreano la calidad es menor.
- Licencia apache-2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B y citar adecuadamente.
- El autor advierte que la versión de teléfono (LiteRT int8) tiene una calidad ligeramente inferior (Tag F1 de 0,490 frente a 0,504 en bf16).
- No se dispone de información sobre sesgos específicos, datos de entrenamiento demográficos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary
- Versión LiteRT-LM int8 para teléfono: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/voice-recording-transcripts-tags-summaries
