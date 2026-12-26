# DarkOcean7/Spiced-Musings-30B-EXL3-4.0bpw

## Resumen

Spiced-Musings-30B-EXL3-4.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo Cyclone-Labs/Spiced-Musings-30B, un ajuste fino de Muse Glimmer 1.5 orientado a roleplay y escritura creativa. La publicación corre a cargo de DarkOcean7, que aplica 4,0 bits por peso (4,768 BPW efectivos) con el cuantizador ExLlamaV3 1.7.4, reduciendo el modelo a 16,53 GiB en 29,78B parámetros almacenados.

El modelo base, según su model card, deriva de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y fue ajustado mediante QLoRA de 4 bits en Unsloth Studio, con adaptadores en las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva capacidad multimodal de visión pese a la cuantización (los pesos de visión se almacenan en 6 bits y los embeddings en BF16).

Es relevante para desarrolladores que quieran desplegar un modelo de 30B con capacidades multimodales y conversacionales en GPU con VRAM limitada: la cuantización EXL3 4,0 BPW permite cargar un modelo de ~30B con 17,8 GB de repo en GPUs de 24 GB, algo imposible en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text, familia Muse Glimmer) |
| Parametros totales | 29,78B almacenados en la cuantizacion; metadatos del Hub indican 8.873.597.312 parametros de pesos completos |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4,0 BPW (4,768 BPW efectivos); LM head en 6 bits; pesos de vision en 6 bits; embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 16,53 GiB en archivos de pesos) |

## Arquitectura y entrenamiento

El modelo base Spiced-Musings-30B es un ajuste fino de Muse Glimmer 1.5 (30B) orientado a roleplay y escritura creativa. Según la model card, el ajuste se realizó en Unsloth Studio con QLoRA de 4 bits, apuntando únicamente a tres proyecciones MLP: `gate_proj`, `up_proj` y `down_proj`. El linaje documentado es Cyclone-Labs/Spiced-Musings-30B, cuyo padre es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored.

La versión publicada aquí es una cuantización posterior con ExLlamaV3 1.7.4 a 4,0 BPW de decodificador, con eficiencia efectiva de 4,768 BPW. Se conservan los pesos de visión en 6 bits y los embeddings en BF16 para mantener la calidad multimodal. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO o técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Roleplay con personajes, diálogo expresivo y escenarios maduros (objetivo declarado del ajuste).
- Escritura creativa: prosa descriptiva, narrativa íntima y ficción atmosférica.
- Ficción interactiva: storytelling colaborativo y tramas ramificadas.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado; pesos de visión presentes).
- Capacidad conversacional en formato chat.
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento.

## Casos de uso

- Roleplay de personajes con memoria de conversación: el modelo está ajustado específicamente para diálogo en personaje con detalles vívidos y lenguaje coloquial; el pipeline conversacional permite mantener sesiones multi-turno.
- Escritura de ficción asistida: útil para autores que necesitan borradores de prosa atmosférica o descripciones detalladas, dado el entrenamiento del ajuste en narrativa descriptiva.
- Ficción interactiva y juegos de texto: el modelo puede generar ramificaciones narrativas y respuestas a acciones del jugador, adecuado por su entrenamiento en storytelling colaborativo.
- Generación de diálogos para guiones o novelas: el ajuste prioriza voz de personaje y menos eufemismos, lo que encaja en proyectos de guion con personajes con registro propio.
- Asistente multimodal para análisis de imagen y texto: el pipeline image-text-to-text permitido por los pesos de visión en 6 bits posibilita tareas que combinen descripción de imágenes con generación creativa.
- Despliegue en GPU de 24 GB: la cuantización EXL3 4,0 BPW (16,53 GiB de pesos) permite servir un modelo de ~30B en tarjetas como RTX 4090 o L4, use case realista para prototipado en local o en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17-19 GB solo para pesos (16,53 GiB de pesos + activaciones y overhead de contexto); con contexto largo se recomienda añadir varios GB adicionales de KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB), A6000 (48 GB), A100/H100 (80 GB) para mayor contexto o concurrencia.
- Cabe en GPU consumer: sí, en GPUs de 24 GB con margen limitado; ajustando la longitud de contexto.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3), TabbyAPI o text-generation-webui con backend ExLlamaV3. No es compatible directamente con llama.cpp ni Ollama al no ser GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| DarkOcean7/Spiced-Musings-30B-EXL3-4.0bpw | 29,78B almacenados | no disponible | EXL3 4,0 BPW | Apache 2.0 | safetensors (EXL3) |
| Cyclone-Labs/Spiced-Musings-30B (original) | ~30B | no disponible | BF16/FP16 | Apache 2.0 | safetensors |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~30B | no disponible | BF16/FP16 | no disponible | safetensors |
| Otros EXL3 4,0 BPW de modelos 30B vision-language | 30B | no disponible | EXL3 4,0 BPW | varia | safetensors (EXL3) |

Comparativa limitada: no se dispone de datos de rendimiento ni de modelos alternativos evaluados en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a contenido maduro y roleplay sin restricciones (base "Uncensored"); puede generar contenido sensible o inapropiado para producción general.
- Riesgo de alucinación característico de modelos de 30B en tareas factuales; no se reportan evaluaciones de veracidad.
- Los idiomas soportados no están documentados; no se garantiza un buen rendimiento fuera del inglés probable.
- La cuantización a 4,0 BPW introduce degradación respecto al original en BF16, especialmente en razonamiento y tareas de precisión.
- Licencia Apache 2.0 declarada, pero las condiciones de uso del modelo base y del linaje "Uncensored" deben verificarse antes de producción comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni validación externa.
- No se especifica longitud de contexto soportada; el despliegue con contextos largos puede verse afectado por la cuantización.
- Compatibilidad limitada a backend ExLlamaV3; no funciona con el ecosistema llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/DarkOcean7/Spiced-Musings-30B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Modelo base (linaje principal según model card): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Artwork/modelo de referencia: https://huggingface.co/Cyclone-Labs/Trained-Muse-Glimmer-30B
- Unsloth Studio (framework de entrenamiento según model card): https://unsloth.ai/docs/new/studio
