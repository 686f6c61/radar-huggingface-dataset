# HawkBearPig/GLM-5.4-EXL3-4.00bpw

## Resumen

HawkBearPig/GLM-5.4-EXL3-4.00bpw es una cuantizacion independiente en formato EXL3 de 4,00 bits por peso (bpw) de promedio del modelo GLM-5.4-BF16 de Z.AI. Se trata de un transformer con arquitectura de mezcla de expertos (MoE) de gran escala que conserva en precision de origen la atencion, las proyecciones densas y compartidas, el enrutamiento, la normalizacion, los embeddings, la cabeza de salida y la torre de vision; solo los 19.200 expertos enrutados se cuantizan a 4 bits.

El modelo cubre la modalidad image-text-to-text, con soporte para ingles y chino, y esta pensado para cargas de codigo y conversacion. Su relevancia radica en reducir el peso de un checkpoint que en BF16 seria prohibitivo a una carga estimada de 374 GiB, lo que permite planificar despliegues en nodos multiple con pesos y cache fragmentados.

En el momento de redactar esta ficha el repositorio esta en construccion: contiene la descripcion de la release y la licencia, pero los archivos de pesos, checksums, lector de referencia e informe de precision estan pendientes de verificacion. No hay resultados de evaluacion completos publicados ni descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (glm-loop): 78 capas fisicas de texto, 28 reutilizadas en una segunda pasada; 256 expertos por capa dispersa, 8 seleccionados por token |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Objetivo de planificacion de 1.048.576 tokens con latentes FP8 o ~639K con latentes BF16 sobre cuatro nodos (estimacion de capacidad, sin validar) |
| Tipos de cuantizacion | EXL3 4,00 bpw promedio en los 19.200 expertos enrutados (codigo de libro mul1, realimentacion de error LDLQ); resto de tensores en precision de origen |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Otra: GLM-5.4 License (license_name: glm-5.4) |
| Formato de pesos | EXL3 (requiere lector EXL3 y bucle GLM personalizados); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura hereda de GLM-5.4-BF16 de Z.AI: un transformer MoE con 78 capas fisicas de texto, de las cuales 28 se reutilizan en una segunda pasada (el rasgo que el autor etiqueta como "glm-loop"). Cada capa dispersa dispone de 256 expertos y enruta 8 por token. La atencion, las proyecciones densas y compartidas, el enrutamiento, la normalizacion, los embeddings, la cabeza de salida y la torre de vision se mantienen en la precision del checkpoint original. La capa MTP (multi-token prediction) opcional queda excluida.

La cuantizacion se realizo con exllamav3 de Turboderp usando el codebook mul1 y realimentacion de error LDLQ sobre los 19.200 expertos enrutados; el nombre indica el promedio de bits de trellis por peso de experto. La calibracion utilizo dos ventanas de 1.440 x 2.048 y 360 x 8.192 tokens, con un total de 5.898.240 posiciones, procedentes del texto de calibracion de Ergo EXL3 v2 convertido a tokens de GLM. Las proyecciones descendentes enrutadas se ajustaron sobre activaciones de gate y up reconstruidas, y las capas de bucle usan entradas de ambas pasadas. No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multimodal: el pipeline declarado es image-text-to-text, con torre de vision en precision de origen.
- Codigo: el autor etiqueta el modelo como orientado a coding.
- Razonamiento y matematicas: no disponible como declaracion explicita del autor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos del repositorio.
- Modo thinking: no disponible.
- Capacidad de loop arquitectonico: reutilizacion de 28 capas fisicas en una segunda pasada, que requiere un lector compatible con el bucle GLM.

## Casos de uso

