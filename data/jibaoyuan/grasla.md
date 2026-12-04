# jibaoyuan/GraSLA

## Resumen

GraSLA (Grasp Spatial-Language-Action) es un modelo de robotica que combina percepcion espacial, instrucciones en lenguaje natural y generacion de acciones motoras, utilizando hipotesis de agarre (grasp hypotheses) como priors geometricos. Lo desarrolla un equipo academico encabezado por Jibao Yuan y publicado en arXiv (2611.15659) en 2026. El checkpoint publicado en Hugging Face corresponde al modelo entrenado sobre el benchmark LIBERO.

El modelo aborda el problema de la manipulacion robotica guiada por lenguaje: dado un entorno visual y una instruccion textual, el modelo debe generar una secuencia de acciones para completar la tarea. La innovacion principal es el uso de hipotesis de agarre como informacion geometrica previa, lo que reduce la carga de aprendizaje puramente visual y mejora la generalizacion en tareas de manipulacion.

Se presenta como un modelo "ligero" (lightweight) dentro de la categoria de modelos Spatial-Language-Action (SLA), orientado a despliegue eficiente en entornos roboticos. El repositorio ocupa 1.8 GB y se distribuye bajo licencia Apache 2.0. No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spatial-Language-Action (SLA) con priors geometricos de agarre; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`grasla_libero.pt`) |

## Arquitectura y entrenamiento

GraSLA es un modelo Spatial-Language-Action, una categoria que integra percepcion visual-espacial, comprension de lenguaje y generacion de acciones en una unica red. La innovacion descrita en el titulo es el uso de hipotesis de agarre como priors geometricos: el modelo incorpora informacion sobre posibles puntos y orientaciones de agarre para guiar la generacion de acciones de manipulacion. El checkpoint publicado esta entrenado sobre el benchmark LIBERO, un conjunto de tareas de manipulacion robotica con instrucciones en lenguaje natural.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa. El modelo se distribuye como un unico fichero de pesos PyTorch (1.8 GB), lo que sugiere un tamano de parametros moderado, coherente con la etiqueta "lightweight" del titulo, aunque el numero exacto no esta disponible.

## Capacidades

- Generacion de acciones motoras para manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Integracion de hipotesis de agarre como informacion geometrica previa para guiar la manipulacion.
- Ejecucion de tareas del benchmark LIBERO (manipulacion con instrucciones en lenguaje natural).
- Percepcion espacial combinada con comprension de lenguaje (paradigma Spatial-Language-Action).
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues, vision general, audio o modos de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en entornos de laboratorio: el modelo puede ejecutar tareas de agarre y colocacion de objetos guiadas por instrucciones textuales, usando las hipotesis de agarre como guia geometrica para seleccionar puntos de contacto validos.
- Investigacion en aprendizaje por imitacion: sirve como checkpoint de referencia sobre LIBERO para comparar metodos de Spatial-Language-Action en tareas estandarizadas de manipulacion.
- Prototipado de asistentes roboticos de escritorio: su caracter "lightweight" y su checkpoint de 1.8 GB permiten desplegarlo en estaciones de trabajo con GPU consumer para experimentacion.
- Evaluacion de priors geometricos: util para estudiar como la incorporacion de hipotesis de agarre afecta a la generalizacion en tareas de manipulacion con objetos novel.
- Base para fine-tuning en tareas especificas: al estar bajo Apache 2.0, puede adaptarse a nuevos conjuntos de tareas roboticas con datos propios.
- Educacion y docencia en robotica: como ejemplo reproducible de modelo SLA entrenado sobre un benchmark publico, adecuado para cursos y practicas de manipulacion robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el checkpoint ocupa 1.8 GB, por lo que en fp32 la huella de pesos seria de ese orden y en fp16 aproximadamente la mitad, aunque no se detalla la arquitectura completa.
- GPU recomendadas: no disponibles. Por el tamano del checkpoint, es plausible que quepa en GPU consumer (por ejemplo, RTX 3060/4090), pero no se confirma en la informacion proporcionada.
- Despliegue: al ser un checkpoint PyTorch (`grasla_libero.pt`), el despliegue se realizaria mediante el codigo del repositorio oficial (https://github.com/Minakanmi-Yuki/GraSLA). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa con modelos concretos de la misma categoria (Spatial-Language-Action para manipulacion robotica) en terminos de parametros, contexto, rendimiento o licencia. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al tratarse de un modelo de accion robotica, el fallo se manifestaria como acciones incorrectas o agarres fallidos, no como texto inventado.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el entrenamiento sobre LIBERO puede limitar la generalizacion a tareas fuera de esa distribucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, conviene revisar las licencias de los datos de entrenamiento (LIBERO) y de las dependencias del codigo.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa; el checkpoint esta orientado a investigacion y requiere el codigo oficial para su uso; no se documentan procesos de seguridad fisica para despliegue en robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/jibaoyuan/GraSLA
- Paper: https://arxiv.org/abs/2611.15659
- Project page: https://minakanmi-yuki.github.io/GraSLA/
- Codigo: https://github.com/Minakanmi-Yuki/GraSLA
