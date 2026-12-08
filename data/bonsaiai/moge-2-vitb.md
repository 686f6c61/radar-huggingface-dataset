# bonsaiai/moge-2-vitb

## Resumen

MoGe-2 ViT-B es un modelo de estimación de profundidad métrica, normales de superficie, nube de puntos y máscara de validez a partir de una sola imagen. Lo desarrolla el equipo de Microsoft Research (repositorio original `Ruicheng/moge-2-vitb-normal`) y esta ficha documenta la conversión publicada por `bonsaiai` para ejecutarse directamente sobre NPUs, no sobre GPU convencional. La relevancia de esta versión concreta no esta en el modelo en si, sino en el empaquetado: permite ejecutar MoGe-2 en el NPU de un AMD Ryzen AI (XDNA2, Strix Point y posteriores) o en el Neural Engine de un Mac con Core AI, sin pasar por un proceso de conversión manual.

El modelo base es un transformer tipo ViT de tamano "base" (ViT-B), entrenado para predecir profundidad métrica (es decir, en unidades del mundo real, no solo profundidad relativa) junto con normales y una máscara que indica que píxeles son fiables. Esta orientado a tareas de reconstruccion 3D monocular: generar mapas de profundidad, nubes de puntos y mapas de normales a partir de una unica fotografia.

Esta version de `bonsaiai` no es un modelo nuevo ni un fine-tuning: es una cuantizacion y exportacion del modelo original a formatos de NPU (IRON para AMD XDNA2 y Core AI para Apple). No es compatible con transformers, llama.cpp ni ONNX; requiere la herramienta `bonsaiai` para ejecutarse. El repositorio ocupa 6,2 GB en total, aunque cada maquina descarga solo el subconjunto que su NPU necesita (entre 1 GB y 3,8 GB segun plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B) para estimacion de profundidad y normales; exportado a IRON (AMD XDNA2) y Core AI (Apple Neural Engine) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | cuantizacion para NPU; el tipo exacto (INT8, INT4, etc.) no esta detallado en la model card |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | exportaciones propietarias de `bonsaiai`: `amd-xdna2` (IRON) y `coreai` / `coreai-<chip>` (Core AI); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo base MoGe-2 ViT-B es un transformer de vision (ViT de tamano base) que toma una imagen y produce simultaneamente un mapa de profundidad métrica, un mapa de normales de superficie y una máscara de validez. La arquitectura concreta, el numero de tokens de entrenamiento y la composicion del dataset no se detallan en la informacion proporcionada; para ello hay que consultar la model card original de `Ruicheng/moge-2-vitb-normal` y el repositorio `microsoft/MoGe`.

La contribucion tecnica de esta version es la conversion a formatos de NPU. El export para AMD se genera con IRON (el formato de compilacion de AMD para XDNA2) y es identico en Linux y Windows. El export para Apple usa Core AI, con variantes precompiladas por chip (`coreai-h13g` para M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5, y sus variantes c/s/d); en un Mac sin carpeta especifica para su chip, la exportacion generica `coreai` se compila en el primer uso. Las exportaciones de Core AI estan ademas especializadas por resolucion de entrada (nueve resoluciones entre 532x938 y 938x532, todas con el mismo numero de pixeles aproximadamente), lo que sugiere que el modelo se compila para formas de entrada fijas.

## Capacidades

