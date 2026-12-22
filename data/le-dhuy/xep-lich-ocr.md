# le-dhuy/xep-lich-ocr

## Resumen

`le-dhuy/xep-lich-ocr` es un paquete de modelos OCR en vietnamita publicado por el usuario le-dhuy, orientado a la lectura de imagenes de horarios docentes dentro de una aplicacion web llamada `xep_lich`. El repositorio no contiene un modelo generativo al uso, sino dos componentes de reconocimiento optico de caracteres: una conversion a ONNX del modelo VietOCR `vgg_transformer` (encoder y decoder separados) y un modelo Tesseract afinado desde `vie` de tessdata_best.

El paquete esta pensado para inferencia en navegador o en entornos ligeros, ya que distribuye los pesos en formato ONNX y una version int comprimida en gzip del modelo Tesseract. El tamano total del repositorio es de aproximadamente 0,2 GB y la licencia declarada es Apache-2.0, heredada de los proyectos originales VietOCR y Tesseract.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto especializado para un caso de uso concreto (extraccion de texto de imagenes de horarios en vietnamita). Resulta util como referencia de como empaquetar VietOCR en ONNX para despliegue web y como ejemplo de ajuste fino de Tesseract para un dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VietOCR `vgg_transformer` (encoder CNN tipo VGG + decoder transformer) y Tesseract LSTM (modelo `vie` afinado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (OCR por linea o region, no aplica contexto textual) |
| Tipos de cuantizacion | ONNX (precision no especificada) y Tesseract int comprimido en gzip |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) y modelo Tesseract (`lich/`) |
| Tamano del repositorio | 0,2 GB |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

El componente principal, `vietocr/`, es una conversion a ONNX del modelo VietOCR `vgg_transformer`. Este modelo combina un encoder convolucional de tipo VGG que transforma la imagen de entrada en una secuencia de caracteristicas ("memory") y un decoder basado en transformer que genera los caracteres paso a paso. El repositorio separa ambos grafos en `encoder.onnx` y `decoder.onnx`, e incluye `vocab.json` con el vocabulario y `info.json` con los parametros de preprocesado y las metricas medidas por el autor. Esta separacion facilita la ejecucion incremental del decoder en entornos con recursos limitados, como un navegador.

El segundo componente, `lich/`, es un modelo Tesseract afinado a partir del modelo `vie` de tessdata_best, distribuido en version int comprimida con gzip. La model card indica que se emplea para leer lineas con el parametro `--psm 13` (modo de segmentacion de texto sin formato, orientado a lineas sueltas). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de ajuste fino ni si se aplicaron tecnicas de aumento de datos o validacion cruzada.

## Capacidades

- Reconocimiento optico de caracteres en vietnamita sobre imagenes de horarios y documentos similares.
- Extraccion de texto linea a linea mediante Tesseract con `--psm 13`.
- Conversion imagen a texto mediante el pipeline encoder-decoder de VietOCR en formato ONNX.
- Ejecucion en navegador o en entornos ligeros gracias a la exportacion ONNX y al modelo Tesseract comprimido.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de horarios docentes en una aplicacion web: el modelo recibe una imagen del horario y devuelve el texto de cada linea, lo que permite poblar una base de datos de asignaturas y franjas horarias sin introduccion manual. La exportacion a ONNX facilita ejecutar la inferencia en el cliente.
- Extraccion de texto en documentos administrativos vietnamitas: el modelo Tesseract afinado con `--psm 13` es adecuado para lineas sueltas de formularios, listados o tablas simples, donde la segmentacion automatica de parrafos no es necesaria.
- Preprocesado de imagenes para pipelines de datos: el encoder ONNX puede usarse para obtener representaciones de imagenes de texto que alimenten un clasificador o un sistema de busqueda documental.
- Prototipado rapido de OCR en vietnamita: al incluir `vocab.json` e `info.json`, el paquete permite reproducir el preprocesado y evaluar el modelo sin depender del repositorio original de VietOCR.
- Verificacion cruzada de resultados: al disponer de dos motores (VietOCR y Tesseract), es posible comparar sus salidas y marcar lineas con baja coincidencia para revision humana.
- Integracion en aplicaciones de escritorio o moviles con recursos limitados: el modelo Tesseract int comprimido ocupa poco espacio y puede ejecutarse sin GPU, lo que resulta util en entornos sin aceleracion hardware.
- Automatizacion de tareas de secretaria academica: lectura de listados de profesores, aulas y asignaturas para generar calendarios o informes internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `info.json` contiene "so luong do" (metricas medidas), pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de modelos ONNX y Tesseract, la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo no requiere GPU para funcionar.
- Compatibilidad con GPU de consumo: si, el modelo puede ejecutarse en CPU y, si se desea acelerar, en cualquier GPU de consumo mediante ONNX Runtime con backend CUDA o DirectML.
- Opciones de despliegue: ONNX Runtime (web, Python, C++), Tesseract CLI o libreria, y contenedores ligeros con los pesos incluidos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `le-dhuy/xep-lich-ocr` | VietOCR ONNX + Tesseract afinado | vietnamita | Apache-2.0 | ONNX, Tesseract | Hugging Face |
| VietOCR (`pbcquoc/vietocr`) | OCR encoder-decoder | vietnamita | Apache-2.0 | PyTorch | GitHub |
| Tesseract `vie` (tessdata_best) | OCR LSTM | vietnamita | Apache-2.0 | Tesseract | GitHub |
| PaddleOCR | OCR multi-idioma | multiples | Apache-2.0 | PaddlePaddle, ONNX | GitHub |

La comparativa se limita a los proyectos de los que procede el paquete, ya que no se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas como PaddleOCR o EasyOCR.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita y en imagenes de horarios; su rendimiento fuera de ese dominio no esta documentado.
- No se han publicado metricas de precision, recall ni tasas de error, por lo que no es posible evaluar su calidad frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las licencias de los proyectos originales (VietOCR y Tesseract) y de los modelos base empleados.
- El ajuste fino de Tesseract se realizo sobre un dominio concreto; puede degradarse con fuentes, resoluciones o disposiciones distintas a las de entrenamiento.
- Riesgo de alucinacion en OCR: el decoder de VietOCR puede generar caracteres plausibles cuando la imagen es de baja calidad, por lo que conviene validar las salidas en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se documenta el pipeline de Hugging Face ni se proporcionan ejemplos de uso en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/le-dhuy/xep-lich-ocr
- VietOCR (repositorio original): https://github.com/pbcquoc/vietocr
- Tesseract tessdata_best: https://github.com/tesseract-ocr/tessdata_best
