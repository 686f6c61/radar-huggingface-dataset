# mobilint/NanoDet_m_0_5x_320

## Resumen

NanoDet_m_0_5x_320 es un modelo de deteccion de objetos de la familia NanoDet, publicado por el autor mobilint en Hugging Face. Se trata de una variante "m" con factor de escala 0,5x y resolucion de entrada de 320 px, derivada del proyecto open source NanoDet de RangiLyu (https://github.com/RangiLyu/nanodet). El repositorio distribuye pesos compilados en formato MXQv7 dentro de la carpeta `aries-rb/`, orientados a la plataforma ARIES-RB de mobilint, no los pesos originales de entrenamiento.

El modelo resuelve el problema de deteccion de objetos en imagenes mediante un detector ligero de una sola etapa, pensado para inferencia en dispositivos con recursos limitados. Su relevancia practica radica en que mobilint publica una verificacion reproducible de release (release check 1.5.1, run `20261205T091459Z-bc408a16`) con metricas sobre COCO val2017 completo (5000 muestras), lo que permite auditar el rendimiento del binario compilado.

La informacion disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y parametros: la model card solo documenta el proceso de compilacion, el hash SHA-256 del artefacto (1 800 034 bytes) y la metrica obtenida. No se proporcionan detalles sobre el numero de parametros, la composicion del dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (familia NanoDet); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); tag `onnx` en el repo; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card identifica el origen en el repositorio NanoDet de RangiLyu y declara licencia upstream Apache-2.0. NanoDet es una familia de detectores ligeros de una sola etapa basados en anchor-free, disenados para maximizar la relacion rendimiento/coste computacional en dispositivos edge. La variante concreta `m_0_5x_320` indica un backbone de tamano medio escalado a 0,5x y una resolucion de entrada de 320 px, lo que reduce el coste de inferencia a cambio de precision.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino o destilacion. La unica informacion de entrenamiento indirecta es la metrica de evaluacion sobre COCO val2017 y el porcentaje de retencion (`retention_percent.map50_95` = 98,92 %), que sugiere que el proceso de compilacion a MXQv7 preserva casi toda la precision del modelo de referencia. El artefacto compilado soporta los modos de ejecucion `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de inferencia de la plataforma ARIES-RB.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) sobre las 80 clases de COCO.
- Inferencia en modo `single` (una imagen) y modos `multi`, `global4` y `global8` de la plataforma ARIES-RB.
- Ejecucion compilada en formato MXQv7, orientada a hardware de mobilint.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes.
- No se documenta soporte multilingue ni modo de razonamiento (thinking mode).

## Casos de uso

- Deteccion de objetos en edge computing: el modelo, con entrada de 320 px y escala 0,5x, esta pensado para ejecutarse en dispositivos con presupuesto computacional reducido donde un detector de mayor resolucion no cabe en latencia o memoria.
- Auditoria de despliegue en ARIES-RB: el artefacto MXQv7 incluye hash SHA-256 y metrica de release check, lo que permite verificar que el binario desplegado corresponde exactamente al evaluado.
- Prototipado de pipelines de vision: al estar disponible bajo Apache-2.0, se puede integrar en pruebas de concepto de deteccion sin restricciones de licencia comercial.
- Comparacion de esquemas de inferencia: los modos `single`, `multi`, `global4` y `global8` permiten medir el impacto de cada esquema en latencia y precision sobre el mismo modelo.
- Deteccion en sistemas embebidos de bajo consumo: la combinacion de resolucion 320 px y factor 0,5x reduce el coste de computo frente a variantes mas grandes de NanoDet.
- Validacion de precision en COCO: el protocolo `coco/coco-bbox-map@1` sobre val2017 completo (5000 muestras) sirve como referencia reproducible para comparar con otras variantes de la familia.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras | Protocolo |
|---|---|---|---|---|
| mAP@0.5:0.95 | 0,1334 | COCO val2017 | 5000 | coco/coco-bbox-map@1 |
| Retencion de mAP@0.5:0.95 tras compilacion | 98,92 % | COCO val2017 | 5000 | release check 1.5.1 |

Datos de la release check 1.5.1, run `20261205T091459Z-bc408a16`, toolchain `2ce0bc8a4676`. No se han publicado resultados de benchmarks adicionales (como mAP@0.5 o latencias) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto compilado ocupa 1 800 034 bytes (aproximadamente 1,8 MB), pero no se documenta el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El modelo esta compilado para la plataforma ARIES-RB de mobilint, no para GPU convencionales.
- Compatibilidad con GPU consumer: no disponible; el formato MXQv7 no es ejecutable directamente en CUDA sin el runtime de mobilint.
- Opciones de despliegue: runtime de mobilint para ARIES-RB (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables a este detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@0.5:0.95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_m_0_5x_320 (mobilint) | no disponible | no aplica | 0,1334 (COCO val2017) | Apache-2.0 | Hugging Face, formato MXQv7 |
| NanoDet (RangiLyu, upstream) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | GitHub |
| Otras variantes NanoDet | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 | GitHub |

No se dispone en la informacion proporcionada de datos suficientes para comparar con alternativas de la misma categoria (por ejemplo, YOLO-nano o SSD-lite) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La precision reportada (mAP@0.5:0.95 = 0,1334) es baja en terminos absolutos, coherente con un detector muy ligero a 320 px y escala 0,5x; no es adecuado para aplicaciones que exijan alta precision.
- El artefacto se distribuye en formato propietario MXQv7 para la plataforma ARIES-RB; no es portable a otros runtimes sin herramientas de conversion de mobilint.
- No se documentan sesgos conocidos, pero al entrenarse sobre COCO hereda los sesgos de dicho dataset (clases desbalanceadas, sesgo geografico y de contexto).
- Riesgo de alucinacion en deteccion: con una precision baja, es esperable un numero elevado de falsos positivos y falsos negativos, especialmente en objetos pequenos.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache-2.0 permite uso comercial, pero el uso del formato MXQv7 puede estar sujeto a los terminos del runtime de mobilint.
- La model card no documenta el numero de parametros ni la arquitectura interna exacta, lo que dificulta la reproducibilidad fuera de la plataforma del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_m_0_5x_320
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_m_0_5x_320
