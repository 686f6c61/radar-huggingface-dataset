# mobilint/YOLO26l-cls

## Resumen

YOLO26l-cls es la variante de clasificación de imágenes del modelo YOLO26 de Ultralytics, publicada por Mobilint como un artefacto cuantizado en formato MXQv7 para su acelerador ARIES-RB. El modelo deriva del checkpoint Ultralytics/YOLO26 y se distribuye con una licencia AGPL-3.0, orientado a tareas de clasificación de imágenes en el conjunto ImageNet.

La publicación incluye los pesos cuantizados y los metadatos de la comprobación de release 1.5.1, que reporta una precisión top-1 de 0,78796 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,70 % respecto al modelo de referencia. El repositorio ocupa aproximadamente 0,2 GB y el artefacto MXQ tiene un tamaño de 15.816.606 bytes.

Su relevancia radica en que permite desplegar una variante cuantizada de YOLO26l-cls directamente sobre hardware de Mobilint (ARIES-RB), con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`) y trazabilidad completa de la evaluación mediante hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Ultralytics/YOLO26, tarea de clasificacion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, clasificacion de imagenes) |
| Tipos de cuantizacion | Cuantizacion asimetrica GPTQ (variante `c0923-asym-gptaq`), formato MXQv7 |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (artefacto de 15.816.606 bytes) |
| Modelo base | Ultralytics/YOLO26 |
| Relacion con modelo base | Cuantizado |
| Modos soportados | `single`, `multi`, `global4`, `global8` |
| Libreria | mobilint |
| Tamano del repositorio | 0,2 GB |
| SHA-256 | `7f1a4e02a35562616677a82905acfd62865c31f75a73bbc34f1b05659f4463c8` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se sabe que deriva del checkpoint Ultralytics/YOLO26 en su variante de clasificacion (`cls`) y que ha sido cuantizado mediante un esquema asimetrico GPTQ (variante `c0923-asym-gptaq`) para su ejecucion en el acelerador ARIES-RB de Mobilint. El artefacto resultante se almacena en formato MXQv7.

La comprobacion de release 1.5.1 (run `20261205T102215Z-07c26ca9`, toolchain `2ce0bc8a4676`) reporta una retencion de precision top-1 del 99,6989 % respecto al modelo de referencia, lo que indica que la cuantizacion introduce una perdida minima de rendimiento. No se detallan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste adicionales.

## Capacidades

- Clasificacion de imagenes: prediccion de clase unica sobre imagenes de entrada, evaluada sobre ImageNet.
- Ejecucion en hardware ARIES-RB de Mobilint con cuatro modos de core: `single`, `multi`, `global4` y `global8`.
- Inferencia cuantizada de baja huella (artefacto de ~15,8 MB).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, vision multimodal ni audio en la informacion disponible.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores ARIES-RB: el artefacto MXQv7 esta listo para desplegarse en el hardware de Mobilint, con modos de ejecucion seleccionables segun el compromiso entre latencia y throughput (`single` frente a `multi`, `global4`, `global8`).
- Sistemas de vision embebida con restricciones de memoria: el peso cuantizado de ~15,8 MB permite integrar clasificacion de imagenes en dispositivos con presupuesto de memoria muy ajustado.
- Filtrado y enrutamiento de imagenes en pipelines: usar la clasificacion top-1 para etiquetar o descartar imagenes antes de etapas mas costosas (deteccion, segmentacion, OCR).
- Control de calidad industrial: clasificar imagenes de producto o defectos en lineas de inspeccion donde el hardware objetivo sea ARIES-RB.
- Moderacion y triaje de contenido visual: clasificar imagenes entrantes en categorias predefinidas para priorizar revision humana.
- Investigacion en cuantizacion: el modelo sirve como referencia reproducible (hashes de evaluacion y dataset incluidos) para estudiar el impacto de GPTQ asimetrico en redes YOLO de clasificacion.
- Benchmark de aceleradores: comparar el rendimiento de los modos `single`/`multi`/`global4`/`global8` sobre ARIES-RB con una carga de clasificacion estandar (ImageNet).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,78796 | ImageNet (val) | 50.000 |
| Retencion top-1 vs. referencia | 99,6989 % | ImageNet (val) | 50.000 |

Datos de la comprobacion de release 1.5.1 (run `20261205T102215Z-07c26ca9`, toolchain `2ce0bc8a4676`). No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto MXQv7 pesa 15.816.606 bytes (~15,8 MB), por lo que la huella de pesos es minima; la memoria de activaciones depende de la resolucion de entrada y del modo de ejecucion, no especificados.
- GPU recomendadas: el modelo esta orientado al acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090).
- GPU de consumo: no se documenta soporte para GPU de consumo; el formato MXQv7 es especifico de la toolchain de Mobilint.
- Opciones de despliegue: libreria `mobilint` con el runtime de ARIES-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26l-cls (Mobilint, MXQv7) | No disponible | No aplica | Top-1 ImageNet 0,78796 | AGPL-3.0 | Hugging Face (mobilint/YOLO26l-cls) |
| Ultralytics/YOLO26 (modelo base) | No disponible | No aplica | No disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| Otras variantes YOLO de clasificacion | No disponible | No aplica | No disponible | AGPL-3.0 (tipicamente) | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o como servicio en red requiere analisis legal y, en su caso, liberar el codigo derivado.
- Modelo de vision especializado en clasificacion: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- Dependencia de hardware: el formato MXQv7 y la libreria `mobilint` estan orientados a ARIES-RB; no hay evidencia de portabilidad a GPU estandar.
- Riesgo de alucinacion/clasificacion erronea: como todo clasificador, puede asignar etiquetas incorrectas con alta confianza en imagenes fuera de distribucion; se recomienda umbral de confianza y validacion.
- Sesgos: no se documenta la composicion del dataset de entrenamiento ni analisis de sesgos; ImageNet presenta desequilibrios conocidos entre clases.
- Precisión top-1 de ~78,8 %: adecuada para triaje, pero insuficiente para aplicaciones criticas sin verificacion adicional.
- Informacion incompleta: no se publican numero de parametros, resolucion de entrada, latencias ni detalles de entrenamiento.
- Fecha de creacion y actualizacion en el repositorio (2026) y trazabilidad de release: conviene verificar que la version descargada coincide con el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26l-cls
- Repositorio de artefactos MXQ (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO26l_cls
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLO26 (referenciado en la model card)
