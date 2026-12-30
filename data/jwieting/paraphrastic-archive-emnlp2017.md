# jwieting/paraphrastic-archive-emnlp2017

## Resumen

`jwieting/paraphrastic-archive-emnlp2017` no es un modelo ejecutable, sino un paquete de archivo publicado en Hugging Face que preserva el fichero `emnlp2017-demo.zip`, el material suplementario del articulo "Learning Paraphrastic Sentence Embeddings from Back-Translated Bitext" (Wieting, Mallinson y Gimpel, EMNLP 2017). El paquete contiene los recursos que el script `setup.sh` del repositorio original de GitHub descargaba desde el espacio web de la Universidad Carnegie Mellon: el fichero `giga.fr`, el fichero de embeddings `paragram_sl999_small.txt` y las particiones dev y test de Annotated-PPDB (5 ficheros, 1,38 GB descomprimidos).

El objeto de investigacion subyacente son los embeddings de frases "parafrasticos" entrenados a partir de bitexto generado por traduccion inversa: representaciones vectoriales de frases que aproximan la parafrasis mediante supervision debil obtenida al traducir frases de un idioma a otro y de vuelta al original. Es relevante ahora por una razon estrictamente de reproducibilidad: los artefactos originales vivian en webspace universitario, una release hermana de la misma familia (`paraphrase-at-scale.zip`) ya habia desaparecido, y los modelos asociados son de la epoca de Theano y no cargan en Python actual.

El repositorio se limita a custodiar el fichero: 240 MB comprimidos, 0,2 GB de tamano de repo en Hugging Face, con verificacion de SHA-256 (`a71ecef7e1c247dd28e70a1939b13e1744a70a82ac1deea6702b105e7ef10dce`), comprobacion de `Content-Length` y un `unzip -t` completo sobre todos los miembros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings de frases de la epoca de Theano (no ejecutable en Python actual); no disponible el detalle exacto de la arquitectura en la informacion proporcionada |
| Parametros totales | No disponible (el repositorio no contiene pesos de modelo, solo el paquete demo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo generativo; el material son embeddings de frases) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en los metadatos de Hugging Face; el paquete incluye el fichero `giga.fr` (datos en frances) y el articulo trabaja con pares de idiomas |
| Licencia | `ldc-gigaword` (etiqueta de Hugging Face: `other`, `license_name: ldc-gigaword`, ver `LICENSE.md` en el repo) |
| Formato de pesos | No hay pesos: el repo contiene un ZIP con los ficheros `giga.fr`, `paragram_sl999_small.txt` y las particiones dev y test de Annotated-PPDB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente. Lo que si documenta la model card es el articulo de referencia: aprendizaje de embeddings de frases parafrasticos a partir de bitexto generado por traduccion inversa (back-translated bitext), con evaluacion sobre la particion Annotated-PPDB. El autor indica que los modelos que acompanan al paquete son de la epoca de Theano y no cargan en versiones actuales de Python, por lo que no existe un artefacto de inferencia funcional dentro de este repositorio.

Tampoco hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas de decodificacion. El unico material de entrenamiento o evaluacion directamente contenido en el paquete son el fichero `giga.fr` y las particiones dev y test de Annotated-PPDB, junto con el fichero de embeddings preentrenados `paragram_sl999_small.txt`.

## Capacidades

- El repositorio no expone un modelo capaz de generar texto, razonar ni ejecutar codigo: es un archivo de ficheros.
- El objeto de investigacion preservado son embeddings de frases orientados a similitud semantica y deteccion/representacion de parafrasis.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- El articulo trabaja con bitexto de traduccion inversa y el paquete incluye datos en frances (`giga.fr`), lo que sugiere cobertura multilingue en la investigacion original; no hay lista de idiomas confirmada.
- No se documentan capacidades de vision, audio, modo thinking ni otras capacidades especiales.

## Casos de uso

