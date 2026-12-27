# laion/humaneness-music-ears

## Resumen

`laion/humaneness-music-ears` es un evaluador musical y modelo de recompensa multimodal desarrollado por LAION que se ejecuta sobre el backbone congelado `laion/clap2-medium-audioxl-s1B` (CLAP2-M). Su objetivo es sustituir a un conjunto heterogéneo de detectores y evaluadores externos (clasificadores de artefactos de habla, DNSMOS, SongEval, detectores de artefactos musicales, clasificadores de género y modo, estimadores de popularidad) por una única pasada de inferencia con múltiples cabezas ligeras.

La innovación principal es la extracción dual de representaciones en el mismo forward pass: por un lado la proyección contrastiva estándar de 640 dimensiones (`emb_640`) y, por otro, estadísticas de la última capa oculta del bloque 12 del NaFlexViT (`last_hidden_mean`, `last_hidden_std`, `last_hidden_max`, que suman 1920 dimensiones, más una representación de atención de 640 dimensiones). Con estas representaciones se predicen más de 570 señales mediante cabezas MLP compactas de entre 33 000 y 36 000 parámetros.

El modelo es relevante ahora porque permite usar un único backbone congelado como señal de recompensa en pipelines de RLHF y DPO para generación musical, con un coste computacional muy bajo: aproximadamente 25 ms en GPU pura y unas 2400 veces tiempo real sobre una RTX 3090 para una canción de 60 segundos. El repositorio publicado no contiene pesos (`tamano del repo: 0.0 GB`), por lo que a fecha de esta ficha el modelo no es descargable pese a estar indexado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CLAP2-M congelado (AudioTower con NaFlexViT) + cabezas MLP compactas multi-tarea |
| Parametros totales | No disponible (el backbone no se informa en la ficha; las cabezas suman entre 33 000 y 36 000 parametros cada una, alrededor de 2,25 MB en BF16 para las 31 cabezas destiladas y unos 15 MB de pesos totales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; se documenta procesamiento de clips de audio de 60 segundos |
| Tipos de cuantizacion | No disponible (pesos en BF16 para las cabezas) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible en la informacion publicada; el repositorio aparece con 0.0 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de audio de CLAP2-M en modo congelado y añade cabezas de predicción ligeras. En una sola pasada se obtienen dos familias de representaciones: la proyección contrastiva de 640 dimensiones del `AudioTower.proj` y las estadísticas enmascaradas de la capa oculta del bloque 12 del NaFlexViT (media, desviación típica y máximo, excluyendo el token de registro), que ocupan 1920 dimensiones, además de una representación de atención de 640 dimensiones. El modelo card subraya que la proyección contrastiva apenas conserva información de degradación de señal: la similitud coseno entre `emb_640` y `last_hidden_attn` es de 0,058, y entre `last_hidden_attn` y `last_hidden_mean` de 0,007. La extracción de estadísticas de la capa oculta muestra paridad bit a bit con la salida del encoder (`max_abs_diff = 0.0`).

Las cabezas se entrenaron mediante destilación desde profesores existentes: CNNs detectoras de artefactos en habla, DNSMOS, SongEval, detectores de artefactos musicales nativos, estimadores de popularidad, la recompensa de audio `R_v13.2` del Jukebox y un clasificador de modo musical. El corpus de evaluación contiene 53 759 clips, con un conjunto de test agrupado por canción sin fuga de datos (`N = 3 296`). También se documenta una taxonomía verificada de 497 subgéneros a 30 macro-géneros (`weights/macro_genre_taxonomy.json`) y un ajuste por log-prior a nivel de subgénero y de macro-género para corregir el colapso de la predicción hacia las clases mayoritarias, motivado por un desequilibrio de clases de 406,8x (entre 23 y 9356 clips por subgénero) y por una correlación de `r = 0,6298` entre el sesgo de la capa final y el logaritmo de la distribución previa de entrenamiento.

## Capacidades

- Predicción simultánea de más de 570 señales musicales en una sola pasada de inferencia.
- Detección de artefactos en habla destilada desde CNNs (9 de 10 cabezas conservadas, con `r` de Pearson medio de 0,8143).
- Detección de artefactos nativos de música (8 de 8 cabezas, ROC-AUC medio de 0,9870), incluyendo filtrado en peine, limitación de banda y compresión de códec.
- Estimación de calidad perceptual de habla estilo DNSMOS en sus cuatro dimensiones (SIG, BAK, OVRL, P808), con correlación de Spearman media de 0,8553.
- Evaluación estética musical en los seis ejes de SongEval, con Spearman medio de 0,8850.
- Estimación de popularidad musical destilada, con Spearman de 0,9331.
- Clasificación de género musical: 497 subgéneros y taxonomía agregada de 30 macro-géneros, con ajuste por log-prior configurable (tau = 0,50 documentado).
- Detección de modo musical (mayor frente a menor), con ROC-AUC de 0,7718 con representación L2 y 0,796 con representación de atención.
- Predicción de recompensa de audio del Jukebox (`R_v13.2`), con Spearman de 0,8835.
- Extracción de embeddings reutilizables de 640, 1920 y 2560 dimensiones para otras tareas.
- No se documentan capacidades de generación de texto, razonamiento, visión, tool calling ni uso de etiquetas think.

## Casos de uso

- Señal de recompensa en RLHF y DPO para modelos generativos de música: el modelo devuelve más de 570 puntuaciones por clip en aproximadamente 25 ms, lo que permite puntuar lotes grandes de candidatos durante el entrenamiento sin mantener un pipeline de varios evaluadores heterogéneos.
- Control de calidad en producción de audio generado: las cabezas de artefactos nativos de música detectan filtrado en peine, limitación de banda y compresión de códec con ROC-AUC medio de 0,9870, por lo que se pueden usar como filtro automático antes de publicar un catálogo.
- Verificación de calidad de habla en pipelines TTS: las cuatro dimensiones DNSMOS (SIG, BAK, OVRL, P808) permiten detectar ruido de fondo y artefactos de señal con una correlación de Spearman de 0,8553 frente al evaluador de referencia.
- Curaduría y etiquetado de catálogos musicales: la clasificación en 497 subgéneros con rendimiento Top-1 del 56,64 % en canciones reales no vistas y el ajuste por log-prior evitan el colapso de la predicción hacia el género pop, que con logits crudos acapara el 21,94 % de las primeras predicciones macro.
- Enrutado y recomendación por macro-género: la taxonomía de 30 macro-géneros alcanza un Top-1 del 74,16 % en el conjunto de test y un Top-3 del 89,96 %, suficiente para sistemas de ordenación y balanceo de catálogo.
- Evaluación estética y de popularidad en herramientas de composición asistida: SongEval (seis ejes, Spearman cercano a 0,90 por eje) y la estimación de popularidad (Spearman de 0,9331) permiten ordenar candidatos generados antes de que un músico los revise.
- Análisis afectivo y de modo musical: la detección de tonalidad mayor frente a menor (ROC-AUC de hasta 0,796) sirve para filtrar o agrupar playlists generadas automáticamente.
- Investigación en evaluación musical: las representaciones de 640, 1920 y 2560 dimensiones permiten entrenar cabezas nuevas sobre un backbone congelado con coste de entrenamiento bajo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test agrupado por canción sin fuga de datos (`N = 3 296` clips de un corpus de 53 759 clips):

| Familia de tarea | Cabezas conservadas | Metrica | `emb_640` | `last_hidden_stats` (1920-D) | `concat_dual` (2560-D) | Media de la mejor cabeza compacta | Ganancia frente a `emb_640` |
|---|---:|---|---:|---:|---:|---:|---:|
| CNNs de artefactos de habla destiladas | 9/10 | Pearson r (mayor es mejor) | 0,7003 | 0,8050 | 0,8111 | 0,8143 | +0,1140 (hasta +0,2939) |
| Detectores nativos de artefactos musicales | 8/8 | ROC-AUC (mayor es mejor) | 0,9525 | 0,9890 | 0,9900 | 0,9870 | +0,0345 (combinada +0,1539) |
| DNSMOS (SIG, BAK, OVRL, P808) | 4/4 | Spearman (mayor es mejor) | 0,8278 | 0,8537 | 0,8193 | 0,8553 | +0,0275 (BAK +0,0610) |
| SongEval (6 ejes) | 6/6 | Spearman (mayor es mejor) | 0,8638 | 0,8850 | 0,8824 | 0,8850 | +0,0212 |
| Popularidad musical (destilación) | 2/2 | Spearman (mayor es mejor) | 0,9191 | 0,9331 | 0,9335 | 0,9331 | +0,0140 |
| Recompensa de audio `R_v13.2` del Jukebox | 1/1 | Spearman (mayor es mejor) | 0,8805 | 0,8671 | 0,8657 | 0,8835 (atencion) | +0,0030 |
| Modo musical (mayor frente a menor) | 1/1 | ROC-AUC (mayor es mejor) | 0,7737 | 0,7731 | 0,7752 | 0,7718 (L2; atencion 0,796) | aproximadamente 0 |

Recuento de representaciones ganadoras en las 31 cabezas conservadas: `last_hidden_stats` gana en 19, `concat_dual` en 9, `last_hidden_attn` en 2, `emb_640_l2` en 1 y `emb_640` sin procesar en 0.

Clasificación de género sobre canciones reales no vistas (`N = 3 436`):

| Metodo | Sub497 Top-1 / Top-5 | Sub497 Macro-R@1 / Activos | Macro30 Top-1 / Top-3 | Macro30 Bal-Rec / Mac-F1 |
|---|---:|---:|---:|---:|
| Logits crudos | 57,51 % / 83,41 % | 12,65 % / 244 de 497 | 74,65 % / 90,10 % | 28,12 % / 38,03 % |
| Z-score de logits (ingenuo) | 34,78 % / 62,28 % | 25,04 % / 451 de 497 | 67,58 % / 85,74 % | 23,52 % / 30,86 % |
| Log-prior tau = 0,50 (Sub497) | 56,64 % / 81,46 % | 20,52 % / 384 de 497 | 75,38 % / 90,45 % | 31,78 % / 41,62 % |
| Macro log-prior tau = 0,50 (Macro30) | No disponible | No disponible | 74,16 % / 89,96 % | 35,18 % / 43,25 % |

No se informan resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia sobre GPU: la ficha indica aproximadamente 25 ms por pasada completa en GPU pura para una canción de 60 segundos, es decir, unas 2400 veces tiempo real sobre una RTX 3090.
- Los pesos de las cabezas ocupan unos 2,25 MB en BF16 (31 cabezas destiladas) y unos 15 MB en total con el resto de pesos incluidos; el consumo dominante es el del backbone CLAP2-M congelado, cuyo tamaño no se detalla en la información disponible.
- El repositorio publicado ocupa 0.0 GB y no contiene pesos descargables, por lo que no es posible ejecutar el modelo tal como está publicado.
- La ficha solo documenta ejecución en GPU (RTX 3090 como referencia); no se detallan requisitos de VRAM ni comportamiento en CPU.
- Opciones de despliegue compatibles con la librería declarada: `open_clip`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en general no cubren este tipo de evaluador de audio.
- Latencia y throughput: alrededor de 25 ms por canción de 60 segundos en RTX 3090; no se informa más detalle de escalado por lote.

## Comparativa con modelos similares

| Modelo | Naturaleza | Contexto o ventana de audio | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laion/humaneness-music-ears` | Evaluador multi-cabeza sobre CLAP2-M congelado | Clips de 60 s documentados | Spearman 0,8850 en SongEval, ROC-AUC 0,9870 en artefactos musicales | CC BY 4.0 | Repositorio sin pesos (0.0 GB) |
| `laion/clap2-medium-audioxl-s1B` | Backbone contrastivo audio-texto CLAP2-M | No disponible | No disponible en la información recopilada | No disponible | En Hugging Face |
| DNSMOS | Evaluador de calidad de habla de referencia | No disponible | Referencia usada como profesor | No disponible | No disponible |
| SongEval | Evaluador estético musical de seis ejes | No disponible | Referencia usada como profesor | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de evaluadores musicales de código abierto fuera de las citadas en el model card.

## Limitaciones y advertencias

- El repositorio de Hugging Face aparece con 0.0 GB y sin descargas: el modelo no está realmente disponible para uso directo pese a estar publicado como ficha.
- Las cabezas son destilaciones de profesores externos (DNSMOS, SongEval, CNNs de artefactos, clasificador de subgéneros), por lo que heredan sus sesgos y sus criterios, no evaluados de forma independiente en la información disponible.
- La salida de subgéneros con logits crudos sufre un sesgo fuerte hacia las clases mayoritarias: solo 244 de 497 subgéneros llegan a ser Top-1 y "pop" acapara el 21,94 % de las predicciones macro. Es necesario aplicar el ajuste por log-prior para obtener resultados equilibrados.
- La detección de modo musical (mayor frente a menor) es la tarea más débil: ROC-AUC de 0,7718–0,796, insuficiente para decisiones automáticas sensibles.
- La recompensa de audio `R_v13.2` mejora muy poco frente a `emb_640` (+0,0030), y la representación `last_hidden_stats` rinde peor que `emb_640` en esa cabeza concreta (0,8671 frente a 0,8805).
- El rendimiento se mide con una única pasada por clip de audio; no se documentan capacidades para clips más largos de 60 segundos ni para audio en streaming.
- No se informan idiomas soportados ni evaluación multilingüe, aunque las cabezas de habla provienen de DNSMOS y de detectores de artefactos de habla sin especificación de idioma.
- El tamaño del backbone no se detalla, por lo que el coste real de despliegue (VRAM) debe obtenerse de la ficha de `laion/clap2-medium-audioxl-s1B`.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene comprobar las licencias de los profesores de destilación (DNSMOS, SongEval) antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/humaneness-music-ears
- Backbone CLAP2-M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Ecosistema Humaneness Jukebox: https://huggingface.co/laion/Humaneness-Jukebox-1.0
- Clasificador de 497 subgéneros de referencia: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
