# jwieting/paraphrastic-archive-iclr2016

## Resumen

Este repositorio no contiene un modelo generativo, sino un archivo de preservación del material de evaluación y entrenamiento que acompanó al artículo "Towards Universal Paraphrastic Sentence Embeddings" (ICLR 2016), firmado por Wieting, Bansal, Gimpel y Livescu. El paquete reproduce el fichero `iclr-demo.zip` original alojado en el servidor del TTIC (Universidad de Chicago), que estaba a punto de desaparecer y solo era accesible mediante una línea de un script de instalación.

El contenido principal son vectores Paragram SL999 de 300 dimensiones sobre un vocabulario de 57.403 palabras, junto con 3.033.753 pares frasales de PPDB XL preprocesados que sirven como datos de entrenamiento, y las particiones canónicas de SST-2 y Annotated-PPDB para evaluación. No hay pesos de un modelo transformer ni pipeline de inferencia asociado: es material de archivo y de reproducción experimental para modelos de embeddings de oraciones basados en composición de vectores de palabras.

Su relevancia actual es fundamentalmente histórica y de reproducibilidad: permite reejecutar la verificación del modelo principal del artículo, Paragram-Phrase XXL, que se publica por separado, y documenta una familia de releases que en varios casos ya no es recuperable desde el host original. El repositorio ocupa unos 0,1 GB en Hugging Face y 343.280.902 bytes una vez descomprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | composicion de embeddings de palabras (Paragram SL993/999) con vectores de 300 dimensiones sobre vocabulario de 57.403 palabras |
| Parametros totales | no disponible (el archivo principal son vectores de palabras, no una red con recuento publicado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre frases de longitud variable; no se declara ventana de contexto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en texto plano (`paragram_sl999_small.txt`) |
| Idiomas soportados | no disponible; el vocabulario y PPDB XL son de origen ingles |
| Licencia | ppdb-derived (campo `license: other`, con `license_name: ppdb-derived` y referencia a LICENSE.md) |
| Formato de pesos | texto plano delimitado; el paquete completo es un zip con ocho entradas |

## Arquitectura y entrenamiento

El material archivado corresponde a la familia de modelos parafrásticos propuesta por Wieting et al. en ICLR 2016, que aprenden representaciones de frases componiendo vectores de palabras y optimizando la similitud coseno sobre pares paráfrasis extraídos de PPDB. Los vectores Paragram SL999 aquí incluidos cubren 57.403 palabras con 300 dimensiones y comparten espacio con los vectores de palabra Paragram, de modo que la composición posterior de una frase se puede hacer sin reentrenar.

Los datos de entrenamiento incluidos son 3.033.753 pares frasales de PPDB XL, ya preprocesados en `ppdb-xl-phrasal-preprocessed.txt`. Para evaluación se incluyen las particiones canónicas de SST-2 (67.349 frases de entrenamiento, 872 de desarrollo y 1.821 de test, en formato `sentence<TAB>label`) y las de Annotated-PPDB (260 pares de desarrollo y 1.000 de test). No se documentan detalles de destilación, RLHF ni ajuste por refuerzo en la model card aportada: el entrenamiento se centra en aprendizaje supervisado de similitud sobre paráfrasis.

## Capacidades

- Generación de vectores de oraciones mediante composición de vectores de palabras: no dispone de generación de texto autoregresiva.
- Similitud semántica y detección de paráfrasis entre frases, tarea principal para la que se entrenó.
- Clasificación de sentimiento a partir de las representaciones aprendidas, con las particiones SST-2 incluidas.
- Reproducción de experimentos del artículo de ICLR 2016 mediante el código del repositorio `jwieting/iclr2016`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modos de pensamiento extendido.
- Soporte multilingüe no disponible; el vocabulario y los pares PPDB son inglés.
- Capacidad de verificación de integridad: el paquete se acompaña de SHA-256 y de una pasada CRC completa sobre todas las entradas.

## Casos de uso

- Reproducción de resultados del artículo: copiar `ppdb-xl-phrasal-preprocessed.txt` en la ruta `demo/ppdb-xl-phrasal-preprocessed.txt` del repositorio `paragram-phrase-xxl` permite ejecutar de nuevo el script de verificación y comprobar la consistencia con las cifras publicadas.
- Búsqueda semántica y deduplicación de corpus en inglés: los vectores Paragram SL999 de 300 dimensiones sirven para calcular similitud coseno entre frases sin necesidad de un modelo neuronal grande, con coste de memoria muy bajo.
- Detección de paráfrasis y near-duplicates en pipelines de curación de datasets: los pares de Annotated-PPDB incluidos permiten evaluar heurísticas de umbral sobre la similitud coseno.
- Investigación sobre representaciones de frases: al ser material de archivo, permite comparar composiciones de embeddings de palabra con modelos posteriores sin depender de los hosts originales.
- Preservación de una familia de releases: los ficheros PPDB XL preprocesados son idénticos a los de `paraphrastic-archive-charagram`, lo que facilita reconstruir experimentos de un proyecto cuyos hosts originales ya no están operativos.
- Evaluación de sentimiento con SST-2: las tres particiones tabuladas permiten plantar un baseline sobre representaciones de oración sin ficheros externos.
- Auditoría de trazabilidad documental: el repositorio registra URL original, tamaño del fichero zip, fecha de verificación y SHA-256, útil para citar la procedencia de los datos en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio archivado no incluye cifras de rendimiento; las cifras del artículo deben consultarse en la publicación original (arXiv:1511.08198) o en el modelo principal `jwieting/paragram-phrase-xxl`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de vectores de palabras de 300 dimensiones sobre 57.403 entradas, la huella en memoria de los vectores es del orden de decenas de MB, apta para CPU.
- GPU recomendadas: no aplica para el uso de los vectores en inferencia; cualquier GPU o CPU es suficiente. El reentrenamiento sobre los 3,03 millones de pares de PPDB XL no tiene requisitos documentados en la model card.
- Cabe en cualquier GPU de consumo y en entornos sin GPU.
- Opciones de despliegue: no hay versión en vLLM, llama.cpp, Ollama ni TGI. El paquete se distribuye como zip de texto plano y se consume con código propio a partir de `jwieting/iclr2016`.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa aproximadamente 0,1 GB; descomprimido suma 343.280.902 bytes repartidos en ocho ficheros.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| `jwieting/paragram-phrase-xxl` | paragram frase | no disponible | no disponible | no disponible | embedding de frases |
| `jwieting/paraphrastic-archive-charagram` | archivo (Charagram) | no disponible | no disponible | no disponible | embeddings de palabra y frase con datos PPDB |
| `jwieting/paraphrastic-archive-paragramword` | archivo (Paragram word) | no disponible | no disponible | no disponible | vectores de palabra |
| este modelo | archivo | 57.403 vectores x 300 dim | no disponible | ppdb-derived | preservación y reproducción |

La comparativa con modelos generativos contemporáneos no es significativa: esta categoría trabaja sobre vectores estáticos y no sobre modelos autoregresivos.

## Limitaciones y advertencias

- Es un archivo de preservación, no un modelo listo para producción: no hay inferencias configurables, no hay pipeline declarado y no existe integración con frameworks estándar.
- Restricciones de licencia: el campo `license: other` con nombre `ppdb-derived` implica que los vectores derivan de PPDB XL, cuya licencia condiciona el uso comercial; conviene revisar `LICENSE.md` antes de cualquier despliegue comercial.
- Los ficheros `sentiment-train`, `sentiment-dev` y `sentiment-test` son de terceros (SST-2), con su propia licencia, distinta de los ficheros del autor.
- Los emparejamientos de paráfrasis de PPDB XL son extracciones automáticas y pueden incluir ruido semántico, sesgo de dominio (noticias) y pares falsos positivos.
- No se documentan idiomas soportados; el vocabulario, los datos de entrenamiento y las particiones de evaluación son en inglés.
- No hay datos de sesgos ni de tasas de alucinación publicados: el modelo no genera texto, por lo que el riesgo de alucinación procede de la recuperación realizada sobre los embeddings.
- El host original (`http://ttic.uchicago.edu/~wieting/`) está en retirada y responde con un stub de 198 bytes; cualquier reproducción debe usar las copias de Hugging Face.
- Repositorios con 0 descargas y 0 likes en el momento de la ficha: la validación por la comunidad es nula.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-iclr2016
- Modelo principal asociado: https://huggingface.co/jwieting/paragram-phrase-xxl
- Archivo Paragram word: https://huggingface.co/jwieting/paraphrastic-archive-paragramword
- Archivo Charagram: https://huggingface.co/jwieting/paraphrastic-archive-charagram
- Dataset Annotated-PPDB: https://huggingface.co/datasets/jwieting/annotated-ppdb
- Código del artículo: https://github.com/jwieting/iclr2016
- Artículo arXiv: https://arxiv.org/abs/1511.08198
- PPDB (Ganitkevitch et al., 2013): https://aclanthology.org/N13-1092/
- SST (Socher et al., 2013): https://aclanthology.org/D13-1170/
