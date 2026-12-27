# khuongxuandinh/clsp-baseline-best

## Resumen
`clsp-baseline-best` es un checkpoint de la etapa 2 (epoch 45) de un sistema de embeddings audio–texto denominado CLSP TwoStage FineMultiPositive, publicado por el usuario de Hugging Face `khuongxuandinh`. El modelo combina los pesos de SPEAR XLarge v1 como backbone de audio y RoBERTa base como backbone de texto, y devuelve embeddings alineados junto con una escala para calcular la similitud coseno entre una entrada de audio y una descripción de texto.

La tarea que resuelve es la de feature-extraction multimodal: dado un audio (que se remuestrea a 16 kHz y se mezcla a mono) y una o varias frases, produce vectores que permiten puntuar pares audio–texto, lo que encaja en tareas de recuperación cross-modal, clasificación zero-shot o verificación de etiquetas auditivas.

Su relevancia es limitada salvo para la reproducción del experimento del autor: el repositorio tiene 0 descargas y 0 likes en el Hub, no declara licencia ni idiomas, y requiere `trust_remote_code=True` con código personalizado, además de un token con permiso de lectura de un repositorio que la model card describe como privado. Los metadatos del Hub indican 724.244.388 parámetros totales y un tamaño de repositorio de 2,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders duales audio–texto: SPEAR XLarge v1 para audio y RoBERTa base para texto, con capa de proyección a espacio de embeddings común calculada por similitud con escala |
| Parametros totales | 724.244.388 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la documentación del repo |
| Tipos de cuantizacion | no disponible; el repositorio publica safetensors sin variantes GGUF ni cuantizadas |
| Idiomas soportados | no disponibles (encoder de texto basado en RoBERTa base, orientado a inglés; el audio es independiente de idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Librerías | transformers, custom_code (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo sigue un esquema two-stage con dos backbones independientes: SPEAR XLarge v1 (`marcoyang/spear-xlarge-speech-audio`) para la rama de audio y RoBERTa base (`FacebookAI/roberta-base`) para la rama de texto. Cada rama produce un embedding en un espacio común y la salida incluye un factor `scale` que multiplica el producto escalar de los embeddings, de modo que la puntuación final se interpreta como una similitud calibrada entre audio y texto. La rama de audio es la que impone el grueso de los 724 M de parámetros.

Según la model card, este artefacto corresponde al checkpoint `latest` de la etapa 2 (`stage2`), en la epoch 45, de una ejecución denominada `val_total` y con una variante de fine-tuning "FineMultiPositive". El entrenamiento se articula en dos etapas y usa pérdidas multi-positivo sobre pares audio–texto, pero no se publican el número de tokens, la composición del dataset, ni si se aplicaron RLHF o DPO. Los metadatos específicos del checkpoint se almacenan en el fichero `clsp_export.json`, que no se detalla en el README.

## Capacidades
- Generación de embeddings de audio con SPEAR XLarge v1 y de texto con RoBERTa base.
- Cálculo de similitud audio–texto con factor de escala personalizado (`scale * audio_emb @ text_emb.T`).
- Carga y preprocesado de audio integrados en el propio modelo: `load_audio` mezcla canales a mono y remuestrea a 16 kHz.
- Soporta múltiples frases de texto por consulta y lotes de audio con longitudes (`audio_lens`).
- Recuperación y clasificación zero-shot sobre etiquetas de texto.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni modo "thinking".
- Requiere `transformers==4.57.3`, `safetensors`, `soundfile` y versiones emparejadas de `torch`/`torchaudio`.

## Casos de uso
- Clasificación zero-shot de eventos sonoros: se pasan como texto las etiquetas candidatas (por ejemplo, "A person is speaking." o "There is background noise.") y se puntúan contra el audio con la similitud escalada, eligiendo la etiqueta de mayor puntuación sin entrenar un clasificador.
- Búsqueda y recuperación de audio por descripción textual: indexar los embeddings de audio de un archivo sonoro y consultar con frases para localizar fragmentos relevantes.
- Verificación de contenido audiovisual: comprobar si un clip coincide con una transcripción o descripción de referencia mediante el producto escalar de embeddings.
- Detección de ruido y calidad de grabación: comparar el audio con etiquetas del tipo "background noise" frente a "clean speech" para filtrado automático en pipelines de datos.
- Construcción de datasets etiquetados por similitud: usar las puntuaciones como filtro débil para preetiquetar clips de audio en un corpus mayor.
- Prototipado de interfaces de búsqueda multimodal: la API devuelve `audio_emb`, `text_emb` y `scale` en una sola llamada, lo que simplifica la integración en demos de búsqueda por texto sobre audio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente la métrica de validación interna de la ejecución (`val_total`) y la epoch 45, sin numéricos ni datasets de referencia (AudioCaps, Clotho, MMLU, etc.).

## Requisitos de hardware
- Peso aproximado en memoria en precisión nativa (fp32): unos 2,9 GB de pesos en safetensors, con picos adicionales por activaciones y el procesado de audio.
- VRAM estimada: alrededor de 3–4 GB para inferencia con batching de tamaño 1 en fp32; menos de 2 GB si se aplica media precisión (bf16/fp16), no obstante no se publican configuraciones validadas.
- Cabe en GPUs de consumo: tarjetas con 4 GB o más, como RTX 3050, RTX 3060, RTX 4060 o superiores; también en Apple Silicon mediante dispositivos MPS.
- GPU de datacenter: A100, H100, L40S o V100 son sobradamente suficientes para este tamaño.
- Despliegue: el modelo usa `custom_code` y carga mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`. No hay soporte documentado de vLLM, TGI ni cuantizaciones GGUF para llama.cpp u Ollama; el uso esperado es inferencia directa en PyTorch.
- Latencia y throughput: no disponibles; dependen del decodificador de audio y del remuestreo a 16 kHz.
- Requiere `HF_TOKEN` con permisos de lectura de un repositorio que la model card describe como privado.

## Comparativa con modelos similares

| Modelo | Backbones | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clsp-baseline-best | SPEAR XLarge + RoBERTa base | 724 M | no disponible | no disponible | Hub, repo con 0 descargas |
| CLAP (LAION) | Encoders audio y texto propios | ~193 M (variante base) | no disponible | código Apache 2.0 en el proyecto upstream | Hub, amplio uso |
| OpenAI CLIP con audio (experimental) | No aplica (solo imagen) | ~150 M | 77 tokens de texto | MIT (código) | Hub |
| Wav2Vec2 + capa de clasificación | Wav2Vec2 base | ~95 M | 30 s de audio | Apache 2.0 (Wav2Vec2) | Hub |

La comparativa directa con CLAP es la más pertinente: ambos alinean audio y texto en un espacio común, pero CLAP está ampliamente integrado y documentado, mientras que `clsp-baseline-best` depende de código propio y de una licencia sin declarar.

## Limitaciones y advertencias
- Licencia no disponible: no hay autorización explícita para uso comercial ni para redistribución, lo que bloquea su integración en productos.
- Repositorio con código personalizado: obliga a `trust_remote_code=True`, con el riesgo de ejecución de código arbitrario que conlleva.
- Requiere un `HF_TOKEN` con acceso al repositorio privado, lo que impide su uso en entornos sin credenciales.
- No hay benchmarks públicos ni métricas reproducibles, solo la referencia interna a `val_total` en la epoch 45.
- Idiomas de texto no declarados; con RoBERTa base, el rendimiento fuera del inglés no está garantizado.
- Los parámetros de contexto y de duración de audio no están documentados, por lo que no puede certificarse el comportamiento en audios largos.
- Riesgo de falsos positivos en clasificación zero-shot por sesgo del conjunto de entrenamiento, que no se especifica.
- Al tratarse de un artefacto de investigación con 0 descargas, no hay evidencia de validación por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/khuongxuandinh/clsp-baseline-best
- Backbone de audio SPEAR XLarge v1: https://huggingface.co/marcoyang/spear-xlarge-speech-audio
- Backbone de texto RoBERTa base: https://huggingface.co/FacebookAI/roberta-base
