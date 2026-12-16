# bio-ontology-research-group/FLOPOVision

## Resumen

FLOPOVision es un conjunto de cabezas de clasificación entrenadas sobre el codificador de imágenes congelado de BioCLIP 2 que predice 26 rasgos morfológicos de una planta a partir de una fotografía, sin necesidad de conocer la especie. Los valores predichos corresponden a la Flora Phenotype Ontology (FLOPO) e incluyen hábito de crecimiento, ciclo de vida, forma y margen foliar, pubescencia de hoja y tallo, color y forma de la flor, tipo de inflorescencia, tipo de fruto y otros caracteres categóricos.

Lo desarrolla el grupo bio-ontology-research-group y se publica bajo licencia MIT en formato open_clip, con un tamaño de repositorio de 0,1 GB. Su relevancia radica en que evita el etiquetado manual: las etiquetas se extrajeron con un modelo de lenguaje a partir de floras publicadas y se asociaron a especies, mientras que las imágenes provienen de observaciones de iNaturalist de calidad de investigación. Es la versión 0.1 y solo cubre rasgos categóricos; las medidas cuantitativas (longitud de hoja, altura de planta) están previstas para versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes BioCLIP 2 congelado (open_clip) más 26 cabezas MLP independientes: Linear(768, 1024) - GELU - Dropout(0.2) - Linear(1024, valores) |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; las cabezas se distribuyen en `flopovision-heads.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida categórica en inglés conforme a las etiquetas FLOPO) |
| Licencia | MIT |
| Formato de pesos | safetensors (`flopovision-heads.safetensors`) más `config.json` |

## Arquitectura y entrenamiento

El modelo reutiliza el image tower de BioCLIP 2 congelado y añade 26 cabezas de clasificación, una por rasgo. Cada cabeza es un perceptrón de dos capas (`Linear(768, 1024) - GELU - Dropout(0.2) - Linear(1024, valores)`) que opera sobre el embedding de imagen L2-normalizado de BioCLIP 2. Las cabezas se entrenaron sin ninguna fotografía etiquetada a mano: las etiquetas son valores de rasgos que un modelo de lenguaje extrajo de floras publicadas y asoció a cada especie, y las imágenes son observaciones de iNaturalist de calidad de investigación de esas especies.

El ejemplo de entrenamiento es la especie, no la fotografía: se usan hasta 64 fotografías por especie, se promedian las probabilidades predichas y la pérdida es el logaritmo negativo de la probabilidad de los valores que las floras permiten para esa especie. Como una flora a menudo admite varios valores ("flores blancas o rosas") y una foto muestra solo parte de la planta, la etiqueta es un conjunto de valores para un conjunto de fotografías. El conjunto de entrenamiento cubre 33.281 especies con fotografías y valores de flora, con entre 1.073 especies (sustrato) y 20.482 (forma foliar) por rasgo. Las cabezas publicadas se entrenaron con todas esas especies.

## Capacidades

- Predicción de 26 rasgos morfológicos categóricos por planta: `branching`, `corolla_shape`, `flower_colour`, `flower_position`, `fruit_colour`, `fruit_shape`, `fruit_type`, `habit`, `inflorescence`, `leaf_apex`, `leaf_arrangement`, `leaf_attachment`, `leaf_base`, `leaf_complexity`, `leaf_hair`, `leaf_margin`, `leaf_persistence`, `leaf_position`, `leaf_shape`, `leaf_texture`, `life_span`, `posture`, `spines`, `stem_hair`, `stem_shape` y `substrate`.
- Predicción a nivel de especie agregando varias fotografías de la misma planta (hasta 64), con promedio de probabilidades; también admite salida por fotografía (`per_photo=True`).
- Funciona sin conocer la especie: infiere el rasgo directamente de la imagen.
- Salida probabilística por valor de cada rasgo (distribución completa, no solo la clase ganadora).
- Interfaz de línea de comandos (`flopovision photo.jpg`, con `--json`) y API de Python (`FLOPOVision().predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen.