- Generacion de codigo asistida en produccion: el modelo esta etiquetado para coding y puede integrarse en flujos de completado o revision de codigo, siempre que se disponga de un runtime EXL3 compatible.
- Atencion a usuarios bilingue ingles-chino: el soporte dual en/zh permite atender conversaciones en ambos idiomas con el mismo checkpoint.
- Analisis de documentos con imagenes: al ser image-text-to-text, admite tareas de extraccion o descripcion sobre contenido visual acompanado de texto.
- Despliegue en cluster con pesos y cache fragmentados: el objetivo de planificacion de 1.048.576 tokens con latentes FP8 y cuatro nodos lo situa como candidato para servicios de contexto largo en infraestructura agregada, condicionado a la validacion del runtime.
- Investigacion en cuantizacion: sirve como referencia para evaluar el impacto de EXL3 a 4,00 bpw mediante divergencia KL forward, acuerdo top-1 y perplejidad frente a BF16 sobre prefijos identicos.
- Evaluacion comparada de precisiones: el repositorio incluye una release hermana de 3,55 bpw, lo que permite contrastar dos configuraciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El plan de evaluacion descrito compara la distribucion completa del siguiente token frente a BF16 sobre prefijos de texto identicos, reportando KL forward en nats por prediccion, acuerdo top-1 y perplejidad sobre los tokens siguientes suministrados. No hay resultados de full-pack.

## Requisitos de hardware

- VRAM estimada: carga de pesos estimada en 374 GiB; no hay mediciones de memoria residente.
- Contexto de planificacion: 1.048.576 tokens con latentes FP8 o ~639K con latentes BF16, sobre cuatro nodos con pesos y cache fragmentados (estimaciones de capacidad no validadas).
- GPU recomendadas: no disponible; un payload de 374 GiB excede cualquier GPU consumer.
- GPU consumer: no cabe en ninguna GPU consumer en la configuracion indicada.
- Opciones de despliegue: requiere un runtime con soporte de EXL3 y del bucle GLM personalizado (el build utiliza exllamav3); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- El checkpoint excluye la capa MTP opcional, lo que afecta a cualquier uso de decodificacion especulativa basada en ella.
- La precision del cache KV es una eleccion independiente de la precision de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HawkBearPig/GLM-5.4-EXL3-4.00bpw | no disponible; 374 GiB de pesos | Objetivo ~1M tokens (FP8, 4 nodos), no validado | Sin resultados publicados | GLM-5.4 License | Repositorio en construccion |
| HawkBearPig/GLM-5.4-EXL3-3.55bpw | no disponible | no disponible | Sin datos en la informacion proporcionada | GLM-5.4 License | Repositorio de release hermana |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | Modelo base de referencia | GLM-5.4 License | Publicado |

## Limitaciones y advertencias

- Repositorio en construccion: faltan pesos, checksums, lector de referencia e informe de precision; no debe considerarse listo para produccion.
- Sin resultados de evaluacion: la precision frente a BF16 no esta medida y el rendimiento en tareas no ha sido validado.
- Requiere un lector personalizado con soporte de bucle GLM y EXL3; el ecosistema comun de inferencia no es compatible por defecto.
- Las cifras de contexto y memoria son estimaciones de capacidad, no mediciones; la recuperacion en contexto largo esta sin validar.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion y sesgos conocidos: no disponible; no se han publicado analisis.
- Licencia GPT/GLM-5.4 propia del modelo base: es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que la licencia se clasifica como "other".
- La capa MTP opcional esta excluida, lo que limita tecnicas de decodificacion especulativa.
- Sin descargas ni likes registrados: no existe evidencia comunitaria de uso en la fecha de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HawkBearPig/GLM-5.4-EXL3-4.00bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16 y revision concreta https://huggingface.co/zai-org/GLM-5.4-BF16/tree/a546af7b525aac32187222e5fcff6a67ed960a08
- Release hermana 3.55 bpw: https://huggingface.co/HawkBearPig/GLM-5.4-EXL3-3.55bpw
- Cuantizador exllamav3: https://github.com/turboderp-org/exllamav3
- Texto de calibracion de referencia (Ergo EXL3 v2): https://huggingface.co/HawkBearPig/Ergo-EXL3-3.08bpw-v2
- Licencia: LICENSE.md en el repositorio del modelo y en el del modelo base
