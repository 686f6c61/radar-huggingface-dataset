# bonsaiai/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Liquid AI, que combina un modelo de lenguaje LFM3 de 2.000 millones de parametros con un codificador de vision capaz de procesar imagenes de 512x512. El repositorio aqui descrito, publicado por bonsaiai, no contiene los pesos originales en formato transformers, sino una conversion cuantizada del modelo base (commit `23387beda43c60310348e83e25f78f33c3140d3a` de `LiquidAI/LFM3-VL-2B`) empaquetada especificamente para ejecutarse en unidades de procesamiento neuronal (NPU) de tres familias de hardware: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).

La relevancia de esta publicacion radica en que permite ejecutar un modelo vision-lenguaje de 2B en NPUs de consumo sin necesidad de conversion previa por parte del usuario. El paquete incluye exportaciones especificas por arquitectura de acelerador, tablas de embeddings compartidas y tokenizer, con tamanos de descarga que oscilan entre 1,75 GB y 4,46 GB segun la plataforma. El modelo de texto se almacena en tablas de 8 bits y el modelo requiere un minimo de 8 GB de memoria en la maquina destino.

Es importante subrayar que estos ficheros solo funcionan con la libreria bonsaiai (https://github.com/shibukawa/bonsaiai); no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuracion de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 (Liquid AI) con codificador de vision; empaquetado para NPU |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tablas de 8 bits (texto); exportaciones q4 para AMD NPU; q8/q128 para Core AI |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones USD de ingresos anuales del grupo) |
| Formato de pesos | Exportaciones propietarias bonsaiai: `amd-npu2-q4`, `coreai`, `qnn-v73`, `qnn-v81`, tablas safetensors |

## Arquitectura y entrenamiento

El modelo base es LFM3-VL-2B de Liquid AI, que combina un modelo de lenguaje LFM3 con un codificador de vision para tareas image-text-to-text. La informacion disponible no detalla la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base emplea un enfoque de codificador de vision acoplado a un modelo de lenguaje de 2.000 millones de parametros, con entrada de imagen fijada en 512x512 pixeles en esta conversion.

La innovacion tecnica de este repositorio no reside en el modelo en si, sino en el pipeline de conversion a formatos nativos de NPU. La exportacion para AMD usa IRON (formato de AMD para su NPU), la de Apple usa Core AI con compilacion anticipada por chip (`coreai-h13g` para M1, `h14g` para M2, `h15g` para M3, `h16g` para M4, `h17g` para M5 y sus variantes c/s/d), y las de Qualcomm usan contextos precompilados por el driver del HTP (v73 para Snapdragon X, v81 para Snapdragon X2). El modelo de texto se almacena en tablas de 8 bits, y la exportacion Core AI usa una cuantizacion agrupada q8 con q128 en la ultima capa. No se dispone de informacion sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text): el modelo acepta entradas de imagen de 512x512 junto con texto.
- Razonamiento multimodal: al combinar codificador de vision y modelo de lenguaje, puede responder preguntas sobre el contenido de imagenes.
- Ejecucion en NPU de consumo: disenado para correr en AMD Ryzen AI, Apple Neural Engine y Qualcomm Hexagon sin GPU dedicada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia visual en portatiles con NPU: un portatil con Ryzen AI (Strix Point o posterior) puede ejecutar el modelo de forma local para describir imagenes o responder preguntas sobre capturas de pantalla, aprovechando la NPU y liberando la GPU y la CPU.
- Procesamiento de documentos escaneados en Mac: en equipos con Apple Silicon (M1 a M5), la exportacion Core AI permite extraer informacion de imagenes de documentos de 512x512 sin conexion a la nube, con una descarga de 2,65 GB y 2,7 GB de memoria en ejecucion.
- Clasificacion y descripcion de imagenes en entornos Windows on Arm: en dispositivos con Snapdragon X o X2, los paquetes qnn-v73 y qnn-v81 permiten ejecutar el modelo con 2,76 GB de descarga y 2,7 GB de memoria, util para aplicaciones de accesibilidad que describan imagenes en tiempo real.
- Prototipado de aplicaciones multimodal en el borde (edge): desarrolladores que quieran validar flujos image-text-to-text en hardware de consumo sin depender de APIs en la nube pueden usar `bonsaiai-chat -m LFM3-VL-2B` como punto de partida.
- Analisis de imagenes medicas o tecnicas de baja resolucion: con entrada fija de 512x512, el modelo es adecuado para tareas donde la resolucion no es critica, como inspeccion visual basica o verificacion de presencia de objetos.
- Integracion en asistentes de escritorio locales: al ejecutarse en la NPU, el modelo puede formar parte de asistentes que procesen imagenes del escritorio o de la camara sin enviar datos a servidores externos, relevante por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la card del modelo original (`LiquidAI/LFM3-VL-2B`) para conocer que hace el modelo y con que calidad, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- Memoria minima de maquina: 8 GB en todas las plataformas soportadas (AMD, Apple, Qualcomm).
- Memoria en ejecucion: 2,6 GB en AMD XDNA2, 2,7 GB en Apple Neural Engine, 2,7 GB en Qualcomm Hexagon.
- Descarga necesaria: 2,76 GB en AMD, 2,65 GB en Apple, 2,76 GB en Qualcomm.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT aun no verificado. Exportacion IRON de 3,01 GB.
- Apple: todos los Mac con Core AI y macOS 27 o posterior. Exportacion Core AI de 1,75 GB (texto) y 0,38 GB (vision); compilacion en el primer uso si no existe carpeta `coreai-<chip>` para el chip concreto.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) en Windows on Arm. Paquetes de 4,46 GB cada uno, con contextos precompilados por el driver del HTP.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; estos ficheros estan pensados exclusivamente para NPU y no son compatibles con transformers, llama.cpp ni ONNX.
- Opciones de despliegue: unicamente la libreria bonsaiai (https://github.com/shibukawa/bonsaiai); descarga manual posible con `hf download bonsaiai/LFM3-VL-2B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoria (modelos vision-lenguaje de 2B empaquetados para NPU). El unico punto de referencia citado es el modelo base `LiquidAI/LFM3-VL-2B`, del que este repositorio es una conversion cuantizada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan con la libreria bonsaiai; no son cargables con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuracion de transformers.
- Resolucion de imagen fija: la entrada de vision esta limitada a 512x512 pixeles, lo que puede ser insuficiente para tareas que requieran detalle fino.
- Licencia restrictiva: lfm-open-1.0 permite uso comercial solo si los ingresos anuales del grupo son inferiores a 10 millones USD; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- Plataformas verificadas de forma desigual: en AMD solo Linux esta comprobado (Windows via XRT no verificado); en Apple se requiere macOS 27 o posterior; en Qualcomm solo Windows on Arm.
- Compilacion en primer uso en Apple: si el Mac no dispone de carpeta `coreai-<chip>`, la exportacion `coreai` se compila la primera vez, lo que anade latencia inicial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo general de los modelos generativos multimodales.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Contexto: no disponible; se desconoce la ventana de contexto del modelo base en esta conversion.
- Deriva de pesos: al ser una cuantizacion (tablas de 8 bits, q4 en AMD), puede haber degradacion de calidad respecto al modelo original en tareas sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
