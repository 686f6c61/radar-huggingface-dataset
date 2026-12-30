# jwieting/paraphrastic-archive-paragramword

## Resumen

`jwieting/paraphrastic-archive-paragramword` no es un modelo entrenado, sino un archivo de preservación del material de entrada con el que se entrenaron los embeddings de palabras Paragram presentados en el apéndice de «From Paraphrase Database to Compositional Paraphrase Model and Back» (TACL, 2015). El paquete contiene dos ficheros: las vectorizaciones GloVe empleadas como inicialización (`glove_small.txt`, 226.553.688 bytes, de terceros) y 186.733 pares léxicos de paráfrasis procedentes de PPDB XL (`ppdb-xl-lexical-preprocessed.txt`, 3.457.109 bytes). No incluye parámetros entrenados.

Su relevancia actual es exclusivamente de preservación: el artefacto original (`http://ttic.uchicago.edu/~wieting/paragram-word-demo.zip`, SHA-256 `1a257a47ed7033ac842662661426dfe9638d6009fcfaeb6397621e482705a468`) yacía únicamente en un servidor universitario ya en desinstalación (la página del autor es un stub de 198 bytes con meta-refresh) y solo era referenciado desde una línea de `setup.sh` en el repositorio `jwieting/paragram-word`. Fue recuperado el 29 de diciembre de 2026 tras verificar el tamaño contra `Content-Length`, pasar un `unzip -t` completo y comprobar el SHA-256.

