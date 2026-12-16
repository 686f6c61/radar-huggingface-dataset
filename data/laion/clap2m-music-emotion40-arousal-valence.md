# laion/clap2m-music-emotion40-arousal-valence

## Resumen

`laion/clap2m-music-emotion40-arousal-valence` es un conjunto de 42 cabezas de regresión afectiva para música, desarrollado por LAION, que se montan sobre el codificador de audio congelado `laion/clap2-medium-audioxl-s1B` (CLAP2-M). El modelo predice 40 emociones musicales de grano fino en escala 0-5 (taxonomía EmoNet-40), además de dos ejes continuos clásicos del modelo circumplejo: arousal (0-5) y valence (-2 a +2).

El problema que resuelve es el fuerte desplazamiento de dominio (*speech-to-music domain shift*) que sufren los modelos de emoción entrenados con voz cuando se aplican a música: colapsan la diversidad emocional y sesgan las puntuaciones Z de arousal y valence entre +2,8 y +3,1 desviaciones estándar. Este modelo se entrena directamente sobre música (14.972 clips estratificados por estilo) y añade estadísticas de calibración Z específicas del dominio musical (N = 69.803 segmentos).

Es relevante porque el paquete completo ocupa solo 7,36 MB en `bf16` (ensemble apilado de 42 cabezas) más 42 checkpoints individuales de 175 KB cada uno, lo que permite indexar catálogos musicales por perfil emocional, construir funciones de recompensa para filtrado de datos y generar embeddings afectivos de 42 dimensiones reutilizando una única pasada del codificador CLAP2-M compartido con el resto de la suite de LAION.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas MLP de regresión (640 -> 128 -> 32 -> 1, 87.489 parámetros cada una) sobre codificador de audio congelado CLAP2-Medium (`laion/clap2-medium-audioxl-s1B`) |
| Parametros totales | 42 cabezas independientes de 87.489 parámetros cada una (aproximadamente 3,67 M en total); el backbone CLAP2-M se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; el codificador usa NaFlexMel a 32 kHz) |
| Tipos de cuantizacion | `bf16` (ensemble apilado de 7,36 MB y checkpoints individuales de 175 KB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (entrada de audio; el modelo no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`): `clap2m_emotion42_stacked_bf16.pt` y `per_head/*.pt`; el backbone se carga vía `open_clip` |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado de extremo a extremo, sino un conjunto de 42 regresores independientes que operan sobre embeddings de audio de 640 dimensiones extraídos por el codificador CLAP2-Medium congelado. Cada cabeza sigue la arquitectura 640 -> 128 -> 32 -> 1 (87.489 parámetros) y se entrena de forma independiente, lo que evita interferencias entre dimensiones afectivas con distribuciones muy distintas.

El entrenamiento se realizó sobre un conjunto de datos musical propio de 14.972 clips equilibrados y estratificados por estilo, con una validación equilibrada del 5 % agrupada por canción para evitar fugas. Cada emoción se entrenó con mini-lotes estratificados 50/50 entre clips con valor cero (emoción ausente) y clips positivos repartidos en cuatro estratos de intensidad, lo que evita la regresión a la media en emociones dispersas. Se incluyen estadísticas de calibración Z del dominio musical calculadas sobre 69.803 segmentos, de modo que `predict_file()` devuelve tanto puntuaciones brutas como Z-scores calibrados para música.

## Capacidades

- Regresión de 40 emociones musicales de grano fino en escala 0-5 (taxonomía EmoNet-40): Anger, Awe, Sadness, Contemplation, Elation, Affection, Amusement, Triumph, Fear, Longing, Contentment, Hope/Enthusiasm, Pride, Gratitude, entre otras.
- Regresión de arousal en escala 0-5 (de calmado/estático a intensamente energético).
- Regresión de valence en escala -2 a +2 (de profundamente negativo/oscuro a luminoso/alegre).
- Generación de embeddings afectivos de 42 dimensiones combinables con los embeddings de estilo de 497 dimensiones de `laion/clap2m-497-subgenre-aesthetics` y las probabilidades de subgénero de `laion/clap2m-497-subgenre-classifier` sobre una misma pasada del codificador CLAP2-M.
- Calibración Z específica de música para comparar y ordenar las 42 dimensiones afectivas.
- Función de recompensa para alineación emocional en pipelines de generación musical.
- No soporta tool calling ni razonamiento multi-paso: es un modelo de regresión de audio, no un modelo generativo de lenguaje.
- No dispone de modo de pensamiento ni capacidades de visión o audio generativo.

## Casos de uso

- Indexación emocional de catálogos musicales: procesar cada pista con `predict_file()` para obtener los 42 valores afectivos y almacenarlos como vectores de 42 dimensiones, permitiendo búsquedas por perfil emocional (por ejemplo, "baladas melancólicas con valence negativa y arousal bajo") sobre catálogos de decenas de miles de canciones.
- Filtrado de datos para entrenamiento de modelos generativos de música: usar las cabezas de arousal, valence y emociones como función de recompensa para verificar que las muestras generadas expresan la emoción solicitada antes de incorporarlas a un dataset de entrenamiento.
- Sistemas de recomendación con control emocional: combinar el embedding afectivo de 42 dimensiones con el de estilo de 497 dimensiones del repositorio hermano para construir recomendaciones que respeten tanto el género como la curva emocional deseada (por ejemplo, transiciones de arousal creciente en listas de entrenamiento).
- Análisis de bandas sonoras y música para cine o videojuegos: medir la trayectoria de arousal y valence a lo largo de una pieza para verificar que la curva emocional acompaña la narrativa o ajustar la selección musical de escenas.
- Investigación en computación afectiva musical: emplear las 42 cabezas como etiquetadores automáticos de referencia para estudios sobre percepción emocional de la música, con Z-scores calibrados que permiten comparar segmentos de distintos estilos.
- Moderación y control de calidad en plataformas de streaming: detectar desajustes entre la emoción declarada en metadatos y la emoción estimada por el modelo (por ejemplo, una pista etiquetada como "alegre" con valence negativa y arousal bajo).
- Construcción de embeddings unificados para búsqueda multimodal de música: al compartir el codificador CLAP2-M con los modelos de subgénero y estética de la suite, una sola pasada del backbone alimenta los tres conjuntos de cabezas y produce un vector combinado de 42 + 497 + 497 dimensiones.

## Benchmarks y rendimiento

Resultados de validación retenida publicados en la model card:

| Dimensión | Escala | Spearman rho | Pearson r | MAE |
|---|---:|---:|---:|---:|
| Arousal | 0..5 | 0,8523 | 0,8544 | 0,3410 |
| Valence | -2..+2 | 0,7697 | 0,7773 | 0,4298 |
| 40 emociones (media) | 0..5 | 0,4954 | no disponible | 0,9904 (macro-MAE en 5 estratos) |
| 40 emociones (mediana) | 0..5 | 0,5472 | no disponible | no disponible |

Cabezas de emoción con mayor correlación de Pearson: Anger (0,788), Contemplation (0,753), Awe (0,750), Affection (0,750), Amusement (0,732), Contentment (0,724), Sadness (0,712), Hope/Enthusiasm (0,710), Pride (0,708), Elation (0,697), Gratitude (0,695).

Ejemplos de filas detalladas de la tabla de la model card: Affection (Spearman 0,6537, Pearson 0,7495, MAE 0,5185, Z medio 0,656 ± 1,042) y Amusement (Spearman 0,7270, Pearson 0,7318, MAE 0,7300, Z medio no disponible en el extracto).

No se han publicado resultados de benchmarks en la información disponible para comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el ensemble apilado en `bf16` ocupa 7,36 MB y cada cabeza individual 175 KB; el consumo dominante es el del codificador CLAP2-Medium congelado, que debe cargarse vía `open_clip`. No se especifica la VRAM del backbone en la documentación disponible.
- GPU recomendadas: no disponible en la model card; al tratarse de un backbone de audio de tamaño medio, cualquier GPU con suficiente memoria para CLAP2-Medium en `bf16` es apta.
- Cabe en GPU de consumo: sí, las 42 cabezas son extremadamente ligeras (menos de 10 MB en total); el requisito real lo marca el codificador CLAP2-M.
- Opciones de despliegue: inferencia vía `inference.py` incluido en el repositorio, con `open_clip` para cargar el backbone; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de regresión de audio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros de las cabezas | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `laion/clap2m-music-emotion40-arousal-valence` | 40 emociones + arousal + valence | 42 cabezas de 87.489 parámetros (7,36 MB en `bf16`) | Audio 32 kHz NaFlexMel vía CLAP2-M | Arousal rho 0,852; Valence rho 0,770; emociones mediana rho 0,547 | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-aesthetics` | 497 estéticas condicionadas por subgénero | MLP apilado de 497 cabezas (375 MB en `bf16`) + LoRA Heavy Metal r=64/128 | Mismo backbone CLAP2-M | Mediana Val rho 0,700; ROC-AUC in/out 0,842 | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-classifier` | Clasificación de 497 subgéneros | MLP congelado (2,8 MB) + LoRA ViT r=64 + MLP (8,4 MB) | Mismo backbone CLAP2-M | Top-1 46,37 %; Top-5 74,45 %; Top-10 80,92 % | CC-BY-4.0 |
| Modelos de emoción entrenados con voz | Emoción en habla | no disponible | Audio de voz | No comparable directamente por el desplazamiento de dominio documentado (+2,8 a +3,1 desviaciones estándar de sesgo en Z de arousal/valence) | no disponible |

Los tres repositorios de la suite comparten el mismo codificador congelado `laion/clap2-medium-audioxl-s1B` y la misma licencia CC-BY-4.0, por lo que son complementarios y no alternativos.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está entrenado exclusivamente con música; aplicarlo a voz, efectos de sonido o audio ambiental puede producir predicciones poco fiables.
- Riesgo de alucinación en el sentido de sobreestimación: las emociones con menos presencia en el dataset pueden tener correlaciones más bajas (la mediana de Spearman en las 40 emociones es 0,547, frente a 0,852 en arousal), por lo que las puntuaciones de emociones raras deben interpretarse con cautela.
- Las puntuaciones Z están calibradas sobre un corpus musical concreto (N = 69.803 segmentos); su comparación con otros corpus puede requerir recalibración.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es obligatorio citar a LAION y mantener el aviso de licencia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y con fecha de creación 2026-12-16, lo que indica un lanzamiento muy reciente y poca validación comunitaria independiente.
- El tamaño del repositorio aparece como 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos se almacenan mediante punteros o que los metadatos no reflejan el contenido real; conviene verificar la descarga antes de integrarlo en producción.
- No se documentan idiomas soportados porque el modelo no procesa texto; no debe usarse para tareas de lenguaje.
- No hay información sobre latencia, throughput ni requisitos de VRAM del backbone, por lo que el dimensionamiento de producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Backbone compartido CLAP2-Medium: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Repositorio hermano de estéticas por subgénero: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Repositorio hermano de clasificador de subgéneros: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