## Casos de uso

- Fenotipado masivo de herbario y colecciones digitalizadas: procesar lotes de fotografías para obtener distribuciones de rasgos por especie y alimentar bases de datos morfológicas sin revisión manual.
- Cribado en estudios de ecología funcional: estimar hábito, persistencia foliar o presencia de espinas en miles de observaciones de iNaturalist para analizar patrones de rasgos a escala de paisaje.
- Anotación asistida de ontologías: generar candidatos de valores FLOPO para especies con descripciones incompletas y priorizar qué caracteres revisar manualmente.
- Filtrado de calidad en plataformas de ciencia ciudadana: marcar observaciones cuyo fenotipo predicho es inconsistente con la identificación propuesta (por ejemplo, color de flor en plantas del mismo género) para revisión por expertos.
- Clasificación de hábito y ciclo de vida en inventarios de vegetación: distinguir herbácea, arbustiva, arbórea o trepadora, y anual, bienal o perenne, a partir de fotografías de campo.
- Detección de caracteres diagnósticos en clave dicotómica: usar las probabilidades de margen foliar, forma foliar, tipo de fruto o inflorescencia como apoyo en la identificación botánica cuando la especie no está en la lista de entrenamiento.
- Monitorización fenológica aproximada: comparar predicciones de color de flor o presencia de fruto entre grupos de fotografías de una misma especie a lo largo del tiempo, con cautela por el sesgo de entorno.

## Benchmarks y rendimiento

Evaluado con validación cruzada de cinco particiones en las que se retienen géneros completos, de modo que cada especie probada pertenece a un género no visto en entrenamiento. La métrica es balanced accuracy (media sobre los valores de cada rasgo) en especies para las que dos floras independientes indican el mismo valor único, con hasta 64 fotografías por especie. Media sobre los 26 rasgos: 0,70.

| Rasgo | Valores (más frecuentes primero) | Balanced accuracy | Especies evaluadas |
|---|---|---|---|
| `branching` | branched, unbranched | 0,73 | 1.244 |
| `corolla_shape` | tubular, funnel, bell, rotate, salverform, urn ... | 0,49 | 583 |
| `flower_colour` | white, yellow, purple, pink, red, green ... | 0,65 | 3.675 |
| `flower_position` | terminal, axillary | 0,78 | 1.415 |
| `fruit_colour` | brown, red, green, yellow, black, orange ... | 0,32 | 1.344 |
| `fruit_shape` | elongate, ovoid, globose, flattened | 0,48 | 3.011 |
| `fruit_type` | capsule, achene, berry, legume, drupe, nut ... | 0,73 | 2.468 |
| `habit` | shrub, herb, tree, climber | 0,89 | 4.790 |
| `inflorescence` | raceme, panicle, cyme, spike, umbel, corymb ... | 0,59 | 2.676 |
| `leaf_apex` | acute, acuminate, obtuse, mucronate, emarginate | 0,52 | 2.120 |
| `leaf_arrangement` | alternate, opposite, whorled | 0,64 | 879 |
| `leaf_attachment` | sessile, petiolate | 0,79 | 945 |
| `leaf_base` | cuneate, rounded, cordate, truncate, decurrent, clasping | 0,52 | 1.905 |
| `leaf_complexity` | compound, simple | 0,88 | 2.660 |
| `leaf_hair` | hairy, glabrous | 0,83 | 3.785 |
| `leaf_margin` | toothed, entire, lobed | 0,68 | 2.561 |
| `leaf_persistence` | evergreen, deciduous | 0,87 | 601 |
| `leaf_position` | basal, cauline | 0,81 | 516 |
| `leaf_shape` | elliptic, lanceolate, ovate, oblong, linear, obovate ... | 0,53 | 1.791 |
| `leaf_texture` | coriaceous, papery, membranous, fleshy | 0,63 | 1.571 |
| `life_span` | perennial, annual, biennial | 0,80 | 3.559 |
| `posture` | erect, ascending, prostrate, climbing | 0,71 | 3.033 |
| `spines` | present, absent | 0,78 | 756 |
| `stem_hair` | hairy, glabrous | 0,84 | 2.432 |
| `stem_shape` | terete, angular, quadrangular | 0,67 | 445 |
| `substrate` | epiphytic, terrestrial | 0,94 | 162 |

