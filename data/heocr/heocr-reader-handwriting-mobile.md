# HeOCR/heocr-reader-handwriting-mobile

## Resumen

HeOCR handwriting reader mobile v1.0 es un modelo compacto de reconocimiento óptico de caracteres (OCR) para escritura manual en hebreo sin puntos vocálicos (unpointed), desarrollado por HeOCR. Se trata de un modelo destilado a partir de HeOCR handwriting reader v1.2, disenado especificamente para inferencia en dispositivo (on-device) en telefonos moviles. El modelo procesa una unica linea de texto recortada y devuelve log-probabilidades CTC sobre un alfabeto de 55 clases.

El modelo se distribuye en formato ONNX con cuantizacion INT8 calibrada, ocupando 7,93 MB (7.933.178 bytes), lo que lo hace adecuado para integracion en aplicaciones iOS y Android. La arquitectura combina un front-end convolucional con bloques de transformer visual y una cabeza CTC con stride horizontal de cuatro. El contexto es limitado a lineas individuales: se requiere segmentacion de pagina como paso previo para procesar documentos completos.

Su relevancia radica en que permite OCR de escritura manual hebrea completamente offline en dispositivos moviles, con una huella de memoria minima y bajo licencia Apache-2.0, lo que facilita su integracion comercial en aplicaciones de digitalizacion de documentos, notas manuscritas y formularios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Front-end convolucional + bloques de transformer visual + cabeza CTC (stride horizontal 4) |
| Parametros totales | No disponible (peso ONNX de 7.933.178 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen: tensor `[1, 1, 64, width]`, anchura maxima 2.048 px, divisible por 4) |
| Tipos de cuantizacion | INT8 (convoluciones con cuantizacion signed INT8 calibrada; pesos lineales signed INT8) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-mobile-v1.0.onnx`, SHA-256 `522e1cbad6f2c6501ba20c24e6717812b679bae66bd9db546d615b3d61f351f9`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida de vision: un front-end convolucional con pooling horizontal de factores 2, 2, 1 (stride CTC resultante de 4) seguido de bloques de transformer visual y una cabeza de clasificacion CTC con 55 clases (incluida la clase blank). La entrada es una imagen en escala de grises redimensionada a altura 64, con anchura divisible por cuatro y maxima de 2.048 pixeles, normalizada como `1 - pixel/255`. La salida son log-probabilidades CTC decodificadas mediante beam search con un prior de caracteres (six-gram) y de palabras incluido en el repositorio.

El entrenamiento consistio en destilacion del teacher v1.2 FP32. El estudiante utilizo las mismas fuentes TRAIN que v1.2 con un subconjunto historico filtrado: 24.000 lineas generadas, 177 lineas Pinkas TRAIN de cinco paginas elegibles y 261 lineas modernas reales. El estudiante aprendio a partir de las posteriores por frame del teacher y de las etiquetas TRAIN. La calibracion de cuantizacion empleo 128 recortes TRAIN. No se uso ningun dato TEST. Una variante derivada para Android (v1.4A QAT INT8 student) aplico 2.000 pasos adicionales de quantization-aware training simulando el redondeo de activaciones y pesos con el front-end convolucional fijo.

## Capacidades

- Reconocimiento de escritura manual en hebreo sin puntos vocálicos (unpointed Hebrew handwriting) a nivel de linea.
- Conversión de imagen a texto (pipeline `image-to-text`) con salida de log-probabilidades CTC.
- Decodificacion CTC con beam search y prior de caracteres (six-gram) y de palabras.
- Inferencia en dispositivo (on-device) en iOS y Android mediante ONNX Runtime 1.32.0 con conversión ARM.
- Procesamiento de lineas de hasta 2.048 px de anchura con altura fija de 64 px.
- Integración en aplicaciones moviles nativas (el grafo se empaqueta dentro de la app bajo Apache-2.0).
- Soporte de cuantizacion INT8 para reducir huella de memoria y acelerar ejecución en CPU ARM.

## Casos de uso

- Digitalizacion de notas manuscritas en hebreo en aplicaciones moviles: el modelo puede procesar recortes de linea capturados por la camara del telefono y convertirlos a texto, integrandose en una app iOS o Android gracias a su tamano de 7,93 MB y su ejecución offline mediante ONNX Runtime.
- Segunda pasada de lectura de imprenta debil en Android: la variante v1.4A QAT del mismo linaje se usa como pasada secundaria ("Print first") para reforzar lecturas debiles de lineas individuales de imprenta.
- Digitalizacion de formularios y documentos historicos: combinando segmentacion de pagina upstream con el recorte de lineas, el modelo puede transcribir documentos manuscritos en hebreo con un CER de referencia del 22,79% en el panel Pinkas DEV.
- Transcripcion de archivos Pinkas (registros comunitarios historicos): el modelo fue entrenado con lineas del corpus Pinkas, lo que lo hace adecuado para proyectos de preservacion documental de registros historicos hebreos.
- Integración en pipelines de OCR multilingues: como componente especializado en hebreo manuscrito dentro de un sistema mayor que enrute segmentos de documento por idioma.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de notas manuscritas en hebreo para usuarios con discapacidad visual o motora, ejecutandose localmente sin conexion.
- Procesamiento por lotes en servidor con ONNX Runtime: despliegue en CPU ARM/x86 para transcripcion masiva de recortes de linea, aprovechando la cuantizacion INT8 para reducir coste de inferencia.

## Benchmarks y rendimiento

Los datos de desarrollo comparan el modelo mobile INT8 con el teacher v1.2 INT8 usando el mismo decodificador y los mismos recortes dentro de cada panel. El CER se agrega sobre caracteres de referencia.

| Panel de desarrollo | Lineas | v1.2 INT8 CER | Mobile INT8 CER | Cambio |
|---|---:|---:|---:|---|
| Pinkas DEV | 156 | 22,79% | 22 (dato truncado en la model card) | No disponible (truncado) |

No se han publicado resultados completos de benchmarks en la informacion disponible; la tabla de desarrollo queda truncada en la model card original. Para la variante Android v1.4A QAT no se listan resultados de desarrollo en este repositorio. En un emulador ARM64 API 35 con dos CPUs virtuales, el grafo tomo 4,47 s de mediana y 6,73 s de p95 por linea (tres vistas de anchura, sin preprocesado ni decodificacion); no se han medido tiempos en hardware fisico.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; el grafo ONNX ocupa 7,93 MB (8,05 MB tras conversion a ORT graph en iPhone), por lo que cabe en cualquier dispositivo movil con unos pocos megabytes libres.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU ARM en dispositivos moviles mediante ONNX Runtime 1.32.0.
- Cabe en GPU consumer: si, aunque no es su objetivo; su tamano permite ejecutarlo en cualquier CPU o GPU sin requisitos relevantes.
- Opciones de despliegue: ONNX Runtime 1.32.0 (commit `fab30a46`) con conversión ARM ORT; integrado en apps iOS y Android de HeOCR desktop v0.4.16 y v0.4.17.
- Latencia y throughput: en emulador ARM64 API 35 con dos vCPUs, 4,47 s de mediana y 6,73 s de p95 por linea (tres vistas de anchura, sin preprocesado ni decodificacion). No se han medido tiempos en movil fisico.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | CER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR handwriting reader mobile v1.0 (este) | 7,93 MB ONNX INT8 | Linea, altura 64, anchura <= 2.048 | 22,79% (v1.2 INT8) / ~22% mobile en Pinkas DEV | Apache-2.0 | Hugging Face + apps HeOCR |
| HeOCR handwriting reader v1.2 (teacher) | No disponible | Linea | 22,79% (INT8) en Pinkas DEV | Apache-2.0 (segun el linaje) | Hugging Face (`HeOCR/heocr-reader-handwriting/tree/v1.2`) |
| Android v1.4A QAT INT8 student | 7,67 MB ONNX / 7,79 MB ORT | Linea (mismo preprocesado) | No disponible | Apache-2.0 | Repositorio de la app `heocr-desktop` v0.4.17 |
| Android regular-stride INT8 student (v0.4.16) | 6,75 MB ONNX / 6,87 MB ORT | Linea | No disponible | Apache-2.0 | Repositorio de la app `heocr-desktop` v0.4.16 |

No se han identificado en la informacion disponible modelos comparables de otros desarrolladores para OCR de escritura manual hebrea en movil.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta especializado exclusivamente en hebreo sin puntos vocálicos y no soporta otros idiomas ni hebreo con vocalizacion.
- Riesgo de alucinacion: en OCR, el riesgo se manifiesta como sustituciones de caracteres; el CER de referencia en Pinkas DEV (22,79% para v1.2 INT8) indica una tasa de error considerable en escritura historica.
- Limitaciones de contexto: procesa una unica linea recortada; no realiza segmentacion de pagina, por lo que requiere un paso previo upstream.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion de avisos; las fuentes de entrenamiento tienen creditos y licencias documentadas en NOTICE.
- Caveat de produccion: el dato mobile INT8 CER del panel Pinkas DEV aparece truncado en la model card ("22"), por lo que debe considerarse provisional; los tiempos de inferencia solo se han medido en emulador, no en movil fisico.
- La variante Android v1.4A QAT no incluye resultados de desarrollo publicados en este repositorio.
- La entrada debe cumplir exactamente el preprocesado esperado (escala de grises, altura 64, anchura divisible por 4, normalizacion `1 - pixel/255`); desviaciones degradan el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile
- Modelo base (teacher v1.2): https://huggingface.co/HeOCR/heocr-reader-handwriting/tree/v1.2
- Receta de construccion y seleccion: https://github.com/HeOCR/heocr-compute/tree/1ce8abaee4b34167e4cdbddee6b8e262d87bd213/experiments/handwriting/mobile_ladder
- Guia de modelo Android v0.4.17: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/android/handwriting/README.md
- Pins Android v0.4.17: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/android/handwriting/pins.json
- Pins iOS v0.4.17: https://github.com/HeOCR/heocr-desktop/blob/v0.4.17/ios/handwriting/pins.json
- Pins Android v0.4.16: https://github.com/HeOCR/heocr-desktop/blob/v0.4.16/android/handwriting/pins.json
- Pins iOS v0.4.16: https://github.com/HeOCR/heocr-desktop/blob/v0.4.16/ios/handwriting/pins.json
