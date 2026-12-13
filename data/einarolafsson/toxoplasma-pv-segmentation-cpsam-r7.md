# einarolafsson/toxoplasma-pv-segmentation-cpsam-r7

## Resumen

Toxoplasma PV v4 es un modelo de segmentación de imágenes de microscopía especializado en la detección de vacuolas parasitóforas (PV) de *Toxoplasma gondii* en células hospedadoras infectadas. Lo desarrolla Einar Olafsson como parte del model zoo de spaCR, una herramienta de análisis de imágenes de microscopía, y se distribuye bajo licencia CC-BY-4.0. El modelo parte de Cellpose-SAM (cpsam_v2), un modelo base de segmentación celular de propósito general, y se ha afinado específicamente para el dominio de la parasitología.

Se trata de la ronda 7 de entrenamiento (pesos `cpsam_v2_toxo_r7`) y corresponde a la versión 4 del modelo, designada como modelo PV por defecto dentro de spaCR. El problema que resuelve es concreto: automatizar la identificación y delimitación de vacuolas parasitóforas en imágenes de fluorescencia, una tarea que de otro modo requiere segmentación manual o ajuste de umbrales poco robustos. Es relevante para laboratorios que realizan cribados de alto contenido (HCS) en placas de 384 pocillos y necesitan cuantificar la infección de forma reproducible.

El modelo no es un modelo de lenguaje: es un segmentador de imágenes con pipeline `image-segmentation`. No dispone de parámetros de contexto, idiomas ni generación de texto, por lo que muchas de las filas habituales de una ficha de modelo de lenguaje no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2), red de segmentación de imágenes derivada de SAM, afinada para microscopía |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (repo de 1,2 GB; pesos cargados por spaCR) |
| Tarea | Segmentación de instancias (image-segmentation) |
| Dominio | Microscopía de fluorescencia, *Toxoplasma gondii* |
| Clase segmentada | Vacuolas parasitóforas (PV) |
| Versión / ronda | v4, ronda de entrenamiento 7 (`cpsam_v2_toxo_r7`) |
| Fecha de entrenamiento | 2026-09-30 |

## Arquitectura y entrenamiento

El modelo se construye sobre Cellpose-SAM, la variante de Cellpose que incorpora el backbone de Segment Anything (SAM) para segmentación celular generalista. El autor parte de los pesos `cpsam_v2` publicados en el repositorio `mouseland/cellpose-sam` y realiza un ajuste fino supervisado sobre imágenes de fluorescencia de células infectadas por *Toxoplasma gondii*, con el parásito marcado con DsRed o con tinción anti-Toxoplasma. No se detalla en la información disponible la arquitectura interna exacta (número de parámetros, tipo de decoder, resolución de entrada) ni si se emplearon aumentos de datos específicos.

En cuanto a los datos, el conjunto de entrenamiento combina los campos de la ronda 6 con 80 campos anotados manualmente de una nueva placa de 384 pocillos, resultando en una partición de 502 imágenes de entrenamiento y 123 de validación. No se especifica el número total de instancias anotadas, la resolución de las imágenes, la composición exacta del dataset ni si hubo etapas de refinamiento tipo RLHF (no aplicable en segmentación) o corrección de máscaras. La innovación principal es el ajuste de dominio: adaptar un segmentador generalista a una estructura biológica concreta (la vacuola parasitófora) que el modelo base no delimita de forma fiable.

## Capacidades

- Segmentación de instancias de vacuolas parasitóforas de *Toxoplasma gondii* en imágenes de fluorescencia.
- Funciona con dos modalidades de marcaje del parásito: DsRed y tinción anti-Toxoplasma.
- Integración nativa con spaCR mediante la clave de modelo `toxoplasma_pv_v4`, con descarga y verificación de pesos en el primer uso.
- Hereda del modelo base Cellpose-SAM la capacidad general de segmentación celular, aunque su ajuste está orientado a PV.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio o vídeo.

## Casos de uso

