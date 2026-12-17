# bio-ontology-research-group/FLOPOVision-Sheet

## Resumen

FLOPOVision-Sheet es un conjunto de cabezas de clasificación y regresión entrenadas sobre embeddings congelados de BioCLIP 2 (imageomics/bioclip-2) para extraer rasgos morfológicos de plantas a partir de pliegos de herbario escaneados. Lo desarrolla el Bio-Ontology Research Group de la KAUST y se publica bajo licencia MIT como versión 0.1 (14 de diciembre de 2026), marcada explícitamente como trabajo en curso.

El modelo predice 33 rasgos categóricos (127 clases: forma de crecimiento, disposición foliar, forma, margen, ápice y base de la hoja, hoja compuesta, color de flor, forma de corola, tipo de fruto, espinas, pilosidad, entre otros) y 22 rasgos de tamaño o recuento (longitud y anchura de hoja, longitud de pétalo, fruto y semilla, altura de planta, número de estambres y pétalos). La entrada no es la imagen completa sin más: cada pliego se embebe como imagen completa rellenada a cuadrado más 3 x 4 tiles solapados, y la cabeza recibe un vector de 1.536 dimensiones formado por el embedding completo y la media de los tiles.

Su relevancia radica en que evita el etiquetado manual: los objetivos de entrenamiento provienen de descripciones de flora transcritas por un modelo de lenguaje y ancladas en Plant Ontology, PATO y FLOPO (el FLOPO Trait Atlas, 40 floras), aplicadas a 1.436.862 pliegos de 101.941 especies procedentes de imágenes de ocurrencias de GBIF. Las predicciones para las 101.941 especies están publicadas como parte de las descargas del atlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone congelado BioCLIP 2 (open_clip) + cabeza MLP de una capa oculta (1.024, GELU, dropout 0,1) |
| Parametros totales | No disponible (la cabeza es un MLP de una capa sobre entrada de 1.536 dimensiones; el backbone BioCLIP 2 se usa congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen; los textos de entrenamiento provienen de floras) |
| Licencia | MIT |
| Formato de pesos | Cabezas en `.pt` (pickles de PyTorch); backbone BioCLIP 2 en el formato de open_clip |

## Arquitectura y entrenamiento

El pipeline usa BioCLIP 2 como extractor de características congelado. Cada pliego escaneado se procesa de dos formas: la imagen completa rellenada a cuadrado y una rejilla de 3 x 4 tiles solapados. La cabeza recibe la concatenación del embedding de la imagen completa y la media de los embeddings de los tiles, lo que da una entrada de 1.536 dimensiones. Antes de embeber, las etiquetas, sellos, códigos de barras y cartas de color se pintan con el color del papel mediante el detector de componentes de pliego Hespi, de modo que el modelo no puede leer la etiqueta.

La cabeza es un MLP de una capa oculta (1.024 unidades, GELU, dropout 0,1) entrenado 8 épocas con una pérdida de conjuntos (set-valued loss): la masa de probabilidad se reparte entre las clases que la flora permite para la especie. Se ajustan temperatura por rasgo y ajuste de logits sobre pliegues retenidos. El conjunto de entrenamiento son 1.436.862 pliegos de 101.941 especies (imágenes de GBIF), cada uno etiquetado con los valores de flora de su especie; ningún pliego fue etiquetado a mano. Se publican cinco cabezas por pliegue de género (`head-0.pt` a `head-4.pt`), donde `head-f` nunca vio ningún género del pliegue f, calculado como `(int(md5(genus).hexdigest()[:8], 16) % 10) // 2`, además de `head-5.pt` entrenada con todos los géneros para material nuevo.

## Capacidades

