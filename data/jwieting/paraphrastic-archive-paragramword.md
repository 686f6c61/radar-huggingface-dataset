# jwieting/paraphrastic-archive-paragramword

## Resumen

`jwieting/paraphrastic-archive-paragramword` es un repositorio de archivo publicado por John Wieting que preserva el fichero `paragram-word-demo.zip`, la release de entrenamiento que acompanaba al apendice del articulo "From Paraphrase Database to Compositional Paraphrase Model and Back" (TACL 2015). No es un modelo entrenado: el zip no contiene parametros entrenados, sino las dos entradas necesarias para reproducir el entrenamiento de los embeddings de palabras Paragram.

El contenido se reduce a dos ficheros de texto: `glove_small.txt` (226.553.688 bytes, vectores GloVe de terceros usados como inicializacion) y `ppdb-xl-lexical-preprocessed.txt` (3.457.109 bytes, 186.733 pares lexicos de palabras procedentes de PPDB XL). El total descomprimido es de 230.010.797 bytes y el repositorio en Hugging Face ocupa 0,1 GB.

Su relevancia es exclusivamente de preservacion y reproducibilidad: los vectores Paragram ya entrenados se publican de forma separada y usable en `jwieting/paragram-embeddings`. Este repositorio interesa a quien necesite reconstruir el pipeline original de 2015 con el mismo material de partida, no a quien quiera ejecutar inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: archivo de datos, no modelo. Contiene inicializacion GloVe y pares de entrenamiento PPDB para embeddings de palabras |
| Parametros totales | No disponible (el zip no contiene parametros entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (ficheros de texto plano) |
| Idiomas soportados | No disponible (los pares PPDB y GloVe son de origen ingles, pero no se declara) |
| Licencia | `other`, con nombre `ppdb-derived` (ver `LICENSE.md`); incluye material de terceros (GloVe) |
| Formato de pesos | No aplica: `.txt` plano (`glove_small.txt`, `ppdb-xl-lexical-preprocessed.txt`) dentro de un `.zip` |

## Arquitectura y entrenamiento

No hay arquitectura que describir en el sentido habitual: el repositorio es un archivo de datos. El pipeline al que pertenece entrena embeddings de palabras Paragram usando como inicializacion los vectores GloVe contenidos en `glove_small.txt` y como senal de entrenamiento 186.733 pares lexicos de palabras extraidos de PPDB XL, preprocesados en `ppdb-xl-lexical-preprocessed.txt`. La idea del trabajo original es ajustar los vectores GloVe hacia una representacion que acerque parafrasis lexicas, de modo que la similitud coseno entre palabras refleje relacion parafrastica y no solo coocurrencia.

Es importante senalar que este archivo contiene el conjunto *lexical* (pares de palabras). El conjunto *phrasal* de la misma release de PPDB aparece en otros repositorios del autor, `charagram-archive` e `iclr2016-archive`, y es una porcion distinta y mucho mayor. El codigo de entrenamiento esta en `https://github.com/jwieting/paragram-word`.

## Capacidades

- No es un modelo generativo: no produce texto, no razona y no soporta instrucciones.
- Uso previsto: servir de material de partida (inicializacion y datos) para entrenar embeddings de palabras Paragram.
- Proporciona 186.733 pares lexicos de parafrasis en ingles extraidos de PPDB XL como senal de supervision debil.
- Proporciona los vectores GloVe concretos empleados en la inicializacion del entrenamiento original, lo que permite reproducir exactamente las condiciones del articulo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles; el material es de origen ingles.
- Capacidad especial: verificabilidad y trazabilidad, al conservar la release original sin modificar, con URL de origen y hash SHA-256 publicados.

## Casos de uso

- Reproducibilidad de resultados academicos: cargar `glove_small.txt` como inicializacion y `ppdb-xl-lexical-preprocessed.txt` como conjunto de pares, ejecutar el codigo de `jwieting/paragram-word` y comprobar si se recuperan los vectores publicados en `jwieting/paragram-embeddings`; util para replicar el articulo de TACL 2015.
- Auditoria de linaje de datos: comparar el SHA-256 del zip (`1a257a47ed7033ac842662661426dfe9638d6009fcfaeb6397621e482705a468`) con copias locales para certificar que un experimento partio del material original.
- Investigacion en similitud lexica: usar los 186.733 pares PPDB XL como conjunto de evaluacion o de supervision para metodos de parafrasis lexica, sin depender de la descarga original de PPDB.
- Inicializacion de embeddings en proyectos propios: partir de los mismos vectores GloVe que el articulo para comparar de forma controlada variantes de ajuste fino con datos parafrasticos.
- Docencia en procesamiento de lenguaje natural: ilustrar el flujo completo datos-en-pares a representaciones vectoriales con un caso real, pequeno y bien documentado.
- Preservacion a largo plazo: mantener una copia independiente de la release original de enero de 2016 cuya URL de origen (`ttic.uchicago.edu`) puede desaparecer.
- Trazabilidad de licencias: el zip incluye material GloVe de terceros y pares derivados de PPDB, por lo que sirve para documentar las obligaciones de atribucion de un proyecto que reutilice estos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un archivo de datos y no un modelo evaluable; las metricas del articulo original no se reproducen en esta ficha.

## Requisitos de hardware

- VRAM: no aplica. No hay inferencia ni parametros; el material son ficheros de texto plano.
- GPU recomendadas: no aplica para el uso del archivo. El entrenamiento posterior con el codigo de `jwieting/paragram-word` puede ejecutarse en CPU o en GPU convencionales; no se especifican requisitos en la documentacion disponible.
- GPU de consumo: irrelevante; el cuello de botella es el almacenamiento y la memoria principal al cargar `glove_small.txt` (226 MB).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el contenido se usa descargando el zip y descomprimiendolo (230.010.797 bytes descomprimidos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Estado | Uso |
|---|---|---|---|---|
| `jwieting/paraphrastic-archive-paragramword` | GloVe small + 186.733 pares lexicos PPDB XL | 0,1 GB (repo) | Archivo de datos | Entrenamiento reproducible |
| `jwieting/paragram-embeddings` | Vectores Paragram entrenados | No disponible | Modelo usable | Inferencia y similitud |
| `jwieting/charagram-archive` | Conjunto phrasal de PPDB para Charagram | No disponible | Archivo de datos | Entrenamiento reproducible |
| `jwieting/iclr2016-archive` | Conjunto phrasal de PPDB (version ICLR 2016) | No disponible | Archivo de datos | Entrenamiento reproducible |

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia, generacion ni evaluacion directa; quien busque vectores debe acudir a `jwieting/paragram-embeddings`.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datos derivan de PPDB y de GloVe, con las limitaciones de cobertura y sesgo propias de esas fuentes.
- Riesgo de alucinacion: no aplica al no haber generacion de texto.
- Limitaciones de idioma: no se declara cobertura; el material PPDB y GloVe es de origen ingles.
- Restricciones de licencia: licencia `other` con nombre `ppdb-derived`; incluye GloVe de terceros, por lo que hay obligaciones de atribucion y posibles restricciones comerciales que deben revisarse en `LICENSE.md` antes de cualquier uso en produccion.
- El zip contiene el conjunto lexico de PPDB, no el phrasal; no debe confundirse con los archivos de `charagram-archive` o `iclr2016-archive`.
- Cero descargas y un solo "like" en el momento de la consulta: es un repositorio de preservacion, sin soporte ni mantenimiento activo.
- Los ficheros tienen fecha de enero de 2016; el contenido es el original y no ha recibido actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paragram-embeddings-less-repo (repositorio de archivo: https://huggingface.co/jwieting/paraphrastic-archive-paragramword)
- Vectores entrenados: https://huggingface.co/jwieting/paragram-embeddings
- Repositorios relacionados: https://huggingface.co/jwieting/charagram-archive y https://huggingface.co/jwieting/iclr2016-archive
- Codigo de entrenamiento: https://github.com/jwieting/paragram-word
- Articulo (TACL 2015): https://aclanthology.org/Q15-1025/
- Erratum del articulo: https://aclanthology.org/Q15-1025e1.pdf
- URL original del archivo: http://ttic.uchicago.edu/~wieting/paragram-word-demo.zip
