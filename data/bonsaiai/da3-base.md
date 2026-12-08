# bonsaiai/DA3-BASE

## Resumen

DA3-BASE para NPUs es una conversión del modelo Depth Anything 3 Base (DA3-BASE) de depth-anything, publicada por bonsaiai, orientada a la inferencia de estimación de profundidad directamente sobre unidades de procesamiento neuronal (NPU) de consumo. El modelo original estima profundidad relativa a partir de una o varias vistas de una escena, y esta versión empaqueta los pesos cuantizados en formatos específicos para el NPU AMD XDNA2 (presente en Ryzen AI Strix Point y posteriores) y para el Apple Neural Engine mediante Core AI.

El repositorio no contiene un modelo de transformers, llama.cpp u ONNX, sino artefactos propietarios del runtime bonsaiai, que descarga únicamente la carpeta correspondiente al NPU de la máquina y ejecuta el modelo sin conversión previa. El tamaño total del repo es de 4,2 GB, distribuido entre el export para AMD (2,38 GB) y nueve exports Core AI para distintas resoluciones de entrada (0,22-0,23 GB cada uno).

Es relevante porque demuestra el despliegue de modelos de visión (depth estimation) en aceleradores de bajo consumo integrados en portátiles y equipos de sobremesa, con requisitos de memoria muy contenidos (0,6-0,75 GB en ejecución) y licencia Apache 2.0, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything 3 Base (transformer de estimación de profundidad); artefactos exportados a IRON (AMD XDNA2) y Core AI (Apple Neural Engine) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada por export: 280x504, 322x504, 336x504, 378x504, 504x280, 504x322, 504x336, 504x378 y 504x504) |
| Tipos de cuantizacion | cuantización para NPU (el autor indica "quantized"); no se detalla el esquema exacto (no disponible) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | artefactos propietarios bonsaiai: `amd-xdna2` (IRON) y `coreai` (Core AI), no safetensors/GGUF/ONNX |

## Arquitectura y entrenamiento

El modelo base es Depth Anything 3 Base, un transformer de estimación de profundidad que, en esta variante, se ejecuta como una sola vista: produce profundidad relativa y su mapa de confianza. La model card indica que admite también N vistas de una escena junto con sus cámaras (opción `--views N` de `iron_da3.py`), lo que sugiere capacidad de estimación multi-vista con información de pose. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que esta ficha se limita a los artefactos de conversión.

La innovación técnica de este repositorio no está en el entrenamiento, sino en la conversión: los pesos del modelo original (commit `f4a6c9b3c95e41c82048423d3493a81ec3fa810e` de depth-anything/DA3-BASE) se exportan a IRON para el NPU AMD XDNA2 y a Core AI para el Neural Engine de Apple, con compilación anticipada por chip (`coreai-h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y variantes c/s/d) o compilación en el primer uso. Los exports Core AI están especializados por resolución de entrada, lo que permite elegir el compromiso entre coste computacional y detalle espacial.

## Capacidades

- Estimación de profundidad relativa a partir de una imagen.
- Generación de un mapa de confianza asociado a la profundidad estimada.
- Estimación multi-vista: N imágenes de una escena junto con sus cámaras.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores) en Linux, con soporte Windows mediante XRT aún no verificado.
- Ejecución sobre Apple Neural Engine en macOS 27 y posteriores, con compilación por chip o en el primer uso.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de varias vistas de una escena con sus cámaras, el modelo produce profundidad relativa consistente que puede alimentar pipelines de reconstrucción densa en equipos sin GPU dedicada.
- Realidad aumentada en portátiles: la inferencia en NPU integrada (0,6-0,75 GB de memoria) permite estimar profundidad en tiempo casi real para superponer objetos virtuales sin cargar la GPU.
- Edición fotográfica con desenfoque selectivo: el mapa de profundidad y su confianza permiten aplicar profundidad de campo sintética en herramientas de retoque ejecutadas localmente en un Mac o un Ryzen AI.
- Robótica y drones de bajo consumo: la estimación de profundidad en el NPU libera la CPU y la GPU para otras tareas de control, con requisitos de memoria compatibles con sistemas embebidos de 16 GB.
- Segmentación y comprensión de escenas: usar la profundidad como señal auxiliar en pipelines de segmentación, detección de obstáculos o navegación autónoma.
- Procesamiento por lotes de imágenes en estaciones de trabajo: los exports Core AI por resolución permiten elegir el tamaño de entrada adecuado (desde 280x504 hasta 504x504) para maximizar el rendimiento según el contenido.
- Prototipado de visión en macOS: la compilación automática en el primer uso facilita probar el modelo en cualquier Mac con Core AI sin pasos manuales de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 0,75 GB en AMD Ryzen AI NPU (XDNA2) y 0,6 GB en Apple Neural Engine.
- Memoria mínima de la máquina: 16 GB en ambos casos.
- Descarga: 2,38 GB para AMD XDNA2; 2 GB para Apple Neural Engine (0,22-0,23 GB por export Core AI individual).
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en NPU, no en GPU.
- Cabe en hardware de consumo: sí, en portátiles y equipos con Ryzen AI Strix Point o posterior y en cualquier Mac con Core AI (macOS 27+).
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-image depth -m DA3-BASE`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/DA3-BASE (esta ficha) | no disponible | resoluciones de 280x504 a 504x504 | NPU AMD XDNA2 y Apple Neural Engine (runtime bonsaiai) | apache-2.0 | Hugging Face |
| depth-anything/DA3-BASE | no disponible | no disponible en esta ficha | GPU/CPU (transformers u otros) | apache-2.0 | Hugging Face |
| Otros modelos de depth estimation | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversión; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los archivos solo funcionan con el runtime bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- El soporte en Windows para AMD XDNA2 es mediante XRT y no está verificado por el autor.
- En macOS se requiere macOS 27 o posterior y un Mac con Core AI; los Mac sin carpeta específica de su chip compilan `coreai` en el primer uso, lo que añade latencia inicial.
- El modelo produce profundidad relativa, no absoluta; para medidas métricas se requiere calibración externa.
- No se detalla el esquema de cuantización ni la pérdida de precisión frente al modelo original.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la profundidad estimada puede ser incorrecta en regiones ambiguas; el mapa de confianza debe usarse para filtrar.
- No hay información sobre sesgos del dataset de entrenamiento original en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y del runtime bonsaiai por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/DA3-BASE
- Modelo base: https://huggingface.co/depth-anything/DA3-BASE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
