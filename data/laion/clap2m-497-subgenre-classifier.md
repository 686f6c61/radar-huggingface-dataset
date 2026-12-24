# laion/clap2m-497-subgenre-classifier

## Resumen

`laion/clap2m-497-subgenre-classifier` es un clasificador de subgeneros musicales de 497 clases desarrollado por LAION sobre el codificador de audio CLAP2-M (`laion/clap2-medium-audioxl-s1B`). El repositorio publica dos variantes: una MLP congelada de 1,44 M de parametros (2,8 MB en bf16) que opera sobre embeddings CLAP2-M congelados de 640 dimensiones, y una variante con LoRA de rango 64 sobre los 12 bloques de atencion del ViT de CLAP2-M mas la MLP (4,39 M de parametros, 8,4 MB en bf16). El modelo recibe audio a traves de un espectrograma NaFlexMel a 32 kHz y devuelve probabilidades y logits sobre 497 subgeneros musicales.

El problema que resuelve es el etiquetado fino de subgenero, una tarea donde los taxonomizadores multiclase clasicos se quedan en categorias gruesas y las APIs genericas de reconocimiento de genero no distinguen subgeneros como death metal frente a metal sinfonico, o drum and bass frente a jungle. El modelo abarca Metal, Electronico, Hip-Hop, Rock, Jazz, Clasica, Folk, Pop, World y bandas sonoras. Es relevante dentro de la suite de comprension musical de LAION: comparte el mismo backbone con modelos de estetica condicionada por subgenero, emocion musical (Arousal/Valence) y estetica destilada de AudioBox, lo que permite reutilizar una sola pasada de CLAP2-M para todas las tareas.

La variante LoRA r=64 alcanza un Top-1 song-level del 46,37% y un Top-5 del 74,45% sobre 497 clases, frente a un azar del 0,20%. El modelo se publica bajo licencia CC-BY-4.0 y se distribuye como pesos PyTorch en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP2-M (ViT de audio + encoder de texto CLIP-like, 12 bloques de atencion ViT) + cabecera MLP `640 -> 1024 -> 512 -> 497` |
| Parametros totales | No disponible para el backbone CLAP2-M completo; cabecera entrenable: 1,44 M (variante congelada) y 4,39 M (variante LoRA r=64 + MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de inferencia configurable, 20 s por defecto con hasta 4 ventanas) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (bf16): `clap2m_subgenre497_cce_frozen_mlp.pt` y `clap2m_subgenre497_cce_lora64_mlp.pt`; backbone cargado via `open_clip` |

## Arquitectura y entrenamiento

El modelo se construye sobre `laion/clap2-medium-audioxl-s1B` (CLAP2-M), un codificador de audio CLIP-like con ViT de 12 bloques que produce embeddings de audio de 640 dimensiones a partir de un espectrograma NaFlexMel de 32 kHz. Sobre esos embeddings se situa una MLP de tres capas lineales `640 -> 1024 -> 512 -> 497`. En la variante congelada, el encoder no se ajusta en absoluto y solo se entrenan 1,44 M de parametros de la cabecera. En la variante LoRA se aplican adaptadores de rango 64 (`alpha=64`) sobre `attn.qkv` y `attn.proj` de los 12 bloques de atencion del ViT, anadiendo 2,95 M de parametros de LoRA, mas la MLP; el total entrenable asciende a 4,39 M.

El entrenamiento uso un dataset interno de musica de 69.803 clips repartidos en 23.282 canciones que cubren las 497 subclases, con una division estricta por cancion: 64.804 clips y 21.615 canciones en entrenamiento frente a 4.999 clips y 1.667 canciones no vistas en validacion. La funcion de perdida es cross-entropy categorica sobre soft-targets con `label_smoothing=0.02`. La evaluacion song-level promedia los logits de varios segmentos de cada cancion no vista, lo que reduce la varianza respecto a la evaluacion por clip y explica la diferencia de metricas entre ambos niveles (por ejemplo, Top-1 del 44,33% song-level frente al 38,59% clip-level en la variante congelada).

## Capacidades

