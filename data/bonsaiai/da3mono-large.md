# bonsaiai/DA3MONO-LARGE

## Resumen

DA3MONO-LARGE (bonsaiai) es una conversión cuantizada del modelo Depth Anything 3 Mono Large de depth-anything, empaquetada específicamente para ejecutarse en NPUs de dispositivos de consumo mediante la librería bonsaiai. No es un modelo de lenguaje: es un modelo de estimación de profundidad monocular que produce mapas de profundidad relativa y segmentación del cielo a partir de una imagen RGB.

El repositorio no contiene pesos en formato estándar (safetensors, GGUF genérico u ONNX), sino exportaciones precompiladas para cuatro familias de aceleradores: AMD Ryzen AI NPU (XDNA2), Apple Neural Engine (Core AI), Qualcomm Hexagon NPU (QNN v73/v81) y Qualcomm Hexagon mediante ggml. El objetivo es permitir la inferencia en NPU sin que el usuario tenga que convertir el modelo, descargando únicamente los artefactos compatibles con su hardware (entre 0,67 GB y 6,66 GB según plataforma).

El modelo base tiene 304.371.712 parámetros (~304 M) y licencia Apache 2.0. Su relevancia actual radica en la creciente disponibilidad de NPUs integradas en portátiles y dispositivos Arm (Ryzen AI, Snapdragon X, Apple Silicon), donde la estimación de profundidad en tiempo real es útil para visión por computador en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad monocular; arquitectura del base no detallada en la información) |
| Parametros totales | 304.371.712 (~304 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa imágenes con resoluciones de entrada específicas) |
| Tipos de cuantizacion | exportaciones NPU precompiladas (IRON para AMD, Core AI para Apple, QNN para Qualcomm, ggml-hexagon); no se especifica el esquema de cuantización numérica |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos específicos de NPU: `amd-xdna2` (IRON), `coreai` (Core AI), `qnn-v73`/`qnn-v81` (QNN), `ggml-hexagon` (ggml GGUF) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Depth Anything 3 Mono Large en la información proporcionada. La model card de la conversión remite explícitamente a la ficha original de depth-anything/DA3MONO-LARGE para conocer el comportamiento y el rendimiento del modelo.

Lo que sí se documenta es el proceso de conversión: cada carpeta del repositorio contiene una exportación compilada para un backend de NPU concreto. Para Apple Neural Engine se ofrecen exportaciones Core AI a varias resoluciones de entrada (280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504), lo que indica que el modelo trabaja con resoluciones de imagen fijas o acotadas. Para Qualcomm se incluyen los contextos ya compilados por el driver del HTP junto con tablas, `config.json` y tokenizer, de modo que el dispositivo no necesita compilar nada en tiempo de ejecución. La exportación para AMD se realizó el 2026-11-15; las de Core AI el 2026-12-03; las de QNN el 2026-12-10; y la de ggml-hexagon el 2026-12-14.

## Capacidades

- Estimación de profundidad monocular relativa a partir de una imagen RGB.
- Segmentación del cielo (el modelo devuelve profundidad y cielo, según la model card).
- Ejecución en NPU sin conversión previa por parte del usuario.
- Selección automática de artefactos según el hardware mediante la herramienta bonsaiai (`bonsaiai-image depth -m DA3MONO-LARGE`).
- Soporte de múltiples plataformas: Linux y Windows (XRT) en AMD XDNA2; macOS 27 y posteriores en Apple Neural Engine; Windows on Arm en Qualcomm Hexagon (QNN y ggml).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües de lenguaje.

## Casos de uso

