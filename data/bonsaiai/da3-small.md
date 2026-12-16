# bonsaiai/DA3-SMALL

## Resumen

DA3-SMALL de bonsaiai es una conversión cuantizada y empaquetada del modelo Depth Anything 3 Small (depth-anything/DA3-SMALL) para su ejecución en unidades de procesamiento neuronal (NPU) de distintos fabricantes. El modelo original resuelve el problema de estimación de profundidad monocular: dada una imagen, predice un mapa de profundidad relativa junto con un mapa de confianza asociado. Esta versión no es un modelo de lenguaje ni un transformer de propósito general, sino un modelo de visión especializado en profundidad.

La relevancia de este repositorio radica en que permite ejecutar el modelo en hardware de aceleración neuronal sin necesidad de conversión previa por parte del usuario. Incluye exportaciones específicas para AMD Ryzen AI NPU (XDNA2), Apple Neural Engine mediante Core AI, y Qualcomm Hexagon NPU tanto a través de QNN como de ggml (formato GGUF). El repositorio tiene un tamaño total de 2,7 GB y el modelo cuenta con 22.069.760 parámetros.

Es importante señalar que estos archivos solo funcionan con la librería bonsaiai, no con transformers, llama.cpp ni ONNX. El archivo `config.json` es la lista de contenidos de bonsaiai, no una configuración de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad basado en Depth Anything 3 Small) |
| Parametros totales | 22.069.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | cuantización para NPU (formatos específicos por plataforma: IRON para AMD, Core AI para Apple, QNN para Qualcomm, ggml para Hexagon) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | formatos propietarios de NPU: IRON (AMD), Core AI (Apple), QNN (Qualcomm), GGUF (ggml-hexagon) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original Depth Anything 3 Small en la información proporcionada. El modelo base es depth-anything/DA3-SMALL (commit `e08cab65ca0ec38e7826075418411ab90cab4da3`), y esta versión es una conversión cuantizada del mismo. El pipeline declarado es `depth-estimation`, lo que indica que su tarea principal es la estimación de profundidad a partir de imágenes.

La innovación técnica de este repositorio no reside en el modelo en sí, sino en el proceso de conversión y empaquetado para múltiples plataformas de NPU. Cada exportación está optimizada para el hardware destino: las carpetas `amd-xdna2` contienen exportaciones IRON para NPU de AMD; `coreai` y `coreai-<chip>` contienen exportaciones Core AI para Apple Neural Engine (con compilación anticipada por chip); `qnn-v73` y `qnn-v81` contienen paquetes QNN para Qualcomm Hexagon; y `ggml-hexagon` contiene un paquete ggml en formato GGUF. No se proporcionan datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF/DPO).

## Capacidades

- Estimación de profundidad relativa a partir de una imagen (una vista).
- Generación de un mapa de confianza asociado al mapa de profundidad.
- Ejecución en NPU de AMD Ryzen AI (XDNA2: Strix Point y posteriores) en Linux (verificado) y Windows mediante XRT (no verificado).
- Ejecución en Apple Neural Engine en macOS 27 y posteriores, con exportaciones específicas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Ejecución en Qualcomm Hexagon NPU (qnn-v73: Snapdragon X; qnn-v81: Snapdragon X2) en Windows on Arm.
- Ejecución en Qualcomm Hexagon NPU mediante ggml (HTP) en Windows on Arm.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo de visión especializado en profundidad.

## Casos de uso

