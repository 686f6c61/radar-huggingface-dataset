# bonsaiai/DA3MONO-LARGE

## Resumen

DA3MONO-LARGE de bonsaiai es una conversión cuantizada del modelo Depth Anything 3 Mono Large (depth-anything/DA3MONO-LARGE) empaquetada específicamente para su ejecución en unidades de procesamiento neuronal (NPU) de consumo. No se trata de un modelo de lenguaje ni de un transformer generativo: es un modelo de estimación de profundidad monocular que produce mapas de profundidad relativa y una máscara de cielo a partir de una única imagen de entrada. La relevancia de este repositorio no está en el modelo en sí, sino en el formato: bonsaiai lo ha exportado para AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (Core AI, macOS 27+) y Qualcomm Hexagon (qnn-v73 y qnn-v81, Snapdragon X y X2), de modo que el hardware descarga únicamente los artefactos que su NPU puede ejecutar.

El paquete no es compatible con transformers, llama.cpp ni ONNX: requiere la librería bonsaiai (github.com/shibukawa/bonsaiai) y su propio `config.json`, que actúa como manifiesto de contenidos y no como configuración de transformers. El repositorio ocupa 24,9 GB en total, pero cada máquina descarga entre 0,9 GB (Apple, memoria en ejecución) y 6,59 GB (AMD y Qualcomm) según su carpeta. La licencia es Apache 2.0, heredada del modelo base.

El interés para desarrolladores e investigadores es práctico: permite desplegar estimación de profundidad de alta calidad en portátiles y equipos de consumo sin GPU dedicada, aprovechando la NPU integrada con un consumo energético bajo y una latencia adecuada para aplicaciones en tiempo real. Las fechas de creación del repositorio (diciembre de 2026) y de los artefactos (noviembre y diciembre de 2026) indican un ecosistema reciente y en evolución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad monocular, base Depth Anything 3 Mono Large) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | cuantizado para NPU (export IRON para AMD, Core AI para Apple, QNN para Qualcomm); esquema exacto no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos propietarios de bonsaiai (IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon); no es safetensors, GGUF ni ONNX |
| Tamaño del repositorio | 24,9 GB (descarga por máquina: 0,9 GB Apple, 6,59 GB AMD/Qualcomm) |
| Pipeline | depth-estimation |
| Modelo base | depth-anything/DA3MONO-LARGE (commit f465978e618db8cc79c83b8bbf24964857db1875) |
| Resoluciones de entrada | 280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378, 504x504 (export Core AI) |

## Arquitectura y entrenamiento

La arquitectura interna del modelo base no está detallada en la información proporcionada; se sabe que Depth Anything 3 Mono Large es un modelo de estimación de profundidad monocular que predice profundidad relativa y una máscara de cielo a partir de una sola imagen. El repositorio de bonsaiai no contiene los pesos originales en formato estándar, sino exportaciones compiladas y cuantizadas para tres familias de NPU: AMD XDNA2 mediante el formato IRON, Apple Neural Engine mediante Core AI (con compilación anticipada por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) y Qualcomm Hexagon mediante contextos QNN compilados para las arquitecturas v73 (Snapdragon X) y v81 (Snapdragon X2).

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de visión de este tipo). La innovación técnica destacable es el propio pipeline de conversión: los contextos QNN incluyen las tablas, el `config.json` y el tokenizer necesarios para que la máquina no descargue el checkpoint original ni compile nada en tiempo de ejecución, y las exportaciones Core AI se compilan en el Mac la primera vez si no existe una carpeta específica para el chip. Las exportaciones Core AI están disponibles en nueve resoluciones de entrada distintas, lo que permite ajustar la relación de aspecto y el coste computacional.

## Capacidades

