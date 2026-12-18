# ai-arie/openmorph-vit-b-clean

## Resumen

OpenMorph ViT-B/16 clean es un modelo de extracción de características visuales para microscopía y cell painting, desarrollado por ai-arie. Se trata de un Vision Transformer ViT-B/16 (768 dimensiones, 12 bloques, 12 cabezas de atención) entrenado con DINO (aprendizaje autosupervisado) sobre el conjunto de entrenamiento de CHAMMI-75, tras eliminar todas las imágenes que también aparecen en los conjuntos de test de los benchmarks de CHAMMI-75 y los duplicados exactos. El modelo procesa un canal de entrada por vez y produce un token CLS de 768 dimensiones por canal, siguiendo el esquema "bag of channels": cada canal se embebe por separado y los tokens CLS resultantes se concatenan.

El modelo sigue la receta de MorphEm (DINO v1 con recortes guiados) y comparte formato de parámetros y `config.json` con MorphEm, cambiando únicamente el backbone (ViT-B en lugar de ViT-S, aproximadamente cuatro veces más cómputo por imagen). Su relevancia radica en que ofrece una alternativa entrenada sobre datos "limpios" (sin solapamiento con los test de los benchmarks), lo que permite evaluar de forma más rigurosa la generalización en tareas de microscopía. Su rendimiento es comparable a MorphEm en cinco de los seis benchmarks de CHAMMI-75 (dentro de aproximadamente un punto), aunque queda 5,5 puntos por debajo en el agregado de CHAMMI, casi todo por el subconjunto WTC (−14,8 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (768-dim, 12 bloques, 12 cabezas), 1 canal de entrada |
| Parametros totales | 108.544.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch, custom_code) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-B/16 con 768 dimensiones de embedding, 12 bloques y 12 cabezas de atención, configurado para una única imagen de entrada de un solo canal. La inferencia sigue el esquema "bag of channels": cada canal de la imagen se embebe de forma independiente y se obtiene un token CLS de 768 dimensiones tras la LayerNorm final; los tokens CLS por canal se concatenan para formar la representación de la imagen. Los pesos corresponden al backbone del profesor DINO tras 100 épocas, con la cabeza DINO incluida.

El entrenamiento utiliza la receta de MorphEm (DINO v1 con recortes guiados) sobre 7.312.999 archivos procedentes de 74 estudios de CHAMMI-75, obtenidos tras eliminar 716.584 archivos de los 8.029.583 publicados por solapamiento entre entrenamiento y benchmark o por ser duplicados exactos. La lista de claves y las listas de exclusión están publicadas. Se usó batch global de 1.792, learning rate de 3,5e-4 (5e-5 × batch / 256), 100 épocas (408.000 iteraciones), precisión bf16, 4 muestras por imagen decodificada y una única semilla. El tamaño de batch fue el único ajuste distinto respecto al modelo ViT-S, aparte del backbone.

## Capacidades

- Extracción de características visuales para imágenes de microscopía y cell painting.
- Representación por canal mediante bag of channels: embedding independiente por canal y concatenación de tokens CLS.
- Aprendizaje autosupervisado con DINO, orientado a representaciones transferibles sin etiquetas.
- Evaluación en seis benchmarks de CHAMMI-75: CHAMMI (WTC, HPA, CP), HPAv23, IDR0017, JUMP-CP1, CellPHIE y RBC-MC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión sin componente textual).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de fenotipos celulares en cell painting: el modelo genera embeddings de 768 dimensiones por canal que pueden alimentar clasificadores lineales o cabezas ligeras para distinguir tratamientos o condiciones experimentales, aprovechando que no ha visto las imágenes de test de los benchmarks.
- Recuperación de imágenes por similitud en bases de datos de microscopía: los embeddings por canal permiten construir índices vectoriales para búsqueda de vecinos más cercanos en estudios de alto contenido.
- Evaluación rigurosa de generalización: al estar entrenado sin solapamiento con los test de CHAMMI-75, sirve como referencia para medir cuánto infla el rendimiento el solapamiento train/test en modelos de microscopía.
- Análisis de imágenes de múltiples estudios (HPA, IDR0017, JUMP-CP1, CellPHIE, RBC-MC): sus puntuaciones son comparables a MorphEm en estos benchmarks, por lo que es adecuado como extractor de características en pipelines de análisis de cribado fenotípico.
- Preentrenamiento y transferencia a tareas downstream: los pesos DINO pueden inicializar fine-tuning en tareas específicas de microscopía con pocas etiquetas.
- Investigación reproducible en aprendizaje autosupervisado: la publicación de la lista de claves de entrenamiento y las listas de exclusión permite auditar exactamente qué imágenes vio el modelo.
- Benchmarking de modelos de visión en bioimagen: útil como baseline ViT-B en comparativas de métodos de representación para microscopía.

## Benchmarks y rendimiento

