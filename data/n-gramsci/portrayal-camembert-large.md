# n-gramsci/portrayal-camembert-large

## Resumen

portrayal-camembert-large es un modelo de clasificación de texto en francés desarrollado por el usuario n-gramsci, afinado a partir de almanach/camembert-large. No es un modelo generativo, sino un cabezal múltiple de clasificación que evalúa cómo un pasaje de prensa francesa retrata a una persona objetivo: si el pasaje habla realmente de ella, si la valora positiva o negativamente, si la enmarca como moderada o extrema, si la muestra en ascenso o en declive, y si el juicio es del propio periodista o de una fuente citada.

El modelo forma parte del proyecto ngramsci_nlp, que construye las entradas (detección de personas mediante NER propp y correferencia con Qwen) y ejecuta este modelo sobre corpus completos. La versión actual (v2) se entrena con etiquetas generadas por Claude Sonnet siguiendo un codebook de anotación (v4) sobre 12.410 pasajes de prensa francesa online entre 2008 y 2026.

Su relevancia reside en el enfoque metodológico: el modelo es ruidoso a nivel de pasaje individual (κ ≈ 0,67–0,88 frente al profesor), pero las medias agregadas por persona sobre centenares de menciones son fiables (r = 0,90–0,96), con un sesgo residual por persona de solo 0,013–0,029 en una escala de −1 a +1. Está pensado para análisis de sesgo mediático a escala de corpus, no para lectura cercana de pasajes sueltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (CamemBERT-large, RoBERTa adaptado a francés) con cabezales de clasificación múltiple |
| Parametros totales | no disponible (heredados de camembert-large, ~336M típicamente, no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16 según entrenamiento) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de almanach/camembert-large, un encoder transformer basado en RoBERTa adaptado al francés. Sobre él se añaden cinco cabezales de clasificación: `pertinent` (binario), `valence` (−1/0/+1), `extremisme` (−1/0/+1), `dynamique` (−1/0/+1) y `journaliste` (binario). La representación que alimenta los cabezales es la media de los estados ocultos sobre los spans marcados de la persona objetivo, concatenada con la media sobre toda la entrada. Las menciones del objetivo se sustituyen por el marcador `[[Nombre]]` para que el modelo juzgue el retrato y no a la persona concreta.

El entrenamiento usa etiquetas profesor generadas por Claude Sonnet siguiendo el codebook v4, sobre 12.410 pasajes de prensa francesa online (2008–2026): 6.250 sobre candidatos presidenciales de 2027 (2.000 elegidos por aprendizaje activo para clases raras), 3.750 adicionales de candidatos y 2.410 sobre otras personas (políticos y no políticos), muchos hallados solo por correferencia. Tras descartar filas donde la mención designa a otra persona, quedan 11.203 filas de entrenamiento y 941 de validación. Hiperparámetros: LR 1,5e-5, 12 épocas, se conserva la última, fp16. El repositorio contiene tres semillas (`seed0/`–`seed2/`) del mismo ajuste fino.

## Capacidades

- Clasificación de retrato mediático de una persona en un pasaje de prensa francesa.
- Detección de pertinencia: distingue una mención de pasada de un pasaje que realmente dice algo sobre el objetivo.
- Análisis de valencia: juicio negativo, neutro o positivo sobre la persona.
- Encuadre ideológico: clasifica si se presenta como moderada, sin encuadre o extrema (por etiqueta o por sustancia).
- Dinámica de carrera: declive, sin información o ascenso en la contienda.
- Atribución del juicio: distingue si la valoración es del periodista o de una fuente citada.
- Manejo de correferencia en la entrada (menciones como "il" o "le maire de Meaux" ya resueltas aguas arriba).
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Análisis de sesgo mediático a escala de corpus: ejecutar el modelo sobre miles de artículos y agregar las medias por persona para obtener retratos comparables entre medios, gracias a que el ruido por pasaje se cancela con el volumen (r = 0,90–0,96 con 100–300 menciones).
- Seguimiento de campaña electoral: monitorizar cómo evoluciona la valencia y el encuadre de cada candidato a lo largo de meses, usando la cabeza `dynamique` para detectar narrativas de ascenso o declive.
- Estudios académicos de framing: cuantificar el encuadre de moderación versus extremismo en la cobertura de actores políticos, con la ventaja de que el modelo separa el juicio del periodista del de las fuentes citadas (`journaliste`).
- Investigación sobre pluralismo informativo: comparar el retrato agregado de una misma persona entre distintos medios franceses para detectar líneas editoriales divergentes.
- Filtrado y enriquecimiento de corpus: usar la cabeza `pertinent` para descartar menciones de pasada y quedarse solo con pasajes sustantivos antes de análisis cualitativos o de otros modelos.
- Monitorización de reputación política: agregar valencias por figura pública a lo largo del tiempo para detectar cambios de tono en la cobertura, con la cautela de que el sesgo por persona (~0,02–0,03) limita comparaciones finas entre individuos.
- Construcción de datasets anotados: emplear las predicciones como preetiquetado para revisión humana en proyectos de anotación de encuadre y estance político.

