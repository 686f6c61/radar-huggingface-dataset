# cstr/heocr-print-v1.1-GGUF

## Resumen

heocr-print-v1.1-GGUF es una conversion a formato GGUF del modelo de reconocimiento optico de caracteres `HeOCR/heocr-reader-print`, orientada al motor `heocr_crnn` de CrispEmbed (id 32, motor `--ocr-engine heocr-crnn`). El modelo original es una red neuronal convolucional recurrente (CRNN) con cabezal CTC que transcribe lineas de texto impreso en hebreo a partir de imagenes en escala de grises de 48 px de alto. Lo publica el usuario `cstr` y lo distribuye bajo licencia Apache-2.0.

El port GGUF conserva la arquitectura `heocr.crnn.line.v1`: seis convoluciones 3x3 de 384 dimensiones seguidas de ocho capas transformer (FFN de 1536, 8 cabezas, head_dim 48) y una salida CTC cruda de 162 clases (la clase 0 es el token en blanco). El objetivo es permitir la inferencia local en CPU con CrispEmbed sin depender de ONNX Runtime, manteniendo la paridad a nivel de etapa frente a los intermedios del modelo original.

Es relevante porque se publican dos artefactos (F16 y Q8_0) con hashes SHA-256 verificables y un barrido de cuantizacion documentado: Q8_0 reproduce literalmente el texto decodificado de las seis lineas de prueba y presenta 0 cambios de argmax en 953 fotogramas. La ventana de contexto no aplica en el sentido habitual de un LLM: el modelo procesa una linea de imagen por inferencia, con anchura redimensionada entre 4 y 2048 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabezal CTC (`heocr.crnn.line.v1`): 6 convs 3x3 de 384d + 8 capas transformer (FFN 1536, 8 cabezas, head_dim 48) + salida CTC de 162 clases |
| Parametros totales | 15.277.090 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa una linea de imagen por inferencia (altura fija 48 px, anchura entre 4 y 2048 px) |
| Tipos de cuantizacion | F16 (referencia) y Q8_0 (conservadora); el barrido documenta tambien Q6_K, Q5_K, Q4_K, Q4_0 e IQ4_NL, aunque solo F16 y Q8_0 conservan las 6 lineas decodificadas |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`heocr-print-v1.1-f16.gguf` de 30.778.240 bytes; `heocr-print-v1.1-q8_0.gguf` de 17.324.544 bytes) |

## Arquitectura y entrenamiento

El modelo es un CRNN de linea orientado a OCR: entra una imagen en escala de grises de 48 px de alto normalizada como `1 - pixel/255`, pasa por seis convoluciones 3x3 de 384 dimensiones, ocho capas transformer con FFN de 1536, 8 cabezas y head_dim 48, y produce logits CTC crudos sobre 162 clases (la 0 es el token en blanco). El preprocesado escala la anchura a `clamp(ceil(w*48/h) redondeado a multiplo de 4, 4, 2048)` con interpolacion bilineal, y la decodificacion es CTC voraz con confianza softmax sobre los fotogramas no blancos, `min_confidence` de 0.927 y limpieza posterior de letras redondas, samekh y bidireccionalidad, con ordenacion canonica de marcas. La familia no usa entrada de convencion, ni LM de caracteres, ni prior de palabra.

No se dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF/DPO. El README indica que los detalles de datos y licencias del entrenamiento estan en `UPSTREAM.md`, fuera del material disponible. La innovacion practica del repositorio es la conversion a GGUF (script `models/convert-heocr-crnn-to-gguf.py`) y el runtime C++ (`src/heocr_crnn_ocr.cpp`) de CrispEmbed, con pruebas de paridad por etapas: 75 etapas sin fallos en F32 y F16 frente a ONNX Runtime, texto decodificado identico y 0 discrepancias de argmax por fotograma.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de lineas de texto impreso en hebreo a partir de imagenes en escala de grises.
- Salida de logits CTC con confianza por fotograma y umbral minimo configurable (0.927 por defecto).
- Limpieza linguistica posterior integrada: letras redondas, samekh, manejo bidireccional y ordenacion canonica de marcas.
- Integracion con CrispEmbed mediante el motor `heocr_crnn` (id 32), flags `--ocr-engine heocr-crnn` y variable de entorno `CRISPEMBED_HEOCR_CRNN_OCR=1`.
- Seleccion de modelo unificada por arquitectura GGUF (`-m`).
- No soporta generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes, modo thinking, audio ni multimodalidad conversacional. Tampoco dispone de LM de caracteres ni de prior de palabra.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: escaner de lineas sueltas con salida de texto y confianza por fotograma; el modelo esta especializado en impreso a 48 px de alto, lo que encaja con escaneos de libros y prensa.
- Extraccion de linea en pipelines de OCR prelineado: si un detector de lineas previo recorta cada renglon, el CRNN transcribe linea a linea con confianza por fotograma para marcar revisiones manuales (umbral 0.927).
- Verificacion de calidad en entornos sin GPU: el artefacto Q8_0 ocupa 17.324.544 bytes y funciona en CPU; el README documenta un panel de 100 lineas con CER normalizado micro 0.0000 y macro 0.0000, lo que permite validar sobre un corpus de control.
- Procesado por lotes en servidores modestos: al ser un modelo de 15,3 M de parametros en GGUF, se puede ejecutar en CPU pura con CrispEmbed sin ONNX Runtime; el README reporta una media de 1219 ms por linea en el panel de 100 lineas.
- Integracion en aplicaciones C++ nativas: el runtime `src/heocr_crnn_ocr.cpp` de CrispEmbed expone el modelo mediante el motor `heocr_crnn`, por lo que se puede enlazar directamente en herramientas de escritorio o servidores de digitalizacion.
- Control de regresion de cuantizaciones: el barrido documentado (F16, Q8_0, Q6_K, Q5_K, Q4_K, Q4_0, IQ4_NL con overrides de cabeza y atencion) sirve como plantilla para elegir variante; Q8_0 `+head_f32` presenta 0 cambios de argmax si se requiere identidad exacta por fotograma.
- Reproduccion de resultados en investigacion de OCR hebreo: los hashes SHA-256 del ONNX de origen y de cada GGUF, junto con el panel de 100 lineas de `HeOCR/hebrew-print-line-pairs` (CC-BY-SA-4.0), permiten replicar las metricas reportadas.