- Clasificacion de audio musical en 497 subgeneros con probabilidades y logits. El azar es del 0,20% en Top-1.
- Etiquetado por ventanas: la inferencia acepta `window_sec` y `max_windows` para procesar canciones largas por segmentos.
- Salida de embeddings de estilo de 497 dimensiones (`probs` o `logits`) utilizables para clustering, recuperacion por similitud y analisis de taxonomias jerarquicas.
- Integracion con el resto de la suite LAION (estetica condicionada por subgenero, emocion musical, estetica de produccion) compartiendo una misma pasada del encoder CLAP2-M congelado.
- Verificacion de pureza de genero y filtrado de datos combinando rango/probabilidad de subgenero con puntuaciones de estetica.
- No es un modelo de texto: no hay generacion, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta soporte de audio en bruto distinto de la carga via `open_clip`/NaFlexMel, ni capacidades de vision, voz o transcripcion.

## Casos de uso

- Etiquetado masivo de catalogos musicales: procesar lotes de pistas con la variante LoRA r=64 (mejor exactitud, 8,4 MB) y asignar los Top-K subgeneros por cancion con `max_windows=4` y `window_sec=20.0` para promediar logits y estabilizar la prediccion.
- Filtrado de calidad y pureza de genero en datasets de entrenamiento: cruzar la probabilidad del subgenero predicho con el modelo hermano `laion/clap2m-497-subgenre-aesthetics` para quedarse solo con pistas cuya autenticidad de genero y calidad estetica dentro del genero superen un umbral.
- Sistemas de recomendacion y similitud de estilo: usar los vectores de 497 dimensiones de `res["probs"]` o `res["logits"]` como representacion de estilo para construir indices vectoriales y recuperar pistas parecidas dentro de un mismo subgenero.
- Monitorizacion de programacion en plataformas de radio o streaming: clasificar en tiempo real flujos de audio con la variante congelada (2,8 MB) y sin sobrecoste de encoder cuando ya se dispone de embeddings CLAP2-M precalculados.
- Analisis de taxonomia musical y estudios de genero: agrupar los logits de 497 clases para detectar subgeneros emergentes, solapamientos entre categorias o sesgos de etiquetado en el corpus interno.
- Desduplicacion y enrutado por genero en pipelines de curacion: enrutar automaticamente cada pista a la lista o al modelo de estilizacion correspondiente usando los Top-1/Top-3 con umbral de confianza, aprovechando que el Top-3 song-level llega al 67,61%.
- Cuantificacion de mezcla de subgeneros: cuando una pista mezcla dos estilos (por ejemplo, metal sinfonico con coros clasicos), la distribucion completa de 497 probabilidades permite ponderar la mezcla en lugar de forzar una sola etiqueta.

## Benchmarks y rendimiento

Resultados de validacion sobre canciones no vistas (song-grouped), con N=4.999 clips y N=1.667 canciones cubriendo las 497 clases. El azar en Top-1 es del 0,20%.

| Variante | Parametros entrenables | Tamano (bf16) | Nivel | CCE Loss | Top-1 | Top-3 | Top-5 | Top-10 | Recall@5 | Macro-R@5 | MRR |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen MLP | 1,44 M | 2,8 MB | Clip (N=4.999) | 3.804 | 38,59% | 59,15% | 67,79% | 76,68% | 46,99% | 20,62% | 0,5155 |
| Frozen MLP | 1,44 M | 2,8 MB | Cancion (N=1.667) | 3.515 | 44,33% | 65,63% | 73,49% | 80,38% | 52,33% | 22,25% | 0,5709 |
| LoRA r=64 + MLP | 4,39 M | 8,4 MB | Clip (N=4.999) | 3.772 | 40,89% | 61,41% | 69,31% | 77,26% | 48,93% | 22,41% | 0,5360 |
| LoRA r=64 + MLP | 4,39 M | 8,4 MB | Cancion (N=1.667) | 3.468 | 46,37% | 67,61% | 74,45% | 80,92% | 53,84% | 23,86% | 0,5891 |

La variante LoRA r=64 mejora en +2,04 puntos porcentuales el Top-1 song-level y en +1,82 el MRR frente a la MLP congelada. No se publican comparaciones con otros sistemas de clasificacion de subgenero (tales como clasificadores basados en MERT, MusicFM o modelos supervisados sobre GTZAN/FMA) en la informacion disponible.

## Requisitos de hardware