- Clasificación de 33 rasgos categóricos de planta con 127 clases en total (forma de crecimiento, disposición, forma, margen, ápice y base de hoja, hoja compuesta, color de flor, forma de corola, tipo de fruto, espinas, pilosidad).
- Regresión de 22 rasgos de tamaño y recuento (longitud y anchura de hoja, longitud de pétalo, fruto y semilla, altura de planta, número de estambres y pétalos).
- Extracción de rasgos a partir de pliegos de herbario escaneados, con robustez frente a etiquetas, sellos, códigos de barras y cartas de color pintados.
- Agregación de varios pliegos por especie para reducir el ruido de las predicciones individuales (`predict_sheet.py --species`).
- Integración con el detector Hespi para replicar el preprocesado de entrenamiento (`--hespi`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión para clasificación y regresión.

## Casos de uso

- Digitalización masiva de colecciones de herbario: aplicar `head-5.pt` sobre los escaneos de un herbario para obtener automáticamente rasgos morfológicos de cada pliego y enriquecer los registros con fenotipos sin revisión manual.
- Medición de hojas a escala de colección: usar los rasgos de tamaño (longitud, anchura y área de hoja) para estudios de variación morfológica entre especies y localidades, con una correlación de Spearman de 0,86, 0,91 y 0,90 frente a los valores de flora.
- Construcción de matrices de rasgos para ecología funcional: agregar las predicciones por especie (con `--species`) para generar matrices comparables con AusTraits, GIFT, TRY o la matriz de África Occidental, donde el modelo alcanza exactitudes balanceadas de 0,838, 0,584, 0,731 y 0,707 respectivamente con géneros retenidos.
- Validación de descripciones de flora: contrastar los valores transcritos de una flora con las predicciones del modelo sobre los pliegos de la especie para detectar errores de transcripción o descripciones atípicas.
- Limpieza previa de imágenes: ejecutar el detector Hespi para tapar etiquetas y sellos antes de embeber, de modo que los rasgos se extraigan solo de la morfología visible y no de texto impreso.
- Investigación en ontologías y fenotipado: usar las salidas alineadas con Plant Ontology, PATO y FLOPO para poblar bases de conocimiento fenotípicas y entrenar modelos posteriores sobre rasgos normalizados.
- Filtrado y priorización de especímenes: clasificar pliegos por rasgos como presencia de espinas, tipo de fruto o color de flor para seleccionar subconjuntos de interés antes de un estudio morfológico o taxonómico.

## Benchmarks y rendimiento

Resultados con géneros retenidos (nivel de especie; exactitud balanceada para rasgos categóricos):

| Referencia | Categóricos | Tamaños (Spearman) |
|---|---|---|
| Floras independientes | 0,749 | No disponible |
| AusTraits | 0,838 | 0,860 |
| GIFT | 0,584 | No disponible |
| TRY | 0,731 | No disponible |
| Matriz de África Occidental | 0,707 | No disponible |

Mediciones de hoja frente a valores de flora: Spearman 0,86 (longitud), 0,91 (anchura) y 0,90 (área), frente a 0,72, 0,85 y 0,81 de LeafMachine3 en las mismas especies. Tapar las etiquetas cuesta alrededor de 1 punto de exactitud; retener instituciones cuesta entre 0,4 y 0,9 puntos. Los números proceden de un borrador de artículo y pueden cambiar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del backbone BioCLIP 2 congelado y del coste de embeber la imagen completa más 12 tiles por pliego.
- GPU recomendadas: no disponible. Al ser un modelo de visión con backbone de tipo CLIP, se espera que quepa en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye `predict_sheet.py` (PyTorch, open_clip_torch, Pillow, NumPy; ultralytics para `--hespi`), `sheet_train.py`, `embed_tiles.py` y `detect_components.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se recomienda escalar las imágenes para que el lado largo mida unos 2.000 píxeles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Rasgos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLOPOVision-Sheet | Cabezas sobre BioCLIP 2 congelado | Pliegos de herbario | 33 categóricos + 22 tamaños | MIT | Hugging Face (bio-ontology-research-group) |
| FLOPOVision | Modelo relacionado de fotografías | Fotografías de plantas | No disponible | MIT | Hugging Face (bio-ontology-research-group) |
| LeafMachine3 | Herramienta de medición de hojas | Imágenes de hojas | Medidas de hoja | No disponible | No disponible |
| BioCLIP 2 | Backbone de visión | Imágenes de organismos | Embeddings | MIT | Hugging Face (imageomics/bioclip-2) |

En mediciones de hoja, FLOPOVision-Sheet supera a LeafMachine3 en las mismas especies (Spearman 0,86/0,91/0,90 frente a 0,72/0,85/0,81 para longitud, anchura y área). No se dispone de más comparativas publicadas.

## Limitaciones y advertencias

- Las etiquetas son a nivel de especie: el modelo predice lo que la flora dice de la especie a partir del pliego, no necesariamente el rasgo real del espécimen individual.
- Los órganos pequeños (número de sépalos, color de fruto) se leen mal.
- Las predicciones de un solo pliego son más ruidosas que las agregadas por especie; se recomienda el modo `--species` cuando haya varios pliegos.
- El modelo está marcado como trabajo en curso y los números de los benchmarks provienen de un borrador y pueden cambiar.
- Las cabezas `.pt` son pickles de PyTorch: deben cargarse solo con código de confianza, como hace `predict_sheet.py`.
- No se redistribuye ninguna imagen de pliego.
- Licencia MIT para código y pesos; BioCLIP 2 es MIT de sus autores y el detector Hespi lo distribuyen sus autores.
- No hay información sobre sesgos, idiomas ni cuantización; el modelo no genera texto y no debe usarse para tareas fuera de clasificación y regresión de rasgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bio-ontology-research-group/FLOPOVision-Sheet
- Modelo relacionado (fotografías): https://huggingface.co/bio-ontology-research-group/FLOPOVision
- Backbone BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- FLOPO Trait Atlas: https://flopo.phenomebrowser.net/
- Artículo de FLOPO: https://doi.org/10.1186/s13326-016-0107-8
