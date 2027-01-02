# jwieting/paraphrastic-archive-iclr2016

## Resumen

`jwieting/paraphrastic-archive-iclr2016` es un archivo de preservación del release original `iclr-demo.zip` que acompanaba al articulo "Towards Universal Paraphrastic Sentence Embeddings" (Wieting, Bansal, Gimpel y Livescu, ICLR 2016). No es un modelo de lenguaje generativo ni un transformer: es un paquete de vectores de palabras y datos de entrenamiento y evaluacion empaquetados en un unico zip de 0,1 GB en el repositorio de Hugging Face.

El contenido principal son los vectores Paragram SL999 (300 dimensiones, 57.403 palabras), el corpus de 3.033.753 pares frasales de PPDB XL preprocesado, y los splits SST-2 y Annotated-PPDB empleados en el articulo. Su relevancia actual es exclusivamente de reproducibilidad historica: permite volver a ejecutar el script de verificacion de `jwieting/paragram-phrase-xxl`, el modelo principal del paper, que se distribuye por separado.

El repositorio se publico en diciembre de 2026 con etiquetas `archival` y `preservation`, no declara pipeline de inferencia y registra cero descargas y un like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de embeddings de palabras (Paragram SL999); no es una red neuronal generativa desplegable |
| Parametros totales | No disponible (el release son ficheros de vectores y datos, no pesos de un modelo end-to-end) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: son embeddings de palabras, sin ventana de contexto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el vocabulario esta en ingles) |
| Licencia | `other`, con `license_name: ppdb-derived` y enlace a `LICENSE.md` |
| Formato de pesos | Vectores en texto plano (`paragram_sl999_small.txt`, 234.175.505 bytes), empaquetados en un zip con datos TSV |

## Arquitectura y entrenamiento

El componente de vectores son los Paragram SL999: representaciones de 300 dimensiones para 57.403 palabras, entrenadas con un objetivo parafrastico supervisado sobre pares de frases de PPDB XL. La aproximacion del articulo parte de vectores Word2Vec inicializados y ajusta una proyeccion lineal (incluida la opcion de matriz de palabras del parseo SL999) para hacer que las frases parafrasicas queden proximas en el espacio de embeddings.

Los datos incluidos en el zip son el corpus de entrenamiento y evaluacion, no un checkpoint entrenado con RLHF ni DPO. `ppdb-xl-phrasal-preprocessed.txt` contiene 3.033.753 pares frasales preprocesados de PPDB XL; los splits de sentimiento corresponden a la particion canonica de SST-2 (67.349 lineas de entrenamiento, 872 de desarrollo, 1.821 de test, separadas por tabulador como `sentence<TAB>label`); Annotated-PPDB aporta 1.000 pares de test y 260 de desarrollo. El release original pesa 141 MB con SHA-256 `3a286b8a91a5816e1a7f6023ebf8b17baf0968fca293252aaa6c03889193534c`, con fecha de enero a febrero de 2016.

## Capacidades

- Representacion de palabras en espacios vectoriales de 300 dimensiones para similitud semantica y parafrasica.
- Calculo de similitud entre frases mediante composicion de embeddings de palabras (no mediante inferencia de un transformer).
- Reproduccion de los experimentos del articulo ICLR 2016 sobre PPDB y SST-2.
- Re-ejecucion del script de verificacion de `jwieting/paragram-phrase-xxl`, que espera `ppdb-xl-phrasal-preprocessed.txt` en su ruta `demo/`.
- No incluye generacion de texto, razonamiento, codigo, tool calling, capacidades de agente, vision ni audio.
- No es un modelo desplegable en pipelines de inferencia tipo vLLM, llama.cpp u Ollama.

## Casos de uso