- Cribado de alto contenido en placas de 384 pocillos: el modelo segmenta automáticamente las PV en cada campo de la placa, permitiendo cuantificar la carga parasitaria por pocillo y detectar compuestos que inhiban la formación de vacuolas. Su entrenamiento incluye precisamente campos de una placa de 384 pocillos, lo que lo hace adecuado para este formato.
- Cuantificación de la infección en ensayos de fármacos: tras tratar células hospedadoras con candidatos antiparasitarios, el modelo delimita las PV remanentes y permite calcular área, número e intensidad media por vacuola de forma reproducible entre réplicas.
- Análisis de imágenes de fluorescencia con marcaje DsRed: en experimentos donde el parásito expresa DsRed, el modelo identifica las vacuolas sin necesidad de ajustar umbrales manualmente por experimento.
- Análisis con tinción anti-Toxoplasma: en protocolos de inmunofluorescencia con anticuerpo específico, el modelo segmenta las PV sobre el canal correspondiente, lo que facilita la comparación entre lotes de anticuerpo y laboratorios.
- Integración en pipelines de spaCR: al ser el modelo PV por defecto de spaCR, se puede encadenar con el resto de análisis de la herramienta (extracción de características, mediciones morfológicas, exportación de resultados) sin configuración adicional.
- Control de calidad y revisión de experimentos: la segmentación automática permite generar máscaras de referencia para revisar manualmente solo los casos dudosos, reduciendo el tiempo de anotación en estudios con cientos de imágenes.
- Reproducibilidad entre experimentos: al fijar los pesos (`cpsam_v2_toxo_r7`) y la versión del modelo, los resultados de segmentación son consistentes a lo largo del tiempo, algo crítico en estudios longitudinales o multi-centro.

## Benchmarks y rendimiento

La model card incluye imágenes (`cards/page1.png`) con puntuaciones frente al modelo base, pero los valores numéricos no están disponibles en el texto proporcionado. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,2 GB, lo que sugiere pesos en el orden de cientos de millones de parámetros, pero no se confirma el tamaño exacto.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repo, es probable que quepa en GPU de consumo, pero no se puede confirmar sin datos del autor.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio (1,2 GB) es compatible con GPUs de 8-12 GB, pero es una estimación, no un dato del autor.
- Opciones de despliegue: spaCR (vía `pathogen_model_name: toxoplasma_pv_v4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Toxoplasma PV v4 (este) | Cellpose-SAM afinado | PV de *T. gondii* | CC-BY-4.0 | Hugging Face, spaCR |
| cpsam_v2 (Cellpose-SAM) | Segmentación celular generalista | Células en microscopía | no disponible en la información | `mouseland/cellpose-sam` |
| Cellpose (versiones previas) | Segmentación celular | Células en microscopía | no disponible en la información | Repositorio Cellpose |

La comparación cuantitativa con el modelo base no está disponible en el texto de la model card; solo se referencia una imagen de puntuaciones sin cifras. No se conocen otros modelos públicos específicos para segmentación de vacuolas parasitóforas de *Toxoplasma*.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.
- El ajuste está restringido a *Toxoplasma gondii* con marcaje DsRed o anti-Toxoplasma; su rendimiento en otras especies, cepas o modalidades de marcaje no está documentado.
- No se especifican métricas de rendimiento numéricas en el texto disponible, por lo que no se puede evaluar su precisión frente al modelo base sin consultar las imágenes de la model card.
- Riesgo de generalización limitada: al entrenarse con campos de una placa concreta de 384 pocillos, puede degradarse en condiciones de iluminación, microscopio o protocolo de tinción distintos.
- Licencia CC-BY-4.0: permite uso comercial y modificación con atribución al autor; conviene revisar los términos exactos y citar adecuadamente.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K, ni usarse para tareas de texto.
- La información sobre arquitectura interna, número de parámetros y requisitos de hardware es insuficiente para garantizar un despliegue en producción sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam-r7
- Modelo base Cellpose-SAM (cpsam_v2): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
