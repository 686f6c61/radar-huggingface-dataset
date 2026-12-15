# mobilint/YOLOv8n

## Resumen

`mobilint/YOLOv8n` es una versión cuantizada y compilada del detector de objetos YOLOv8n de Ultralytics, publicada por Mobilint para su plataforma de aceleración `aries-rb`. No es un modelo de lenguaje: es un modelo de visión por computador para detección de objetos, empaquetado en el formato propietario MXQv7 (5.282.914 bytes) en lugar de los pesos originales de Ultralytics.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue específico para el hardware y el toolchain de Mobilint, con una validación de release concreta (release check 1.5.1, ejecución `20261205T101707Z-aad8bb31`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras. El resultado reportado es mAP50-95 de 0,36872, con una retención del 98,76 % respecto al modelo de referencia.

El interés práctico está en que documenta un pipeline de cuantización GPTQ (variante `c0923-gptq`) con modos de ejecución `single`, `multi`, `global4` y `global8`, y con verificación de integridad mediante SHA-256. Para quien no use el runtime de Mobilint, el artefacto no es directamente utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia YOLOv8 de Ultralytics); detalles internos de capas no disponibles |
| Parametros totales | no disponible (el modelo base YOLOv8n se describe habitualmente como el de menor tamaño de la familia, pero no se da cifra en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion GPTQ, variante `c0923-gptq`; formato empaquetado MXQv7; modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para `aries-rb`); etiqueta `onnx` en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo deriva de `Ultralytics/YOLOv8`, un detector de objetos de una etapa orientado a inferencia en tiempo real. La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base: no hay datos sobre número de tokens, composición del dataset de entrenamiento, ni uso de técnicas de alineación como RLHF o DPO (no aplicables en un detector supervisado).

La innovación relevante de esta publicación no está en la arquitectura, sino en el pipeline de cuantización y compilación: cuantización GPTQ de la variante `c0923-gptq`, compilación con `inference_scheme: "all"` y generación de un artefacto MXQv7 con SHA-256 verificable (`8f54ed5bc5bea6b3cb95c2e5dedff12dd94c4e5876302e1011e15be27edd07a0`). El modelo se evalúa sobre `coco/val2017/all` con protocolo `coco/coco-bbox-map@1` y 5000 muestras, con hashes de anotaciones y de lista de muestras registrados para reproducibilidad.

## Capacidades

- Detección de objetos en imágenes (bounding boxes) sobre las clases de COCO.
- Inferencia en cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`, según el esquema de compilación `all`.
- Ejecución sobre la plataforma `aries-rb` de Mobilint mediante la librería `mobilint`.
- Verificación de integridad del artefacto por SHA-256 y tamaño en bytes.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, agentes ni capacidades multilingües: es exclusivamente un detector.

## Casos de uso

- Detección de objetos en tiempo real en dispositivos con acelerador `aries-rb`: el modelo está compilado para ese hardware con modos `single`/`multi`/`global4`/`global8`, lo que permite elegir el esquema de ejecución según el compromiso entre latencia y rendimiento.
- Validación de pipelines de cuantización: sirve como caso de referencia para comprobar que una cuantización GPTQ mantiene la precisión, dado que la model card reporta una retención de mAP50-95 del 98,76 % frente al modelo base.
- Control de calidad en líneas de producción industrial: detección de piezas o defectos visibles en imágenes de cámara, aprovechando el tamaño reducido del artefacto (5,28 MB).
- Sistemas de videovigilancia y conteo de personas u objetos: el modelo base YOLOv8n está pensado para inferencia rápida; en este caso, la ejecución queda supeditada al runtime de Mobilint.
- Reproducibilidad de benchmarks: el artefacto incluye hashes de anotaciones y de lista de muestras, lo que permite auditar la evaluación sobre COCO val2017 (5000 muestras) en un entorno de CI.
- Integración en flujos de visión embebida donde el formato MXQv7 y el toolchain `2ce0bc8a4676` ya forman parte de la infraestructura de despliegue.
- Referencia para desarrolladores que quieran comparar el rendimiento de YOLOv8n cuantizado con GPTQ frente al modelo original de Ultralytics en su propio conjunto de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mAP50-95 | 0,36872 | COCO val2017 (`coco/val2017/all`) | 5000 |
| Retencion de mAP50-95 | 98,76 % | COCO val2017 | 5000 |

Datos de la release check 1.5.1, ejecución `20261205T101707Z-aad8bb31`, toolchain `2ce0bc8a4676`. No se han publicado en la información disponible resultados de otros benchmarks (mAP50, latencia, throughput) ni comparaciones con modelos similares.

## Requisitos de hardware

- El artefacto está compilado para la plataforma `aries-rb` de Mobilint; no se indica que sea ejecutable en GPU convencionales.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible; el destino es el acelerador `aries-rb`.
- Compatibilidad con GPU de consumo: no disponible (no consta soporte para CUDA, ROCm ni inferencia en CPU).
- Opciones de despliegue: librería `mobilint` con el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles.
- Tamaño del artefacto: 5.282.914 bytes (aproximadamente 5,28 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8n (esta ficha) | no disponible | no aplica | mAP50-95 0,36872 en COCO val2017 (5000 muestras) | AGPL-3.0 | Hugging Face, formato MXQv7 para `aries-rb` |
| Ultralytics/YOLOv8 (modelo base) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio de Ultralytics |
| Otras variantes YOLOv8 (s, m, l, x) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio de Ultralytics |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas como YOLOv5, YOLOv9 o RT-DETR.

## Limitaciones y advertencias

- Dependencia total del runtime de Mobilint y del hardware `aries-rb`: el formato MXQv7 no es portable a otros entornos sin el toolchain correspondiente.
- La licencia AGPL-3.0 impone obligaciones de copyleft en caso de distribución o de ofrecer el modelo como servicio en red; conviene revisar el cumplimiento antes de uso comercial.
- La model card no documenta sesgos, tasas de alucinación (no aplica) ni limitaciones por clase o dominio; el rendimiento solo está verificado sobre COCO val2017.
- La cuantización GPTQ introduce una pérdida de precisión medida del 1,24 % en mAP50-95 respecto al modelo de referencia; en dominios distintos de COCO la degradación podría ser mayor.
- No se especifican requisitos de memoria, latencia ni compatibilidad con versiones concretas del runtime, lo que dificulta planificar despliegues en producción.
- El repositorio tiene un tamaño de 0,0 GB en los metadatos de Hugging Face y muy pocas descargas (83), lo que sugiere un uso limitado y poca validación comunitaria.
- No hay información sobre el número de parámetros del modelo ni sobre la arquitectura exacta de la variante `c0923-gptq`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv8n
- Repositorio del modelo base: https://github.com/ultralytics/ultralytics
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv8n
