# Beeam9/korean-ppocrv6-tiny-rec

## Resumen

korean-ppocrv6-tiny-rec es un modelo de reconocimiento de texto (OCR) para coreano, desarrollado por el usuario Beeam9 a partir del checkpoint oficial PaddlePaddle/PP-OCRv6_tiny_rec. Su funcion es leer lineas de texto coreano ya recortadas (crops) procedentes de un detector de texto, devolviendo la transcripcion en hangul, latin, digitos y signos de puntuacion. El modelo pesa tan solo 6,05 MB y esta pensado para inferencia en CPU, lo que lo hace adecuado para entornos con recursos limitados.

La relevancia de este modelo radica en que los checkpoints oficiales de PP-OCRv6 no incluyen pesos para hangul, y el ajuste fino ingenuo sobre coreano impreso provoca un olvido severo de los caracteres no hangul (el error de simbolos llega al 33-35 %). El autor resuelve esto mediante una mezcla sintetica del 15 % que combina frases de Wikipedia coreana y plantillas de texto mixto, logrando eliminar practicamente el olvido de simbolos.

Se distribuye en formato ONNX (opset 17) con FP32, acompanado de un diccionario de 11.946 caracteres (ppocrv5_korean_dict.txt) y un script de inferencia. La arquitectura subyacente es PPLCNetV4-tiny, un backbone convolutional ligero propio de la familia PP-OCR, con cabeza de reconocimiento CTC. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV4-tiny (backbone convolucional ligero) con cabeza de reconocimiento CTC, familia PP-OCRv6 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada por linea de imagen) |
| Tipos de cuantizacion | FP32 (unico formato publicado en el repositorio) |
| Idiomas soportados | coreano (ko), ingles (en), digitos y signos de puntuacion |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17); exportacion Paddle verificada (inference.pdiparams) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint PaddlePaddle/PP-OCRv6_tiny_rec y emplea el backbone PPLCNetV4-tiny, una red convolucional disenada para OCR de bajo coste computacional. La cabeza de reconocimiento usa decodificacion CTC sobre un diccionario de 11.946 caracteres que cubre las 11.172 silabas hangul modernas, latin, digitos y puntuacion. El proceso de adaptacion al coreano se realizo en etapas controladas sobre un conjunto de validacion bloqueado de 9.109 lineas, sin fuga de datos entre particiones (verificado con 7 hashes).

La receta final (v1.0) consistio en un pool de 100.000 imagenes con una mezcla B' del 15 % (10 % frases de Wikipedia coreana y 5 % plantillas de texto mixto), entrenado durante 15 epocas (1.500.000 exposiciones, mejor checkpoint en 1.300.000), con BatchNorm congelado, un calentamiento de cabeza de 50.000 pasos y decaimiento coseno. La exportacion oficial rep() se verifico con una coincidencia exacta de 500/500. El autor documenta que la mezcla B' redujo el CER macro de validacion en 1,164 puntos porcentuales y elimino el olvido de simbolos (de 33,42 % a 0,000 % en el modelo small hermano).

## Capacidades

- Reconocimiento de texto impreso en coreano: cubre las 11.172 silabas hangul modernas, incluidas silabas raras (exactitud del 78,5 % en silabas raras segun la tabla de progresion).
- Reconocimiento de caracteres latinos, digitos y signos de puntuacion, con olvido de simbolos practicamente nulo (1,3 % de error de simbolos en la version tiny).
- Entrada de imagen de una sola linea (crop) y salida de transcripcion de texto mediante decodificacion CTC.
- Inferencia en CPU con latencia p50 de 2,91 ms y p95 de 11,23 ms por linea (ONNX Runtime, AMD Ryzen 7 7800X3D, FP32, batch 1, 2 hilos).
- Compatibilidad verificada entre Paddle Inference y ONNX Runtime: 880/880 transcripciones identicas (100 %).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni otras capacidades de modelos generativos: es un modelo discriminativo de OCR.
- Capacidad multilingue limitada a coreano e ingles (mas digitos y simbolos), segun los metadatos del modelo.

## Casos de uso

