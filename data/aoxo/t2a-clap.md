# aoxo/t2a-clap

## Resumen

`aoxo/t2a-clap` es un modelo de extracción de características y clasificación de audio publicado por el usuario `aoxo` en Hugging Face, obtenido mediante fine-tuning del modelo base `laion/clap-htsat-unfused` de LAION. Se distribuye en formato `safetensors` para la librería `transformers` y está etiquetado con los pipelines `feature-extraction` y `audio-classification`, además de las etiquetas temáticas `asmr` y `webasmr`, lo que sugiere una especialización en audio de tipo ASMR.

El modelo cuenta con 153.543.196 parámetros almacenados en pesos completos según los metadatos del Hub y un repositorio de 7,4 GB. Su propósito es generar representaciones vectoriales (embeddings) de audio y clasificar clips, una tarea habitual en sistemas de búsqueda por similitud, moderación de contenido y detección de eventos sonoros.

Su relevancia es limitada pero concreta: se trata de un checkpoint derivado de CLAP, una arquitectura contrastiva audio-texto que permite alinear el espacio de embeddings de audio con el de texto, algo útil para búsqueda semántica multimodal. Es importante señalar que el acceso está restringido (gated) en Hugging Face, la licencia no está declarada y no hay información de idiomas ni de datos de entrenamiento publicada en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (audio-texto contrastivo) sobre backbone HTSAT, fine-tune de `laion/clap-htsat-unfused` |
| Parametros totales | 153.543.196 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; depende de la duración del clip y de la configuración de la feature extractor) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a CLAP (Contrastive Language-Audio Pretraining), un modelo bimodal que proyecta audio y texto a un espacio común mediante aprendizaje contrastivo. El backbone de audio del checkpoint base `laion/clap-htsat-unfused` es HTSAT (Hierarchical Token-Semantic Audio Transformer), un transformer jerárquico pensado para espectrogramas de audio, y el checkpoint base es la variante "unfused" de LAION, es decir, sin fusión de las ramas de audio y texto en una única torre. El fine-tuning publicado por `aoxo` conserva el total de 153.543.196 parámetros del modelo base según los metadatos del Hub.

No se dispone de información sobre el dataset de fine-tuning, el número de tokens o clips de audio utilizados, la composición del corpus, ni si se emplearon técnicas de optimización adicional como DPO o RLHF. Los tags `asmr` y `webasmr` apuntan a un ajuste orientado a detectar o representar audio ASMR y contenido de audio web, pero no hay documentación técnica que detalle la estrategia ni las métricas de entrenamiento. Tampoco se publica información sobre innovaciones técnicas específicas del checkpoint.

## Capacidades

- Extracción de embeddings de audio (pipeline `feature-extraction`), útiles para búsqueda por similitud, clustering y deduplicación de clips.
- Clasificación de audio (pipeline `audio-classification`), orientada probablemente a categorías relacionadas con ASMR y audio web.
- Representación contrastiva audio-texto heredada de CLAP, que permite alinear embeddings de audio con embeddings de texto del componente textual del modelo base.
- Capacidad multilingüe en la rama textual: no disponible (no se especifica).
- Tool calling / function calling: no disponible; el modelo no está orientado a agentes.
- Modo de razonamiento extendido (etiquetas think): no disponible; el modelo no es de tipo generativo con razonamiento.
- Soporte de visión, vídeo o audio en streaming: no disponible.

## Casos de uso

