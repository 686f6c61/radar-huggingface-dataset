# Jakobura/AI-TB-Africa

## Resumen

AI-TB-Africa es un repositorio de codigo de investigacion y documentacion publicado por el usuario Jakobura en Hugging Face, vinculado al proyecto homonimo alojado en GitHub. Segun la model card, el proyecto aborda la clasificacion explicable de radiografias de torax para el cribado de tuberculosis (TB), una tarea de aprendizaje automatico cientifico con enfasis en interpretabilidad (explainable AI).

Es importante subrayar que este repositorio no contiene un modelo desplegable: se trata de un espejo selectivo de codigo y documentacion. Los pesos originales en formato TFLite, las radiografias, los metadatos de pacientes y los conjuntos de datos restringidos no estan incluidos. El propio autor indica que la validacion externa independiente esta pendiente y que el material no debe usarse para diagnostico clinico ni para uso operativo.

Su relevancia actual es, por tanto, documental y de reproducibilidad cientifica: sirve como archivo versionado de software de investigacion (con DOI en Zenodo) y como punto de entrada para localizar el proyecto original, no como un modelo listo para inferencia. El tamano del repositorio es de 0.0 GB y no se declaran arquitectura, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos originales TFLite no estan incluidos) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (no se declara licencia nueva de software ni de datos) |
| Formato de pesos | no disponible (el proyecto original usaba TFLite, no incluido en el espejo) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo original: no se especifica si es una red convolucional, un transformer de vision u otra familia, ni se detallan el numero de parametros, la resolucion de entrada o el esquema de entrenamiento. La model card solo caracteriza la tarea como clasificacion explicable de radiografias de torax para cribado de tuberculosis, con etiquetas de aprendizaje automatico cientifico, investigacion medica y IA explicable.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO ni innovaciones tecnicas concretas. El autor remite a la documentacion original (README y documentacion de datos) dentro del archivo fuente en GitHub y al registro de datos asociado para obtener esos detalles. Los pesos TFLite, las imagenes y los metadatos de pacientes no se redistribuyen en este repositorio.

## Capacidades

- Clasificacion de radiografias de torax para cribado de tuberculosis, segun la descripcion del proyecto original (no verificable en este espejo, que no incluye pesos).
- Enfoque de IA explicable: el proyecto se etiqueta como explainable-ai, orientado a justificar las predicciones del clasificador.
- Material de investigacion reproducible: codigo fuente y documentacion versionados con DOI en Zenodo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte multilingue.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Revision de metodologia cientifica: un investigador en salud publica puede consultar el codigo y la documentacion para evaluar como se planteo la clasificacion explicable de radiografias de torax, sin necesidad de disponer de los datos restringidos.
- Reproducibilidad y auditoria de software de investigacion: el archivo versionado en Zenodo y el enlace al commit concreto de GitHub permiten citar y auditar la revision exacta del codigo utilizada en una publicacion.
- Punto de partida para solicitar acceso a datos: el repositorio enlaza con el proyecto original y sus registros de datos, lo que facilita localizar el procedimiento de acceso a los conjuntos restringidos de radiografias y metadatos.
- Docencia en IA aplicada a salud: el material puede servir como ejemplo documentado de un proyecto de cribado de TB con enfasis en explicabilidad y en buenas practicas de gestion de datos sensibles.
- Planificacion de validacion externa: un equipo que quiera replicar el estudio puede usar la documentacion como base para disenar su propio protocolo de validacion independiente, que el autor senala como pendiente.
- Referencia para politicas de datos medicos: el espejo ejemplifica que artefactos se redistribuyen (codigo y documentacion) y cuales se excluyen (pesos, imagenes, metadatos de pacientes), util como modelo de gobernanza de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos y no se documenta la arquitectura.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el proyecto original empleaba pesos TFLite, no incluidos en este espejo, y el autor indica explicitamente que no es un modelo desplegable ni apto para uso operativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-TB-Africa (Jakobura) | no disponible | no disponible | no disponible | no disponible | Espejo de codigo y documentacion; pesos no incluidos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- No es un modelo desplegable: el repositorio es un espejo selectivo de codigo y documentacion; los pesos TFLite originales, las radiografias, los metadatos de pacientes y los conjuntos de datos restringidos no estan incluidos.
- No apto para diagnostico clinico ni para uso operativo, segun el propio autor.
- Validacion externa independiente pendiente: no hay evidencia publicada en este material de rendimiento en poblaciones o centros distintos de los de desarrollo.
- Licencia no declarada: no se declara licencia nueva de software ni de datos; se mantienen los terminos existentes de contribuidores, datos y software, por lo que debe consultarse el proyecto y los registros de datos originales antes de reutilizar o redistribuir.
- Sesgos conocidos: no disponibles; no se documenta la composicion demografica ni geografica de los datos originales.
- Riesgo de alucinacion: no aplicable directamente al no tratarse de un modelo generativo desplegable, pero cualquier reutilizacion del codigo debe acompanarse de validacion propia.
- Repositorio sin descargas ni valoraciones (0 descargas, 0 likes) en el momento de la consulta, lo que refleja su caracter de archivo de investigacion y no de artefacto de produccion.
- El contenido de la model card atribuye etiquetas de region "us" en el repositorio de Hugging Face, dato que no contradice ni confirma el ambito geografico del proyecto Africa.

## Enlaces

- [Hugging Face: Jakobura/AI-TB-Africa](https://huggingface.co/Jakobura/AI-TB-Africa)
- [GitHub fuente en la revision replicada](https://github.com/Jakobura/AI-TB-Africa/tree/42cc8a12ace4f313639d08690de3adc7cee7c615)
- [Archivo versionado de software de investigacion (Zenodo)](https://doi.org/10.5281/zenodo.25817587)
