# jwieting/iclr2016-archive

## Resumen

`jwieting/iclr2016-archive` es un repositorio de preservación que empaqueta el fichero `iclr-demo.zip`, la release original que acompañaba al artículo "Towards Universal Paraphrastic Sentence Embeddings" (Wieting, Bansal, Gimpel y Livescu, ICLR 2016). No es un modelo en el sentido habitual: es un archivo histórico de 0,1 GB que contiene vectores de embeddings de frases y palabras entrenados, el corpus de entrenamiento y los conjuntos de evaluación asociados al paper.

El contenido principal es `paragram_sl999_small.txt`, un fichero de vectores Paragram SL999 de 300 dimensiones sobre 57.403 palabras, junto con 3.033.753 pares frasales de PPDB XL y las particiones canónicas de SST-2 (67.349 / 872 / 1.821 líneas). El modelo principal del artículo, Paragram-Phrase XXL, se publica por separado en `jwieting/paragram-phrase-xxl`.

Su relevancia es fundamentalmente arqueológica y de reproducibilidad: el webspace original de TTIC está siendo desmantelado y este artefacto solo era accesible desde una línea de un script de shell, por lo que los inventarios basados en `index.html` lo pasaban por alto. La licencia es `ppdb-derived`, derivada de PPDB, lo que impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (vectores de embeddings; el paper describe una red de tipo Paragram) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (fichero de texto plano con vectores) |
| Idiomas soportados | no disponible |
| Licencia | ppdb-derived (license: other) |
| Formato de pesos | texto plano (`paragram_sl999_small.txt`, 234.175.505 bytes) |

## Arquitectura y entrenamiento

El artículo de ICLR 2016 propone vectores de embeddings de frases entrenados sobre pares de paráfrasis de PPDB XL (3.033.753 pares frasales en la versión preprocesada incluida en el zip). La variante Paragram SL999 corresponde al modelo entrenado con la función de pérdida y configuración descritas en el paper; el fichero incluido cubre 57.403 palabras con vectores de 300 dimensiones.

No se dispone en la información proporcionada de detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset más allá de PPDB XL, ni sobre si se aplicó RLHF o DPO (no procede en un modelo de embeddings de 2016). Los conjuntos SST-2 incluidos son la partición canónica tabulada como `sentence<TAB>label`.

## Capacidades

- Representación de frases y palabras como vectores densos de 300 dimensiones.
- Similitud semántica entre frases y paráfrasis (tarea principal del artículo).
- Clasificación de sentimiento sobre SST-2 como evaluación estándar.
- Evaluación de pares de paráfrasis con Annotated-PPDB (splits dev y test incluidos).
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de resultados del paper: usar los vectores incluidos y las particiones SST-2 para verificar las cifras publicadas en ICLR 2016.
- Investigación en embeddings de frases: punto de partida histórico para comparar métodos modernos de sentence embeddings frente a Paragram SL999.
- Re-entrenamiento de `paragram-phrase-xxl`: el fichero `ppdb-xl-phrasal-preprocessed.txt` es exactamente el que la card de `paragram-phrase-xxl` indica que hay que colocar en `demo/ppdb-xl-phrasal-preprocessed.txt` para ejecutar su script de verificación.
- Evaluación de paráfrasis: los splits Annotated-PPDB dev (260 pares) y test (1.000 pares) permiten medir precisión en detección de paráfrasis.
- Archivística y preservación: mantener una copia verificada (SHA-256 registrado) de un artefacto cuyo host original está desapareciendo.
- Docencia: ejemplo histórico de cómo se entrenaban embeddings de frases antes de la era de los transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni equivalentes; el artículo original sí reporta resultados en SST-2 y Annotated-PPDB, pero no están reproducidos en la información proporcionada.

## Requisitos de hardware

- Inferencia: no aplica en el sentido de un LLM; el uso típico es cargar el fichero de vectores en memoria (234 MB de texto plano) para búsquedas de similitud.
- VRAM estimada: no disponible; los vectores pueden residir en CPU o GPU según el pipeline de uso.
- GPU recomendadas: no disponible; para operaciones de similitud a escala, cualquier GPU consumer (RTX 4090, etc.) es suficiente, pero no hay recomendación oficial.
- Cabe en consumer GPU: sí, con amplio margen, dado el tamaño del fichero.
- Opciones de despliegue: no disponible; no hay integración con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jwieting/iclr2016-archive | Archivo de vectores Paragram SL999 | no aplica | ppdb-derived | HF, 0 descargas |
| jwieting/paragram-phrase-xxl | Modelo principal del paper | no aplica | no disponible | HF, publicado aparte |
| jwieting/paragram-word-archive | Archivo hermano (word demo) | no aplica | no disponible | HF |
| jwieting/charagram-archive | Archivo hermano (charagram) | no aplica | no disponible | HF |

## Limitaciones y advertencias

- Es un archivo histórico, no un modelo listo para producción; no tiene pipeline asignado en Hugging Face.
- La licencia `ppdb-derived` restringe el uso comercial y exige citar PPDB (Ganitkevitch et al., 2013) y SST (Socher et al., 2013).
- Los ficheros SST-2 incluidos son de terceros; su uso está sujeto a las condiciones originales de SST.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación (no es generativo).
- El webspace original de TTIC está siendo desmantelado; este repositorio es una copia de preservación con SHA-256 verificado el 29 de diciembre de 2026.
- El artefacto solo era accesible desde una línea de un script de shell, no desde páginas de índice; su descubrimiento depende de este repositorio.

## Enlaces

- Repositorio HF: https://huggingface.co/jwieting/iclr2016-archive
- Modelo principal: https://huggingface.co/jwieting/paragram-phrase-xxl
- Archivo hermano (word): https://huggingface.co/jwieting/paragram-word-archive
- Archivo hermano (charagram): https://huggingface.co/jwieting/charagram-archive
- Annotated-PPDB: https://huggingface.co/datasets/jwieting/annotated-ppdb
- Paper (arXiv): https://arxiv.org/abs/1511.08198
- Código: https://github.com/jwieting/iclr2016
- PPDB: https://aclanthology.org/N13-1092/
- SST: https://aclanthology.org/D13-1170/
