# hudanoor-app/tilawa-v1

## Resumen

Tilawa v1 (repositorio espejo `hudanoor-app/tilawa-v1`) es un conjunto de ficheros de modelo en formato ONNX procedentes del proyecto de codigo abierto Tilawa para reconocimiento de recitacion del Coran, mantenido originalmente en https://tilawa.dev y https://github.com/yazinsai/tilawa bajo licencia MIT. Este repositorio concreto no desarrolla ni entrena ningun modelo: es un espejo sin cambios de los artefactos originales, publicado para que la aplicacion Huda & Noor (هدى ونور) disponga de una ubicacion estable desde la que descargar los pesos y los ficheros de referencia.

El contenido se limita a dos variantes cuantizadas a int8 del modelo principal (`models/spliced-clean-lite/1-int8/model.onnx` y `models/spliced-clean/1-int8/model.onnx`) y un fichero de referencia JSON (`reference/ref-v2.json`), con checksums SHA-256 documentados. El tamano total del repositorio es de 0,1 GB, lo que indica modelos compactos orientados a inferencia en dispositivo.

Es relevante para desarrolladores interesados en reconocimiento de audio aplicado a recitacion coranica y en despliegues ONNX ligeros, pero conviene tener presente que la ficha refleja exclusivamente los datos publicados en este espejo: la model card original no detalla arquitectura, parametros, entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos distribuidos en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variantes `spliced-clean-lite/1-int8` y `spliced-clean/1-int8`) |
| Idiomas soportados | no disponible (tarea de reconocimiento de recitacion coranica en arabe segun la descripcion del proyecto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en el material disponible. Los artefactos son ficheros ONNX cuantizados a int8, nombres de variante `spliced-clean-lite/1-int8` y `spliced-clean/1-int8`, lo que sugiere dos tamanos o configuraciones del mismo modelo, pero no se documenta si se trata de una red convolucional, un transformer, un modelo hibrido ni que tarea exacta resuelve cada uno.

Tampoco hay datos sobre volumen o composicion del dataset de entrenamiento, numero de tokens o horas de audio, procesos de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas. La model card unicamente indica que los ficheros son copias sin modificar del proyecto Tilawa original y que el credito corresponde a dicho proyecto.

## Capacidades

- Reconocimiento de recitacion coranica: el proposito declarado del proyecto original es el reconocimiento de recitacion del Coran, aunque este espejo no detalla la salida exacta (transcripcion, alineamiento de versos, deteccion de errores, etc.).
- Inferencia mediante ONNX: los pesos estan en formato ONNX, ejecutable con ONNX Runtime en CPU, GPU o entornos moviles.
- Cuantizacion int8: ambas variantes estan cuantizadas a int8, lo que reduce el peso y facilita el despliegue en dispositivos con recursos limitados.
- Fichero de referencia (`reference/v2`): se incluye un JSON de referencia que presumiblemente contiene datos auxiliares para la aplicacion, sin documentacion adicional.
- Soporte de tool calling, agentes, razonamiento multietapa, vision o audio generativo: no disponible en la informacion proporcionada.

## Casos de uso

- Aplicacion movil de recitacion: la app Huda & Noor puede cargar los dos ficheros ONNX int8 desde un unico repositorio estable y ejecutar inferencia local con ONNX Runtime, sin depender de un servidor externo, gracias al reducido tamano del repositorio (0,1 GB).
- Verificacion de integridad de artefactos: los checksums SHA-256 publicados en la model card permiten validar que los ficheros descargados coinciden con los originales del proyecto Tilawa antes de desplegarlos.
- Reconocimiento de recitacion coranica en dispositivos de bajo consumo: la variante `spliced-clean-lite/1-int8` esta pensada para entornos con menos recursos, mientras que `spliced-clean/1-int8` seria la version completa, segun la nomenclatura.
- Prototipado con ONNX Runtime: investigadores que quieran evaluar el reconocimiento de recitacion coranica pueden cargar los modelos en Python con `onnxruntime` sin necesidad de convertir pesos desde un framework de entrenamiento.
- Integracion en pipelines offline: al no requerir conexion, el modelo puede usarse en aplicaciones educativas o de estudio del Coran sin conexion.
- Base para reentrenamiento o fine-tuning: el proyecto original en GitHub (licencia MIT) permite reutilizar y modificar los modelos; este espejo sirve como punto de partida reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB, por lo que cada variante int8 ocupa decenas de megabytes, pero no se indica el consumo en ejecucion.
- GPU recomendadas: no disponible.
- Ejecucion en GPU de consumo: no disponible; por el formato ONNX y la cuantizacion int8 es plausible su ejecucion en CPU y en GPUs de consumo, pero no hay datos publicados.
- Opciones de despliegue: ONNX Runtime (CPU, GPU, movil); otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica, el proyecto original Tilawa (https://github.com/yazinsai/tilawa) seria la fuente de comparacion natural, pero sus cifras no aparecen en este material.

## Limitaciones y advertencias

- Este repositorio es un espejo de terceros: no se garantiza que los ficheros se actualicen si el proyecto Tilawa publica versiones nuevas; conviene consultar el repositorio original.
- No hay documentacion sobre arquitectura, precision, idiomas o dominios de aplicacion; el uso fuera del reconocimiento de recitacion coranica no esta respaldado por datos.
- Los modelos estan cuantizados a int8, lo que puede introducir una perdida de precision frente a los pesos originales; no se publica la degradacion esperada.
- Riesgo de alucinacion y sesgos: no se han publicado analisis al respecto.
- Licencia MIT: permite uso comercial y modificacion, pero exige conservar el aviso de copyright y la atribucion al proyecto Tilawa original.
- El autor del repositorio (`hudanoor-app`) no es el autor del modelo; cualquier incidencia de calidad o seguridad debe reportarse al proyecto original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hudanoor-app/tilawa-v1
- Proyecto original Tilawa: https://tilawa.dev
- Codigo fuente en GitHub: https://github.com/yazinsai/tilawa
