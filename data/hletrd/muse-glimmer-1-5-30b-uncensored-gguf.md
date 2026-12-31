# hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario hletrd en Hugging Face. El artefacto esta orientado a su ejecucion con llama.cpp y emplea tecnicas de cuantizacion con imatrix, ademas de una variante "abliterated" o "uncensored" en la que se han reducido los mecanismos de rechazo del modelo base. El pipeline declarado es image-text-to-text, de modo que el modelo acepta imagenes y texto como entrada y genera texto como salida.

El modelo original cuenta con 27.854.794.240 parametros segun los metadatos del Hub (aproximadamente 27,9 mil millones), lo que lo situa en la categoria de los 30B densos o cercanos a ella. La ficha del repositorio acumula 73.415 descargas y 2 likes desde su creacion el 21 de diciembre de 2026, con ultima actualizacion el 30 de diciembre de 2026. El repositorio ocupa 189,4 GB, coherente con la publicacion de multiples variantes de cuantizacion de un modelo de este tamano.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de ~28B en hardware local o en servidores con GPU modestas mediante cuantizacion GGUF, y en que la variante "uncensored" interesa a desarrolladores que necesitan un modelo con menos rechazos para tareas de generacion creativa, analisis de contenido sensible o investigacion sobre alineamiento. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,9B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas y bits por peso no detalladas en la informacion proporcionada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

Datos adicionales del repositorio: tamano total 189,4 GB; pipeline image-text-to-text; tags que incluyen llama.cpp, gguf, quantized, abliterated, uncensored, multimodal, muse_glimmer, imatrix, conversational y endpoints_compatible; modelo base meta-models/Muse-Glimmer-1.5-30B; referencias a los papers arXiv:2504.13181 y arXiv:2609.19969; acceso restringido (gated).

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, un modelo híbrido ni la naturaleza del componente de vision. Si se confirma que el pipeline es image-text-to-text, lo que implica un codificador de imagenes acoplado a un decodificador de lenguaje, pero no se dispone de datos sobre el numero de capas, dimensiones de atencion, tipo de atencion (completa, lineal o sliding window) ni mecanismo de fusion multimodal.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento en el modelo base. La unica informacion relevante sobre el proceso de entrenamiento o post-procesado es que esta variante se etiqueta como "abliterated" y "uncensored", lo que indica una modificacion de los pesos o del comportamiento de rechazo respecto al modelo original, y que la cuantizacion se ha realizado con imatrix (matriz de importancia) para preservar mejor la calidad en bits bajos. El repositorio referencia dos articulos de arXiv (2504.13181 y 2609.19969), pero no se dispone de su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto y genera respuestas textuales.
- Comportamiento "uncensored"/"abliterated": reduccion de rechazos en el modelo, orientado a contenido que el modelo base podria declinar.
- Ejecucion en llama.cpp mediante pesos GGUF cuantizados.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Razonamiento, generacion de codigo, matematicas, tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Despliegue local de un modelo multimodal de ~28B: gracias a los pesos GGUF cuantizados y a imatrix, el modelo puede ejecutarse con llama.cpp en estaciones de trabajo con GPU de consumo alta o en servidores con una o dos GPU profesionales, sin depender de APIs externas.
- Analisis de imagenes en entornos con requisitos de privacidad: el modelo image-text-to-text permite describir, clasificar o extraer informacion de imagenes dentro de una infraestructura propia, evitando enviar datos a servicios en la nube.
- Asistentes conversacionales con entrada visual: la etiqueta "conversational" y el pipeline image-text-to-text lo hacen adecuado para interfaces de chat en las que el usuario adjunta capturas, fotografias o diagramas.
- Generacion creativa sin filtros restrictivos: la variante uncensored/abliterated interesa para escritura de ficcion, guiones o contenido editorial donde el modelo base podria rechazar peticiones legitimas.
- Investigacion sobre alineamiento y seguridad: comparar el comportamiento del modelo base frente a la variante abliterated permite estudiar el efecto de la ablacion de direcciones de rechazo en un modelo de ~28B.
- Evaluacion de cuantizaciones con imatrix: el repositorio sirve como caso practico para medir la degradacion de calidad de distintas cuantizaciones GGUF en un modelo multimodal grande.
- Integracion en pipelines de llama.cpp o servidores compatibles con endpoints: la etiqueta "endpoints_compatible" facilita exponer el modelo como servicio HTTP para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia general para un modelo de ~27,9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-18 GB de VRAM mas overhead de contexto y del componente de vision; las de 8 bits, en torno a 30-32 GB. Estos valores son estimaciones genericas y no proceden de la ficha del repositorio.
- GPU recomendadas: no indicadas en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; dependeria del tamano de la cuantizacion elegida, dato no disponible.
- Opciones de despliegue: llama.cpp (libreria declarada), y por extension cualquier runtime compatible con GGUF; el repositorio no detalla otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, cuantizaciones, rendimiento) de este modelo o de alternativas concretas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (hletrd) | ~27,9B | No disponible | Apache 2.0 | GGUF | Variante abliterated/uncensored, multimodal, acceso gated |
| Muse-Glimmer-1.5-30B (meta-models) | ~27,9B (modelo base) | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantizacion |
| Alternativas de ~30B multimodal | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- La variante "uncensored"/"abliterated" elimina o reduce los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido inapropiado, danino o no conforme a politicas de uso; no es recomendable en aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como todo modelo generativo, puede producir informacion incorrecta, especialmente en tareas visuales o de razonamiento complejo.
- La cuantizacion GGUF con imatrix introduce perdida de precision respecto a los pesos originales; el grado de degradacion depende del tamano de cuantizacion, que no se detalla en la informacion proporcionada.
- Idiomas soportados no declarados: se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede valorar su idoneidad para tareas que requieran ventanas largas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso automatizado en pipelines.
- Aunque la licencia declarada es Apache 2.0, la modificacion "abliterated" y el acceso gated introducen condiciones que conviene revisar antes de un uso comercial en produccion.
- El modelo base pertenece a meta-models; la licencia y condiciones del modelo base deben verificarse de forma independiente, ya que la ficha solo declara la licencia del repositorio de cuantizacion.
- Tamano del repositorio de 189,4 GB: requiere espacio en disco y ancho de banda considerables para descargar todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper arXiv:2504.13181: https://arxiv.org/abs/2504.13181
- Paper arXiv:2609.19969: https://arxiv.org/abs/2609.19969
