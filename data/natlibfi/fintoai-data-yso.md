# NatLibFi/FintoAI-data-YSO

## Resumen

FintoAI-data-YSO no es un modelo de lenguaje generativo, sino un repositorio de datos y configuraciones de proyectos del sistema Annif para la indizacion automatica de materias con el vocabulario YSO (Yleinen suomalainen ontologia, ontologia general finlandesa). Lo mantiene la Biblioteca Nacional de Finlandia (NatLibFi) y da soporte al servicio Finto AI, que asigna terminos de materia a registros bibliograficos de forma automatizada. El repositorio agrupa multiples proyectos de clasificacion de texto entrenados con distintas tecnicas (Omikuji Bonsai, fastText, MLLM y modelos basados en Nikomakhos), cada uno en fines, sueco e ingles.

El problema que resuelve es la carga manual de la indizacion tematica en bibliotecas, archivos y museos (sector GLAM/LAM). En lugar de que un catalogador asigne materias una a una, los proyectos del repositorio reciben texto libre (titulos, resumenes, descripciones) y devuelven terminos del vocabulario YSO con una puntuacion de confianza. El repositorio es relevante para instituciones que quieran replicar o auditar el pipeline de Finto AI, ya que publica las configuraciones `.cfg`, el pipeline DVC de entrenamiento y evaluacion, y los artefactos resultantes.

El tamano del repositorio (193,9 GB) refleja que contiene los datos y pesos de todos los proyectos y lenguas, no un unico modelo. La licencia es CC0-1.0, lo que permite reutilizacion sin restricciones. La informacion disponible no detalla arquitecturas concretas ni parametros por proyecto; esos datos deben consultarse en los ficheros de configuracion individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: Omikuji Bonsai, fastText, MLLM y modelos Nikomakhos (por proyecto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, sv, fi |
| Licencia | CC0-1.0 |
| Formato de pesos | no disponible (artefactos de Annif por proyecto) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino doce proyectos de indizacion agrupados por lengua y tecnica. Los proyectos `yso-bonsai-*` emplean Omikuji Bonsai, un clasificador de texto multietiqueta basado en arboles de decision extremos con representaciones dispersas; los `yso-fasttext-*` usan fastText, la libreria de embeddings de palabras y clasificacion de Facebook; los `yso-mllm-*` corresponden a modelos de lenguaje multimodal (MLLM); y los proyectos `yso-en`, `yso-fi` y `yso-sv` (etiquetados como 2026.11.Nikomakhos) usan una familia de modelos no detallada en la informacion disponible.

El entrenamiento se realizo con Python 3.11.13 y Annif 1.5.0. Las configuraciones de cada proyecto estan en ficheros `.cfg` en la raiz del repositorio, y el pipeline DVC de entrenamiento y evaluacion se publica en el repositorio GitHub FintoAI-data-YSO. Los corpus de entrenamiento publicos estan en el repositorio Annif-corpora. La informacion disponible no especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable dado que se trata de clasificadores y no de modelos generativos.

## Capacidades

- Clasificacion de texto multietiqueta para asignacion de materias del vocabulario YSO.
- Indizacion automatica en fines, sueco e ingles.
- Salida de terminos candidatos con puntuacion de relevancia (propia de Annif).
- Integracion con el ecosistema Annif mediante el comando `annif download`.
- Soporte de multiples tecnicas de clasificacion (Omikuji Bonsai, fastText, MLLM, Nikomakhos) para comparar enfoques.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues limitadas a los tres idiomas declarados.

## Casos de uso

- Indizacion tematica en bibliotecas nacionales: el proyecto `yso-fi` procesa registros bibliograficos en fines y asigna materias YSO, reduciendo el trabajo manual de catalogacion.
- Catalogacion en bibliotecas multilingues de Finlandia: los proyectos `yso-fi`, `yso-sv` y `yso-en` permiten tratar registros en las tres lenguas oficiales con un mismo vocabulario.
- Archivística y descripcion documental: los proyectos `yso-bonsai-*` clasifican descripciones de fondos con un clasificador ligero y rapido, adecuado para grandes volumenes.
- Museos y colecciones GLAM: los proyectos `yso-mllm-*` permiten explorar la aplicacion de modelos multimodales a la indizacion de materiales con componente visual.
- Investigacion en indizacion automatica: el repositorio publica configuraciones y pipeline DVC, lo que permite reproducir y comparar tecnicas (fastText frente a Bonsai frente a MLLM).
- Evaluacion comparativa de clasificadores: al reunir varios enfoques sobre el mismo vocabulario, sirve para medir que tecnica rinde mejor por lengua y dominio.
- Despliegue de un servicio de sugerencia de materias: integrado con Annif, puede alimentar una interfaz que proponga terminos YSO a catalogadores para su validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un pipeline DVC de evaluacion, pero los valores concretos no aparecen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del proyecto concreto (fastText y Bonsai son ligeros, MLLM puede requerir GPU).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente para los proyectos fastText y Bonsai, pero no confirmado en la informacion disponible.
- Opciones de despliegue: Annif (version 1.5.0 o compatible), con descarga de proyectos via `annif download`; el resto de opciones no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| FintoAI-data-YSO | Coleccion de proyectos Annif (clasificacion) | fi, sv, en | CC0-1.0 | Hugging Face, GitHub |
| Annif-corpora | Corpus de entrenamiento para Annif | multiple | no disponible | GitHub |
| Otros servicios de indizacion automatica | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye modelos comparables directos con datos de rendimiento; la comparativa se limita a los recursos del propio ecosistema Annif.

## Limitaciones y advertencias

- No es un modelo generativo: no debe evaluarse con criterios de LLM (razonamiento, codigo, matematicas).
- Los sesgos dependen del corpus de entrenamiento bibliografico, que puede sobrerrepresentar ciertos dominios tematicos.
- Riesgo de asignacion incorrecta de materias; el sistema esta pensado para sugerir, no para sustituir la validacion humana.
- Cobertura limitada a tres idiomas (fi, sv, en) y al vocabulario YSO; no sirve para otros vocabularios sin reentrenamiento.
- La licencia CC0-1.0 permite uso comercial sin restricciones, pero conviene verificar la licencia de los corpus de origen en Annif-corpora.
- El repositorio es muy grande (193,9 GB); la descarga selectiva por proyecto es recomendable.
- La informacion disponible no detalla el rendimiento por proyecto ni los requisitos de hardware, lo que dificulta la planificacion de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NatLibFi/FintoAI-data-YSO
- Repositorio GitHub FintoAI-data-YSO: https://github.com/NatLibFi/FintoAI-data-YSO
- Annif: https://annif.org
- Vocabulario YSO: https://finto.fi/yso
- Servicio Finto AI: https://ai.finto.fi/
- Annif-corpora: https://github.com/NatLibFi/Annif-corpora/
- Wiki de Annif sobre integracion con Hugging Face: https://github.com/NatLibFi/Annif/wiki/Hugging-Face-Hub-integration
