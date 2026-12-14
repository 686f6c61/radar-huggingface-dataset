# Kotomiya07/sumi-ocr-web

## Resumen

Sumi-OCR es un sistema de reconocimiento optico de caracteres (OCR) especializado en textos japoneses premodernos, en concreto en libros y documentos de la era Edo y anteriores escritos en escritura cursiva o *kuzushiji*. Lo publica el usuario Kotomiya07 en Hugging Face como un paquete de modelos ONNX orientado a ejecutarse directamente en el navegador mediante ONNX Runtime Web con backend WASM, sin necesidad de servidor. Resuelve el problema de la transcripcion automatica de textos japoneses antiguos, una tarea en la que los OCR convencionales fallan por la variabilidad de la caligrafia y la ausencia de separacion clara entre caracteres.

El repositorio combina varios componentes: un detector de lineas basado en RTMDet-S (1280x1280) procedente de NDL古典籍OCR-Lite del Laboratorio de la Biblioteca Nacional de la Dieta de Japon, un reconocedor propio (Sumi-OCR) con encoder y CTC extraidos de un modelo PLE de un solo paso, y modulos auxiliares de deteccion de caracteres, conexion de caracteres y ordenacion de columnas procedentes del proyecto kuzushiji-det-gnn. Ademas incluye un decodificador autorregresivo para reconocimiento con etiquetas.

La relevancia actual del modelo reside en su enfoque de despliegue: cuantizacion ausente, pesos FP32, formato ONNX y ejecucion en WASM permiten llevar OCR de textos historicos a un navegador web, algo poco habitual en este dominio. El tamano del repositorio es de 0,5 GB y no se han publicado resultados de benchmarks ni metricas de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector RTMDet-S (lineas) + encoder/CTC (reconocedor Sumi-OCR) + GNN de deteccion de caracteres + transformer de ordenacion de columnas + decodificador autorregresivo con atencion cruzada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el decodificador autorregresivo se detiene a los 512 pasos) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en FP32 y no se aplica cuantizacion |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible para los pesos propios; el detector NDL se distribuye bajo CC BY 4.0; los modulos de kuzushiji-det-gnn no tienen licencia NDL aplicable |
| Formato de pesos | ONNX (ndl.onnx, sumi.onnx, ar_init.onnx, ar_step.onnx, kuzushiji_det_w8_dq.onnx, kuzushiji_char_gnn.onnx, kuzushiji_col_tf.onnx) + vocab.json, manifest.json, tagged.json, ple0.bin-ple3.bin |

## Arquitectura y entrenamiento

El sistema es un pipeline de varias etapas. La deteccion de lineas usa RTMDet-S a resolucion 1280x1280, con entrada rellenada en negro hasta un cuadrado y reescalada a 1024, normalizada en BGR con media [103.53, 116.28, 123.675] y desviacion [57.375, 57.12, 58.395]. El reconocedor Sumi-OCR es un encoder con cabeza CTC extraido de un modelo PLE (probablemente *Perceiver-like encoder*) entrenado con PLE de factor 1, semilla 42 y 30 epocas, en FP32. La salida de memoria tiene forma [1, T, 384] y se usa tanto para reconocimiento plano como para el modo con etiquetas. Las lineas verticales se rotan 90 grados a la izquierda, se convierten a escala de grises, se reescalan a altura 96, se normalizan invertidas y se rellenan por la derecha con ceros hasta multiplo de 8; la anchura W puede ir de 8 a 4576.

El modo con etiquetas usa un decodificador autorregresivo compuesto por ar_init.onnx (construye las claves y valores de atencion cruzada a partir del encoder) y ar_step.onnx (autoatencion sobre el historial, ID actual, posicion, claves/valores de atencion cruzada y resultados de busqueda PLE). El historial reserva una primera posicion ficticia que se excluye del calculo de atencion. Se ejecuta con batch 1 y solo la anchura valida. Los ficheros ple0.bin a ple3.bin contienen tablas FP32 por capa con 2 cabezas de 2-gramas y 2 cabezas de 3-gramas, 16 elementos por fila; en cada paso se recuperan 256 elementos y se pasan al decodificador. El vocabulario tiene 10.027 elementos incluyendo el blank 0.

El entrenamiento del reconocedor se realizo sobre un manifiesto de 1.072.052 lineas procedentes de honkoku-lines (via el dataset premomodern-japanese-books-line-ocr v6) y de CODH. La composicion por licencias de imagen es: 542.482 lineas PDM 1.0, 376.196 CC BY 4.0, 51.945 CC BY-SA 4.0, 42.817 FREE LICENSE with Attribution, 5.502 CC BY-NC-SA 4.0, 3.218 CC BY-NC 4.0, 871 CC BY-NC-ND 4.0, 443 CC BY-ND 4.0, 16.539 sin confirmar y 32.039 de CODH. No se especifica el numero total de tokens ni si hubo RLHF o DPO; el reconocedor es un modelo CTC, no un modelo de lenguaje generativo.

## Capacidades

- Reconocimiento de lineas de texto japones premoderno en escritura *kuzushiji* y variantes cursivas.
- Deteccion de lineas de texto en imagenes de paginas de libros antiguos.
- Deteccion de caracteres individuales, conexion entre caracteres y ordenacion de columnas mediante los modulos GNN y transformer incluidos.
- Reconocimiento con etiquetas (tagged) mediante decodificador autorregresivo con atencion cruzada y busqueda PLE, independiente de la salida plana.
- Ejecucion en navegador mediante ONNX Runtime Web 1.22.0 con backend WASM.
- Procesamiento de lineas verticales y horizontales con preprocesado especifico (rotacion, escala de grises, normalizacion invertida).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- Capacidad multilingue limitada al japones; no se documentan otros idiomas.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del OCR.