- Las cabeceras son minimas (2,8 MB y 8,4 MB en bf16); el coste real lo domina el encoder CLAP2-M, cargado via `open_clip`, cuyos requisitos de VRAM no se especifican en la model card.
- La variante congelada (1,44 M de parametros entrenables) permite reutilizar una unica pasada del encoder para las cuatro tareas de la suite; la variante LoRA r=64 anade adaptadores sobre los 12 bloques ViT, lo que incrementa ligeramente el coste de atencion.
- GPU recomendadas y VRAM estimada: no disponibles en la documentacion publicada. Se trata de un ViT de 12 bloques de audio, por lo que cabe en GPUs de consumo ampliamente disponibles, pero no se aportan cifras medidas.
- Opciones de despliegue: la model card proporciona `inference.py` con la clase `CLAP2MSubgenreClassifier` y los parametros `variant`, `repo_id`, `window_sec` y `max_windows`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros / tamano | Contexto / ventana | Resultado publicado | Licencia |
|---|---|---|---|---|---|
| `laion/clap2m-497-subgenre-classifier` (este) | 497 subgeneros | 1,44 M / 2,8 MB (congelada); 4,39 M / 8,4 MB (LoRA r=64) | Ventana configurable, 20 s por defecto, hasta 4 ventanas | Top-1 song-level 46,37%, Top-5 74,45%, Top-10 80,92% (497 clases) | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-aesthetics` | Estetica condicionada por subgenero | MLP de 497 cabezas (375 MB bf16) + LoRA r=64/128 | Backbone CLAP2-M compartido | Median Val rho = 0,700; ROC-AUC 0,842 | CC-BY-4.0 |
| `laion/clap2m-music-emotion40-arousal-valence` | Emocion musical (40 emociones + arousal/valence) | MLP de 42 cabezas (7,36 MB) | Backbone CLAP2-M compartido | Arousal rho = 0,852; Valence rho = 0,770; median 40 emociones rho = 0,547 | CC-BY-4.0 |
| `laion/clap2m-audiobox-aesthetics-distilled` | Estetica de produccion destilada de AudioBox | MLP de 1,47 MB / 0,80 MB + LoRA 6,71 MB | Backbone CLAP2-M compartido | Mean-4 Val rho = 0,9078 | CC-BY-4.0 |

No se dispone de comparativa frente a clasificadores de genero independientes (basados en MERT, MusicFM, wav2vec2 o modelos de openl3) en la informacion proporcionada. Las tres alternativas listadas son modelos hermanos de la misma suite y no compiten en la misma tarea: la de estetica, emocion y calidad de produccion complementan a la de subgenero, y las cuatro comparten el mismo backbone CLAP2-M de 640 dimensiones.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento es interno (69.803 clips de 23.282 canciones) y no se detalla su composicion por region, decada ni idioma; el rendimiento puede degradarse en estilos subrepresentados o fuera del dominio de la coleccion de entrenamiento.
- Riesgo de alucinacion en el sentido clasico de modelos generativos: no aplica como tal, pero al ser un clasificador de 497 clases siempre devuelve una distribucion de probabilidad, incluso para audio que no es musica o para generos fuera de las 497 categorias; es necesario aplicar umbrales de confianza.
- Rendimiento no trivial: el Top-1 song-level del mejor modelo se queda en el 46,37% sobre 497 clases, pese a que el Top-5 (74,45%) y el Top-10 (80,92%) son sensiblemente mas altos. Para etiquetado de una sola clase conviene usar Top-K con verificación adicional.
- La diferencia entre evaluacion clip-level y song-level es notable (38,59% frente a 44,33% en Top-1 en la variante congelada); el codigo debe agregar logits de varias ventanas de la misma cancion para reproducir las cifras publicadas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, sin el requisito de compartir derivados; hay que incluir el credito a LAION y cumplir las condiciones de la licencia Creative Commons.
- No hay informacion sobre sesgos relacionados con genero, instrumentacion o regionalidades musicales, ni evaluaciones de robustez frente a ruido, remixes o grabaciones de baja calidad.
- El modelo depende de `laion/clap2-medium-audioxl-s1B`, que se carga automaticamente via `open_clip`; su versionado y disponibilidad condicionan el funcionamiento del clasificador.

## Enlaces

- Repositorio principal: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Backbone: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Modelo hermano de estetica por subgenero: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Modelo hermano de emocion musical: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Modelo hermano de estetica destilada: https://huggingface.co/laion/clap2m-audiobox-aesthetics-distilled
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Pagina de LAION en Hugging Face: https://huggingface.co/laion
