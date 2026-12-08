# bonsaiai/DA3-SMALL

## Resumen

DA3-SMALL para NPUs es una conversión del modelo Depth Anything 3 Small de depth-anything, empaquetada por bonsaiai para ejecutarse directamente sobre unidades de procesamiento neuronal (NPU) en lugar de GPUs. El modelo original resuelve estimación de profundidad monocular: dada una imagen, produce un mapa de profundidad relativa junto con una medida de confianza por píxel. Esta versión no es un modelo de transformers, llama.cpp ni ONNX, sino un artefacto específico del runtime bonsaiai con pesos cuantizados y exportados para AMD XDNA2 (Ryzen AI, Strix Point y posteriores) y para el Apple Neural Engine vía Core AI.

La relevancia de esta ficha es acotada pero clara: permite ejecutar estimación de profundidad en hardware de bajo consumo (NPUs integradas en portátiles y Macs) sin necesidad de convertir el modelo a mano ni de disponer de una GPU dedicada. El repositorio ocupa 1,5 GB e incluye exportaciones separadas por plataforma y por resolución de entrada, de modo que el runtime descarga solo la variante que la máquina puede ejecutar.

Se trata de un modelo de visión puro, sin capacidades de generación de texto, razonamiento, código ni tool calling. Su licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es depth-estimation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimacion de profundidad basado en el base Depth Anything 3 Small; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | pesos cuantizados para NPU (exportaciones IRON para AMD XDNA2 y Core AI para Apple Neural Engine); no se especifica el esquema numerico exacto |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | exportaciones propietarias del runtime bonsaiai: `amd-xdna2` (IRON) y `coreai` / `coreai-<chip>` (Core AI); no son safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo original ni su proceso de entrenamiento; remite explícitamente a la card de depth-anything/DA3-SMALL para esa información. Lo que sí documenta es el proceso de conversión: los pesos del modelo base (commit `e08cab65ca0ec38e7826075418411ab90cab4da3`) se cuantizan y se exportan a dos formatos de NPU. Para AMD se genera una exportación IRON con dos artefactos (`da3-small-mv3` de 0,13 GB y `da3-small` de 1,03 GB). Para Apple se generan exportaciones Core AI por resolución de entrada (280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504), cada una de unos 0,06-0,07 GB, además de variantes compiladas por chip (`h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y sus variantes c/s/d).

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque no aplican al artefacto publicado: este repositorio contiene únicamente la conversión para NPU, no un modelo reentrenado.

## Capacidades

- Estimación de profundidad relativa monocular a partir de una única vista de imagen.
- Salida de mapa de profundidad acompañado de una medida de confianza por píxel.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores) en Linux, con soporte de Windows vía XRT indicado como no verificado.
- Ejecución sobre Apple Neural Engine en macOS 27 y posteriores, con compilación anticipada por chip o compilación en el primer uso.
- Soporte de múltiples resoluciones de entrada en la exportación Core AI (nueve relaciones de aspecto y tamaños entre 280x504 y 504x504).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reconstrucción 3D en dispositivos de borde: el modelo genera mapas de profundidad relativa que alimentan pipelines de fotogrametría o generación de mallas en un portátil con NPU, sin GPU dedicada ni conexión a la nube.
- Realidad aumentada en movilidad: la estimación de profundidad por vista única permite colocar objetos virtuales con oclusión aproximada en aplicaciones para Mac o portátiles Ryzen AI, aprovechando el bajo consumo de la NPU.
- Preprocesado en robótica de bajo consumo: un robot o dron con cómputo integrado puede obtener profundidad de una cámara monocular para navegación reactiva, con la ventaja de que el modelo corre en el mismo SoC.
- Asistencia a la accesibilidad: generación de descripciones espaciales o avisos de obstáculos a partir de una imagen, combinando el mapa de profundidad con lógica de aplicación propia.
- Edición fotográfica y efecto bokeh: el mapa de profundidad y su confianza permiten separar primer plano y fondo para desenfoque selectivo en herramientas de escritorio para macOS.
- Automatización de flujos de visión en CI o escritorio: al ejecutarse mediante el comando `bonsaiai-image depth -m DA3-SMALL`, se puede integrar en scripts de procesado por lotes de imágenes sin depender de CUDA.
- Prototipado de investigación en NPUs: sirve como referencia para medir latencia y consumo de un modelo de profundidad en XDNA2 o en el Neural Engine antes de invertir en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (AbsRel, RMSE, delta) ni de latencia o throughput para ninguna de las plataformas.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en ambas plataformas según la tabla de la model card.
- Memoria en ejecución: 0,5 GB en AMD Ryzen AI NPU (XDNA2) y 0,6 GB en Apple Neural Engine.
- Descarga: 1,03 GB para AMD XDNA2 y 0,57 GB para Apple Core AI.
- AMD: requiere NPU XDNA2 (Strix Point o posterior); Linux verificado, Windows a través de XRT no verificado.
- Apple: requiere macOS 27 o posterior y un Mac con Core AI; los chips M1 a M5 tienen carpeta propia (`coreai-h13g` a `coreai-h17g` y variantes c/s/d); un Mac sin carpeta específica compila `coreai` en el primer uso.
- No se ejecuta en GPU convencionales ni en CPU mediante este repositorio: no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| bonsaiai/DA3-SMALL | Conversion para NPU de Depth Anything 3 Small | no disponible | no aplica | Apache 2.0 | Solo runtime bonsaiai (AMD XDNA2, Apple Neural Engine) |
| depth-anything/DA3-SMALL | Modelo original de estimacion de profundidad | no disponible | no aplica | Apache 2.0 | Transformers y ecosistema estandar |
| Otros modelos de profundidad monocular (p. ej. MiDaS, Depth Anything V2) | Estimacion de profundidad | no disponible en la informacion proporcionada | no aplica | variable | GPU/CPU via frameworks estandar |

La comparación relevante es con el modelo base: esta versión intercambia portabilidad de framework por ejecución nativa en NPU con cuantización, y no puede usarse fuera del runtime bonsaiai. Frente a alternativas de profundidad monocular de propósito general, la ventaja es el consumo y la integración en hardware de borde; la desventaja es la dependencia total de un runtime específico y la ausencia de métricas publicadas en este repositorio.

## Limitaciones y advertencias

- Los archivos solo funcionan con el runtime bonsaiai; no son cargables por transformers, llama.cpp ni ONNX, y `config.json` no es una configuración de transformers.
- La cuantización para NPU puede degradar la precisión del mapa de profundidad respecto al modelo original; no se publican métricas que cuantifiquen esa pérdida.
- El soporte en Windows para AMD XDNA2 está indicado como no verificado.
- El soporte en Apple requiere macOS 27 o posterior; en Macs sin carpeta de chip específica hay una compilación en el primer uso que añade latencia inicial.
- La model card no documenta sesgos del modelo base; al ser un modelo de visión, los sesgos relevantes serían los del dataset de entrenamiento original, no descritos aquí.
- Riesgo de estimaciones erróneas en escenas con superficies reflectantes, transparentes o texturas repetitivas, habitual en profundidad monocular; no se documenta en esta card.
- Uso comercial permitido por la licencia Apache 2.0, heredada del modelo base, sin restricciones adicionales indicadas.
- No apto para tareas de lenguaje, razonamiento ni agentes: es exclusivamente un modelo de profundidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/DA3-SMALL
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