La precisión con una sola fotografía es inferior a la obtenida con muchas fotografías por especie y depende de si el órgano está en el encuadre: cada cabeza devuelve una distribución para toda fotografía, incluso cuando no hay fruto visible para `fruit_type`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio de cabezas ocupa 0,1 GB; el consumo real lo domina el image tower de BioCLIP 2, que se descarga en el primer uso.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un ViT con cabezas ligeras, la inferencia es viable en GPU de gama media y también en CPU para lotes pequeños.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido de las cabezas y el codificador base; no se especifican modelos concretos.
- Opciones de despliegue: paquete Python `flopovision` (instalable con `pip install git+https://github.com/flora-phenotype-ontology/FLOPOVision`) y CLI `flopovision`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLOPOVision | 26 cabezas sobre BioCLIP 2 congelado | No disponible (repo 0,1 GB) | No aplica | Balanced accuracy media 0,70 en 26 rasgos (géneros retenidos) | MIT | Hugging Face y GitHub |
| BioCLIP 2 (`imageomics/bioclip-2`) | Codificador de imagen para biología | No disponible | No aplica | No disponible en esta ficha | No disponible en la información proporcionada | Hugging Face |
| Otros clasificadores de rasgos vegetales | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de fenotipado por imagen no está disponible en la información proporcionada. Frente a su modelo base, FLOPOVision añade predicción estructurada de rasgos FLOPO en lugar de solo representaciones o identificación de especies.

## Limitaciones y advertencias

- Las etiquetas son afirmaciones a nivel de especie procedentes de floras: las cabezas aprenden el aspecto típico de las plantas con un valor declarado. La predicción para un individuo que se desvía de su especie solo está respaldada para color de flor (azul frente a escarlata en *Anagallis*, género retenido en entrenamiento: 98,6 % de concordancia con la identificación en 5.999 observaciones) y no se ha probado para la mayoría de los demás rasgos.
- Las predicciones varían ligeramente según el entorno de la fotografía; diferencias de unos pocos puntos porcentuales entre grupos de fotos de una misma especie no deben interpretarse como diferencias entre plantas.
- Las fotografías son observaciones de iNaturalist con sesgo geográfico hacia Norteamérica y Europa, y las floras cubren el mundo de forma desigual.
- Se excluyen los valores raros (menos de 50 especies de entrenamiento). Se incluyen rasgos de baja precisión (color de fruto, ápice foliar, forma de corola) por completitud, con balanced accuracy entre 0,32 y 0,52.
- No detecta ausencia de órganos: devuelve una distribución para cada fotografía aunque el fruto no aparezca en la imagen.
- Solo rasgos categóricos en la versión 0.1; las medidas cuantitativas no están soportadas.
- Licencia MIT, sin restricciones conocidas para uso comercial; deben respetarse, no obstante, las condiciones de las fuentes de datos (iNaturalist y floras) y del modelo base BioCLIP 2.
- La model card aparece truncada en la información disponible; no se detallan más advertencias sobre el image tower.

## Enlaces

- Hugging Face: https://huggingface.co/bio-ontology-research-group/FLOPOVision
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Repositorio de inferencia y entrenamiento: https://github.com/flora-phenotype-ontology/FLOPOVision
- Flora Phenotype Ontology (FLOPO): https://github.com/flora-phenotype-ontology/flopoontology