- Visión por computador en el borde en portátiles con Ryzen AI: usar la exportación `amd-xdna2` para obtener mapas de profundidad en local sin GPU dedicada, aprovechando la NPU XDNA2 de Strix Point y posteriores.
- Aplicaciones de realidad aumentada en macOS: emplear las exportaciones Core AI en resoluciones como 504x504 para estimar profundidad en tiempo real en Macs con Neural Engine (M1 a M5).
- Procesamiento de imagen en dispositivos Windows on Arm: desplegar la exportación `qnn-v81` en equipos con Snapdragon X2 para tareas de profundidad en aplicaciones nativas Arm.
- Segmentación de cielo en pipelines fotográficos: combinar la salida de profundidad y cielo para reemplazo de cielo o composición automática en herramientas de edición.
- Automatización de captura de datos 3D aproximados: generar mapas de profundidad relativa para reconstrucción preliminar o efectos de desenfoque de fondo (bokeh) sin hardware gráfico dedicado.
- Integración en flujos de robótica o drones con Snapdragon: usar la variante ggml-hexagon para ejecutar el modelo sobre el HTP de Qualcomm en plataformas embebidas Windows on Arm.
- Evaluación comparativa de backends NPU: el repositorio permite medir el mismo modelo base en cuatro aceleradores distintos (AMD, Apple, Qualcomm QNN y Qualcomm ggml) con un único comando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de esta conversión no incluye métricas de precisión ni de latencia; remite a la ficha del modelo base (depth-anything/DA3MONO-LARGE) para conocer el rendimiento del modelo.

## Requisitos de hardware

- Memoria mínima de máquina indicada por el autor: 16 GB en todas las plataformas.
- Memoria en ejecución según plataforma: 1,4 GB en AMD Ryzen AI NPU (XDNA2); 0,9 GB en Apple Neural Engine; 1,5 GB en Qualcomm Hexagon (QNN y ggml).
- Descarga por plataforma: 6,59 GB (AMD `amd-xdna2`); 6,01 GB (Apple `coreai`); 6,66 GB (Qualcomm `qnn-v73`, `qnn-v81` y `ggml-hexagon`).
- Tamaño de las exportaciones individuales: 6,59 GB para AMD; 0,67 GB por resolución en Core AI; 6,32 GB (qnn-v73) y 6,33 GB (qnn-v81); 0,33 GB para `ggml-hexagon`.
- GPU dedicadas: no aplica; el modelo está orientado exclusivamente a NPUs.
- Cabe en hardware de consumo: sí, en equipos con NPU integrada (Ryzen AI XDNA2, Apple Silicon con Neural Engine, Snapdragon X/X2).
- Opciones de despliegue: únicamente la librería bonsaiai (`bonsaiai-image depth -m DA3MONO-LARGE`). No es compatible con transformers, llama.cpp ni ONNX según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/DA3MONO-LARGE | ~304 M | resoluciones de imagen acotadas (hasta 504x504 en Core AI) | no disponible | Apache 2.0 | exportaciones NPU para AMD, Apple y Qualcomm |
| depth-anything/DA3MONO-LARGE (base) | ~304 M | no disponible en esta ficha | no disponible aquí; ver ficha original | Apache 2.0 | pesos originales en Hugging Face |
| Otros modelos de profundidad monocular | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de estimación de profundidad monocular.

## Limitaciones y advertencias

- El repositorio no es un modelo de lenguaje: no admite prompts de texto, generación, tool calling ni razonamiento multi-paso.
- Los archivos solo funcionan con la librería bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX. El `config.json` del repositorio es la lista de artefactos de bonsaiai, no una configuración de transformers.
- La salida es profundidad relativa, no métrica absoluta; no debe interpretarse como distancia física calibrada sin post-procesado.
- Las resoluciones de entrada están acotadas (las exportaciones Core AI cubren hasta 504x504); imágenes de mayor resolución requerirán redimensionado.
- El soporte de Windows para AMD XDNA2 a través de XRT está marcado como "not checked yet" por el autor.
- Apple Neural Engine requiere macOS 27 o posterior; un Mac sin carpeta específica de su chip compila `coreai` la primera vez, lo que añade tiempo de arranque.
- Requiere al menos 16 GB de memoria en la máquina, lo que excluye dispositivos de gama baja.
- El modelo base no incluye información sobre sesgos, alucinación o idiomas en esta ficha; consúltese la ficha original para advertencias de uso.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y el aviso de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/DA3MONO-LARGE
- Modelo base: https://huggingface.co/depth-anything/DA3MONO-LARGE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base referenciado: `f465978e618db8cc79c83b8bbf24964857db1875`
