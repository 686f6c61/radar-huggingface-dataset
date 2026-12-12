# MHamdan/HAND-models

## Resumen

HAND (Hierarchical Attention Network for Multi-Scale Handwritten Document Recognition and Layout Analysis) es un conjunto de sistemas de inferencia para reconocimiento de texto manuscrito y análisis de maquetación de documentos, publicado por Mohammed Hamdan, Abderrahmane Rahiche y Mohamed Cheriet en el repositorio MHamdan/HAND-models. No se trata de un unico modelo fundacional, sino de un paquete de reconocedores y componentes auxiliares (localizadores de linea y parrafo, modelo de orden de lectura, divisor de paginas y un reescritor opcional N-best) entrenados por corpus. Los reconocedores leen lineas de texto; una etapa documental factorizada gestiona parrafos y paginas completas.

El paquete cubre cuatro corpus historicos y modernos: READ 2016 (aleman de la Edad Moderna temprana, 1470-1805), RIMES 2011 (frances), IAM con particion RWTH (ingles) y KHATT (arabe). Cada safetensors es un checkpoint congelado y evaluado, convertido sin modificaciones, con verificacion de integridad SHA-256 mediante manifest.json. El repositorio ocupa 1,6 GB y se distribuye bajo una licencia mixta: Apache-2.0 para READ 2016 y CC BY-NC 4.0 para el resto.

Su relevancia actual reside en que ofrece un pipeline completo y reproducible de reconocimiento de documentos manuscritos (HTR) con resultados publicados en CER/WER a nivel de linea, parrafo y pagina, algo poco habitual en modelos de este nicho, y con un subconjunto (READ 2016) utilizable comercialmente. La implementacion acompanante vive en el repositorio de codigo `hand_paper_v1/deploy`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hierarchical Attention Network (HAND) para reconocimiento y analisis de maquetacion; etapa documental factorizada con localizadores, orden de lectura aprendido y division de paginas por gutter |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas, parrafos y paginas completas; sin ventana de tokens declarada) |
| Tipos de cuantizacion | no disponible (checkpoints safetensors congelados; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | aleman (READ 2016, aleman temprano 1470-1805), frances (RIMES 2011), ingles (IAM RWTH), arabe (KHATT) |
| Licencia | Apache-2.0 (READ 2016) y CC BY-NC 4.0 (RIMES 2011, IAM, KHATT); licencia compuesta apache-2.0-and-cc-by-nc-4.0 |
| Formato de pesos | safetensors (con manifest.json de verificacion SHA-256) |

## Arquitectura y entrenamiento

HAND combina un reconocedor de lineas basado en red de atencion jerarquica con una etapa documental factorizada que resuelve la maquetacion de forma separada: un ensamble de localizadores de linea, un modelo de orden de lectura aprendido y un divisor de paginas por gutter para documentos de una, dos o tres paginas. Sobre esa base, un reescritor opcional N-best aplica modelos de lenguaje (n-gramas y un ByT5-small afinado) con pesos congelados sobre datos de validacion; este reescritor solo esta disponible para READ 2016.

El entrenamiento es por corpus: cada reconocedor se entrena con las transcripciones de su dataset de origen, y en READ 2016 se anaden lineas impresas sinteticas. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplica en un modelo de reconocimiento). La innovacion destacable es la factorizacion entre reconocimiento de linea y analisis de maquetacion, que permite escalar de linea a pagina sin reentrenar el reconocedor, mas el reescritor N-best con pesos fijados en validacion para evitar sobreajuste.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea para aleman, frances, ingles y arabe.
- Reconocimiento a nivel de parrafo y de pagina completa (pagina simple, doble y triple) en READ 2016.
- Analisis de maquetacion: localizacion de lineas y parrafos, orden de lectura aprendido y division de paginas por gutter.
- Reescritura N-best opcional con n-gramas y ByT5-small (solo READ 2016), que reduce CER y WER respecto al modo estandar.
- Procesamiento de documentos historicos con tipografia de la Edad Moderna temprana (READ 2016).
- Salida de texto plano a partir de imagenes RGB cargadas con preprocesado a DPI configurable (por ejemplo 300 DPI).
- Verificacion de integridad de checkpoints mediante SHA-256 en la carga.
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de archivos historicos alemanes: el reconocedor READ 2016, con licencia Apache-2.0, permite procesar paginas de documentos de 1470-1805 y obtener transcripciones con CER del 3,92 % a nivel de pagina simple en modo reescrito, apto para proyectos comerciales de patrimonio documental.
- Transcripcion de correspondencia y formularios franceses: los reconocedores RIMES 2011 alcanzan CER del 2,72 % a nivel de linea y parrafo, utiles en investigacion sobre documentos administrativos galos (uso no comercial).
- Procesamiento de manuscritos ingleses en investigacion: IAM RWTH ofrece CER del 5,20 % a nivel de linea, adecuado para estudios de HTR y comparativas academicas.
- Reconocimiento de escritura arabe: KHATT aporta CER del 8,28 % a nivel de linea y 10,49 % a nivel de parrafo, utilizable en proyectos academicos de digitalizacion en arabe.
- Analisis de maquetacion multi-pagina: la etapa factorizada con divisor por gutter permite segmentar y ordenar paginas dobles o triples de libros y cuadernos escaneados antes del reconocimiento.
- Mejora de transcripciones con reescritura N-best: en READ 2016, aplicar el reescritor reduce el CER de 4,18 % a 3,92 % en pagina simple, por lo que encaja en pipelines donde se prioriza precision sobre latencia.
- Evaluacion y benchmarking de HTR: el paquete incluye ejemplos de validacion de READ 2016 con transcripciones de referencia, lo que facilita reproducir las metricas publicadas y comparar con otros sistemas.

