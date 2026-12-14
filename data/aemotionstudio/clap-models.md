# AEmotionStudio/clap-models

## Resumen

LAION-CLAP (Contrastive Language-Audio Pretraining) es un modelo de embedding conjunto audio-texto desarrollado originalmente por LAION-AI. Este repositorio, `AEmotionStudio/clap-models`, es un espejo (mirror) que redistribuye los pesos del modelo en formato `.safetensors` en lugar del `.pt` original, eliminando la dependencia de pickle y reduciendo el tamano del repositorio aproximadamente un factor de 3. El modelo permite mapear audio y texto a un mismo espacio vectorial, habilitando tareas de recuperacion cruzada como busqueda de audio por descripcion textual, similitud entre clips y etiquetado automatico.

El repositorio incluye dos variantes: una general entrenada sobre 630k clips y AudioSet con backbone HTSAT-tiny, y una especializada en musica afinada sobre corpus musicales con backbone HTSAT-base, que alcanza un 90,14 % en ESC-50. Ambas se cargan mediante la libreria `laion_clap` y se usan para generar embeddings de audio y texto que luego se comparan por similitud coseno.

Es relevante ahora porque el formato `.safetensors` evita los problemas de seguridad y compatibilidad de los checkpoints pickle con PyTorch 2.6+ (`weights_only=True`), y porque el modelo sigue siendo una referencia practica para pipelines de busqueda audio-texto en produccion, especialmente en herramientas de edicion y catalogacion de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio HTSAT (Hierarchical Token-Semantic Audio Transformer) + encoder de texto, entrenamiento contrastivo audio-texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors de precision original) |
| Idiomas soportados | no disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (dos ficheros: `630k-audioset-best.safetensors` y `music_audioset_epoch_15_esc_90.14.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma CLAP: dos encoders independientes (audio y texto) entrenados con un objetivo contrastivo tipo CLIP para alinear representaciones de audio y descripciones textuales en un espacio comun. El encoder de audio se basa en HTSAT, un transformer jerarquico con tokenizacion semantica; el encoder de texto es un transformer estandar (detalles exactos no disponibles en la informacion proporcionada). La variante `general` usa HTSAT-tiny y se entrena sobre 630k clips mas AudioSet; la variante `music` usa HTSAT-base y se afina sobre corpus musicales, alcanzando 90,14 % en ESC-50.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF/DPO (no procede en un modelo contrastivo de embeddings). La innovacion principal de este mirror es el empaquetado en safetensors, que elimina metadatos de entrenamiento y reduce el peso del repositorio a 7,4 GB.

## Capacidades

- Generacion de embeddings de audio a partir de arrays de audio (via `get_audio_embedding_from_data`).
- Generacion de embeddings de texto para descripciones y etiquetas.
- Recuperacion audio-texto (text search): dado un texto, devolver los clips mas similares.
- Recuperacion audio-audio (similar clips): dado un clip, encontrar los mas parecidos en el corpus.
- Etiquetado automatico de audio (auto-tag) por similitud con etiquetas textuales.
- Especializacion musical en la variante `music` (mejor rendimiento en corpus musicales).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda de audio por descripcion textual: indexar un corpus de clips con embeddings de audio y consultar con texto libre ("guitarra acustica suave") para recuperar los top-K mas similares por similitud coseno.
- Deteccion de duplicados y clips similares: calcular embeddings de todo el catalogo y agrupar por cercania para identificar variaciones o reutilizaciones del mismo material.
- Etiquetado automatico de bibliotecas de sonido: proyectar cada clip contra un vocabulario de etiquetas textuales y asignar las de mayor similitud, reduciendo el trabajo manual de catalogacion.
- Organizacion de corpus musicales: usar la variante `music` (90,14 % en ESC-50) para clasificar generos, instrumentos o ambientes en archivos de musica.
- Enriquecimiento de paneles de edicion (por ejemplo, el panel CLAP de Tessera): integrar busqueda por texto y clips similares directamente en la interfaz de edicion de audio.
- Filtrado de contenido en pipelines de moderacion: comparar embeddings de audio entrante contra un conjunto de referencias textuales o de audio para detectar categorias no deseadas.
- Construccion de mapas de corpus (corpus map): usar los embeddings como coordenadas para visualizar y navegar una coleccion de audio por proximidad semantica.

## Benchmarks y rendimiento

| Benchmark | Variante `music` | Variante `general` |
|---|---|---|
| ESC-50 (accuracy) | 90,14 % | no disponible |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K no aplican a este tipo de modelo; no hay datos de recuperacion audio-texto como AudioCaps o Clotho).

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 7,4 GB, por lo que la inferencia de una sola variante requiere varios GB de VRAM en precision original.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU consumer con 8-16 GB (RTX 3060/4070/4090) deberia ser suficiente para inferencia de una variante.
- Cabe en GPU consumer: probablemente si, para una unica variante; no confirmado.
- Opciones de despliegue: libreria `laion_clap` con carga via `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAION-CLAP (este mirror) | no disponible | no disponible | 90,14 % ESC-50 (variante music) | CC0-1.0 | Hugging Face (safetensors) |
| LAION-CLAP upstream (`lukewys/laion_clap`) | no disponible | no disponible | mismo modelo base | CC0-1.0 | Hugging Face (`.pt`) |
| Otros modelos audio-texto (p. ej. CLAP de Microsoft, AudioCLIP) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, codigo ni razonamiento.
- La variante `music` presenta una regresion marginal en voz y efectos de sonido frente a la variante `general`.
- El API legacy `load_ckpt(ckpt=...)` no funciona con estos ficheros safetensors; es necesario cargar con `safetensors.torch.load_file` y `load_state_dict(..., strict=False)`.
- No se documentan sesgos, riesgos de alucinacion (no aplica) ni limitaciones de idioma en la informacion disponible.
- Licencia CC0-1.0 permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo upstream y de los datos de entrenamiento.
- Repositorio con 0 descargas y 0 likes: es un mirror de terceros, no el repositorio oficial; conviene contrastar con el upstream antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/clap-models
- Modelo upstream: https://huggingface.co/lukewys/laion_clap
- Repositorio GitHub de LAION-CLAP: https://github.com/LAION-AI/CLAP