- Estimacion de profundidad métrica a partir de una unica imagen (unidades del mundo real, no solo relativas).
- Prediccion de normales de superficie por pixel.
- Generacion de nube de puntos 3D a partir de la imagen y la profundidad estimada.
- Produccion de una máscara de validez que indica que regiones de la prediccion son fiables.
- Ejecucion en NPU: AMD Ryzen AI (XDNA2, Strix Point y posteriores) y Apple Neural Engine (Macs con Core AI, macOS 27 o posterior).
- No soporta tool calling, agentes, texto ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Reconstruccion 3D monocular en local: a partir de una foto se obtiene profundidad, normales y nube de puntos para generar mallas o escenas 3D, ejecutando todo en el NPU del portatil sin GPU dedicada.
- Digitalizacion de espacios en movil o portatil: capturar fotos de una habitacion u objeto y estimar su geometria para visores de realidad aumentada o catalogos 3D, aprovechando que el modelo corre en el Neural Engine de un Mac.
- Preprocesado para pipelines de vision por computador: usar la profundidad y las normales como entrada auxiliar de modelos de segmentacion, deteccion o síntesis novel-view, ejecutando el paso de profundidad en el NPU para liberar la GPU.
- Robotica y navegacion de bajo consumo: estimacion de profundidad en tiempo casi real en un dispositivo con Ryzen AI, donde el NPU dedicado reduce el consumo frente a una GPU.
- Edicion fotografica con desenfoque de profundidad: generar un mapa de profundidad métrica para aplicar bokeh sintetico o efectos de reenfoque en postproduccion, con la máscara de validez para evitar artefactos en bordes.
- Prototipado de investigacion en reconstruccion 3D: evaluar MoGe-2 en hardware de consumo (Mac o portatil AMD) sin necesidad de convertir manualmente los pesos a un formato de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de precision ni de latencia; remite a la model card del modelo original para evaluar su calidad.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): requiere 16 GB de memoria de maquina, 2,1 GB en ejecucion y 3,8 GB de descarga (carpeta `amd-xdna2`). Linux verificado; Windows a traves de XRT no verificado todavia.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): requiere 16 GB de memoria, 1 GB en ejecucion y 2,65 GB de descarga (carpetas `coreai` y `coreai-<chip>`).
- No esta pensado para GPU convencional (NVIDIA, AMD Radeon); no hay soporte de CUDA, ROCm ni Metal a traves de esta conversion.
- Opciones de despliegue: exclusivamente la herramienta `bonsaiai` (comando `bonsaiai-image depth -m moge-2-vitb`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| MoGe-2 ViT-B (esta conversion) | ViT para profundidad y normales | no disponible (ViT-B) | no aplica | MIT | NPU via `bonsaiai` |
| MoGe-2 ViT-B original (`Ruicheng/moge-2-vitb-normal`) | ViT para profundidad y normales | no disponible (ViT-B) | no aplica | MIT | GPU/CPU via PyTorch |
| Depth Anything V2 | ViT para profundidad (relativa/metrica segun variante) | no disponible | no aplica | no disponible | GPU/CPU via PyTorch, ONNX |

La comparativa se limita a senalar la diferencia principal: esta version solo anade el empaquetado para NPU; en precision y capacidades equivale al modelo original, que es la referencia a consultar para comparaciones de calidad frente a Depth Anything u otros estimadores de profundidad. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card original no documenta sesgos; al ser un modelo de vision, puede heredar sesgos de los datasets de imagenes con los que se entreno el modelo base.
- Riesgo de alucinacion geometrica: en escenas ambiguas, superficies reflectantes o con poca textura, la profundidad y las normales pueden ser incorrectas; la máscara de validez ayuda a detectarlo pero no lo elimina.
- Solo funciona con la herramienta `bonsaiai`; no es un modelo de transformers ni ONNX, y `config.json` no es un config de transformers. Integrarlo en un pipeline existente requiere adaptarse a esa herramienta.
- Requiere hardware especifico: NPU AMD XDNA2 o Neural Engine de Apple. No funciona en GPU NVIDIA ni en CPU generica a traves de esta conversion.
- En Windows con AMD, el soporte via XRT no esta verificado por el autor.
- En Macs sin carpeta `coreai-<chip>` precompilada, la primera ejecucion compila el modelo, lo que anade latencia inicial.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright del modelo original (Microsoft/MoGe).
- El repositorio se creo en diciembre de 2026 y no tiene descargas ni likes; es una conversion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/bonsaiai/moge-2-vitb
- Modelo base original: https://huggingface.co/Ruicheng/moge-2-vitb-normal
- Repositorio del modelo original (Microsoft MoGe): https://github.com/microsoft/MoGe
- Licencia del modelo original: https://github.com/microsoft/MoGe/blob/main/LICENSE
- Herramienta de ejecucion `bonsaiai`: https://github.com/shibukawa/bonsaiai
