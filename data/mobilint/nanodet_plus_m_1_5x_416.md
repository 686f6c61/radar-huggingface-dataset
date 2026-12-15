# mobilint/NanoDet_Plus_m_1_5x_416

## Resumen

NanoDet_Plus_m_1_5x_416 es un modelo de deteccion de objetos en tiempo real distribuido por mobilint en Hugging Face. Se trata de una variante del detector NanoDet-Plus de codigo abierto (desarrollado originalmente por RangiLyu), compilada y empaquetada por mobilint en su formato propietario MXQv7 para su despliegue en la plataforma de aceleracion Aries-RB. El modelo se evalua sobre el conjunto de validacion de COCO (5000 muestras) con una metrica mAP@[0.50:0.95] de 0,33818.

El nombre del modelo indica una variante "m" (media) con factor de escala 1,5x y resolucion de entrada de 416x416 pixeles, coherente con la familia NanoDet-Plus, disenada para deteccion en dispositivos con recursos limitados. La relevancia de esta ficha radica en que documenta un artefacto de despliegue concreto (formato MXQ, modos de ejecucion `single`, `multi`, `global4` y `global8`) en lugar de pesos de entrenamiento convencionales.

La informacion disponible sobre arquitectura interna, datos de entrenamiento, parametros y capacidades es muy limitada: la model card solo aporta metadatos de compilacion, evaluacion y licencia. Todos los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanoDet-Plus (detector de objetos de una etapa, familia anchor-free); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (6.490.290 bytes, SHA-256 `3037110c9d121b828a086e01240b7460997705e33b5b8ee6848fdc972e66ea41`); etiquetado como `onnx` en los tags |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna mas alla de su pertenencia a la familia NanoDet-Plus, un detector de objetos de una etapa disenado para inferencia en tiempo real en hardware de bajo consumo. El modelo se distribuye como un artefacto compilado en formato MXQv7, no como pesos entrenables, por lo que no se dispone de datos sobre numero de parametros, capas, cabezas de deteccion ni mecanismos de asignacion de etiquetas.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de imagenes, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino. La unica informacion de evaluacion disponible corresponde a una comprobacion de release (`release check 1.5.1`, ejecucion `20261205T091500Z-413384a0`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras, con un valor de `map50_95` de 0,33818 y una retencion del 99,18 % respecto al modelo de referencia. El repositorio incluye la carpeta `aries-rb/` con el MXQ generado y enlaza al archivo de modelos de mobilint en GitHub.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`), con salida de cajas delimitadoras y etiquetas de clase en el protocolo COCO bbox mAP.
- Inferencia en tiempo real orientada a hardware Aries-RB de mobilint, con cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision generativa, audio ni tool calling.
- No se documenta soporte multilingue ni de agentes.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Deteccion de objetos en video vigilancia: el modelo puede procesar fotogramas a resolucion 416x416 y devolver cajas delimitadoras por clase, adecuado para sistemas de conteo de personas o vehiculos en camaras IP con hardware Aries-RB.
- Automatizacion industrial en linea de produccion: inspeccion visual de piezas en cinta transportadora, donde la baja resolucion de entrada y el formato compilado permiten inferencia de baja latencia en dispositivos embebidos.
- Analisis de aforo en comercios: conteo de personas en imagenes capturadas por camaras fijas, aprovechando la evaluacion sobre COCO para clases como `person`.
- Deteccion en vehiculos o robots moviles: el modelo es adecuado para tareas de percepcion basica (peatones, senales, obstaculos) en plataformas con recursos limitados, siempre que se valide el rendimiento en el dominio concreto.
- Procesamiento de imagenes aereas o de dron: deteccion de vehiculos y objetos en imagenes de 416x416, con la cautela de que el modelo no ha sido evaluado en ese dominio.
- Integracion en pipelines de analitica de imagenes: uso como etapa de deteccion previa a un clasificador o a un sistema de seguimiento multiobjeto, dado el formato MXQ listo para despliegue en la toolchain de mobilint.
- Prototipado de aplicaciones de vision en el borde: al estar bajo licencia Apache-2.0, puede integrarse en productos comerciales sin restricciones de licencia, aunque la dependencia del runtime MXQ/Aries-RB limita la portabilidad.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mAP@[0.50:0.95] (`map50_95`) | 0,33818 | COCO val2017 | 5000 |
| Retencion de mAP@[0.50:0.95] | 99,18 % | COCO val2017 | 5000 |

No se han publicado resultados de benchmarks adicionales (mAP@0.50, latencia, throughput, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 6.490.290 bytes (aproximadamente 6,5 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El modelo esta orientado a la plataforma Aries-RB de mobilint; no se documenta compatibilidad con GPU convencionales.
- Cabe en GPU de consumo: no disponible; no se confirma soporte para RTX 4090, RTX 3090 u otras GPU consumer.
- Opciones de despliegue: toolchain de mobilint con runtime MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_Plus_m_1_5x_416 (este) | no disponible | 416x416 | mAP@[0.50:0.95] 0,33818 en COCO val2017 | Apache-2.0 | Hugging Face (formato MXQv7) |
| NanoDet-Plus (upstream, RangiLyu) | no disponible | configurable | no disponible en esta ficha | Apache-2.0 | GitHub RangiLyu/nanodet |
| Otros detectores ligeros (YOLO, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no puede completarse con los datos proporcionados; solo se confirma la relacion con el proyecto upstream NanoDet-Plus, del que este modelo es una variante compilada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un detector entrenado sobre COCO, es previsible un sesgo hacia las 80 clases de ese conjunto y un rendimiento inferior en clases no representadas.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones erroneas: no se aportan metricas de precision/recall por clase ni curvas de confianza.
- Limitaciones de resolucion: la entrada es de 416x416, lo que penaliza objetos pequenos en imagenes de alta resolucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato MXQv7 y el runtime Aries-RB son especificos de mobilint y pueden introducir dependencias de despliegue no cubiertas por la licencia del modelo.
- Caveat de produccion: el artefacto es un binario compilado (no pesos entrenables); no es posible reentrenar ni ajustar finamente el modelo a partir de este repositorio.
- No se documenta el rendimiento fuera de COCO val2017; cualquier uso en un dominio distinto requiere validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles publicamente o que el artefacto se distribuye por otra via.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_Plus_m_1_5x_416
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Archivo de modelos de mobilint (carpeta del modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_Plus_m_1_5x_416
