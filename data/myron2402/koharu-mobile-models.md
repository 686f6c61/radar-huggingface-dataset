# Myron2402/koharu-mobile-models

## Resumen

Koharu Mobile vision models es un conjunto de exportaciones ONNX publicadas por el usuario Myron2402 para alimentar la aplicacion movil de codigo abierto Koharu Mobile, cuyo objetivo es localizar y leer texto en paginas de manga directamente en el telefono. No se trata de un modelo de lenguaje, sino de un paquete de artefactos de inferencia (detector de texto y componentes de reconocimiento optico de caracteres, OCR) empaquetados para su ejecucion en dispositivos moviles.

El repositorio combina dos procedencias distintas: un detector de texto derivado de `yolo26m-text.pt` del proyecto hayai-ocr-v2.7-supernova, exportado con Ultralytics, y varios ficheros `hayai_vision*.onnx`, `hayai_decoder*.onnx` y `hayai_tokenizer.json` procedentes del mismo proyecto de OCR. La publicacion incluye un `manifest.json` que registra la revision de origen y el hash SHA-256 de cada fichero, lo que facilita la trazabilidad y la verificacion de integridad de los binarios distribuidos.

La relevancia de este repositorio es practica: ofrece pesos listos para inferencia en formato ONNX, un formato portable que permite ejecutar los modelos con runtimes ligeros en Android o iOS sin depender de frameworks de entrenamiento. El tamano total del repositorio es de aproximadamente 1,1 GB y la licencia declarada es AGPL-3.0, condicionada por el uso de Ultralytics YOLO en el detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo YOLO (variante `yolo26m-text`) para deteccion de texto, mas componentes de vision y decodificador para OCR (hayai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen exportaciones ONNX; no se detallan precisiones FP32/FP16/INT8) |
| Idiomas soportados | no disponible (orientado a texto en paginas de manga) |
| Licencia | AGPL-3.0 (el detector deriva de Ultralytics YOLO); los ficheros hayai se declaran Apache-2.0 en la tabla de la model card |
| Formato de pesos | ONNX (`.onnx`) mas `hayai_tokenizer.json` y `manifest.json` |

## Arquitectura y entrenamiento

El paquete no describe un entrenamiento propio: es una recopilacion de exportaciones. El componente de deteccion de texto proviene de `yolo26m-text.pt`, un modelo de la familia YOLO (Ultralytics) especializado en localizar regiones de texto, exportado a ONNX con las herramientas de Ultralytics. Los componentes de reconocimiento (`hayai_vision*.onnx`, `hayai_decoder*.onnx`) y el tokenizador asociado proceden del proyecto hayai-ocr-v2.7-supernova, que actua como pipeline de OCR para texto en manga.

No se proporcionan en la informacion disponible datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si hubo ajuste fino con tecnicas de refuerzo. La model card unicamente documenta el origen de cada fichero, su licencia y la existencia de scripts de exportacion y un informe de paridad (`parity report`) en el repositorio de la aplicacion, bajo el directorio `export/`. Esa verificacion de paridad sugiere que las exportaciones ONNX se contrastaron contra los pesos originales para comprobar que las salidas coinciden.

## Capacidades

- Deteccion de regiones de texto en imagenes de paginas de manga (cuadros de dialogo, rotulos, texto suelto).
- Reconocimiento optico de caracteres sobre las regiones detectadas, mediante los componentes hayai de vision y decodificacion.
- Tokenizacion del texto reconocido a traves de `hayai_tokenizer.json`.
- Inferencia en dispositivo movil gracias al formato ONNX y a runtimes portables.
- Trazabilidad e integridad de los artefactos mediante `manifest.json` con revision de origen y SHA-256.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general, audio ni modo de pensamiento.

## Casos de uso

- Lectura de manga en el telefono: la aplicacion Koharu Mobile usa el detector para localizar los globos de dialogo y el OCR para extraer el texto, permitiendo al lector consultar o traducir el contenido sin salir del dispositivo.
- Traduccion asistida de manga en local: al obtener el texto de cada region, una aplicacion puede enviarlo a un traductor o mostrarlo superpuesto, manteniendo la inferencia de vision en el terminal.
- Digitalizacion de paginas escaneadas: el detector y el OCR permiten convertir paginas en texto estructurado para archivo o busqueda, aprovechando el formato ONNX en entornos de escritorio o servidor ligero.
- Accesibilidad: extraccion del texto de viñetas para lectores de pantalla o sintesis de voz, mejorando el acceso a contenido visual.
- Indexacion y busqueda de contenido: procesar lotes de paginas para construir un indice de texto que permita buscar por dialogo o personaje.
- Prototipado e investigacion en OCR de manga: los artefactos ONNX y el informe de paridad sirven como base reproducible para experimentar con pipelines de deteccion y reconocimiento en un dominio especifico.
- Integracion en aplicaciones multiplataforma: al ser ONNX, los modelos pueden ejecutarse con ONNX Runtime en Android, iOS o escritorio, reduciendo el trabajo de portabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta pensado para inferencia en movil, por lo que se espera un consumo de memoria moderado, pero no se documentan cifras.
- GPU recomendadas: no disponible. Para ejecucion en servidor, cualquier GPU compatible con ONNX Runtime o CUDA podria servir, pero no hay recomendaciones del autor.
- Compatibilidad con GPU de consumo: no se detalla. El objetivo declarado es el telefono, no una GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (movil y escritorio); otros runtimes compatibles con ONNX no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koharu Mobile vision models (este repo) | Deteccion de texto + OCR en ONNX | no disponible | no aplica | AGPL-3.0 / Apache-2.0 segun fichero | Hugging Face, 1,1 GB |
| hayai-ocr-v2.7-supernova | Pipeline OCR de origen | no disponible | no aplica | Apache-2.0 (segun la model card) | Hugging Face |
| Ultralytics YOLO (familia) | Deteccion de objetos | no disponible para la variante `yolo26m-text` | no aplica | AGPL-3.0 | Repositorio y pesos de Ultralytics |

La comparativa se limita a los proyectos citados en la propia model card, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas equivalentes de OCR para manga en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; su uso esta acotado a deteccion y reconocimiento de texto en imagenes.
- La licencia AGPL-3.0 derivada de Ultralytics YOLO impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de aplicaciones que integren el detector; conviene revisar la compatibilidad con la licencia del resto de componentes.
- La model card declara Apache-2.0 para los ficheros hayai, pero la licencia global del repositorio figura como AGPL-3.0; la coexistencia de ambas debe verificarse antes de su uso en produccion.
- No se documentan sesgos, tasas de error ni cobertura de idiomas; el rendimiento en tipos de letra, idiomas o layouts distintos del manga no esta caracterizado.
- Riesgo de fallos en deteccion o reconocimiento ante paginas con ruido, baja resolucion, texto estilizado o superpuesto.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se ha publicado informacion de benchmarks ni de validacion externa.
- La fecha de creacion indicada (2026-12-07) resulta anomala y conviene tratarla con cautela al evaluar la madurez del proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Myron2402/koharu-mobile-models
- Repositorio de la aplicacion Koharu Mobile: https://github.com/Myron4iktop/koharu-mobile
- Proyecto de origen hayai-ocr-v2.7-supernova: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Ultralytics YOLO (origen del detector): no disponible en la informacion proporcionada
