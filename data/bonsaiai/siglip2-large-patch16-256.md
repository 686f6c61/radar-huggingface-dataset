# bonsaiai/siglip2-large-patch16-256

## Resumen

SigLIP 2 Large es un modelo de vision-lenguaje desarrollado originalmente por Google, disenado para tareas de clasificacion de imagenes zero-shot y generacion de embeddings multimodales. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato transformers, sino una conversion cuantizada de los pesos de `google/siglip2-large-patch16-256` para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) de AMD (XDNA2, presente en Ryzen AI Strix Point y posteriores) y de Apple (Neural Engine en todos los Mac con Core AI).

El repositorio contiene exclusivamente los artefactos necesarios para que la herramienta bonsaiai ejecute el modelo en NPU sin requerir una conversion previa por parte del usuario. No incluye pesos en safetensors ni GGUF para transformers, llama.cpp u ONNX; el `config.json` es un manifiesto propio de bonsaiai, no una configuracion de transformers. El modelo trabaja a resolucion de 256 x 256 y, segun la model card, ofrece etiquetas y embeddings mas precisos que variantes menores a costa de aproximadamente tres veces mas computo.

La relevancia de esta publicacion radica en que demuestra el despliegue de un modelo SigLIP 2 Large en hardware de consumo con NPU integrada, con descargas de entre 1,78 y 1,85 GB y requisitos de memoria de 1,1 a 1,7 GB en ejecucion, lo que lo hace viable en portatiles modernos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-lenguaje, basada en transformer con atencion sigmoidea); exportada a formatos NPU IRON (AMD) y Core AI (Apple) |
| Parametros totales | no disponible (el modelo base es SigLIP 2 Large; el numero exacto de parametros no se indica en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no se especifica ventana de texto) |
| Tipos de cuantizacion | cuantizacion para NPU (los pesos son una version cuantizada del modelo base); no se detallan los esquemas exactos (int8, int4, etc.) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | exportaciones propietarias de bonsaiai: `amd-xdna2` (IRON, para NPU AMD) y `coreai` / `coreai-<chip>` (Core AI, para Apple Neural Engine); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo base `google/siglip2-large-patch16-256` emplea la arquitectura SigLIP 2, una evolucion del enfoque de lenguaje-imagen con perdida sigmoidea (sigmoide en lugar de softmax contrastivo) que permite entrenamiento y clasificacion mas eficientes. Opera con parches de 16 x 16 a una resolucion de entrada de 256 x 256. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que remite a la card del modelo original para esos datos.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en el despliegue: los pesos han sido convertidos y cuantizados para ejecutarse nativamente en NPU. Para AMD se ofrece una exportacion IRON (identica en Linux y Windows) bajo la carpeta `amd-xdna2`; para Apple se ofrece una exportacion Core AI que se compila en el propio Mac la primera vez, con variantes precompiladas `coreai-<chip>` para los chips M1 a M5 (identificadores h13g a h17g) y sus variantes c/s/d. Esta especializacion por chip permite aprovechar el Neural Engine sin conversion manual.

## Capacidades

- Clasificacion de imagenes zero-shot: asignacion de etiquetas textuales a imagenes sin entrenamiento especifico, mediante comparacion de embeddings imagen-texto.
- Generacion de embeddings multimodales: representaciones vectoriales conjuntas de imagenes y texto, utiles para busqueda y recuperacion.
- Similitud imagen-texto: calculo de puntuaciones de afinidad entre una imagen y descripciones en lenguaje natural.
- Ejecucion en NPU: inferencia acelerada en AMD Ryzen AI (XDNA2) y Apple Neural Engine.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: no dispone de modo de razonamiento, vision generativa, audio ni generacion de texto; su funcion es exclusivamente de representacion y clasificacion visual.

## Casos de uso

