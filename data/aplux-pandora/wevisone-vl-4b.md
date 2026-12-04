# APLUX-Pandora/WeVisOne-VL-4B

## Resumen

WeVisOne-VL-4B es un modelo vision-lenguaje (VLM) de 4 mil millones de parametros desarrollado por Tencent, adaptado y redistribuido por APLUX-Pandora para su ejecucion en dispositivos con aceleracion NPU. El modelo original resuelve tareas de comprension y generacion condicionada por imagen; la adaptacion de APLUX-Pandora lo empaqueta en el formato AIDEM y lo compila para las NPU de las plataformas Qualcomm QCS8550, QCS9075, QCS8625 y QCS8275, con el objetivo de habilitar inferencia totalmente local en dispositivos de borde (edge).

La relevancia de esta ficha radica en que no se trata de una publicacion de pesos nuevos, sino de una distribucion on-device de un modelo existente: los archivos se cargan mediante el SDK del repositorio de demostracion y requieren el entorno Aidlux LMS, sin necesidad de instalar QNN por separado. El repositorio ocupa 27,4 GB e incluye pesos cuantizados por plataforma, lo que refleja un enfoque de despliegue industrial mas que de investigacion.

La informacion publica disponible es escasa: no se detallan parametros activos, composicion del dataset, resultados de benchmarks ni idiomas soportados. La model card se centra en instrucciones de descarga y ejecucion, no en las caracteristicas tecnicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tencent/WeVisOne-VL-4B; presumiblemente transformer vision-lenguaje) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos compilados para NPU Qualcomm (formato AIDEM); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | aplux-pandora-model-adaptations (los archivos originales conservan la Tencent WeVisOne License) |
| Formato de pesos | AIDEM (cargado por el SDK `pandora_wevisone_vl_4b`); repo con tags ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base mas alla de su naturaleza vision-lenguaje y su tamano de 4B parametros. La model card no detalla el tipo de transformer, el mecanismo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO.

La innovacion destacable de esta distribucion es el pipeline de despliegue: los pesos se compilan para la NPU Hexagon de los SoC Qualcomm mediante el formato AIDEM y se cargan con un SDK Python (`LanguageModel.from_pretrained`). El repositorio incluye carpetas especificas por plataforma (`targets/qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`), lo que indica compilacion con QNN 2.4.8 para cada SoC. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones algorítmicas.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Deteccion de objetos (object detection).
- Localizacion referencial (referring localization) a partir de descripciones en lenguaje natural.
- Conteo de cajas y de puntos (box/point counting).
- Localizacion por puntos (point localization).
- Segmentacion (segmentation).
- Matting libre (free matting) y matting guiado por caja (box-guided matting).
- Ejecucion de las ocho tareas integradas de forma secuencial en el dispositivo, segun la demostracion en QCS8550.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision, audio u otras capacidades especiales: no disponibles (solo vision y las tareas enumeradas).

## Casos de uso

- Vision artificial en dispositivos de borde sin conectividad: el modelo se ejecuta localmente en la NPU de un SoC QCS8550 o similar, lo que permite procesar imagenes en campo (inspeccion, vigilancia, robotica) sin enviar datos a la nube.
- Deteccion y conteo de objetos en lineas de produccion: la capacidad de box/point counting permite contar piezas o unidades en una imagen capturada por una camara industrial integrada en el mismo dispositivo.
- Localizacion referencial para interfaces de realidad aumentada: dado un enunciado en lenguaje natural, el modelo devuelve la region correspondiente, util para resaltar objetos en pantalla de gafas o moviles.
- Segmentacion y matting para edicion fotografica on-device: las tareas de free matting y box-guided matting permiten recortar sujetos en aplicaciones de edicion sin subir la imagen a un servidor.
- Asistencia a personas con discapacidad visual: descripcion de imagenes capturadas por la camara del dispositivo, ejecutada en local para preservar la privacidad.
- Automatizacion industrial con NPU: integracion del SDK Python en pipelines de control que ya corren sobre Aidlux, aprovechando la aceleracion por hardware para reducir latencia frente a inferencia en CPU.
- Prototipado de productos de vision en hardware Qualcomm: el repositorio incluye targets para cuatro SoC, lo que facilita validar el mismo modelo en distintas gamas de dispositivo antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU integrada, no en GPU dedicada. El repositorio ocupa 27,4 GB, pero la memoria en tiempo de ejecucion depende del target y no se especifica.
- GPU recomendadas: no disponibles; el modelo esta compilado para NPU Qualcomm.
- SoC soportados: QCS8550, QCS9075, QCS8625 y QCS8275 (carpetas `targets/<soc>_qnn248`).
- Requisito de software: Aidlux LMS instalado y operativo (`sudo lms check` debe devolver true); no requiere instalacion separada de QNN.
- Opciones de despliegue: SDK Python `pandora_wevisone_vl_4b` y demo web del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia es un video de demostracion de 40 segundos que ejecuta las ocho tareas en secuencia en QCS8550, sin desglose por tarea.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparacion rigurosa. Se indica a continuacion lo que se conoce de alternativas de la misma categoria (VLM de ~4B para edge), sin afirmar superioridad ni equivalencia:

| Modelo | Parametros | Contexto | Licencia | Despliegue edge |
|---|---|---|---|---|
| WeVisOne-VL-4B (APLUX-Pandora) | 4B | no disponible | aplux-pandora-model-adaptations | NPU Qualcomm (AIDEM) |
| Alternativas de ~4B (p. ej. familia Qwen-VL, PaliGemma, Phi-3-Vision) | ~3-4B | no disponible en esta ficha | varian por modelo | principalmente GPU/CPU |

No se dispone de datos de benchmarks del modelo ni de las alternativas en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion tecnica muy limitada: no se publican contexto, idiomas, dataset ni benchmarks, lo que dificulta evaluar su idoneidad frente a alternativas.
- Dependencia de hardware especifico: solo funciona en los SoC Qualcomm listados y con Aidlux LMS; no es desplegable en GPU convencional ni en CPU generica sin recompilacion.
- Licencia restrictiva: la licencia `aplux-pandora-model-adaptations` es de tipo "other" y los archivos originales conservan la Tencent WeVisOne License; es necesario revisar ambos textos antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo VLM, puede generar descripciones o localizaciones incorrectas.
- Sesgos: no documentados.
- Idiomas: no disponibles; no se puede asumir soporte multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El modelo se distribuye como adaptacion de un modelo de terceros (Tencent); la calidad final depende del modelo base y del proceso de compilacion, no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/WeVisOne-VL-4B
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-4B
- Repositorio de demostracion: https://github.com/APLUX-Pandora/wevisone-vl-4b-demo
- API Python: https://github.com/APLUX-Pandora/wevisone-vl-4b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/wevisone-vl-4b-demo/blob/main/examples/README.md
- Licencia Tencent WeVisOne: https://huggingface.co/APLUX-Pandora/WeVisOne-VL-4B/blob/main/LICENSES/Tencent-WeVisOne-License.txt