- Estimación de profundidad en dispositivos móviles y portátiles: el modelo puede ejecutarse en la NPU de un portátil con Ryzen AI o un Mac con Apple Silicon para generar mapas de profundidad en tiempo real a partir de la cámara, con un consumo de memoria de 0,5-0,7 GB según la plataforma.
- Realidad aumentada y mixta: la profundidad relativa y el mapa de confianza permiten colocar objetos virtuales en escenas reales con oclusión correcta, aprovechando la ejecución en NPU para mantener la latencia baja en dispositivos con Snapdragon X o Apple Neural Engine.
- Robótica y navegación autónoma: el modelo puede proporcionar percepción de profundidad monocular a robots equipados con NPU de Qualcomm o AMD, sirviendo como complemento a sensores de profundidad dedicados con un coste computacional reducido.
- Reconstrucción 3D y fotogrametría ligera: a partir de imágenes individuales, el modelo genera mapas de profundidad que pueden alimentar pipelines de reconstrucción de escenas o generación de mallas, ejecutándose en el propio dispositivo sin necesidad de GPU dedicada.
- Procesamiento de imágenes en el borde (edge computing): en entornos industriales o de vigilancia donde no hay GPU disponible, el modelo puede ejecutarse en la NPU integrada de mini-PC con Ryzen AI o dispositivos Windows on Arm para tareas de segmentación por profundidad.
- Edición fotográfica y efectos de desenfoque: el mapa de profundidad permite aplicar efectos de profundidad de campo (bokeh) en aplicaciones de edición de imagen que corren en macOS o Windows on Arm, aprovechando la aceleración por NPU para procesar imágenes de forma interactiva.
- Automoción y asistencia a la conducción: la estimación de profundidad monocular puede integrarse en sistemas de asistencia en vehículos equipados con plataformas Snapdragon, aportando información de distancia relativa a bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo original (depth-anything/DA3-SMALL) para conocer su rendimiento, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 0,5 GB en AMD Ryzen AI NPU (XDNA2); 0,6 GB en Apple Neural Engine; 0,7 GB en Qualcomm Hexagon NPU (tanto QNN como ggml).
- Memoria mínima de la máquina: 8 GB en todas las plataformas soportadas.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en NPU, no en GPU. Las plataformas soportadas son AMD Ryzen AI (XDNA2: Strix Point y posteriores), Apple Silicon con Core AI (M1 a M5 y variantes), y Qualcomm Snapdragon X / X2 con Hexagon NPU.
- Cabe en hardware de consumo: sí, en portátiles y dispositivos con las NPU mencionadas (Ryzen AI, Apple Silicon, Snapdragon X).
- Opciones de despliegue: únicamente mediante la librería bonsaiai (`bonsaiai-image depth -m DA3-SMALL`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni ONNX.
- Descarga por plataforma: 1,03 GB en AMD XDNA2; 0,57 GB en Apple Neural Engine; 0,62 GB en Qualcomm Hexagon (QNN o ggml).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/DA3-SMALL | 22.069.760 | no disponible (visión) | no disponible | Apache 2.0 | Hugging Face, solo con bonsaiai |
| depth-anything/DA3-SMALL | no disponible | no disponible (visión) | no disponible en la información | Apache 2.0 | Hugging Face |
| Otros modelos de estimación de profundidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base depth-anything/DA3-SMALL, del cual esta versión es una conversión cuantizada. No se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su integración en pipelines estándar.
- El archivo `config.json` no es una configuración de transformers, sino la lista de contenidos de bonsaiai; usarlo con otras herramientas puede causar errores.
- La estimación de profundidad es relativa, no métrica absoluta; no proporciona distancias en unidades físicas sin calibración adicional.
- La ejecución en Windows mediante XRT para AMD XDNA2 no está verificada (solo Linux está verificado).
- La ejecución en Apple Neural Engine requiere macOS 27 o posterior; en Macs sin carpeta específica de chip, la compilación Core AI se realiza la primera vez, lo que añade latencia inicial.
- Al ser una conversión cuantizada, puede haber pérdida de precisión respecto al modelo original, aunque no se cuantifica en la información disponible.
- No se dispone de información sobre sesgos, riesgo de alucinación (en el sentido de errores en la estimación de profundidad) ni limitaciones de idioma, al no ser un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta conversión comparten la misma licencia; se recomienda revisar las condiciones del modelo original.
- El repositorio tiene solo 260 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/DA3-SMALL
- Modelo base: https://huggingface.co/depth-anything/DA3-SMALL
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
- Commit del modelo base: `e08cab65ca0ec38e7826075418411ab90cab4da3`