| Benchmark | Este modelo | MorphEm ViT-S | Diferencia [IC 95 %] | OpenMorph ViT-S |
|---|---|---|---|---|
| CHAMMI (media de 3 subconjuntos) | 43,31 | 48,76 | no disponible | 38,53 |
| WTC (macro-F1) | 46,89 | 61,72 | −14,83 [−18,06, −11,52] | 45,18 |
| HPA (macro-F1) | 53,96 | 55,84 | −1,88 [−3,04, −0,73] | 42,31 |
| CP (macro-F1) | 29,09 | 28,72 | +0,37 [−2,46, +3,23] | 28,09 |
| HPAv23 macro AP, todas las categorías únicas | 43,34 | 44,03 | −0,69 [−1,41, −0,02] | 41,46 |
| HPAv23 macro AP, categorías del challenge | 58,63 | 59,16 | −0,53 [−1,14, +0,10] | 56,09 |
| IDR0017 AUROC | 75,77 | 75,47 | +0,31 [−0,89, +1,55] | 75,81 |
| JUMP-CP1 mAP | 77,23 | 76,32 | +0,91 [−0,48, +2,26] | 78,51 |
| CellPHIE AUC | 80,26 | 80,51 | −0,25 [−0,91, +0,30] | 79,33 |
| RBC-MC accuracy | 67,91 | 66,71 | +1,21 [+0,83, +1,56] | 66,86 |

Las evaluaciones se ejecutaron con los scripts de benchmark del repositorio de CHAMMI-75, con dos correcciones: en HPAv23 se pasa el nombre que selecciona las 31 categorías (el script original puntúa dos veces las 19 categorías del challenge), y en IDR0017 el paso de whitening se calcula en float64 porque en float32 produce NaN con las características del ViT-B. Los intervalos son bootstrap pareado al 95 % sobre las unidades de test del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; un ViT-B/16 de 108,5 M de parámetros en fp32 ocupa aproximadamente 0,4 GB de pesos, pero el consumo real depende del tamaño de imagen y del número de canales procesados.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: la librería indicada es pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor indica que el ViT-B supone aproximadamente cuatro veces el cómputo por imagen respecto al ViT-S.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMorph ViT-B/16 clean (este modelo) | ViT-B/16 | 108.544.000 | no disponible | MIT | Hugging Face (ai-arie) |
| OpenMorph ViT-S clean | ViT-S/16 | no disponible | no disponible | MIT | Hugging Face (ai-arie) |
| MorphEm | ViT-S/16 | no disponible | no disponible | MIT | Hugging Face (CaicedoLab) |

En rendimiento, este modelo supera a OpenMorph ViT-S en CHAMMI (43,31 frente a 38,53) y en HPAv23, y queda por debajo de MorphEm en CHAMMI (43,31 frente a 48,76), con diferencias dentro de aproximadamente un punto en HPAv23, IDR0017, JUMP-CP1, CellPHIE y RBC-MC. La principal diferencia de MorphEm es su mejor puntuación en CHAMMI-WTC (61,72 frente a 46,89).

## Limitaciones y advertencias

- No se pudo reproducir la puntuación de CHAMMI-WTC de MorphEm ni con este modelo ni con el ViT-S; el autor atribuye la diferencia a un detalle del entrenamiento original no incluido en la publicación.
- Una sola semilla: entre dos semillas ViT-B entrenadas en el subconjunto pequeño, CHAMMI varió 4,8 puntos, casi todo en el subconjunto HPA, por lo que las puntuaciones de CHAMMI-HPA y CHAMMI llevan ruido de semilla de varios puntos.
- En RBC-MC, la variación entre semillas es de aproximadamente 0,9 puntos (desviación estándar), por lo que la ventaja de +1,2 sobre MorphEm no es una diferencia fiable.
- Posible efecto pequeño del solapamiento train/benchmark a tamaño ViT-B, no establecido: dos semillas ViT-B con solapamiento puntúan 4,8 puntos más en CHAMMI-WTC que dos sin él, pero con dos ejecuciones por brazo no es estadísticamente significativo (p = 0,17; IC 95 % −5 a +15).
- Riesgo de alucinación: no aplica directamente por ser un extractor de características sin generación de texto.
- Restricciones de licencia: el modelo es MIT, pero las imágenes de entrenamiento conservan sus propias licencias.
- Los intervalos de confianza publicados no incluyen la variación entre ejecuciones de entrenamiento.
- No hay datos sobre cuantización, idiomas ni requisitos de hardware en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-arie/openmorph-vit-b-clean
- Modelo ViT-S clean: https://huggingface.co/ai-arie/openmorph-vit-s-clean
- MorphEm: https://huggingface.co/CaicedoLab/MorphEm
- Colección OpenMorph: https://huggingface.co/collections/ai-arie/openmorph-6b1e9e16d7e04aa1162218c6
- Dataset de resultados y listas de exclusión: https://huggingface.co/datasets/ai-arie/openmorph-chammi75-clean-results
- Repositorio GitHub: https://github.com/ai-arie/openmorph
- Paper MorphEm (arXiv 2512.20833): https://arxiv.org/abs/2512.20833