- Reproducibilidad de investigacion: descargar el zip y ejecutar el codigo de `https://github.com/jwieting/iclr2016` para regenerar los resultados del articulo ICLR 2016 sobre PPDB XL y SST-2.
- Verificacion de `jwieting/paragram-phrase-xxl`: copiar `ppdb-xl-phrasal-preprocessed.txt` a `demo/ppdb-xl-phrasal-preprocessed.txt` del repositorio principal para que su script de verificacion pueda ejecutarse.
- Similitud semantica de palabras: cargar `paragram_sl999_small.txt` como matriz de embeddings de 300 dimensiones y calcular similitudes coseno entre terminos en ingles.
- Extraccion de caracteristicas para clasificacion de texto: usados como embeddings de entrada en clasificadores clasicos (SVM, regresion logistica) sobre tareas en ingles.
- Linea base historica en investigacion de embeddings: comparar aproximaciones modernas de embeddings de frases contra los resultados publicados en este release.
- Analisis de parafrasis con PPDB XL: utilizar los 3.033.753 pares frasales preprocesados como corpus para entrenar o evaluar modelos de parafrasis propios.
- Arqueologia de datasets: recuperar los splits exactos de SST-2 y Annotated-PPDB empleados en 2016 para auditorias de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo ICLR 2016 reporta evaluaciones de similitud semantica y SST-2, pero el repositorio no incluye una tabla de resultados y no se dispone de cifras verificables en la informacion proporcionada.

## Requisitos de hardware

- No requiere GPU para usarse: el release son ficheros de texto y datos.
- Los vectores Paragram SL999 (57.403 x 300 en float) ocupan aproximadamente 69 MB en memoria como matriz densa de 32 bits.
- El zip descomprimido ocupa 343.280.902 bytes, por lo que basta con menos de 1 GB de disco libre y RAM modesta para cargar los datos.
- No hay despliegue via vLLM, llama.cpp, Ollama o TGI porque no existe un modelo autoregresivo con pesos en safetensors o GGUF.
- Latencia y throughput no aplican; cualquier operacion se limita a lookup de embeddings y operaciones matriciales convencionales.

## Comparativa con modelos similares

| Aspecto | Este archivo | `jwieting/paragram-phrase-xxl` | `jwieting/charagram-archive` |
|---|---|---|---|
| Naturaleza | Archivo de vectores y datos | Modelo principal del paper (vectores entrenados usables) | Archivo con modelo Charagram |
| Licencia | ppdb-derived (`other`) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Uso directo | Requiere codigo externo para cargar | Uso directo con su script de verificacion | Uso directo con su script de verificacion |
| Contenido | Paragram SL999, PPDB XL, SST-2, Annotated-PPDB | Vectores parafrastricos entrenados | Vectores basados en caracteres y PPDB XL |

Alternativas fuera del ecosistema Wieting, como FastText o GloVe, son embeddings de palabras comparables funcionalmente, pero no se dispone de datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni atiende instrucciones; usarlo como si fuera un LLM daria resultados incorrectos.
- Los vectores cubren 57.403 palabras en ingles; cualquier termino fuera del vocabulario queda sin representacion.
- La licencia es `other` con nombre `ppdb-derived` y remite a `LICENSE.md`; el uso comercial depende de lo que ese fichero permita, por lo que hay que leerlo antes de redistribuir o emplear comercialmente los datos derivados de PPDB.
- Los splits SST-2 incluidos son de terceros y su atribucion corresponde a Socher et al. (2013) y al articulo original.
- El origen de datos PPDB XL arrastra las condiciones de uso de PPDB (Ganitkevitch et al., 2013).
- Es un archivo estatico de 2016 sin mantenimiento; no hay garantia de que su codigo asociado en GitHub permanezca actualizado frente a versiones modernas de Python.
- No hay informacion sobre sesgos, porque no se han auditado los vectores en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-iclr2016
- Articulo arXiv: https://arxiv.org/abs/1511.08198
- Codigo: https://github.com/jwieting/iclr2016
- Modelo principal del paper: https://huggingface.co/jwieting/paragram-phrase-xxl
- Archivo Charagram: https://huggingface.co/jwieting/charagram-archive
- Dataset Annotated-PPDB: https://huggingface.co/datasets/jwieting/annotated-ppdb
- PPDB: https://aclanthology.org/N13-1092/
- SST: https://aclanthology.org/D13-1170/
- URL original del release: http://ttic.uchicago.edu/~wieting/iclr-demo.zip