- Reproduccion historica de resultados academicos: recuperar el paquete exacto que espera `setup.sh` de `jwieting/emnlp2017` para replicar la evaluacion sobre las particiones dev y test de Annotated-PPDB del articulo EMNLP 2017.
- Auditoria de artefactos de investigacion: el repositorio permite verificar integridad (SHA-256, byte count y `unzip -t`) de un fichero que dependia de webspace universitario, util en trabajos de preservacion de ciencia reproducible.
- Estudio de embeddings parafrasticos: investigadores que analicen la familia de embeddings de frases basados en traduccion inversa pueden usar `paragram_sl999_small.txt` como objeto de comparacion, con la salvedad de que no hay cargador actualizado en el repo.
- Docencia en procesamiento del lenguaje natural: como ejemplo real de paquete de investigacion que deja de ser ejecutable al cambiar el stack (Theano) y de un caso de fuga de enlaces donde un HTTP 200 sirve una homepage en lugar del fichero.
- Comparacion de evaluaciones de parafrasis: el paquete incluye las particiones de Annotated-PPDB usadas en el paper, lo que facilita usar los mismos splits si se quiere comparar con resultados historicos.
- Gestion de riesgos en laboratorios de investigacion: el repo sirve de modelo de una estrategia de archivo con mirrors, verificacion criptografica y documentacion de procedencia (URL original, tamano, fecha de verificacion).
- Construccion de pipelines de checkpoint de datasets: los ficheros de datos preservados (`giga.fr`, splits de Annotated-PPDB) pueden integrarse en pipelines propios de preparacion de datos con registro de hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de integridad del fichero: 240 MB comprimidos, 1,38 GB descomprimidos, SHA-256 `a71ecef7e1c247dd28e70a1939b13e1744a70a82ac1deea6702b105e7ef10dce`, verificado frente al `Content-Length` del servidor y con `unzip -t` completo.

## Requisitos de hardware

- No aplica inferencia con GPU: el repositorio no contiene pesos ejecutables y los modelos originales son de la epoca de Theano.
- VRAM estimada: no aplica.
- GPU recomendadas: no aplica; el paquete se maneja como fichero (descarga, descompresion y verificacion de hash).
- Cabe en GPU consumer: no aplica, no hay modelo que cargar.
- Almacenamiento: 240 MB comprimidos; 1,38 GB descomprimidos.
- Opciones de despliegue: ninguna de las habituales (vLLM, llama.cpp, Ollama, TGI) es aplicable a este repositorio; el uso previsto es la descarga y verificacion del ZIP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / recurso | Tipo | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `jwieting/paraphrastic-archive-emnlp2017` | Archivo de paquete demo (no ejecutable) | 0,2 GB en repo; 240 MB zip; 1,38 GB descomprimido | No disponible | `ldc-gigaword` | Preservado, artifactos en Theano caducado |
| `paraphrase-at-scale.zip` (misma familia, host de un colaborador) | Archivo de release | No disponible | No aplica | No disponible | Desparecido: la URL devolvia HTTP 200 con una homepage; sobrevive por copias locales |
| `paragram_sl999_small.txt` (incluido en este paquete) | Fichero de embeddings preentrenados | No disponible | No aplica | `ldc-gigaword` | Contenido dentro del ZIP |
| Otros repositorios de embeddings de frases de la misma epoca | Modelos ejecutables en frameworks actuales | No disponible | No aplica | No disponible | No disponible como comparativa detallada en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo funcional: la propia model card advierte "This is an archive, not a working model". No debe intentarse cargarlo como pipeline de Hugging Face; el campo `pipeline` aparece como no disponible.
- Los modelos asociados son de la epoca de Theano y no cargan en Python actual, por lo que reproducir la demo original exige reconstruir un entorno antiguo.
- Licencia `ldc-gigaword` a traves de `LICENSE.md` (campo `license: other`): condiciones asociadas a material derivado de LDC Gigaword; revisar el fichero de licencia antes de cualquier uso, en especial comercial.
- No se listan idiomas soportados en los metadatos, pese a que el paquete incluye el fichero `giga.fr`.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad, porque no hay modelo generativo que evaluar.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face a fecha de la actualizacion (2026-12-30), lo que indica que su funcion es de custodia y no de consumo masivo.
- Riesgo de confundir el paquete con un checkpoint listo para uso en produccion: cualquier integracion debe limitarse a la obtencion de los ficheros de datos y embeddings tras validar el SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-emnlp2017
- Articulo (ACL Anthology): https://aclanthology.org/D17-1026/
- Repositorio de codigo original: https://github.com/jwieting/emnlp2017
- URL original del paquete (referenciada en la model card): http://www.cs.cmu.edu/~jwieting/emnlp2017-demo.zip
- Fichero de licencia en el repo: https://huggingface.co/jwieting/paraphrastic-archive-emnlp2017/blob/main/LICENSE.md