- Búsqueda semántica de audio: indexar los embeddings generados para una biblioteca de clips y recuperar sonidos similares mediante similitud coseno. La ventana de audio y la dimensionalidad dependen de la configuración de la feature extractor, no publicada.
- Moderación y filtrado de contenido ASMR: clasificar clips subidos por usuarios para identificar material con las características propias de ASMR antes de su publicación, aprovechando las etiquetas temáticas del checkpoint.
- Deduplicación de catálogos de efectos sonoros: generar embeddings de cada archivo y agrupar los que superen un umbral de similitud, reduciendo el almacenamiento y evitando duplicados en plataformas de audio.
- Sistemas de recomendación sonora: usar el vector de audio como entrada a un ranker para sugerir clips a partir de la última escucha del usuario.
- Anotación automática de bibliotecas musicales o de efectos: la cabeza de clasificación permite etiquetar automáticamente audios de un corpus propio antes de un proceso editorial.
- Alineación audio-texto para búsqueda por consulta escrita: utilizar el componente textual del modelo base CLAP para recuperar clips a partir de descripciones en lenguaje natural, siempre que se conserve la cabecera de proyección común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: con 153,5 millones de parámetros en fp32 se necesitan aproximadamente 0,61 GB solo para pesos, más activaciones y buffers del procesador de audio; con fp16/bf16 se reduce a unos 0,31 GB de pesos. Sin cuantizaciones oficiales, la estimación más conservadora ronda 1-2 GB de VRAM para lotes pequeños.
- GPU recomendadas: al ser un modelo pequeño, funciona en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y también en GPU de centro de datos (A10, L4, A100, H100); para cargas por lotes y alto throughput es preferible una GPU con al menos 16 GB para procesar varios segmentos en paralelo.
- Cabe en consumer GPU: sí, en GPUs con 4 GB o más, teniendo en cuenta el margen para activaciones y el tamaño de los espectrogramas.
- Opciones de despliegue: `transformers` (librería declarada en el Hub) con `pipeline("audio-classification")` o `pipeline("feature-extraction")`, e integración mediante servidores compatibles con la API de inferencia (`endpoints_compatible`). No hay soporte publicado de GGUF ni de llama.cpp.
- Latencia y throughput: no disponible (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aoxo/t2a-clap` | 153.543.196 | no disponible | extraccion y clasificacion de audio | no disponible | gated en Hugging Face |
| `laion/clap-htsat-unfused` (base) | 153.543.196 | depende de la configuracion de la feature extractor | audio-texto contrastivo | no disponible en la informacion proporcionada | publico en Hugging Face |
| `laion/larger_clap_general` (variante CLAP de mayor tamano de la familia LAION) | no disponible | no disponible | audio-texto contrastivo | no disponible | requirio busqueda adicional |

La comparativa fiable se limita al modelo base: `aoxo/t2a-clap` es un fine-tune del mismo tamano que `laion/clap-htsat-unfused`, por lo que el coste de inferencia es equiparable y la diferencia esperada está en la especialización a audio ASMR y web. Para una comparación con alternativas de la misma categoría (CLAP, AST, wav2vec2) haría falta verificar sus fichas respectivas, ya que no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: sin una licencia explícita no se puede asumir permiso de uso comercial ni redistribución; conviene contactar con el autor o escalar al modelo base `laion/clap-htsat-unfused` cuya licencia sí esté documentada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatización de pipelines de CI/CD sin credenciales aprobadas.
- Modelo muy poco difundido (18 descargas, 0 likes en el Hub): no hay validación comunitaria ni informes independientes de calidad; debe tratarse como experimental hasta aplicar pruebas propias.
- Sin información de datos de entrenamiento: existe riesgo de sesgos de dominio (por ejemplo, sobre representación de contenido ASMR concreto) y de sobreajuste al corpus de ajuste, no cuantificado.
- Alucinación en la rama textual de CLAP: si se usa para tareas de recuperación audio-texto, el componente textual puede devolver descripciones poco fieles en audios fuera de distribución.
- Cobertura lingüística desconocida: no se publican idiomas soportados, por lo que la búsqueda por texto en castellano no está garantizada.
- Ambigüedad de task: los tags de pipeline mezclan `feature-extraction` y `audio-classification`; hay que comprobar en el `config.json` qué cabecera está realmente presente antes de asumir clasificación con etiquetas cerradas.
- No se publican cuantizaciones, benchmarks, requisitos de hardware ni límites de duración del audio procesado; cualquier despliegue en producción requerirá medir latencia y precisión en el dominio objetivo.

## Enlaces

- [aoxo/t2a-clap en Hugging Face](https://huggingface.co/aoxo/t2a-clap)
- [Modelo base: laion/clap-htsat-unfused](https://huggingface.co/laion/clap-htsat-unfused)
- Perfil del autor en Hugging Face: https://huggingface.co/aoxo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