## Benchmarks y rendimiento

Resultados reportados en test (CER / WER en %):

| Corpus | Nivel | Estandar | Reescrito |
|---|---|---|---|
| READ 2016 | linea | 2,83 / 12,07 | 2,63 / 11,22 |
| READ 2016 | parrafo | 3,47 / 13,91 | 3,26 / 12,69 |
| READ 2016 | pagina simple | 4,18 / 14,73 | 3,92 / 13,70 |
| READ 2016 | pagina doble | 4,20 / 14,66 | 3,99 / 13,71 |
| READ 2016 | pagina triple | 4,19 / 14,65 | 3,94 / 13,56 |
| RIMES 2011 | linea | 2,72 / 7,21 | no disponible |
| RIMES 2011 | parrafo | 2,72 / 7,26 | no disponible |
| IAM (RWTH) | linea | 5,20 / 15,42 | no disponible |
| IAM (RWTH) | parrafo | 6,29 / 17,54 | no disponible |
| KHATT | linea | 8,28 / 13,20 | no disponible |
| KHATT | parrafo | 10,49 / 15,85 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) por tratarse de un sistema de reconocimiento de imagen a texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,6 GB, pero el tamano de cada checkpoint individual no se detalla.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo de vision de tamano moderado (repo de 1,6 GB) es plausible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el paquete se usa mediante la libreria PyTorch y el codigo `hand_paper_v1.deploy` del repositorio HAND, con carga de safetensors y verificacion SHA-256. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto/nivel | Rendimiento publicado |
|---|---|---|---|---|---|
| HAND (este paquete) | HTR + maquetacion, por corpus | de, fr, en, ar | Apache-2.0 (READ) y CC BY-NC 4.0 (resto) | linea, parrafo, pagina | CER 2,63-10,49 % segun corpus |
| TrOCR (Microsoft) | Transformer imagen-a-texto | en (principalmente) | MIT (pesos) | linea | no disponible en esta ficha |
| Kraken / OCR-D | HTR clasico basado en segmentacion + reconocedor | multiidioma via modelos | segun modelo | linea y pagina | no disponible en esta ficha |
| ByT5 (Google) | seq2seq texto | multilingue | Apache-2.0 | linea (usado aqui como reescritor) | no disponible en esta ficha |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; las filas de TrOCR, Kraken y ByT5 se incluyen solo como referencia de categoria y sus datos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Los modelos solo leen las escrituras y dominios documentales con los que fueron entrenados; no generalizan a otros idiomas o tipografias fuera de de, fr, en y ar.
- Los niveles de pagina solo estan validados para READ 2016; en el resto de corpus la validacion es a nivel de linea y parrafo.
- La calidad de la maquetacion procede de la etapa factorizada y es muy inferior a los valores de layout reportados en el preprint anterior, segun el propio autor.
- Las puntuaciones del modelo no son confianzas calibradas, por lo que no deben usarse como umbrales de certeza en produccion.
- Restricciones de licencia: RIMES 2011, IAM y KHATT son CC BY-NC 4.0, solo para investigacion no comercial; no se pueden conceder derechos comerciales sobre ellos. Solo READ 2016 es Apache-2.0 y admite uso comercial.
- Las transcripciones de entrenamiento y los reescritores de RIMES, IAM y KHATT no se incluyen en el repositorio.
- Riesgo de alucinacion: no documentado explicitamente, pero en HTR los errores de sustitucion e insercion se reflejan en el CER/WER reportado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MHamdan/HAND-models
- Paper (arXiv): https://arxiv.org/abs/2412.18981
- Dataset READ 2016 (Zenodo): https://doi.org/10.5281/zenodo.1297399
- Modelo base del reescritor (ByT5-small): https://huggingface.co/google/byt5-small
- Repositorio de codigo HAND (`hand_paper_v1/deploy`): no disponible como URL directa en la informacion proporcionada
- Demos: no disponibles