- Estimación de profundidad relativa monocular a partir de una única imagen RGB.
- Predicción de máscara de cielo junto con el mapa de profundidad.
- Ejecución en NPU de consumo: AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- Soporte de múltiples resoluciones de entrada en la exportación Core AI (nueve combinaciones entre 280 y 504 píxeles).
- Compilación anticipada por chip en Apple (M1 a M5 y variantes) y por arquitectura en Qualcomm (v73, v81).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reconstrucción 3D en dispositivos móviles y portátiles: el modelo genera mapas de profundidad relativa que alimentan pipelines de fotogrametría o generación de mallas, ejecutándose en la NPU del propio equipo sin depender de la nube.
- Realidad aumentada y mixta: la máscara de cielo y la profundidad permiten ocluir objetos virtuales detrás de elementos reales y segmentar el horizonte en tiempo real en gafas o visores con Snapdragon X2 o Apple Silicon.
- Edición fotográfica con desenfoque de profundidad: aplicaciones de retoque pueden usar el mapa de profundidad para sintetizar bokeh o separar planos focales, aprovechando la baja latencia de la NPU en equipos de consumo.
- Robótica y drones de bajo consumo: la estimación monocular en NPU reduce el consumo energético frente a GPU, lo que resulta adecuado para navegación basada en visión en plataformas embebidas con Qualcomm Hexagon.
- Automoción y asistencia a la conducción: la detección de profundidad y cielo puede complementar sistemas de percepción en vehículos con SoC Snapdragon, ejecutándose localmente sin conexión.
- Procesado de vídeo en tiempo real: la exportación Core AI con compilación por chip permite procesar fotogramas sucesivos en el Neural Engine de un Mac, por ejemplo para estabilización o segmentación de escenas.
- Escaneo de documentos y digitalización 3D: la profundidad relativa ayuda a corregir la perspectiva de documentos fotografiados y a reconstruir superficies en aplicaciones de captura con Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 16 GB de memoria de máquina, 1,4 GB en ejecución, 6,59 GB de descarga. Linux verificado; Windows mediante XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): 16 GB de memoria de máquina, 0,9 GB en ejecución, 6,01 GB de descarga. Compilación anticipada para h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
- Qualcomm Hexagon NPU (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2): 16 GB de memoria de máquina, 1,4 GB en ejecución, 6,59 GB de descarga. Windows on Arm.
- No requiere GPU dedicada; el objetivo es la NPU integrada. No se especifican modelos de GPU NVIDIA o AMD discretas compatibles.
- Despliegue exclusivamente mediante la librería bonsaiai: `bonsaiai-image depth -m DA3MONO-LARGE`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Descarga selectiva por hardware: `hf download bonsaiai/DA3MONO-LARGE --include "amd-xdna2/*"` (o la carpeta correspondiente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/DA3MONO-LARGE | Exportación NPU de Depth Anything 3 Mono Large | Hasta 504x504 (Core AI) | Apache 2.0 | Hugging Face, requiere bonsaiai |
| depth-anything/DA3MONO-LARGE | Modelo original de estimación de profundidad | no disponible | Apache 2.0 | Hugging Face |
| Depth Anything V2 (referencia de la familia) | Estimación de profundidad monocular | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El repositorio no funciona con transformers, llama.cpp ni ONNX; solo con la librería bonsaiai. Intentar cargarlo con herramientas estándar fallará.
- El `config.json` incluido es un manifiesto de bonsaiai, no una configuración de transformers.
- La cuantización para NPU puede introducir pérdida de precisión en los mapas de profundidad respecto al modelo original; no se documenta el error métrico.
- Solo se soportan las plataformas y arquitecturas listadas: AMD XDNA2, Apple Neural Engine con Core AI y Qualcomm Hexagon v73/v81. Otras NPU no están cubiertas.
- El soporte en Windows para AMD mediante XRT no está verificado según la model card.
- Requiere 16 GB de memoria de máquina como mínimo en todas las plataformas.
- Modelo puramente visual: no procesa texto, no tiene capacidades multilingües ni de agente.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de estimaciones de profundidad incorrectas en escenas ambiguas, superficies reflectantes o texturas repetitivas.
- Licencia Apache 2.0 permite uso comercial, pero los artefactos derivados quedan sujetos a la misma licencia y a la dependencia de la librería bonsaiai.
- No se documentan sesgos específicos del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/DA3MONO-LARGE
- Modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