## Casos de uso

- Digitalizacion de fondos bibliograficos antiguos: el pipeline completo (deteccion de lineas, deteccion de caracteres, ordenacion de columnas y reconocimiento) permite transcribir paginas de libros de la era Edo en un flujo por etapas, adecuado para bibliotecas y archivos que necesitan texto buscable sin depender de servicios en la nube.
- Herramienta web de consulta para investigadores: al ejecutarse en ONNX Runtime Web con WASM, puede integrarse en una pagina que permita a un investigador cargar una imagen de un documento y obtener la transcripcion en el propio navegador, sin enviar la imagen a un servidor.
- Apoyo a proyectos de transcripcion colaborativa: el reconocimiento con etiquetas (tagged) permite generar anotaciones estructuradas que pueden compararse con transcripciones humanas en plataformas como みんなで翻刻, facilitando la revision y correccion.
- Catalogacion y metadatos: la deteccion de lineas y columnas permite segmentar paginas para extraer regiones de texto que alimenten sistemas de catalogacion o indices de contenido de colecciones digitalizadas.
- Investigacion en humanidades digitales: el modelo sirve como linea base reproducible (semilla 42, 30 epocas, FP32) para experimentos de OCR de *kuzushiji*, con pesos ONNX y vocabulario documentado que permiten comparar variantes.
- Preservacion y accesibilidad: convertir textos antiguos a texto plano permite generar versiones legibles, indices de terminos y busquedas sobre corpus que de otro modo solo existirian como imagenes.
- Prototipado rapido en el navegador: investigadores que quieran probar OCR de textos japoneses antiguos sin infraestructura GPU pueden usar el paquete ONNX directamente en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos se distribuyen en FP32 y el repositorio ocupa 0,5 GB, por lo que el conjunto completo cabe en memoria de sistema de un equipo convencional; el detector RTMDet-S a 1280x1280 es el componente mas costoso.
- GPU recomendadas: no se especifican. Al ejecutarse via ONNX Runtime Web con WASM, el objetivo principal es CPU en navegador; no se documenta aceleracion por GPU.
- Compatibilidad con GPU de consumo: no confirmada. El paquete esta pensado para WASM, no para CUDA.
- Opciones de despliegue: ONNX Runtime Web 1.22.0 con backend WASM (verificado por el autor); al ser ONNX, podria ejecutarse tambien con ONNX Runtime nativo u otros runtimes compatibles, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumi-OCR (este) | OCR *kuzushiji* con pipeline ONNX | ja | no disponible | no disponible (pesos propios); detector NDL CC BY 4.0 | Hugging Face, ONNX |
| NDL古典籍OCR-Lite | OCR de textos clasicos japoneses | ja | no disponible | CC BY 4.0 (segun la model card) | GitHub (ndl-lab) |
| kuzushiji-det-gnn | Deteccion y ordenacion de caracteres *kuzushiji* | ja | no disponible | no disponible | GitHub (Kotomiya07) |
| OCR genericos (Tesseract, etc.) | OCR generalista | multi | no aplica | variable | amplia |

No se dispone de datos de rendimiento comparativo entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de errores de segmentacion y transcripcion en casos de *warichu* (texto dividido en dos lineas), composiciones complejas en columnas y caracteres poco contrastados o tenues.
- La salida con etiquetas es una prediccion independiente de la salida plana; no debe interpretarse como una verificacion de esta.
- El modelo solo cubre japones; no se documenta soporte para otros idiomas ni para japones moderno.
- La licencia de los pesos propios (sumi.onnx, ar_init.onnx, ar_step.onnx, ficheros ple*.bin, vocab.json, tagged.json) no esta declarada en la model card, por lo que el uso comercial y la redistribucion no estan garantizados.
- El detector NDL se distribuye bajo CC BY 4.0, pero esa licencia no se aplica a los modulos de kuzushiji-det-gnn, cuya licencia no se especifica.
- El corpus de entrenamiento incluye 9.591 lineas con condiciones no comerciales y 1.314 con condiciones de no derivacion (871 lineas cumplen ambas), lo que puede condicionar la redistribucion de los pesos derivados.
- El origen y las condiciones de 16.539 lineas de entrenamiento figuran como no confirmados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precision o recall frente a alternativas.
- El decodificador autorregresivo se limita a 512 pasos y batch 1, lo que restringe el procesamiento a lineas individuales.
- No hay garantia de que el pipeline funcione fuera de ONNX Runtime Web 1.22.0 con WASM; otras configuraciones no estan verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kotomiya07/sumi-ocr-web
- NDL古典籍OCR-Lite (origen del detector): https://github.com/ndl-lab/ndlkotenocr-lite/tree/0f80dcef7a605032ec1c784689c69969013a43ae
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- kuzushiji-det-gnn (modulos de deteccion y ordenacion): https://github.com/Kotomiya07/kuzushiji-det-gnn/tree/a1bae0dc98ad4c8d2f8616fba10621fa317447ad/docs/model
- Dataset honkoku-lines: https://doi.org/10.5281/zenodo.20656128
- Dataset premomodern-japanese-books-line-ocr v6: https://huggingface.co/datasets/Kotomiya07/premodern-japanese-books-line-ocr
- Dataset de formas de caracteres kuzushiji (CODH): https://codh.rois.ac.jp/char-shape/
- DOI del dataset CODH: https://doi.org/10.20676/00000340
