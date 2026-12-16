# mohitsaijith/Semantic_Blindness_Of_VLMs

## Resumen

`mohitsaijith/Semantic_Blindness_Of_VLMs` no es un modelo de lenguaje con pesos descargables, sino un repositorio de Hugging Face que aloja un informe tecnico (publicacion) titulado "The Semantic Blindness of Frontier VLMs: A Proposal for Layout-Aware Vision Encoders", de Saijith Mohit (Anthracite Research Lab), publicado en Zenodo el 16 de diciembre de 2026 bajo licencia CC BY 4.0. El recurso incluye el articulo completo (`Research Paper 2.txt`, 30,7 kB) y su DOI asociado (10.5281/zenodo.25299803).

El trabajo analiza una limitacion de los modelos de vision-lenguaje (VLM) de frontera: la perdida de informacion semantica ligada al diseno grafico y a la disposicion espacial de los documentos (layout). Como propuesta, plantea el uso de codificadores visuales (vision encoders) con conciencia de layout, orientados a tareas de comprension de documentos donde la estructura visual transporta significado.

Es relevante para desarrolladores e investigadores que trabajen en pipelines de extraccion de informacion de documentos, OCR semantico o evaluacion de VLM, porque documenta un modo de fallo concreto y propone una direccion tecnica. No contiene arquitectura, parametros, pesos ni resultados de benchmarks propios: es material de lectura y referencia, no un artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es un informe tecnico sobre VLM y vision encoders) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | no disponible (el unico artefacto citado es `Research Paper 2.txt`, 30,7 kB) |

## Arquitectura y entrenamiento

El recurso no describe una arquitectura de modelo propia ni un proceso de entrenamiento con datos, tokens o tecnicas de alineamiento (RLHF, DPO). Su contenido es una propuesta conceptual y un analisis critico de los VLM de frontera existentes, centrado en la limitacion que el autor denomina "ceguera semantica": la incapacidad de los codificadores visuales actuales para preservar la semantica derivada del layout (jerarquia visual, tablas, columnas, relaciones espaciales entre elementos de un documento).

La propuesta tecnica que da titulo al trabajo es el diseno de vision encoders "layout-aware", es decir, codificadores que incorporen de forma explicita la estructura espacial y de composicion grafica en la representacion visual, en lugar de tratarla como ruido o como informacion secundaria tras el redimensionamiento o el troceado de la imagen. No se detallan en la informacion disponible detalles de implementacion, hiperparametros, datasets ni resultados experimentales.

## Capacidades

- El repositorio no expone un modelo ejecutable, por lo que no ofrece capacidades de inferencia (generacion de texto, codigo, matematicas, tool calling, agentes, multimodalidad, etc.).
- Su "capacidad" es documental: contiene un informe tecnico de 30,7 kB sobre limitaciones de VLM de frontera en tareas dependientes de layout.
- Incluye metadatos de cita (BibTeX) y un DOI de Zenodo para referenciar el trabajo.
- Etiquetas tematicas: `vision-language-models`, `vision-encoders`, `layout-aware`, `technical-report`.

## Casos de uso

- Revision bibliografica sobre limitaciones de VLM: sirve como referencia citada (via DOI) para justificar por que los VLM actuales fallan en documentos con estructura visual compleja.
- Diseno de pipelines de comprension de documentos: util para equipos que evaluan si necesitan un codificador visual con conciencia de layout en lugar de un VLM generico para facturas, formularios o informes.
- Justificacion de I+D en vision encoders: el informe puede emplearse como base argumental para propuestas internas de investigacion sobre representaciones visuales sensibles a la estructura.
- Docencia y divulgacion: material de lectura para cursos o seminarios sobre evaluacion de VLM y fallos conocidos en tareas de documentos.
- Definicion de benchmarks propios: el trabajo puede orientar el diseno de pruebas que midan la perdida de semantica de layout en modelos candidatos.
- Trazabilidad y citacion academica: al estar depositado en Zenodo con DOI, es adecuado para referenciar en articulos, informes tecnicos o documentacion de proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el repositorio no contiene pesos ni codigo de inferencia.
- No requiere VRAM ni GPU para su uso; unicamente un lector de texto para consultar el informe.
- Opciones de despliegue: no disponibles (no hay artefacto desplegable en vLLM, llama.cpp, Ollama, TGI ni similares).
- Latencia y throughput: no aplicables.

## Comparativa con modelos similares

No disponible. El recurso es un informe tecnico, no un modelo, por lo que no existe comparativa directa por parametros, contexto o rendimiento con modelos de la misma categoria. Como referencia de categoria, los VLM de frontera que el informe analiza (sin nombrarlos en la informacion disponible) serian los terminos de comparacion, pero no se aportan datos numericos en el repositorio.

## Limitaciones y advertencias

- No es un modelo: no debe esperarse inferencia, pesos, tokenizador ni configuracion de despliegue.
- El contenido es una propuesta y un analisis; no se aportan resultados experimentales ni validacion empirica en la informacion disponible.
- Sin revision por pares acreditada en los metadatos: el deposito es en Zenodo como publicacion, con autor unico y afiliacion "Anthracite Research Lab".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- La licencia CC BY 4.0 permite uso comercial y modificaciones con atribucion, pero no implica garantia de idoneidad tecnica del contenido.
- El informe esta en ingles; no se declaran idiomas soportados en los metadatos del repositorio.
- Cualquier decision de arquitectura basada en este trabajo deberia contrastarse con literatura revisada por pares y con experimentos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mohitsaijith/Semantic_Blindness_Of_VLMs
- DOI de Zenodo: https://doi.org/10.5281/zenodo.25299803
- Publicacion en Zenodo (lectura y descarga de `Research Paper 2.txt`): https://doi.org/10.5281/zenodo.25299803
