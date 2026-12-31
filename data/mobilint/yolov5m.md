# mobilint/YOLOv5m

## Resumen

`mobilint/YOLOv5m` es una version cuantizada y compilada del detector de objetos YOLOv5m de Ultralytics, publicada por Mobilint para su plataforma de aceleracion `aries-rb`. El repositorio no contiene pesos en formato generico, sino un artefacto propietario MXQv7 (formato de red neuronal compilada para el hardware de Mobilint) generado durante el proceso de verificacion de release de la toolchain.

El modelo resuelve la tarea de deteccion de objetos en imagenes (bounding boxes sobre las 80 clases de COCO) y resulta relevante para desarrolladores que despliegan inferencia sobre aceleradores de Mobilint, ya que el artefacto ha sido validado con una metrica reproducible: 0,44485 de mAP@[0.5:0.95] sobre las 5000 muestras de COCO val2017, con una retencion del 98,35 % respecto al modelo base.

Se trata, por tanto, de una ficha de despliegue de un modelo cuantizado de terceros, con licencia GPL-3.0 heredada de Ultralytics, un unico artefacto de 23,7 MB y soporte declarado para los modos de ejecucion `single`, `multi`, `global4` y `global8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; familia YOLOv5 (detector one-stage, base `Ultralytics/YOLOv5`, variante `m`) |
| Parametros totales | No disponible (el repositorio solo publica un artefacto cuantizado de 23,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye compilado en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | No aplica / no disponible (modelo de vision; interfaz textual no documentada) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto compilado para `aries-rb`); SHA-256 `32bb403cd68f79c435bf243d475a4ae34d42056adf3b3abe8f74391385e1a9b9` |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de YOLOv5m de Ultralytics, un detector de objetos de una sola etapa basado en una red convolucional con cuello de agregacion multiescala. La model card no documenta detalles de la arquitectura interna, del dataset de entrenamiento original (mas alla de la evaluacion en COCO) ni de los hiperparametros de cuantizacion.

La innovacion relevante de esta publicacion no esta en el entrenamiento sino en el pipeline de compilacion: Mobilint genera un artefacto MXQv7 especifico para su hardware `aries-rb`, con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y un esquema de inferencia `all`. La verificacion de release 1.5.1 (run `20261205T091459Z-e38aa6c1`, toolchain `2ce0bc8a4676`) reporta una retencion del 98,35 % en mAP@[0.5:0.95] sobre COCO val2017, lo que indica una perdida de precision por cuantizacion de aproximadamente 0,7 puntos porcentuales.

## Capacidades

- Deteccion de objetos con bounding boxes sobre las 80 clases de COCO.
- Metricas de evaluacion publicadas bajo el protocolo `coco/coco-bbox-map@1` sobre `coco/val2017/all`.
- Ejecucion acelerada en la plataforma `aries-rb` de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Integracion mediante la libreria `mobilint` (campo `library_name: mobilint`).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades de agente, segmentacion ni vision-lenguaje: es exclusivamente un detector de objetos.
- No se documentan capacidades multilingues ni modos de pensamiento tipo etiquetas think.

## Casos de uso

- Inspeccion industrial en linea: el modelo se ejecuta sobre `aries-rb` para localizar piezas y defectos en imagenes de camara, usando el modo `single` cuando la latencia es critica y `global4`/`global8` cuando prima el rendimiento por lote.
- Monitorizacion de trafico o aforo: deteccion de vehiculos y personas en capturas de camara fija, con la metrica mAP publicada como referencia de calidad antes de calibrar umbrales de confianza.
- Verificacion de pipeline de cuantizacion: el artefacto sirve como referencia de reproducibilidad (SHA-256 y run id documentados) para validar futuras versiones de la toolchain 2ce0bc8a4676 o superiores.
- Procesado por lotes en servidor: lotes de imagenes COCO-like evaluados con el modo `multi` para medir en produccion la misma metrica que reporta la model card.
- Prototipado en borde con acelerador dedicado: despliegue en dispositivos con `aries-rb` donde no se dispone de GPU generalista (NVIDIA) y se necesita un detector ligero de 23,7 MB.
- Control de calidad de datasets: ejecutar el detector sobre imagenes propias para preetiquetar bounding boxes y auditar anotaciones, aprovechando la inferencia de la libreria `mobilint`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,44485 | COCO val2017 (5000 muestras) | `coco/coco-bbox-map@1` |
| Retencion de mAP@[0.5:0.95] | 98,3463 % | COCO val2017 | Frente al modelo base |
| Tamano del artefacto | 23.718.959 bytes (aprox. 23,7 MB) | - | Formato MXQv7 |
| Release check | 1.5.1, run `20261205T091459Z-e38aa6c1`, toolchain `2ce0bc8a4676` | - | - |

No se publican resultados adicionales (por ejemplo mAP@0.5, precision/recall por clase o latencia por modo) en la informacion disponible. Tampoco se ofrece comparativa numerica frente a otras variantes de YOLOv5.

## Requisitos de hardware

- El artefacto esta compilado exclusivamente para el acelerador `aries-rb` de Mobilint; no hay informacion de VRAM ni de consumo porque no se distribuyen pesos genericos.
- No cabe en GPU consumer en su formato publicado: no existen pesos `safetensors`, `GGUF` ni `ONNX` en el repositorio (pese a la etiqueta `onnx`, el artefacto es MXQv7).
- Opciones de despliegue: libreria `mobilint` sobre `aries-rb`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Para ejecutar YOLOv5m en GPU generalista habria que emplear el modelo base `Ultralytics/YOLOv5` en su formato original, no este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5m (este) | No disponible (MXQv7 de 23,7 MB) | Solo inference en `aries-rb` | mAP@[0.5:0.95] = 0,44485 en COCO val2017 | GPL-3.0 | Hugging Face, uso ligado a hardware Mobilint |
| Ultralytics/YOLOv5 (base, variante m) | No disponible en la informacion | No disponible | No disponible en la informacion | GPL-3.0 (segun el modelo base) | Repositorio original de Ultralytics |
| Otras variantes de YOLOv5 (s, l, x) | No disponible | No disponible | No disponible en la informacion | GPL-3.0 | Repositorio de Ultralytics |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- El repositorio solo contiene un artefacto MXQv7 ligado al hardware `aries-rb`; fuera de esa plataforma el modelo no es utilizable sin recompilar.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso en productos distribuidos puede exigir liberar codigo derivado. Conviene revisarla antes de un despliegue comercial.
- Riesgo de alucinacion aplicable a deteccion: falsos positivos y cajas mal ajustadas en objetos pequenos u ocluidos, habitual en detectores one-stage; no se publican curvas por clase ni umbrales recomendados.
- La precision reportada (0,44485 mAP@[0.5:0.95]) corresponde exclusivamente a COCO val2017; no hay evidencia de generalizacion a dominios propios (industrial, medico, aereo).
- No hay informacion sobre sesgos por clase ni sobre el equilibrio del dataset de entrenamiento original.
- El modelo no soporta tareas de texto, razonamiento ni agentes; cualquier uso de ese tipo requiere un modelo distinto.
- La cuantizacion reduce la precision un 1,65 % en mAP respecto al modelo base (retencion del 98,3463 %).
- La model card no documenta versionado de la toolchain fuera del hash `2ce0bc8a4676`; cambios de version pueden invalidar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLOv5m
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5m
- Repositorio original de YOLOv5: https://github.com/ultralytics/yolov5