- Clasificacion automatica de imagenes en aplicaciones de escritorio: usar `bonsaiai-image label` para etiquetar lotes de imagenes localmente en un portatil con NPU AMD o Mac, sin enviar datos a la nube y con un consumo de memoria de 1,1 a 1,7 GB.
- Moderacion de contenido visual en el dispositivo: clasificar imagenes subidas por usuarios contra un conjunto de etiquetas predefinidas (por ejemplo, contenido sensible) aprovechando la inferencia en NPU para baja latencia y privacidad.
- Busqueda semantica de imagenes: generar embeddings de un catalogo de imagenes y de consultas textuales para recuperacion por similitud, adecuado por la naturaleza contrastiva del modelo base.
- Organizacion de fototecas personales: etiquetado zero-shot de fotografias por categorias definidas por el usuario, ejecutandose en el propio Mac o PC con Ryzen AI sin GPU dedicada.
- Filtrado previo en pipelines de datos: clasificacion rapida de grandes volumenes de imagenes antes de un procesamiento mas costoso, gracias a la ejecucion acelerada en NPU.
- Prototipado de sistemas multimodal en hardware de consumo: validar flujos de vision-lenguaje en portatiles antes de escalar a infraestructura con GPU, usando los mismos pesos cuantizados.
- Accesibilidad: descripcion categorica de imagenes para aplicaciones de asistencia, clasificando el contenido visual contra vocabularios controlados en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: 1,7 GB en NPU AMD Ryzen AI (XDNA2) y 1,1 GB en Apple Neural Engine.
- Descarga y almacenamiento: 1,85 GB para la exportacion AMD y 1,78 GB para la de Apple.
- Memoria minima de la maquina: 16 GB en ambos casos, segun la tabla de la model card.
- NPU AMD: Ryzen AI con XDNA2 (Strix Point y posteriores); Linux verificado, Windows a traves de XRT no verificado aun.
- NPU Apple: todos los Mac con Core AI, macOS 27 o posterior; chips M1 a M5 (h13g a h17g) y variantes c/s/d.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el modelo esta empaquetado exclusivamente para NPU y no se ejecuta con transformers, llama.cpp ni ONNX.
- Opciones de despliegue: unicamente la herramienta bonsaiai (`bonsaiai-image label -m siglip2-large-patch16-256`), que descarga automaticamente la variante adecuada para la NPU de la maquina.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/siglip2-large-patch16-256 (esta ficha) | no disponible (base SigLIP 2 Large) | 256 x 256 | apache-2.0 | NPU AMD XDNA2 y Apple Core AI via bonsaiai | Conversion cuantizada; solo NPU |
| google/siglip2-large-patch16-256 | no disponible | 256 x 256 | apache-2.0 | transformers (safetensors) | Modelo original; requiere GPU/CPU |
| google/siglip2-base-patch16-256 | no disponible | 256 x 256 | apache-2.0 | transformers | Variante menor del mismo linaje; menos precision, menos computo |
| CLIP ViT-L/14 (OpenAI) | no disponible | 224 x 224 | licencia propia de OpenAI | transformers, ONNX | Alternativa clasica de vision-lenguaje; no optimizada para NPU |

La comparacion de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva de la herramienta bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX, lo que limita la portabilidad y obliga a usar el ecosistema del autor.
- Compatibilidad de hardware restringida: solo NPU AMD XDNA2 (Strix Point y posteriores) y Apple Neural Engine con Core AI; no se ejecuta en GPU NVIDIA ni en CPU convencional.
- Soporte de Windows en AMD marcado como no verificado; solo Linux esta comprobado.
- La cuantizacion para NPU puede introducir perdida de precision respecto al modelo original; no se documenta el impacto exacto en la calidad de clasificacion.
- Riesgo de clasificacion erronea en dominios alejados de los datos de entrenamiento del modelo base; los sesgos del SigLIP 2 original se heredan sin analisis especifico en esta card.
- Idiomas soportados no documentados; el comportamiento multilingue de las etiquetas de texto depende del modelo base y no se detalla.
- Licencia apache-2.0 permite uso comercial, pero al ser una obra derivada cuantizada se mantiene sujeta a los terminos del modelo base.
- La model card original recomienda consultar la card de Google para conocer capacidades y limitaciones reales; esta publicacion solo cubre el empaquetado para NPU.
- Sin descargas ni likes registrados en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/siglip2-large-patch16-256
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-256
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: `787800c8990e6f058423089178e718139608408c`