Quien necesite los vectores entrenados y utilizables debe acudir a `jwieting/paragram-embeddings`; este repositorio es solo el conjunto de inicialización y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (archivo de datos: vectores GloVe de inicialización + pares léxicos PPDB XL) |
| Parametros totales | no disponible (el paquete no contiene parámetros entrenados) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no declarados; los pares PPDB XL son mayoritariamente en inglés) |
| Licencia | `other` / `ppdb-derived` (ver `LICENSE.md`; los vectores GloVe son de terceros) |
| Formato de pesos | ficheros de texto plano dentro de un ZIP (`glove_small.txt`, `ppdb-xl-lexical-preprocessed.txt`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura de red: es el corpus de entrada de un procedimiento de ajuste de embeddings de palabras. La inicialización son los vectores GloVe (etiquetados como `Glove small`), y el conjunto de entrenamiento son 186.733 pares léxicos de paráfrasis extraídos de PPDB XL, preprocesados. El método Paragram, descrito en el artículo de TACL 2015, ajusta los embeddings para que las representaciones de sinónimos o paráfrasis léxicas queden próximas en el espacio vectorial, manteniendo la información distribucional de la inicialización.

Conviene señalar que este paquete corresponde a la porción *léxica* de PPDB XL (pares de palabras). La porción *frásica*, de mayor tamaño, se distribuyó por separado y se conserva en los repositorios hermanos `jwieting/paraphrastic-archive-charagram` y `jwieting/paraphrastic-archive-iclr2016`. El paquete descomprimido ocupa 230.010.797 bytes en dos ficheros fechados en enero de 2016.

## Capacidades

- No es un modelo generativo ni de inferencia: no soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- Uso previsto: servir de inicialización y de conjunto de entrenamiento reproducible para reproducir los embeddings Paragram.
- Los pares léxicos de PPDB XL pueden emplearse como recurso de paráfrasis léxica para experimentos de similitud o normalización semántica de tokens.
- No dispone de plantilla de chat, tokenizador, modo de razonamiento ni capacidades multilingües declaradas.
- No se ha publicado pipeline ni tarea asociada en el Hub.

## Casos de uso

- Reproducibilidad de investigación: descargar el ZIP y ejecutar `setup.sh` del repositorio `jwieting/paragram-word`, que apunta exactamente a esta URL, para regenerar los embeddings Paragram de 2015 con los mismos datos de entrada.
- Archivística y preservación digital: conservar como copia verificable (SHA-256 documentado) un artefacto que hasta diciembre de 2026 solo existía en un host universitario en proceso de desmantelamiento.
- Auditoría de linaje de modelos: rastrear qué datos de inicialización y entrenamiento alimentaron los embeddings Paragram y comparar su procedencia con la de otros artefactos de la familia.
- Extracción de recursos léxicos: parsear `ppdb-xl-lexical-preprocessed.txt` para obtener 186.733 pares de palabras relacionadas y construir tesauros o listas de normalización en pipelines de PLN clásicos.
- Inicialización de embeddings en entornos con presupuesto computacional reducido: usar `glove_small.txt` como punto de partida para ajustes sobre vocabularios específicos de dominio, siempre respetando la licencia de terceros.
- Experimentos académicos de comparación: reproducir las condiciones de evaluación del artículo TACL 2015 frente a otros métodos de embeddings de la misma época.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: no aplica, el repositorio no contiene parámetros entrenados ni código de inferencia.
- Carga de datos: el ZIP original ocupa 87,5 MB (87.931.374 bytes) y 230 MB descomprimido; cabe en cualquier máquina con ~250 MB de disco libre. La carga de `glove_small.txt` (226 MB de texto) requiere aproximadamente 1-2 GB de RAM si se materializa como matriz de floats.
- GPU: innecesaria para almacenar o inspeccionar el archivo; el ajuste de embeddings que permite realizar puede hacerse en CPU o en cualquier GPU consumer (RTX 3060 en adelante) por el reducido tamaño del vocabulario.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el acceso es por descarga directa del ZIP y lectura de ficheros de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jwieting/paraphrastic-archive-paragramword` | Archivo de datos | GloVe small + 186.733 pares léxicos PPDB XL | ppdb-derived (con GloVe de terceros) | Hugging Face, 29/12/2026 |
| `jwieting/paragram-embeddings` | Embeddings entrenados | Vectores Paragram utilizables | no disponible en la informacion | Hugging Face |
| `jwieting/paraphrastic-archive-charagram` | Archivo de datos | Porción frásica de PPDB XL (Charagram) | no disponible en la informacion | Hugging Face |
| `jwieting/paraphrastic-archive-iclr2016` | Archivo de datos | Porción frásica de PPDB XL (ICLR 2016) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No es un modelo: cualquier intento de cargarlo como checkpoint, de pasarlo a un motor de inferencia o de integrarlo en una plataforma de despliegue fallará por ausencia de parámetros.
- Mezcla de licencias: `glove_small.txt` es material de terceros bajo su propia licencia, distinta de la licencia `ppdb-derived` del paquete; es obligatorio revisar `LICENSE.md` antes de cualquier uso, especialmente comercial.
- La licencia PPDB puede imponer restricciones derivadas de las fuentes originales de paráfrasis; no se detallan en la información disponible, por lo que el uso comercial debe considerarse no verificado.
- Cobertura lingüística no declarada; PPDB XL es un recurso en inglés, por lo que los pares léxicos no son aprovechables para otros idiomas.
- Los ficheros tienen fecha de enero de 2016: cualquier comparación de resultados con modelos actuales de embeddings (subword, contextuales o neuronales densos modernos) no será equivalente en condiciones ni en rendimiento.
- El artefacto hermano `paraphrase-at-scale.zip` no se llegó a recuperar según la propia model card: devolvía HTTP 200 con una página de inicio y el Internet Archive nunca capturó el fichero real, de modo que puede faltar contexto experimental de la misma familia.
- El artículo original tiene una errata de autoría: la metadata de ACL Anthology lista cuatro autores, pero debe citarse con cinco (incluyendo a Dan Roth), según el erratum oficial.
- Sin cuantizaciones, sin tokenizador, sin contexto y sin benchmarks: ninguna ficha de evaluación de rendimiento es aplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jwieting/paraphrastic-archive-paragramword
- Embeddings entrenados (Paragram): https://huggingface.co/jwieting/paragram-embeddings
- Archivo hermano Charagram: https://huggingface.co/jwieting/paraphrastic-archive-charagram
- Archivo hermano ICLR 2016: https://huggingface.co/jwieting/paraphrastic-archive-iclr2016
- Código: https://github.com/jwieting/paragram-word
- Artículo TACL 2015: https://aclanthology.org/Q15-1025/
- Erratum del artículo: https://aclanthology.org/Q15-1025e1.pdf
- URL original del artefacto: http://ttic.uchicago.edu/~wieting/paragram-word-demo.zip