## Benchmarks y rendimiento

Los datos disponibles provienen del README del repositorio; no se comparan con modelos externos.

| Prueba | Resultado |
|---|---|
| Panel acotado de CER (100 lineas, `HeOCR/hebrew-print-line-pairs`, CC-BY-SA-4.0) | CER normalizado micro 0.0000 / macro 0.0000; CER bruto micro 0.0027; WER normalizado micro 0.0000 |
| Latencia media por linea (panel de 100 lineas) | 1219 ms/linea (CPU local) |
| Paridad por etapas frente a ONNX Runtime (75 etapas) | F32: 0 fallos; F16: 0 fallos; texto decodificado identico; 0 discrepancias de argmax |
| Barrido de cuantizacion (6 lineas dev de Rivok) | F16 y Q8_0 conservan las 6 lineas decodificadas; Q8_0 `+head_f32`: 0 cambios de argmax en 953 fotogramas, cos_global minimo 0.9999958 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos OCR de terceros (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso en disco es de 30.778.240 bytes (F16) y 17.324.544 bytes (Q8_0), lo que indica un modelo apto para CPU.
- GPU recomendadas: no disponible; el README solo documenta ejecucion en CPU local.
- Cabida en GPU de consumo: si, por tamano (en torno a 15,3 M de parametros) cabe en cualquier GPU de consumo, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: motor `heocr_crnn` de CrispEmbed (id 32) mediante `--ocr-engine heocr-crnn`, `CRISPEMBED_HEOCR_CRNN_OCR=1` y seleccion de modelo con `-m`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1219 ms/linea de media en CPU en el panel de 100 lineas; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/heocr-print-v1.1-GGUF (este) | 15.277.090 | no aplica (linea de imagen, 4-2048 px de anchura, 48 px de alto) | CER norm. micro 0.0000 / macro 0.0000 en panel de 100 lineas; 1219 ms/linea en CPU | Apache-2.0 | Hugging Face (este repo) y CrispEmbed |
| HeOCR/heocr-reader-print (modelo base, ONNX) | no disponible de forma explicita; archivo ONNX de 16.630.109 bytes | no aplica | Referencia de paridad frente al GGUF | Apache-2.0 | Hugging Face |
| Otras alternativas OCR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de terceros para una comparacion cuantitativa con otros modelos OCR.

## Limitaciones y advertencias

- El modelo solo cubre hebreo (`he`) y solo texto impreso (familia `print`); no se documenta soporte para manuscrito.
- No hay LM de caracteres ni prior de palabra: los errores se corrigen solo con la limpieza posterior y el umbral `min_confidence` de 0.927.
- La imagen de entrada debe ser una linea: altura fija de 48 px, anchura entre 4 y 2048 px y escalado bilineal; entradas fuera de ese rango o con preprocesado distinto pueden degradar el resultado.
- Sesgos: no se han documentado sesgos especificos. El entrenamiento puede heredar sesgos del corpus de origen; los detalles de datos y licencia estan en `UPSTREAM.md` y no estan disponibles en este material.
- Riesgo de alucinacion: no aplica en el sentido de generacion libre; el riesgo es de confusion entre caracteres y de lecturas incorrectas en lineas de baja calidad, mitigable con el umbral de confianza.
- Licencia: Apache-2.0 permite uso comercial, pero el aviso del repositorio remite a los terminos del dataset de evaluacion `HeOCR/hebrew-print-line-pairs` (CC-BY-SA-4.0), que afectan a su redistribucion.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes, y apenas 12 minutos de vida al recogerse; conviene validar los hashes SHA-256 y ejecutar el panel de control antes de adoptarlo. Para identidad exacta por fotograma con Q8_0 el README recomienda usar `Q8_0 +head_f32`. El README aclara que las lecturas son las del modelo, no de CrispEmbed.
- Los resultados de la busqueda web sobre "CSTR" no se refieren a este modelo (corresponden a reactores CSTR y otros temas homonimos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cstr/heocr-print-v1.1-GGUF
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-print
- Dataset de evaluacion: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Revision upstream: `0670b7c5d5b5a9feb6c5b0cb877e0af62f2890be`
- Evidencia de pruebas: `tests/results/heocr-crnn/20270101/` en el repositorio de CrispEmbed (enlace no disponible)
- Script de conversion: `models/convert-heocr-crnn-to-gguf.py` en el repositorio de CrispEmbed (enlace no disponible)
- Runtime: `src/heocr_crnn_ocr.cpp` en el repositorio de CrispEmbed (enlace no disponible)