## Benchmarks y rendimiento

Concordancia con el profesor (Claude Sonnet) en el conjunto gold (596 pasajes), semilla 0 sola, medida como κ de Cohen:

| Cabeza | κ (gold) |
|---|---|
| valence | 0,67 |
| extremisme | 0,69 |
| dynamique | 0,68 |
| pertinent | 0,72 |
| journaliste | 0,88 |

κ medio en otros conjuntos: A 0,59, B 0,75, C 0,63. Como referencia de la variabilidad del profesor, Claude Opus concuerda con Sonnet en 200 menciones gold con κ = 0,74 (valence), 0,77 (extremisme), 0,80 (dynamique), 0,73 (pertinent) y 0,67 (journaliste).

Fiabilidad de las medias por persona (agregado gold + A + B, 19 candidatos, mediana de 72 menciones):

| Cabeza | r (media modelo vs media profesor) | Offset global | Error aleatorio por candidato | Sesgo por candidato |
|---|---|---|---|---|
| valence | 0,90 | +0,016 | 0,047 | 0,029 |
| extremisme | 0,96 | +0,002 | 0,020 | 0,013 |
| dynamique | 0,96 | +0,008 | 0,026 | 0,021 |

Proyección de r según menciones por candidato (valence): 0,87 con 30 menciones, 0,94 con 100, 0,96 con 300, 0,97 con 1.000, techo 0,98.

## Requisitos de hardware

- VRAM estimada: al ser un encoder de ~336M parámetros en fp16, el modelo ocupa aproximadamente 0,7 GB de pesos; con overhead de inferencia por lotes pequeños, cabe holgadamente en 2–4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3090, RTX 4090, A100 o H100 para procesamiento de corpus a gran escala con lotes grandes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más (GTX 1660, RTX 3060, etc.).
- Opciones de despliegue: el paquete propio `ngramsci[portrayal]` (instalable desde el repositorio GitHub) es la vía recomendada; al ser un modelo de clasificación estándar de Hugging Face, también puede servirse con Transformers, TGI o un pipeline de `text-classification`.
- Latencia y throughput: no disponible en la información proporcionada; al ser un encoder de contexto corto (384 tokens), el throughput por GPU es alto y adecuado para procesar corpus completos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idioma | Licencia | Tarea |
|---|---|---|---|---|---|---|
| portrayal-camembert-large | Encoder clasificador multi-cabeza | no disponible (~336M) | 384 | fr | MIT | Retrato mediático (5 cabezales) |
| almanach/camembert-large (base) | Encoder | ~336M | 512 | fr | MIT | Representaciones generales, sin cabezales |
| Modelos de stance detection genéricos (p. ej. ajustes de XLM-R) | Encoder clasificador | variable | variable | multilingüe | variable | Detección de postura binaria, sin las cinco dimensiones |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada, ya que la tarea (retrato mediático multidimensional con atribución periodística) es específica de este proyecto.

## Limitaciones y advertencias

- Ruido a nivel de pasaje: κ ≈ 0,67–0,72 en cuatro de las cinco cabezas; no debe usarse para clasificar pasajes individuales en lectura cercana ni para contar casos raros uno a uno.
- Sesgo residual por persona: aunque pequeño (0,013–0,029 en escala −1/+1), no se reduce aumentando el número de menciones; limita comparaciones finas entre individuos.
- Las métricas miden concordancia con el profesor (Claude Sonnet), no con anotadores humanos; la calidad depende del codebook v4 y del modelo profesor.
- Solo francés: no soporta otros idiomas.
- Ventana de contexto limitada a 384 tokens; pasajes más largos deben truncarse o segmentarse.
- Depende de entradas preprocesadas correctamente: sustituciones `[[Nombre]]`, resolución de correferencia y formato `"Titre : <title>\n<passage>"`; un preprocesado defectuoso degrada las predicciones.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas en pasajes ambiguos o con ironía.
- Licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y su uso en contextos editoriales o de reputación requiere validación humana.
- Entrenado sobre prensa francesa 2008–2026; puede no generalizar a otros géneros (redes sociales, documentos oficiales) o a medios con estilos muy distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n-gramsci/portrayal-camembert-large
- Repositorio del proyecto ngramsci_nlp: https://github.com/regicid/ngramsci_nlp
- Modelo base almanach/camembert-large: https://huggingface.co/almanach/camembert-large
- Revisión anterior (v1, 5 semillas): disponible en la revisión `v1-5seeds-base` del mismo repositorio de Hugging Face