- Digitalizacion de documentos coreanos: el modelo lee lineas recortadas por un detector previo, por lo que encaja en pipelines de OCR de facturas, contratos o formularios coreanos con un coste de computo minimo en CPU.
- Procesamiento de recibos y tickets: el autor valido el modelo sobre 256 recortes de recibos, lo que respalda su uso en extraccion de importes, fechas y conceptos en comercio electronico o contabilidad automatizada.
- OCR en dispositivos de borde: con 6,05 MB y latencia p50 inferior a 3 ms en CPU, puede ejecutarse en mini-PC, Raspberry Pi o contenedores sin GPU para digitalizar carteles, etiquetas o menus.
- Indexacion y busqueda de texto en imagenes: integrado en un pipeline de deteccion + reconocimiento, permite extraer texto de capturas de pantalla o fotos de documentos coreanos para alimentar motores de busqueda internos.
- Accesibilidad: conversion de texto en imagenes (capturas, fotos de libros) a texto legible por lectores de pantalla para usuarios coreanos, con un consumo de recursos despreciable.
- Preprocesamiento para LLM: como etapa previa a un modelo de lenguaje, el OCR extrae el texto de documentos escaneados en coreano para su posterior analisis, resumen o traduccion.
- Automatizacion de archivo documental: clasificacion y etiquetado masivo de imagenes escaneadas en coreano en servidores sin GPU, aprovechando la compatibilidad con ONNX Runtime.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| CER macro en validacion (9.102 lineas, 5 areas) | 2,556 % |
| CER silabas hangul (D3, 11.172 silabas) | 21,25 % (exactitud comun 79,0 % / rara 78,5 %) |
| Error de simbolos (D6) | 1,300 % |
| Coincidencia exacta Paddle vs ONNX | 880/880 (100 %) |
| Latencia CPU p50 por linea | 2,91 ms |
| Latencia CPU p95 por linea | 11,23 ms |
| Latencia CPU p50 por crop (4 hilos) | 3,91 ms frente a 14,28 ms del PP-OCRv5 mobile oficial coreano |

Comparativa interna de etapas de entrenamiento (modelo tiny):

| Etapa | CER macro validacion | CER D3 silabas | Error D6 simbolos |
|---|---|---|---|
| PP-OCRv5_mobile_rec oficial (referencia) | 3,625 % | 73,75 % | 0,720 % |
| Inicializacion PP-OCRv6 tiny (0 exposiciones) | 76,99 % | 102,2 % | 0,16 % |
| 500k exposiciones, solo AI-Hub (Mix A) | 3,308 % | 44,60 % | 34,96 % (olvido) |
| 500k exposiciones, mezcla B' 15 % | 1,998 % | 55,75 % | 1,000 % |
| v1.0 final, 1,5M exposiciones (mezcla B' 15 %) | 1,918 % | 21,25 % | 1,300 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU. En GPU, el peso FP32 de 6,05 MB ocupa una fraccion minima de memoria, pero no se han publicado mediciones en GPU.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero el caso de uso optimo es CPU.
- GPU de consumo: cabe en cualquier GPU de consumo (incluso integradas), aunque no es el escenario medido.
- Despliegue: ONNX Runtime 1.23.2 (verificado), Paddle Inference 3.2.2 (verificado), con scripts de inferencia incluidos en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: p50 de 2,91 ms y p95 de 11,23 ms por linea en un AMD Ryzen 7 7800X3D con 2 hilos internos, FP32 y batch 1; 3,91 ms por crop con 4 hilos. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | CER macro validacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| korean-ppocrv6-tiny-rec (este modelo) | 6,05 MB | 2,556 % | ko, en | Apache 2.0 | Hugging Face (19 descargas) |
| korean-ppocrv6-small-rec (hermano) | 17,80 MB | 1,192 % (test CER) | ko, en | Apache 2.0 (presumible) | Hugging Face |
| PP-OCRv5_mobile_rec oficial coreano | 13,34 MB | 3,625 % | ko, en | licencia PaddleOCR | PaddlePaddle |

El modelo tiny sacrifica precision en silabas raras (78,5 % frente a 93,4 % del small) a cambio de un peso tres veces menor y una latencia inferior, por lo que la eleccion entre ambos depende del presupuesto de computo y del requisito de exactitud sobre hangul poco frecuente.

## Limitaciones y advertencias

- El modelo solo reconoce lineas ya recortadas; requiere un detector de texto previo (por ejemplo, el detector de PP-OCR) para funcionar sobre imagenes completas.
- La exactitud sobre silabas hangul raras es limitada (78,5 % en la version tiny), lo que puede afectar a textos con vocabulario poco comun, nombres propios o terminologia tecnica.
- El CER macro de 2,556 % incluye errores del propio conjunto de referencia; no es una medida de exactitud absoluta sobre texto limpio.
- Riesgo de confusion en caracteres visualmente similares del hangul y en la puntuacion, aunque el olvido de simbolos es bajo (1,3 %).
- Solo soporta coreano e ingles; no debe usarse para otros alfabetos sin reentrenamiento.
- No se han publicado datos sobre sesgos; al ser un modelo de OCR, el riesgo principal es la disparidad de exactitud entre estilos de fuente y calidades de imagen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base PP-OCRv6_tiny_rec procede de PaddlePaddle y conviene verificar las condiciones de la familia PP-OCR para usos derivados.
- El repositorio tiene muy pocas descargas (19) y ninguna validacion externa independiente; la unica verificacion disponible es la del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beeam9/korean-ppocrv6-tiny-rec
- Modelo hermano de alta precision: https://huggingface.co/Beeam9/korean-ppocrv6-small-rec
- Repositorio GitHub: https://github.com/bumguhan99-netizen/korean-ppocrv6-rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
