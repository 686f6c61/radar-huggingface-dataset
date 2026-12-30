# jwieting/paragram-word-archive

## Resumen

`jwieting/paragram-word-archive` no es un modelo, sino un archivo de preservación publicado en Hugging Face el 29 de diciembre de 2026 por John Wieting (TTIC, Universidad de Chicago). Contiene la copia exacta de `paragram-word-demo.zip`, la release de entrenamiento que acompañaba el apéndice del artículo *From Paraphrase Database to Compositional Paraphrase Model and Back* (TACL 2015). El zip no incluye parámetros entrenados: es el material de entrada al entrenamiento, es decir, una inicialización (vectores GloVe) y un conjunto de datos de pares léxicos extraídos de PPDB XL.

El problema que resuelve es la desaparición de artefactos de investigación: el fichero solo era accesible a través de una línea dentro de un script de shell (`setup.sh` del repositorio `jwieting/paragram-word`), por lo que ningún índice web lo había capturado. Además, la webspace original de TTIC está siendo desmantelada y la página que listaba las descargas ya es un stub de 198 bytes con un meta-refresh. La relevancia actual es, por tanto, de preservación y reproducibilidad, no de inferencia.

Los embeddings Paragram entrenados se publican por separado y de forma utilizable en `jwieting/paragram-embeddings`; esta release debe tratarse únicamente como fuente de datos y como inicialización para reproducir el entrenamiento original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; archivo de datos de entrenamiento) |
| Parametros totales | no disponible (el zip no contiene parámetros entrenados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (los datos son pares de palabras en inglés de PPDB XL, según el artículo de origen) |
| Licencia | other / ppdb-derived (ver `LICENSE.md` en el repo) |
| Formato de pesos | txt plano: `glove_small.txt` (226.553.688 B) y `ppdb-xl-lexical-preprocessed.txt` (3.457.109 B) |

Metadatos del repositorio:

| Campo | Valor |
|---|---|
| ID | jwieting/paragram-word-archive |
| Autor | jwieting |
| Tamaño del repo | 0,1 GB (87.931.374 bytes comprimidos; 230.010.797 bytes desempaquetados) |
| SHA-256 del zip | 1a257a47ed7033ac842662661426dfe9638d6009fcfaeb6397621e482705a468 |
| Fecha de aseguramiento | 29 de diciembre de 2026 |
| Fecha de los ficheros internos | enero de 2016 |
| Descargas / likes | 0 / 0 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal en esta release: el zip contiene dos ficheros de texto. El primero, `glove_small.txt` (226,55 MB), son los vectores GloVe de terceros utilizados para inicializar el entrenamiento. El segundo, `ppdb-xl-lexical-preprocessed.txt` (3,46 MB), son 186.733 pares léxicos de palabras de PPDB XL que constituyen el conjunto de entrenamiento.

Según el artículo de TACL 2015, el método Paragram aprende representaciones de palabras inicializadas con GloVe y las ajusta para que las paráfrasis queden próximas en el espacio de embeddings, lo que después permite construir un modelo composicional de paráfrasis a nivel de frase. Este archivo corresponde al subconjunto *lexical* (pares de palabras); el subconjunto *phrasal* de la misma release de PPDB es mucho mayor y está archivado en `charagram-archive` e `iclr2016-archive`.

Destaca la propia metodología de preservación: en el momento de la descarga se verificó de tres formas (recuento de bytes frente al `Content-Length` del servidor, `unzip -t` sobre todos los miembros del zip y el SHA-256 indicado). La verificación está documentada en la model card, junto con el aviso de que `paraphrase-at-scale.zip`, de la misma familia, no pudo capturarse íntegramente porque su host devolvía HTTP 200 con una página de inicio en lugar de un 404.

## Capacidades

- Almacenamiento y redistribución verificable de un artefacto de investigación de 2016 que de otro modo se habría perdido.
- Proporciona la inicialización GloVe exacta y el conjunto de 186.733 pares léxicos de PPDB XL necesarios para reproducir el entrenamiento de los embeddings Paragram.
- Sirve de punto de partida para experimentos de paráfrasis léxica y de aprendizaje de representaciones de palabras con pares de paráfrasis.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni modo de pensamiento: no hay modelo que invocar.
- Idiomas soportados: no disponibles en la model card; los datos de PPDB XL son pares de palabras en inglés.
- No incluye servidor de inferencia, tokenizador ni código de entrenamiento: el código está en el repositorio `jwieting/paragram-word`.

## Casos de uso

- Reproducibilidad de resultados académicos: descargar el zip, verificar el SHA-256 y usar `glove_small.txt` como inicialización y `ppdb-xl-lexical-preprocessed.txt` como conjunto de entrenamiento para reconstruir los vectores Paragram del artículo de TACL 2015.
- Preservación de datos en laboratorios: mantener una copia local y verificable del artefacto antes de que la webspace de TTIC desaparezca por completo, tal como documenta la model card.
- Estudio de metodologías de archivo: usar este repositorio como ejemplo de verificación en tres pasos (Content-Length, CRC con `unzip -t`, SHA-256) aplicable a otros artefactos huérfanos alojados en páginas universitarias.
- Investigación sobre paráfrasis léxica: entrenar o evaluar modelos que aprendan a ordenar pares de palabras por similitud parafrástica a partir de los 186.733 pares de PPDB XL incluidos.
- Construcción de benchmarks propios: emplear los pares léxicos como conjunto de desarrollo para tareas de similitud de palabras o de identificación de paráfrasis, combinándolo con los embeddings ya publicados en `jwieting/paragram-embeddings`.
- Auditoría de licencias de datos derivados: analizar el `LICENSE.md` para determinar qué restricciones impone la procedencia PPDB a los vectores GloVe de terceros incluidos en el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no tratarse de un modelo entrenado, no existen métricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación de rendimiento asociadas a este repositorio.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene un modelo que ejecutar.
- GPU: ninguna requerida para descargar o inspeccionar los ficheros. Para reentrenar Paragram a partir de estos datos haría falta GPU, pero el artículo y la model card no especifican configuración de entrenamiento.
- GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (no procede vLLM, llama.cpp, Ollama ni TGI). El acceso se realiza descargando el repositorio y descomprimiendo el zip con `unzip`.
- Espacio en disco: unos 0,1 GB para el repositorio comprimido y 230.010.797 bytes para su contenido desempaquetado.
- Latencia y throughput: no aplica.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Contenido | Licencia | Estado |
|---|---|---|---|---|
| `jwieting/paragram-word-archive` | Archivo de datos | GloVe inicial (226,55 MB) + 186.733 pares léxicos PPDB XL (3,46 MB) | ppdb-derived | Archivado el 29/12/2026 |
| `jwieting/paragram-embeddings` | Embeddings entrenados | Vectores Paragram utilizables | no disponible | Publicado como modelo usable |
| `jwieting/charagram-archive` | Archivo de datos | Conjunto phrasal de PPDB XL | no disponible | Archivo de la misma colección |
| `jwieting/iclr2016-archive` | Archivo de datos | Conjunto phrasal de PPDB XL (release ICLR 2016) | no disponible | Archivo de la misma colección |

La comparación con modelos de lenguaje no tiene sentido en este caso: ninguno de los artefactos listados es un modelo de inferencia. La única alternativa operativa para usar representaciones de palabras es `jwieting/paragram-embeddings`, que contiene los vectores ya entrenados en lugar de los datos de entrada.

## Limitaciones y advertencias

- No es un modelo: no contiene parámetros entrenados y no puede usarse para inferencia, generación ni evaluación de texto.
- La licencia es `other` con nombre `ppdb-derived`; las condiciones concretas están en el `LICENSE.md` del repositorio y deben revisarse antes de cualquier uso comercial o de redistribución. `glove_small.txt` es un fichero de terceros con su propia licencia, independiente de la de los datos PPDB.
- Los idiomas soportados no están declarados en la model card; los datos proceden de PPDB XL, que es un recurso en inglés.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentación más allá de la model card: no hay comunidad, issues ni soporte asociado.
- La proveniencia depende de la webspace de TTIC, que está siendo desmantelada; el contenido ya está asegurado en el Hub, pero el enlace original puede dejar de funcionar.
- No hay datos de sesgos, alucinación ni rendimiento porque no existe un modelo que los produzca; los sesgos potenciales residirían en los pares léxicos de PPDB y en los vectores GloVe de inicialización.
- La lista de autores del artículo requiere cuidado: ACL Anthology lista cuatro, pero el propio artículo tiene una fe de errores (`Q15-1025e1.pdf`) que añade a Dan Roth como quinto autor; la cita correcta es la del BibTeX de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jwieting/paragram-word-archive
- Embeddings Paragram entrenados: https://huggingface.co/jwieting/paragram-embeddings
- Archivo charagram: https://huggingface.co/jwieting/charagram-archive
- Archivo ICLR 2016: https://huggingface.co/jwieting/iclr2016-archive
- Código: https://github.com/jwieting/paragram-word
- Artículo (ACL Anthology): https://aclanthology.org/Q15-1025/
- Fe de errores del artículo: https://aclanthology.org/Q15-1025e1.pdf
- URL original del zip: http://ttic.uchicago.edu/~wieting/paragram-word-demo.zip
- Licencia en el repositorio: LICENSE.md (referenciado como `license_link`)
