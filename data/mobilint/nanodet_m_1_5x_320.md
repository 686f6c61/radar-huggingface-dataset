# mobilint/NanoDet_m_1_5x_320

## Resumen

NanoDet_m_1_5x_320 es un modelo de deteccion de objetos en imagenes publicado por Mobilint en Hugging Face, distribuido en formato MXQ (MXQv7) y compilado para la plataforma Aries-RB de la propia compania. Se trata de una variante del detector NanoDet (proyecto original de RangiLyu, licencia Apache-2.0) con backbone escalado 1.5x y resolucion de entrada de 320 pixeles, orientado a inferencia ligera en hardware de borde.

El modelo no es un modelo de lenguaje: su pipeline es `object-detection` y su unico artefacto relevante es un fichero MXQ de 5.548.602 bytes (aproximadamente 5,3 MiB) que ocupa el directorio `aries-rb/` del repositorio. La model card documenta una evaluacion sobre COCO val2017 completo (5000 muestras) con un mAP@[0.5:0.95] de 0,23342 y una retencion del 99,13 % respecto al modelo de referencia, lo que indica que la compilacion a MXQ degrada la precision de forma marginal.

Su relevancia es acotada: no aporta innovacion en arquitectura ni en entrenamiento, sino que sirve como referencia reproducible de despliegue de un detector Anchor-free de baja latencia en el runtime de Mobilint. Es util para quien necesite un detector pequeno con pesos ya compilados y metricas verificadas en COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos Anchor-free tipo NanoDet (variante m, escala 1.5x, entrada 320x320) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 compilado; modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (upstream NanoDet: Apache-2.0) |
| Formato de pesos | MXQv7 (tamano 5.548.602 bytes, SHA-256 `65437c0c2935a43d5b617a73d56ecd8a5fbfaea1ee346f1eeb09301952bf53a7`) |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa y Anchor-free, disenado para maximizar la relacion precision/latencia en dispositivos con recursos limitados. La variante `m` con factor de escala 1.5x amplia los canales del backbone y del cuello respecto a la version base, y fija la resolucion de entrada en 320 pixeles, lo que reduce el coste computacional a cambio de sensibilidad en objetos pequenos.

La model card no documenta el esquema de entrenamiento: no se indica numero de epochs, composicion del dataset de entrenamiento, funciones de perdida ni tecnicas de aumento de datos. Tampoco se menciona el uso de destilacion, reparametrizacion o cuantizacion durante el entrenamiento. La unica informacion reproducible es el resultado de la comprobacion de release: release 1.5.1, run `20261205T091500Z-824c731b`, toolchain `2ce0bc8a4676`, evaluada sobre COCO val2017 con protocolo `coco/coco-bbox-map@1` y 5000 muestras.

## Capacidades

- Deteccion de objetos en imagenes mediante cajas delimitadoras (bounding boxes) sobre las clases de COCO.
- Inferencia de una sola etapa, sin propuestas de region, adecuada para flujos en tiempo real.
- Ejecucion compilada para el runtime Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multilingues.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No incorpora vision multimodal, audio ni modo de pensamiento: es exclusivamente un detector de imagenes.

## Casos de uso

- Vigilancia en camaras IP de baja resolucion: el modelo acepta entradas de 320x320 y su peso de 5,3 MiB permite ejecutarlo en dispositivos de borde conectados a camaras, detectando personas y vehiculos en flujos de video sin necesidad de GPU dedicada.
- Conteo de peatones y vehiculos en analitica urbana: al ser Anchor-free y de una sola etapa, puede procesar fotogramas consecutivos con baja latencia para estimar ocupacion en aceras, carriles o accesos.
- Automatizacion de inventario en retail: integrado en un pipeline que captura imagenes de estanterias, el detector localiza productos de las clases de COCO y alimenta un contador de stock; su tamano reducido permite desplegarlo en terminales de tienda.
- Preprocesado en sistemas de vision industrial: como etapa previa a un clasificador o a un OCR, el modelo localiza regiones de interes (objetos, personas, vehiculos) y recorta parches para modelos mas costosos.
- Prototipado rapido en investigacion: el repositorio incluye metricas verificadas sobre COCO val2017 (mAP@[0.5:0.95] = 0,23342) y un SHA-256 del fichero, lo que facilita la reproducibilidad en experimentos comparativos de cuantizacion o compilacion.
- Filtrado de imagenes en pipelines de datos: para descartar o etiquetar imagenes que contienen determinadas clases antes de alimentar un modelo mayor, reduciendo el coste de anotacion manual.
- Demostraciones de despliegue en hardware Aries-RB: sirve como ejemplo de referencia para validar el toolchain de Mobilint y comparar los cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) en terminos de precision y rendimiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@[0.5:0.95] | 0,23342 | COCO val2017 | 5000 | coco/coco-bbox-map@1 |
| Retencion de mAP@[0.5:0.95] | 99,125 % | COCO val2017 | 5000 | respecto al modelo de referencia |

Datos de la comprobacion de release 1.5.1 (run `20261205T091500Z-824c731b`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados de mAP@0.5, mAP@0.75, latencia ni throughput, ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 5,3 MiB en formato MXQv7, por lo que el consumo de memoria en el dispositivo Aries-RB es reducido, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible. El modelo esta compilado para la plataforma Aries-RB de Mobilint; no se documenta compatibilidad con GPU de proposito general (A100, H100, RTX 4090).
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime Aries-RB de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime, pese a que la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el proyecto upstream NanoDet (RangiLyu) ofrece variantes con backbone y resolucion distintas, pero no se incluyen sus metricas en esta ficha. Tampoco se aportan resultados de otros detectores de una etapa como YOLO, SSD o FCOS.

| Modelo | Parametros | Contexto | mAP@[0.5:0.95] | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_m_1_5x_320 (Mobilint) | no disponible | no aplica | 0,23342 (COCO val2017) | Apache-2.0 | Hugging Face, formato MXQv7 |
| NanoDet upstream (RangiLyu) | no disponible | no aplica | no disponible | Apache-2.0 | GitHub |
| Otros detectores de una etapa | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta compilado en formato MXQv7 para el runtime Aries-RB de Mobilint; no se garantiza su ejecucion en otros runtimes ni en GPU convencionales.
- La precision es moderada (mAP@[0.5:0.95] = 0,23342 sobre COCO val2017), adecuada para deteccion aproximada pero no para aplicaciones que exijan localizacion fina o clases poco representadas.
- La resolucion de entrada fija de 320x320 limita la deteccion de objetos pequenos.
- No se documentan sesgos, composicion del dataset de entrenamiento ni cobertura de clases fuera de COCO.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del runtime Aries-RB y del toolchain de Mobilint, que no se detallan en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de soporte activo.
- No se publican datos de entrenamiento, calibracion de cuantizacion ni sensibilidad a cambios de dominio; en produccion conviene validar el modelo con datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_m_1_5x_320
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_m_1_5x_320
- Proyecto upstream NanoDet: https://github.com/RangiLyu/nanodet
