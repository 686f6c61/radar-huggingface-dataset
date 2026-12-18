# 65537k/umt5-xxl-encoder-bf16

## Resumen

`65537k/umt5-xxl-encoder-bf16` es un espejo (mirror) del encoder de texto UMT5-XXL en precisión bfloat16, publicado en formato safetensors para su uso directo con la librería `transformers`. Se trata de una conversión encoder-only derivada de `google/umt5-xxl` (Apache-2.0), repaquetada byte a byte desde `ai-toolkit/umt5_xxl_encoder` sin modificar ningún valor de peso. El modelo está pensado como componente de codificación de texto dentro de pipelines de generación de vídeo del estilo Wan/b16.

Con 5.680.910.336 parámetros en pesos completos y un repositorio de 11,4 GB, el modelo expone la arquitectura UMT5 en su variante solo-encoder mediante la clase `UMT5EncoderModel`. La particularidad de este repositorio frente al layout de origen es que mantiene los ficheros del encoder y del tokenizador en la raíz, de modo que ambos se cargan directamente desde el mismo `model_id` con `AutoTokenizer` y `UMT5EncoderModel`.

Su relevancia es práctica: facilita la carga en `transformers` de un encoder UMT5-XXL en BF16 sin necesidad de conversiones manuales ni de lidiar con pesos duplicados (el embedding atado se omite porque `transformers` enlaza `encoder.embed_tokens.weight` con `shared.weight`). Es un artefacto de infraestructura más que un modelo generativo: no produce texto, sino representaciones (embeddings) de la entrada textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UMT5 (encoder-only, transformer) |
| Parametros totales | 5.680.910.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (bfloat16); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards + index), bf16 |

## Arquitectura y entrenamiento

El modelo es la parte encoder de UMT5-XXL, un transformer de tipo T5 con atención y embeddings multilingües (UMT5), en su variante de 5,68 mil millones de parámetros. Este repositorio no entrena ni afina nada: repaqueta los pesos del encoder de `google/umt5-xxl` tal como fueron convertidos por `ai-toolkit/umt5_xxl_encoder` (revisión `0dc787b18485f27e1eb5a678127868becc2401ef`), sin modificar valores de peso.

La innovación técnica del empaquetado es de ingeniería de carga: se usa el layout `UMT5EncoderModel`, se omite la copia duplicada del embedding atado (porque `transformers` ata `encoder.embed_tokens.weight` a `shared.weight`) y se colocan encoder y tokenizador en la raíz del repositorio. El tokenizador deriva de `google/umt5-xxl` y se reserializa para el layout de tokenizador rápido usado por b16-world; `spiece.model` y `special_tokens_map.json` coinciden byte a byte con el upstream. Los ficheros de pesos repaquetados se verificaron cruzados contra la conversión en formato Wan `models_t5_umt5-xxl-enc-bf16.pth`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Extracción de características (`feature-extraction`): genera representaciones vectoriales de texto para pipelines downstream.
- Codificación de prompts de texto para pipelines de generación de vídeo (estilo Wan/b16).
- Carga directa en `transformers` con `AutoTokenizer` y `UMT5EncoderModel` desde un único `model_id`.
- Compatibilidad con `endpoints_compatible` según los metadatos del Hub.
- Ejecución en BF16 nativo para reducir huella de memoria frente a FP32.
- No es un modelo generativo: no produce texto, código, matemáticas ni visión.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no aplica a un encoder-only).
- Capacidades multilingües: la arquitectura UMT5 es multilingüe, pero la model card no documenta la lista concreta de idiomas.

## Casos de uso

- Codificación de prompts en pipelines de vídeo: el modelo convierte la descripción textual en embeddings que alimentan el módulo de cross-attention de un generador de vídeo tipo Wan/b16, sustituyendo conversiones manuales de pesos `.pth`.
- Integración en `transformers` sin glue code: al estar encoder y tokenizador en la raíz, un equipo puede cargar `AutoTokenizer` y `UMT5EncoderModel` con el mismo `model_id` y evitar scripts de conversión propios.
- Búsqueda semántica y recuperación: usar los embeddings del encoder para indexar documentos y consultas en un sistema de retrieval, aprovechando la ventana de atención del transformer UMT5.
- Clustering y deduplicación de textos: agrupar documentos por similitud vectorial en pipelines de curación de datos.
- Clasificación con cabezas ligeras: congelar el encoder y entrenar un clasificador lineal o MLP sobre sus representaciones para tareas de etiquetado.
- Reproducción de resultados de b16-world: los pesos se verificaron contra la conversión `models_t5_umt5-xxl-enc-bf16.pth`, por lo que sirve para validar reproducibilidad en ese ecosistema.
- Servido como endpoint de embeddings: gracias a `endpoints_compatible` y al pipeline `feature-extraction`, puede desplegarse para servir representaciones a aplicaciones cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 11,4 GB solo para pesos (5,68 mil millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; se recomienda reservar 16 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para producción; en consumer, RTX 4090 (24 GB) permite cargar el modelo completo en BF16 con margen.
- Cabe en GPU consumer de 24 GB (RTX 3090/4090); en tarjetas de 16 GB el margen es ajustado y puede requerir cuantización adicional no documentada en este repositorio.
- Opciones de despliegue: `transformers` (vía `UMT5EncoderModel`), servidor de inferencia compatible con el pipeline `feature-extraction`; no se documentan recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `65537k/umt5-xxl-encoder-bf16` | 5.680.910.336 | no disponible | Apache-2.0 | Hugging Face (38 descargas) | Mirror encoder-only BF16 en safetensors, layout raíz |
| `ai-toolkit/umt5_xxl_encoder` | no disponible | no disponible | Apache-2.0 | Hugging Face | Origen de la conversión encoder-only |
| `google/umt5-xxl` | no disponible | no disponible | Apache-2.0 | Hugging Face | Checkpoint upstream completo (encoder+decoder) |

## Limitaciones y advertencias

- Es un modelo encoder-only: no genera texto ni soporta tareas generativas; usarlo para ello es un error de diseño.
- No se documentan sesgos conocidos, pero al derivar de UMT5 hereda los sesgos del checkpoint upstream de Google.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero los embeddings pueden reflejar sesgos del corpus de entrenamiento original.
- La lista de idiomas soportados no está documentada en la model card.
- La longitud de contexto no está documentada en la model card.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la model card de Google y el repositorio de conversión para la trazabilidad completa.
- Artefacto de bajo uso (38 descargas, 0 likes): no hay evidencia comunitaria de validación en producción.
- Los pesos están en BF16; cargar en FP32 duplica la huella de memoria sin ganancia documentada.

## Enlaces

- Hugging Face: https://huggingface.co/65537k/umt5-xxl-encoder-bf16
- Origen de la conversión: https://huggingface.co/ai-toolkit/umt5_xxl_encoder
- Checkpoint upstream: https://huggingface.co/google/umt5-xxl
