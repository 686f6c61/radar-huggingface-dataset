# kapsikkum/conrod-spotter-2b

## Resumen

conrod-spotter-2b es un modelo de visión-lenguaje de pequeno tamano (1.720 millones de parametros) desarrollado por el usuario kapsikkum como fine-tune de Qwen3-VL-2B-Instruct. Su proposito es muy concreto: leer un unico vehiculo a partir de una fotografia y devolver un objeto JSON estructurado con la marca, el modelo, la matricula, el numero de competicion, la ubicacion de dicho numero, el texto visible en la librea, el color exterior, el tipo de carroceria y etiquetas de accion visibles. Es el lector de vision que utiliza la aplicacion de seleccion de fotos Conrod.

El modelo se distribuye exclusivamente en formato GGUF y esta empaquetado para llama.cpp, con pares de ficheros que combinan el modelo de lenguaje (cuantizado en q8_0) y el proyector de vision mmproj en f16. La version actual es la v4, que cubre coches, motocicletas, camiones y autobuses; se mantienen los ficheros v3 para compilaciones antiguas de la aplicacion.

Su relevancia radica en que demuestra un patron de uso muy practico: especializar un VLM pequeno y abierto en una tarea de extraccion estructurada y desplegarlo localmente con llama.cpp, sin depender de APIs externas. La licencia Apache-2.0 y el reducido tamano lo hacen adecuado para ejecucion en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-2B-Instruct) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo en llama-server) |
| Tipos de cuantizacion | q8_0 (modelo de lenguaje) y f16 (proyector de vision mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-2B-Instruct, un transformer multimodal con un proyector de vision que se carga de forma separada como fichero mmproj. La distribucion en llama.cpp exige cargar conjuntamente el modelo de lenguaje cuantizado y el proyector de vision en f16. No se dispone de informacion sobre el proceso de fine-tune: numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla de la propia base Qwen3-VL.

La unica informacion disponible sobre el entrenamiento es funcional: el modelo esta ajustado para producir un unico objeto JSON como respuesta, con campos opcionales que se rellenan solo si el prompt los solicita y con valor `null` cuando el dato no es visible en la imagen. El prompt de sistema de la aplicacion es parte del contrato de uso.

## Capacidades

- Extraccion estructurada de atributos de vehiculos a partir de una imagen, con salida en JSON.
- Lectura de matricula, numero de competicion (conservando la letra de clase pintada con el, por ejemplo `C151` o `103F`) y ubicacion del numero.
- Transcripcion de texto visible en la librea (marcas, modelos, rotulacion).
- Clasificacion de color exterior, tipo de carroceria y etiquetas de accion visibles (por ejemplo `sideways`, `tyre_smoke`).
- Estimacion de confianza y campo de evidencia (por ejemplo `badge`) para justificar la identificacion de marca y modelo.
- Generacion de una descripcion textual breve del vehiculo y la escena.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Seleccion y catalogacion de fotos de automovilismo: el modelo lee cada recorte de vehiculo y devuelve numero de competicion, matricula y librea, lo que permite filtrar y agrupar imagenes por coche o por evento en la aplicacion Conrod.
- Gestion de flotas y archivo de vehiculos: a partir de fotografias de coches, motos, camiones y autobuses se extraen marca, modelo, color y matricula para poblar una base de datos sin transcripcion manual.
- Control de acceso y registro en recintos: lectura de matriculas y descripcion del vehiculo en imagenes capturadas en un punto de entrada, con validacion posterior del JSON por parte del sistema receptor.
- Moderacion y enriquecimiento de contenido generado por usuarios: etiquetado automatico de fotos de vehiculos con atributos estructurados antes de publicarlas en un marketplace o red social.
- Analisis de imagenes de competicion para medios: extraccion del numero y la librea para generar pies de foto o metadatos indexables en un archivo deportivo.
- Despliegue local en el borde: al ejecutarse con llama.cpp en hardware modesto, permite procesar imagenes en una estacion de trabajo o servidor pequeno sin enviar fotografias a servicios externos, lo que resulta util por privacidad.
- Preprocesado en pipelines de vision mas amplios: el JSON de salida se puede usar como entrada de un segundo modelo o de reglas de negocio para tareas de verificacion y deduplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de lenguaje q8_0 ocupa aproximadamente 1,83 GB y el proyector de vision f16 unos 0,82 GB, lo que suma en torno a 2,65 GB de pesos; conviene reservar adicionalmente memoria para el contexto y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM efectiva; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` para cargar el proyector de vision; tambien es compatible con endpoints de estilo OpenAI segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| conrod-spotter-2b | 1.720 M | 4096 (config. de ejemplo) | si | Apache-2.0 | GGUF |
| Qwen3-VL-2B-Instruct (base) | ~2.000 M | no disponible | si | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-VL-3B-Instruct | ~3.000 M | no disponible | si | Apache-2.0 | safetensors, GGUF |

La comparacion con la base Qwen3-VL-2B-Instruct es la mas directa: conrod-spotter-2b es un ajuste especializado que sacrifica generalidad a cambio de una salida JSON fiable para atributos de vehiculos. Frente a Qwen2.5-VL-3B-Instruct, el modelo de Conrod es mas pequeno y esta orientado a una unica tarea, por lo que no es un sustituto generalista. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Procesa un solo vehiculo por recorte; las multitudes, los coches lejanos de fondo y la oclusion intensa provocan errores.
- La precision depende de la legibilidad: textos pequenos, borrosos o parcialmente ocultos suelen devolverse como `null`, y los nombres de modelo solo se indican cuando hay una insignia o rotulacion visible.
- Describe y transcribe, pero no identifica personas ni actua como base de datos de caras o matriculas.
- La salida es texto JSON; el sistema llamante debe validarlo antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos, comportamiento multilingue ni rendimiento fuera del dominio de vehiculos.
- La licencia Apache-2.0 se hereda de Qwen3-VL-2B-Instruct; las notas y avisos de la licencia de Qwen se aplican a los pesos base.
- No se han publicado resultados de benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapsikkum/conrod-spotter-2b
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
