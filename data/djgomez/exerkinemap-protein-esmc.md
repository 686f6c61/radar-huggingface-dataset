# djgomez/exerkinemap-protein-esmc

## Resumen

`djgomez/exerkinemap-protein-esmc` es un repositorio de pesos publicado en Hugging Face por el autor `djgomez`. La identificacion del nombre sugiere un modelo derivado de ESM-C (Evolutionary Scale Modeling, familia de modelos de lenguaje de proteinas desarrollada por EvolutionaryScale) orientado a la tarea anotada como "exerkinemap". El repositorio se publico el 28 de diciembre de 2026 y no presenta descargas ni "likes" en el momento de redactar esta ficha.

La model card disponible es practicamente vacia: unicamente declara la licencia MIT y no incluye descripcion de arquitectura, datos de entrenamiento, capacidades ni resultados de evaluacion. Tampoco se especifica el pipeline de uso ni los idiomas (dato poco aplicable en modelos de proteinas). Esto limita radicalmente la evaluacion tecnica que puede hacerse a partir de la informacion publica suministrada.

Por tanto, esta ficha documenta lo que se puede verificar y marca de forma explicita aquello que no esta disponible. Cualquier intento de inferir parametros concretos, ventana de contexto o rendimiento a partir del nombre del repositorio seria una especulacion no sostenida por la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere ascendencia ESM-C, sin confirmar) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible ningun detalle sobre la arquitectura del modelo (tipo de transformador, atencion lineal o estandar, cabezas de prediccion, dimensionalidad de embeddings), ni sobre el conjunto de datos de entrenamiento, numero de tokens o secuencias, o si se aplico ajuste fino supervisado, RLHF o DPO.

El identificador del repositorio incluye "protein" y "esmc", lo que sugiere que el autor ha tomado como base un modelo de la familia ESM-C (modelos de lenguaje de proteinas, entrenados sobre secuencias de aminoacidos) y lo ha adaptado o reempaquetado para una tarea etiquetada como "exerkinemap". Sin embargo, esta inferencia no esta respaldada por la model card: no se indica ni el checkpoint de partida, ni el tamano de modelo empleado (ESM-C existe en varios tamanoes), ni la naturaleza del ajuste.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Segun la ascendencia presumible (ESM-C), la familia se asocia a representacion y generacion de secuencias de proteinas, pero no hay confirmacion publicada en este repositorio.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplicable o no disponible.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

No se describe ningun caso de uso en la model card. A continuacion se enumeran escenarios plausibles para un modelo de la familia ESM-C ajustado, dejando claro que requeririan validacion con la documentacion o el codigo del autor antes de llevarse a produccion:

- Anotacion de secuencias de proteinas: el modelo podria usarse como codificador para clasificar o etiquetar residuos o secuencias completas, si el ajuste "exerkinemap" corresponde a una tarea de prediccion supervisada.
- Generacion de representaciones (embeddings): extraccion de embeddings por residuo o por secuencia para clustering, busqueda de homologos o analisis de similitud estructural.
- Filtrado en diseno de proteinas: puntuacion de candidatos generados en pipelines de diseno computacional para priorizar experimentos de laboratorio.
- Busqueda semantica en bases de datos de proteinas: indexacion de embeddings para recuperacion de secuencias similares a partir de una consulta.
- Integracion en pipelines de bioinformatica: uso como componente de un flujo de analisis existente, siempre que se documente el formato de entrada y salida esperado.
- Evaluacion exploratoria en investigacion: analisis de la utilidad de la representacion del modelo en tareas de anotacion, con resultados a validar experimentalmente.

En todos los casos debe confirmarse previamente el tipo de entrada (secuencia de aminoacidos, formato, tokenizador) y si el modelo es de solo codificacion o tambien generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el numero de parametros).
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se indican formatos como safetensors, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `djgomez/exerkinemap-protein-esmc` | no disponible | no disponible | no disponible | MIT | Hugging Face, sin metadatos de uso |
| Modelos ESM-C (familia base de EvolutionaryScale) | varios tamanoes | no disponible en esta ficha | publican evaluaciones propias en su repositorio | no confirmado para este derivado | disponibles en Hugging Face |
| No se identifican otros derivados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es incompleta porque el repositorio no publica parametros ni resultados que permitan situarlo frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Los modelos de proteinas heredan los sesgos de las bases de datos de secuencias empleadas en su entrenamiento, pero en este repositorio no se declara ninguno.
- Riesgo de alucinacion: no aplicable de forma directa si el modelo es de codificacion; en modelos generativos de secuencias la salida no es una proteina funcional verificada y requiere validacion experimental.
- Limitaciones de contexto o idioma: no documentadas. Al tratarse de un modelo de proteinas, los "idiomas" son secuencias de aminoacidos, no lenguas naturales.
- Restricciones de licencia: la licencia mit permite uso comercial y modificacion con atribucion y sin garantia; conviene verificar si el autor ha incluido la licencia de la base ESM-C, cuyos terminos pueden ser distintos.
- Caveats de produccion: la model card esta vacia; no hay informacion sobre formato de pesos, tokenizador, dependencias ni pasos de carga. El numero de descargas es cero y el repositorio es reciente, por lo que no existe evidencia publica de uso ni validacion. Cualquier despliegue exige inspeccionar directamente los archivos del repositorio.
- No se mencionan etiquetas think ni modos de razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/djgomez/exerkinemap-protein-esmc
- Model card del autor: https://huggingface.co/djgomez/exerkinemap-protein-esmc/blob/main/README.md
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
