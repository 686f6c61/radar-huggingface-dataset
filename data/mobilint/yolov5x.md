# mobilint/YOLOv5x

## Resumen

mobilint/YOLOv5x es una version cuantizada y compilada del detector de objetos YOLOv5x de Ultralytics, publicada por Mobilint para su acelerador de IA Aries-RB. No se distribuye como pesos PyTorch estandar, sino como un artefacto MXQv7 (formato propietario de Mobilint) de aproximadamente 92 MB, generado a partir de una variante GPTQ del modelo base. El repositorio de Hugging Face ocupa 0,7 GB e incluye la carpeta `aries-rb/` con el MXQ almacenado por el chequeo de release.

El modelo resuelve deteccion de objetos en imagenes (bbox) con una precision reportada de mAP50-95 de 0,50045 sobre las 5000 muestras de COCO val2017, con una retencion del 98,97 % respecto al modelo de referencia. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de despliegue para el hardware de Mobilint, con soporte para los modos de nucleo `single`, `multi`, `global4` y `global8`.

La informacion publicada es escasa: no hay detalles sobre el dataset de calibracion, hiperparametros de cuantizacion ni idiomas, y el modelo base es YOLOv5, una arquitectura de deteccion, no un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5x (detector de objetos de una etapa, backbone CSP + cuello PANet + cabeza de deteccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | GPTQ (variante `c0923-gptq` segun metadatos); formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el repo tambien incluye etiqueta `onnx` |

## Arquitectura y entrenamiento

YOLOv5x es la variante mas grande de la familia YOLOv5 de Ultralytics: un detector de objetos de una etapa con backbone CSPDarknet, cuello PANet y cabeza de prediccion con anchors. El modelo publicado por Mobilint no es un reentrenamiento, sino una cuantizacion GPTQ del checkpoint `Ultralytics/YOLOv5` compilada al formato MXQv7 para el acelerador Aries-RB.

Los metadatos del release check (version 1.5.1, run `20261205T091501Z-4e0a991b`, toolchain `2ce0bc8a4676`) indican evaluacion sobre COCO val2017 con 5000 muestras, protocolo `coco/coco-bbox-map@1`, y una retencion de mAP50-95 del 98,97 % respecto al modelo sin cuantizar. No se publican datos sobre el conjunto de calibracion, el numero de muestras usadas para GPTQ ni la composicion del dataset de entrenamiento original.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras (pipeline `object-detection`).
- Evaluacion sobre COCO val2017 con protocolo bbox mAP.
- Ejecucion en los modos de nucleo `single`, `multi`, `global4` y `global8` del acelerador Aries-RB.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de objetos en produccion sobre hardware Aries-RB: el artefacto MXQv7 esta compilado especificamente para ese acelerador, por lo que se usaria como modelo de inferencia en dispositivos con ese chip, con los modos de nucleo `single` o `multi` segun el paralelismo disponible.
- Analisis de video en el borde: al ser un modelo de deteccion de una etapa y ~92 MB en formato MXQ, es adecuado para procesar fotogramas en dispositivos con recursos limitados, siempre que el hardware sea compatible con MXQv7.
- Conteo y localizacion de objetos en imagenes industriales: la precision de 0,50045 mAP50-95 en COCO es suficiente para tareas de conteo y localizacion aproximada en escenas con objetos bien definidos.
- Validacion de pipelines de despliegue: el repositorio incluye un chequeo de release con SHA-256 y metadatos de evaluacion, util para verificar integridad y reproducibilidad en un pipeline de CI antes de desplegar el modelo.
- Investigacion sobre cuantizacion GPTQ en detectores: el modelo sirve como referencia de la retencion de precision (98,97 %) al aplicar GPTQ a YOLOv5x, aunque no se publican los detalles del procedimiento.
- Prototipado de deteccion con ONNX: la etiqueta `onnx` sugiere que el artefacto puede integrarse en flujos basados en ONNX Runtime, aunque no se documenta el procedimiento de exportacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 | 0,50045 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091501Z-4e0a991b` |
| Retencion mAP50-95 | 98,97 % | COCO val2017 | Respecto al modelo de referencia sin cuantizar |

No se han publicado resultados de benchmarks adicionales (mAP50, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 92.195.819 bytes (~88 MiB), pero no se documenta el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta compilado para el acelerador Aries-RB de Mobilint, no para GPU genericas.
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 es propietario y no se indica soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: la libreria `mobilint` y el runtime de Aries-RB; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aqui).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50-95 (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5x | no disponible | no aplica | 0,50045 | GPL-3.0 | Hugging Face (formato MXQv7) |
| Ultralytics/YOLOv5x | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 | Repositorio Ultralytics |
| YOLOv8x | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 | Repositorio Ultralytics |
| YOLOv11x | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 | Repositorio Ultralytics |

No se dispone de datos comparativos de rendimiento de los modelos alternativos en la informacion proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta compilado para el acelerador Aries-RB; no es directamente ejecutable en GPU generica sin el runtime de Mobilint.
- El formato MXQv7 es propietario y no se documenta su conversion a ONNX, GGUF u otros formatos abiertos.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial en productos distribuidos puede requerir liberar el codigo derivado.
- No se publican datos sobre sesgos, dominios de aplicacion ni rendimiento fuera de COCO; el modelo puede degradarse en escenas o clases distintas a las de COCO.
- Riesgo de falsos positivos y negativos inherente a un detector de una etapa con mAP50-95 de ~0,50; no es adecuado para aplicaciones de seguridad critica sin validacion adicional.
- No hay informacion sobre el conjunto de calibracion de GPTQ, por lo que no se puede evaluar si la cuantizacion introduce sesgos especificos.
- El modelo no procesa texto ni idiomas; cualquier uso linguistico queda fuera de su alcance.
- El repositorio tiene 5 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5x
- Repositorio del modelo en GitHub: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5x
- Codigo fuente de YOLOv5: https://github.com/ultralytics/yolov5
- Modelo base: https://huggingface.co/Ultralytics/YOLOv5
