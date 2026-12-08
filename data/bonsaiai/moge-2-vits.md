# bonsaiai/moge-2-vits

## Resumen

MoGe-2 ViT-S es un modelo de estimacion de profundidad monoculo con salida de mapas de profundidad metrica, nubes de puntos, normales de superficie y mascara de validez. El modelo original lo desarrolla Ruicheng (Microsoft Research Asia) dentro del proyecto MoGe, y esta ficha concreta corresponde a la conversion realizada por bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD (XDNA2, Ryzen AI) y de Apple (Neural Engine mediante Core AI).

La relevancia de esta variante no esta en el modelo en si, sino en el empaquetado: bonsaiai ha cuantizado y exportado los pesos originales a formatos especificos de NPU (IRON para AMD, Core AI para Apple), de modo que el modelo se ejecuta en aceleradores de bajo consumo sin necesidad de conversion previa por parte del usuario. Esto lo hace interesante para despliegues en portatiles y equipos de sobremesa con NPU integrada, donde una GPU dedicada no esta disponible o no se quiere usar.

El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos compilados para NPU. La arquitectura subyacente es un transformer ViT-S (variante pequena de Vision Transformer) con cabeceras de regression para profundidad, puntos y normales. El contexto, los parametros exactos y los datos de entrenamiento no se detallan en la informacion disponible; se remite a la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S) con cabeceras de profundidad, puntos, normales y mascara |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | cuantizacion para NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine); no se especifica el esquema numerico exacto |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | artefactos propietarios de bonsaiai: `amd-xdna2` (IRON) y `coreai` / `coreai-<chip>` (Core AI); no safetensors, no GGUF, no ONNX |
| Modelo base | Ruicheng/moge-2-vits-normal (commit 26b477f41595707c5db6770294c0d1721e8ed4ed) |
| Tamano del repositorio | 3.7 GB |
| Pipeline | depth-estimation |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Vision Transformer de tamano pequeno (ViT-S) que procesa una imagen de entrada y produce varias salidas densas por pixel: profundidad metrica (en unidades reales, no relativa), coordenadas 3D de nube de puntos, normales de superficie y una mascara que indica que pixeles tienen prediccion valida. Esta combinacion de salidas en un solo pase es la caracteristica distintiva de la familia MoGe frente a modelos de profundidad que solo devuelven un mapa relativo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplicable a un modelo de vision) ni innovaciones de decodificacion. La model card de esta variante remite explicitamente a la del modelo original para esos datos. Lo que si se documenta es el proceso de conversion: los pesos originales se han exportado a IRON para AMD XDNA2 y a Core AI para Apple Neural Engine, con compilacion anticipada por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d) y compilacion en el primer uso para Macs sin carpeta especifica.

## Capacidades

- Estimacion de profundidad metrica a partir de una unica imagen RGB.
- Generacion de nubes de puntos 3D por pixel.
- Prediccion de normales de superficie.
- Mascara de validez por pixel para filtrar regiones sin prediccion fiable.
- Ejecucion en NPU de AMD Ryzen AI (XDNA2, Strix Point y posteriores) y en Apple Neural Engine (macOS 27 y posteriores).
- Seleccion automatica de la exportacion adecuada segun la NPU detectada (descarga solo lo que la maquina ejecuta).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Reconstruccion 3D en portatiles con NPU: un portatil con Ryzen AI puede generar nubes de puntos y normales de una foto sin GPU dedicada, usando el modelo via `bonsaiai-image depth -m moge-2-vits`; util para escaneo de interiores o modelado rapido sobre el terreno.
- Realidad aumentada en macOS: la exportacion Core AI permite insertar objetos virtuales con oclusion correcta en tiempo real en Macs con Neural Engine, aprovechando la profundidad metrica y la mascara de validez.
- Robotica de bajo consumo: integracion en robots o drones con NPU integrada para percepcion de profundidad en navegacion, evitando el coste energetico de una GPU.
- Post-procesado fotografico: desenfoque de fondo sintetico (efecto bokeh) y separacion de sujeto usando la mascara y la profundidad metrica en lugar de profundidad relativa, lo que permite elegir el plano de enfoque en unidades fisicas.
- Digitalizacion de patrimonio y documentacion tecnica: captura de geometria aproximada de objetos y espacios con una sola imagen, aprovechando la salida de nube de puntos para mediciones orientativas.
- Prototipado en investigacion de vision: banco de pruebas para comparar profundidad metrica frente a modelos relativos en hardware de borde, con despliegue reproducible en AMD y Apple sin recompilar.
- Previsualizacion en pipelines de videojuegos o VFX: generacion rapida de mapas de profundidad y normales para pruebas de iluminacion o composicion antes del render final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la del modelo base (Ruicheng/moge-2-vits-normal) para evaluacion de calidad; no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): memoria de maquina minima 8 GB, consumo en ejecucion 1.9 GB, descarga 2.52 GB. Linux verificado; Windows a traves de XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): memoria de maquina minima 8 GB, consumo en ejecucion 0.8 GB, descarga 1.37 GB.
- No requiere GPU dedicada: el modelo esta disenado para ejecutarse en la NPU integrada.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; solo funciona con la libreria bonsaiai.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Despliegue en NPU | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/moge-2-vits (esta ficha) | no disponible (ViT-S) | profundidad metrica, puntos, normales, mascara | MIT | Si (AMD XDNA2, Apple ANE) | Hugging Face |
| Ruicheng/moge-2-vits-normal | no disponible (ViT-S) | profundidad metrica, puntos, normales, mascara | MIT | No (pesos originales) | Hugging Face |
| Depth Anything V2 (variantes ViT-S/B/L) | ViT-S a ViT-L | profundidad relativa | Apache 2.0 / CC-BY-NC segun variante | No de forma nativa | Hugging Face |
| MiDaS (variantes) | ViT-S a ViT-L | profundidad relativa | MIT | No de forma nativa | Hugging Face |

La comparativa se limita a categoria y licencia; no se dispone de cifras de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona con la libreria bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- La cuantizacion para NPU puede degradar la precision respecto a los pesos originales; no se documenta el error introducido.
- La salida de profundidad metrica depende de la calibracion de la imagen de entrada; escenas con poca textura, superficies reflectantes o iluminacion extrema pueden producir predicciones poco fiables, reflejadas parcialmente en la mascara de validez.
- No procesa texto ni lenguaje: no es adecuado para tareas de NLP, agentes o tool calling.
- La licencia MIT del modelo base se mantiene, pero el usuario debe verificar las condiciones de la libreria bonsaiai para uso comercial en produccion.
- La exportacion para Windows via XRT no esta verificada; el soporte en Windows AMD es experimental.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni comunidad establecida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/moge-2-vits
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vits-normal
- Repositorio de la libreria bonsaiai: https://github.com/shibukawa/bonsaiai
- Repositorio MoGe (Microsoft): https://github.com/microsoft/MoGe
- Licencia MoGe: https://github.com/microsoft/MoGe/blob/main/LICENSE
