# mobilint/NanoDet_m_1_5x_416

## Resumen

NanoDet_m_1_5x_416 es una distribucion del detector de objetos NanoDet (variante m con factor de escala 1,5x y resolucion de entrada 416x416) publicada por mobilint en formato MXQv7, un formato compilado para su ecosistema de inferencia (etiqueta `aries-rb`). No es un modelo de lenguaje: es un detector de cajas delimitadoras ancladas-libres (anchor-free) orientado a despliegue en dispositivos de borde, derivado del proyecto original de RangiLyu.

El modelo se publica con un paquete de verificacion de release (release check 1.5.1) que incluye resultados medidos sobre COCO val2017 (5000 muestras) con un mAP@[0.5:0.95] de 0,26477 y una retencion del 98,84 % respecto al modelo de referencia. El artefacto pesa 5.796.627 bytes (aproximadamente 5,8 MB) y soporta cuatro modos de ejecucion del core: `single`, `multi`, `global4` y `global8`.

Su relevancia radica en que ofrece un detector compacto con licencia Apache-2.0, trazabilidad de compilacion (hash de toolchain y de datos de evaluacion) y un formato listo para inferencia en hardware de mobilint, lo que simplifica la reproducibilidad frente a pesos sin compilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanoDet (detector anchor-free, variante m, escala 1,5x, entrada 416x416) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos de core `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado, 5.796.627 bytes); el upstream NanoDet usa ONNX/PyTorch |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa y anchor-free disenado para eficiencia computacional. La variante `m` con factor 1,5x escala el ancho de los canales respecto a la version base, y la resolucion de entrada es 416x416. El modelo original se entrena sobre COCO con las perdidas habituales de deteccion (clasificacion focal y regresion de cajas distribucional). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de refinamiento posteriores.

La contribucion de esta publicacion es el proceso de compilacion y verificacion: el artefacto MXQv7 se genera con la toolchain de mobilint (hash `2ce0bc8a4676`) y se valida en un release check (run `20261205T091500Z-010665a3`) que mide la retencion de precision tras la compilacion. El esquema de inferencia declarado es `all` y se soportan los modos de core `single`, `multi`, `global4` y `global8`.

## Capacidades

- Deteccion de objetos en imagenes (cajas delimitadoras) en 80 clases de COCO.
- Inferencia anchor-free de una sola etapa, adecuada para dispositivos de borde.
- Ejecucion en cuatro modos de core (`single`, `multi`, `global4`, `global8`) segun el hardware objetivo.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni agentes.
- No dispone de capacidades multilingues ni de modo de razonamiento (thinking).
- No se declaran capacidades de segmentacion, pose ni clasificacion de imagen completa.

## Casos de uso

- Deteccion de objetos en tiempo real en camaras de vigilancia o trafico: el modelo procesa fotogramas de 416x416 con un coste de computo bajo, adecuado para hardware de borde con presupuesto limitado.
- Conteo de personas y vehiculos en escenas urbanas: al ser un detector de 80 clases COCO, permite contar instancias por clase en flujos de video sin necesidad de infraestructura de servidor.
- Automatizacion en linea de produccion: inspeccion visual de piezas o deteccion de defectos gruesos en cintas transportadoras, donde la latencia y el tamano del artefacto (5,8 MB) son criticos.
- Robotica movil y drones: deteccion de obstaculos o marcadores a bordo, aprovechando el bajo consumo de memoria del modelo compilado.
- Analisis de inventario en comercio minorista: localizacion de productos en estanterias mediante camaras fijas, con procesamiento local sin envio de imagenes a la nube.
- Sistemas de asistencia a la conduccion de bajo coste: deteccion de peatones, vehiculos y senales como modulo auxiliar en placas embebidas.
- Prototipado rapido de pipelines de vision: el paquete de release check incluye hashes de datos y toolchain, lo que facilita la reproducibilidad en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,26477 | COCO val2017 | 5000 |
| Retencion de mAP@[0.5:0.95] | 98,84 % | COCO val2017 | 5000 |

Protocolo declarado: `coco/coco-bbox-map@1`, conjunto `coco/val2017/all`. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, latencia o throughput) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto compilado ocupa 5,8 MB, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no disponible; el modelo esta orientado a hardware de mobilint (etiqueta `aries-rb`) y a dispositivos de borde.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 no es directamente ejecutable en GPUs convencionales sin la toolchain de mobilint.
- Opciones de despliegue: runtime de mobilint para MXQv7; el upstream NanoDet puede desplegarse con ONNX Runtime, OpenVINO o TensorRT si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@[0.5:0.95] COCO | Licencia | Formato |
|---|---|---|---|---|---|
| NanoDet_m_1_5x_416 (esta ficha) | no disponible | 416x416 | 0,26477 | Apache-2.0 | MXQv7 |
| NanoDet-Plus-m (upstream) | no disponible | 416x416 | no disponible en esta ficha | Apache-2.0 | PyTorch/ONNX |
| YOLOv5n | no disponible | 640x640 | no disponible en esta ficha | GPL-3.0 | PyTorch/ONNX |
| YOLOv8n | no disponible | 640x640 | no disponible en esta ficha | AGPL-3.0 | PyTorch/ONNX |

No se dispone de datos comparativos verificados en la informacion proporcionada; la tabla solo refleja diferencias de licencia y formato conocidas.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto ni mantiene contexto conversacional.
- Riesgo de falsos positivos y negativos en escenas con oclusion, objetos pequenos o condiciones de iluminacion adversas, propio de detectores ligeros.
- El mAP@[0.5:0.95] de 0,26477 es moderado; no es adecuado para aplicaciones que exijan alta precision (por ejemplo, diagnostico medico o conduccion autonoma de nivel superior).
- La licencia Apache-2.0 permite uso comercial, pero el formato MXQv7 requiere el runtime de mobilint, lo que puede limitar la portabilidad.
- El modelo se distribuye sin pesos en formato estandar (PyTorch/ONNX) en este repositorio; para otros runtimes hay que recurrir al proyecto upstream.
- No se declaran sesgos especificos, pero al entrenarse sobre COCO hereda los sesgos de dicho dataset (predominio de escenas cotidianas, clases desbalanceadas).
- La fecha de creacion indicada (2026-12-15) y el run de release check (20261205) son posteriores a la fecha actual de redaccion; conviene verificar la integridad del repositorio antes de usarlo en produccion.
- El numero de descargas y likes es 0, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_m_1_5x_416
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Carpeta de archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_m_1_5x_416
