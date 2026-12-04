# biblissima-textes/papie-legacy

## Resumen

PaPie Legacy es un conjunto de modelos de etiquetado de secuencias (token classification) orientado a anotación linguistica de lenguas historicas y minorizadas. Lo publica el proyecto biblissima-textes, vinculado a la plataforma Biblissima para el estudio del patrimonio escrito medieval y renacentista. El repositorio no contiene un unico modelo, sino decenas de variantes especializadas, cada una entrenada para una tarea concreta (lematizacion o prediccion de un rasgo morfosintactico del esquema Universal Dependencies) sobre una lengua determinada.

El modelo cubre diez codigos de lengua: neerlandes medio (dum), frances moderno temprano (frm), frances antiguo (fro), frances contemporaneo (fr), griego antiguo (grc), armenio (hy, con las variantes oriental hye, occidental hyw y clasico xcl), latin (la), occitano (oc), castellano antiguo (osp) y armenio clasico. La libreria de carga es pie-thunder, un runtime propio del proyecto, y el pipeline declarado es token-classification.

La relevancia actual es doble: por un lado, cubre lenguas y estadios historicos para los que apenas existen modelos publicos de PLN; por otro, su enfoque fragmentado (una cabeza por tarea y lengua) permite usar solo el submodelo necesario. El repositorio ocupa 5,4 GB y la licencia es "other" con terminos por modelo, lo que exige revisar el fichero LICENSES.md antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token classification; arquitectura base no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | dum, fr, frm, fro, grc, hy (hye, hyw, xcl), la, oc, osp |
| Licencia | other (per-model; ver LICENSES.md) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Se trata de un modelo de etiquetado a nivel de token (pipeline token-classification) con cabezas de clasificacion para lematizacion y para rasgos morfosintacticos del esquema Universal Dependencies: abbr, adptype, animacy, aspect, case, connegative, definite, degree, deixis, echo, hyph, lemma, mood, nametype, number, number-psor, numform, numtype, person, person-psor, polarity, polite, pos, poss, prontype, reflex, style, subcat, tense, typo, verbform y voice. La cobertura de rasgos varia por lengua: el armenio oriental y occidental exponen el conjunto mas amplio, mientras que occitano contemporaneo, frances moderno temprano y neerlandes medio solo ofrecen lematizacion y, en algun caso, POS.

El dato de entrenamiento mas relevante es que se trata de una conversion de los modelos legacy PaPie sin reentrenamiento: "Legacy PaPie model converted without retraining". No se indican numero de tokens, composicion del corpus, ni si hubo ajuste fino con RLHF o DPO (poco probable en una tarea de etiquetado). Cada carpeta de variante tiene su propia model card con los detalles especificos, que no estan incluidos en la informacion disponible.

## Capacidades

- Lematizacion: asignacion de lema a cada token para occitano contemporaneo, frances moderno temprano, neerlandes medio, castellano antiguo y las tres variedades de armenio.
- Etiquetado POS (part of speech) para occitano contemporaneo, frances moderno temprano y las variedades de armenio.
- Prediccion de rasgos morfosintacticos UD: caso, numero, persona, tiempo, modo, voz, aspecto, polaridad, posesion, tipo de pronombre, tipo de numeral, entre otros, segun la variante.
- Anotacion de abreviaturas (abbr) y de errores tipograficos (typo) en armenio occidental.
- Tratamiento de estadios historicos de la lengua: frances antiguo, neerlandes medio, castellano antiguo, griego antiguo, latin y armenio clasico.
- No soporta generacion de texto, razonamiento, codigo ni vision: es exclusivamente un modelo discriminativo de etiquetado.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Creacion de corpus anotados para linguistica historica: aplicar la variante correspondiente (por ejemplo, `freem/lemma` o `freem/pos`) sobre transcripciones de textos franceses del siglo XVI-XVII para obtener lemas y categorias gramaticales de forma masiva.
- Enriquecimiento de bibliotecas digitales: integrar el etiquetado en pipelines de digitalizacion de manuscritos y ediciones antiguas para generar indices de formas y lemas consultables.
- Busqueda y recuperacion en corpus historicos: la lematizacion permite buscar por lema en lugar de por forma superficial, lo que resuelve la variacion ortografica de las lenguas medievales.
- Investigacion en linguistica de corpus: cuantificar frecuencias de rasgos morfosintacticos (caso, tiempo, persona) en armenio clasico o griego antiguo para estudios diacronicos.
- Normalizacion de textos para edicion digital: usar la variante `hy_hyw/typo` y `hy_hyw/abbr` para detectar abreviaturas y errores en transcripciones de armenio occidental.
- Docencia y aprendizaje de lenguas historicas: generar glosas automaticas de lemas y categorias sobre textos de latin, occitano o castellano antiguo como apoyo a la lectura.
- Preprocesado para modelos generativos: producir anotaciones morfosintacticas que alimenten posteriores tareas de traduccion o analisis sintactico de lenguas historicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de variantes de la model card incluye una columna "Results" que aparece vacia en todas las filas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio completo ocupa 5,4 GB, pero al cargar una sola variante el consumo sera una fraccion de esa cifra; no se especifica el tamano por variante.
- GPU recomendadas: no disponible. Al ser un modelo de token classification, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: la model card solo documenta la libreria propia pie-thunder (`from piethunder.hub import from_pretrained, available_variants`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Cobertura desigual por lengua: varias variantes solo ofrecen lematizacion o POS, no el conjunto completo de rasgos. La variante `osp/lemma-pos` se describe explicitamente como "dummy models", lo que sugiere que su calidad puede ser limitada.
- Sin reentrenamiento: al ser una conversion de modelos legacy, no se ha validado ni mejorado sobre el estado del arte actual.
- Licencia restrictiva y poco clara: "other" con terminos por modelo; es imprescindible leer LICENSES.md antes de cualquier uso, incluido el academico o comercial.
- Dependencia de una libreria propia (pie-thunder): dificulta la integracion con ecosistemas estandar de Hugging Face (transformers, pipelines habituales).
- Sin datos de sesgo, alucinacion ni robustez: no se han publicado evaluaciones de calidad, por lo que no se puede garantizar el rendimiento en produccion.
- Sin informacion sobre contexto maximo: no se sabe como se comporta con secuencias largas, algo critico en transcripciones de manuscritos.
- Riesgo de error en lenguas de bajos recursos: la anotacion de estadios historicos suele arrastrar alta variacion ortografica y escasez de datos dorados.
- Cero adopcion visible: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biblissima-textes/papie-legacy
- Licencias por modelo: https://huggingface.co/biblissima-textes/pie-thunder-legacy-papie-model/blob/main/LICENSES.md
- Repositorio del proyecto pie-thunder legacy papie: https://huggingface.co/biblissima-textes/pie-thunder-legacy-papie-model
- Proyecto Biblissima: no disponible en la informacion proporcionada
- Paper o publicacion tecnica: no disponible en la informacion proporcionada
