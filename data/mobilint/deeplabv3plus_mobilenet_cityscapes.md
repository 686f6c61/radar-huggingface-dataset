# mobilint/deeplabv3plus_mobilenet_cityscapes

## Resumen

`deeplabv3plus_mobilenet_cityscapes` es un modelo de segmentacion semantica de imagenes publicado por Mobilint, basado en la arquitectura DeepLabV3+ con backbone MobileNet y entrenado sobre el dataset Cityscapes. El modelo procede del repositorio de referencia VainF/DeepLabV3Plus-Pytorch y se distribuye en el formato propietario MXQv7 de Mobilint, orientado a la aceleracion en hardware de la familia Aries-RB mediante su libreria `mobilint`.

La relevancia de esta publicacion radica en que no es solo un modelo de segmentacion, sino un artefacto verificado de despliegue: incluye un release check con run_id, hash de toolchain, SHA-256 del binario y una evaluacion reproducible sobre 500 muestras del split de validacion de Cityscapes. El modelo reporta un mIoU de 0,70999 con una retencion del 98,52 % respecto al modelo de referencia, lo que lo convierte en una opcion practica para inferencia de segmentacion urbana en dispositivos con aceleradores Mobilint.

El repositorio de Hugging Face tiene un tamano de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados ni datos de entrenamiento detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone MobileNet (segmentacion semantica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de core: single, multi, global4, global8) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (tamano 46.083.673 bytes; SHA-256 `2507e462ff1260df3c89e892671473a1aaa0066c6390c58bb0d560d0b30eae82`) |

## Arquitectura y entrenamiento

El modelo implementa DeepLabV3+, un codificador-decodificador para segmentacion semantica que combina un backbone convolucional (MobileNet) para extraer caracteristicas multiescala con un modulo de agregacion de contexto (ASPP) y un decodificador que refina los bordes mediante conexiones de salto. El backbone MobileNet reduce el coste computacional frente a variantes con ResNet, lo que lo hace adecuado para inferencia en dispositivos con recursos limitados.

El entrenamiento original se realizo sobre el dataset Cityscapes (segmentacion urbana con clases como carretera, vehiculo, persona, edificio, vegetacion, etc.). La model card no detalla el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino o regularizacion adicionales. Tampoco se especifica si el modelo fue reentrenado o solo convertido y verificado por Mobilint. La innovacion destacable es la cadena de verificacion de despliegue: el release check 1.5.1 (run `20261205T101838Z-e0974d91`, toolchain `2ce0bc8a4676`) documenta la evaluacion sobre 500 muestras de Cityscapes con protocolo `cityscapes/cityscapes-miou@1`.

## Capacidades

- Segmentacion semantica de imagenes a nivel de pixel (mapas de clases por pixel).
- Inferencia sobre escenas urbanas del dominio Cityscapes (carretera, vehiculos, peatones, edificios, vegetacion, cielo, etc.).
- Ejecucion en los modos de core `single`, `multi`, `global4` y `global8` del runtime Mobilint.
- Compatibilidad con el pipeline `image-segmentation` de Hugging Face.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion de escenas urbanas para conduccion autonoma: el modelo produce mapas de clases por pixel sobre imagenes de camara, utiles para identificar carretera, vehiculos y peatones en pipelines de percepcion.
- Analisis de trafico y monitorizacion vial: procesar fotogramas de camaras fijas para cuantificar ocupacion de carriles, presencia de vehiculos y zonas peatonales.
- Preprocesado para sistemas de vision en bordes: al estar empaquetado en MXQv7 para el runtime Aries-RB, se puede desplegar en dispositivos con aceleradores Mobilint para segmentacion en tiempo real.
- Etiquetado asistido de datos: generar mascaras semanticas preliminares sobre imagenes urbanas para acelerar la anotacion manual en proyectos de vision.
- Validacion de modelos de segmentacion: servir como referencia reproducible (mIoU 0,70999 sobre 500 muestras) para comparar conversiones, cuantizaciones o cambios de toolchain.
- Investigacion en segmentacion semantica: base para experimentos de ablation sobre backbone, decodificador o modos de ejecucion (single, multi, global4, global8) en entornos Mobilint.
- Sistemas de asistencia a la conduccion (ADAS) en vehiculos: deteccion de limites de carretera y obstaculos como componente de bajo coste computacional.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras | Protocolo |
|---|---|---|---|---|
| mIoU | 0,70999 | Cityscapes | 500 | cityscapes/cityscapes-miou@1 |
| Retencion de mIoU | 98,51667869234612 % | Cityscapes | 500 | respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos o metricas por clase) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo pesa 46.083.673 bytes (aproximadamente 44 MB) en formato MXQv7, pero no se especifica el consumo de memoria del runtime.
- GPU recomendadas: no disponible. El modelo esta orientado al hardware Aries-RB de Mobilint mediante la libreria `mobilint`; no se documenta compatibilidad con GPU convencionales.
- Cabe en consumer GPU: no disponible; no se confirma soporte en GPU de consumo.
- Opciones de despliegue: runtime `mobilint` con modos de core `single`, `multi`, `global4` y `global8`; pipeline `image-segmentation` de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deeplabv3plus_mobilenet_cityscapes (Mobilint) | DeepLabV3+ / MobileNet | no disponible | no aplica | mIoU 0,70999 (Cityscapes, 500 muestras) | MIT | Hugging Face, formato MXQv7 |
| DeepLabV3Plus-Pytorch (VainF) | DeepLabV3+ / MobileNet | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub |
| Alternativas de segmentacion semantica | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio Cityscapes (escenas urbanas); su rendimiento fuera de ese dominio no esta documentado.
- No se detallan sesgos conocidos ni el impacto de clases poco representadas en Cityscapes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de segmentaciones erroneas en condiciones de iluminacion, clima o camaras distintas a las de entrenamiento.
- La licencia MIT permite uso comercial, pero el formato MXQv7 y el runtime `mobilint` pueden imponer dependencias de hardware y software propietarios.
- No se documentan requisitos de memoria, latencia ni compatibilidad con GPU convencionales, lo que limita la evaluacion de despliegue fuera del ecosistema Mobilint.
- El repositorio presenta 0 descargas y 0 likes, y el modelo card no incluye informacion sobre el proceso de entrenamiento ni sobre posibles limitaciones de precision por clase.
- El campo `publication.status` es `public` con motivo `release-check`; no se indica si existen variantes adicionales o versiones futuras.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3plus_mobilenet_cityscapes
- Repositorio de referencia DeepLabV3Plus-Pytorch: https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3plus_mobilenet_cityscapes
