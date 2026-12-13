# bonsaiai/DA3-SMALL

## Resumen

DA3-SMALL es la versión Small de Depth Anything 3, un modelo de estimación de profundidad monocular desarrollado originalmente por el equipo de Depth Anything y publicado en Hugging Face bajo licencia Apache 2.0. El repositorio que nos ocupa, `bonsaiai/DA3-SMALL`, no es el modelo original sino una conversión cuantizada del mismo realizada por el autor `bonsaiai` para ejecutarse sobre unidades de procesamiento neuronal (NPU) de distintos fabricantes: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2). La salida del modelo es un mapa de profundidad relativa junto con su mapa de confianza, a partir de una única vista de imagen.

La relevancia de esta conversión radica en que permite ejecutar estimación de profundidad de forma local y acelerada por hardware en equipos de consumo, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario. El repositorio incluye exportaciones específicas por arquitectura de NPU (IRON para AMD, Core AI para Apple, contextos QNN para Hexagon), con tamaños que van desde los 0,06 GB de las exportaciones Core AI hasta los 1,03 GB de las exportaciones AMD. El modelo solo funciona con la herramienta `bonsaiai`, no con transformers, llama.cpp ni ONNX.

Es importante subrayar que esta ficha describe el artefacto de despliegue, no el modelo de investigación original: los detalles de arquitectura interna, datos de entrenamiento y benchmarks deben consultarse en la model card de `depth-anything/DA3-SMALL`, que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad; detalles en la model card del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | pesos cuantizados para NPU (relacion `base_model_relation: quantized`); esquema exacto no disponible |
| Idiomas soportados | no disponible (tarea de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | exportaciones propietarias de bonsaiai: IRON (`amd-xdna2`), Core AI (`coreai`, `coreai-<chip>`), contextos QNN (`qnn-v73`, `qnn-v81`) |

## Arquitectura y entrenamiento

El modelo base es Depth Anything 3 Small, un estimador de profundidad monocular que produce profundidad relativa y un mapa de confianza a partir de una sola vista. La información proporcionada no detalla la arquitectura interna del modelo original (tipo de backbone, número de parámetros, composición del dataset de entrenamiento ni si hubo fases de ajuste fino supervisado o por refuerzo). Estos datos deben consultarse en la model card de `depth-anything/DA3-SMALL`.

La innovación técnica de este repositorio concreto es la conversión y cuantización de los pesos para su ejecución nativa en NPUs de tres ecosistemas distintos, con exportaciones precompiladas por arquitectura. En el caso de Apple, se ofrecen compilaciones adelantadas (`coreai-<chip>`) para los Neural Engine de las familias M1 a M5 (identificadores h13g, h14g, h15g, h16g, h17g y sus variantes c/s/d), además de una exportación genérica `coreai` que se compila en el Mac la primera vez. En el caso de Qualcomm, se incluyen los contextos ya compilados por el driver del HTP correspondiente (v73 para Snapdragon X, v81 para Snapdragon X2), de modo que la máquina no descarga el checkpoint ni compila nada. En AMD se distribuye la exportación IRON, idéntica en Linux y Windows. Las exportaciones Core AI están disponibles en varias resoluciones de entrada (280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504).

## Capacidades

- Estimación de profundidad relativa monocular a partir de una única imagen.
- Generación de un mapa de confianza asociado a la predicción de profundidad.
- Ejecución acelerada por NPU en AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- Ejecución local en el dispositivo, sin dependencia de servicios en la nube.
- Selección automática del artefacto adecuado por parte de la herramienta `bonsaiai` según el hardware detectado.
- Soporte de múltiples resoluciones de entrada en las exportaciones Core AI.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría en local: el mapa de profundidad por vista sirve como entrada para pipelines de estructura a partir del movimiento (SfM) o de síntesis de vistas, ejecutándose en el NPU del portátil sin GPU dedicada.
- Realidad aumentada en movilidad: en un portátil Snapdragon X o en un Mac con Neural Engine, el modelo estima profundidad en tiempo de ejecución para colocar objetos virtuales con oclusión coherente.
- Edición fotográfica con desenfoque de profundidad: el mapa de profundidad y su confianza permiten aplicar efectos de bokeh sintético o separación de sujeto y fondo en herramientas de retoque que corren en el dispositivo.
- Robótica y drones de bajo consumo: la estimación monocular de profundidad con ejecución en NPU encaja en plataformas embebidas con presupuesto energético ajustado y sin GPU.
- Automatización de flujos de imágenes por lotes: procesamiento de grandes volúmenes de imágenes para generar mapas de profundidad en estaciones de trabajo con Ryzen AI, aprovechando la descarga selectiva de solo el artefacto necesario.
- Prototipado e investigación en percepción: evaluación de modelos de profundidad en hardware de consumo para comparar latencia y calidad frente a ejecuciones en GPU, gracias a las exportaciones precompiladas por arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio remite explícitamente a la card del modelo base (`depth-anything/DA3-SMALL`) para conocer "qué hace el modelo y con qué calidad". Tampoco se proporcionan métricas de latencia o throughput por NPU.

## Requisitos de hardware

- Memoria en ejecución estimada: 0,5 GB en AMD Ryzen AI NPU (XDNA2); 0,6 GB en Apple Neural Engine; 0,6 GB en Qualcomm Hexagon.
- Memoria mínima de máquina considerada por la herramienta: 8 GB en los tres casos.
- Descarga necesaria: 1,03 GB para AMD XDNA2; 0,57 GB para Apple Neural Engine; 1,03 GB para Qualcomm Hexagon (v73 y v81).
- AMD: Ryzen AI NPU XDNA2 (Strix Point y posteriores); verificado en Linux, Windows a través de XRT aún no verificado.
- Apple: cualquier Mac con Core AI, macOS 27 o posterior; compilaciones adelantadas para M1 a M5 y variantes.
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2), sobre Windows on Arm.
- No requiere GPU dedicada: está pensado para ejecutarse en la NPU integrada.
- Despliegue exclusivamente mediante la herramienta `bonsaiai` (comando `bonsaiai-image depth -m DA3-SMALL`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Despliegue en NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/DA3-SMALL | Conversion NPU de Depth Anything 3 Small | no aplica | Apache 2.0 | Si (AMD XDNA2, Apple ANE, Qualcomm Hexagon) | Hugging Face, requiere `bonsaiai` |
| depth-anything/DA3-SMALL | Modelo original de profundidad | no aplica | Apache 2.0 | No (pesos originales) | Hugging Face |
| Otros estimadores de profundidad monocular | no disponible | no aplica | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación cuantitativa. La comparación se limita, por tanto, al artefacto de despliegue frente al modelo original.

## Limitaciones y advertencias

- El repositorio no es un modelo de transformers, llama.cpp ni ONNX: solo funciona con la herramienta `bonsaiai`, lo que limita su integración en pipelines estándar.
- El `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers; no debe interpretarse como tal.
- La cuantización para NPU puede introducir degradación en la calidad del mapa de profundidad frente a los pesos originales en coma flotante; no se documenta la magnitud de esta pérdida.
- La estimación es de profundidad relativa, no métrica: no proporciona distancias absolutas en unidades físicas.
- El soporte en Windows para AMD XDNA2 a través de XRT está marcado como no verificado en la model card.
- En Mac sin carpeta específica de su chip, la exportación `coreai` debe compilarse la primera vez, lo que añade latencia inicial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas (la tarea es visual); no hay datos disponibles al respecto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del mismo.
- No se especifican los datos de entrenamiento del modelo base, por lo que no puede evaluarse la representatividad de su dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/DA3-SMALL
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
