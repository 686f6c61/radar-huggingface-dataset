# iw4p/ketab-ocr

## Resumen

Ketab OCR es una familia de modelos ONNX orientada al reconocimiento óptico de caracteres en persa (farsi), desarrollada por iw4p y publicada bajo licencia Apache-2.0. Su componente principal es un lector de lineas de texto de 5,6 millones de parametros que convierte una imagen de linea impresa en texto Unicode, disenado especificamente para libros persas escaneados, con una tasa declarada de unas 50 lineas por segundo en la CPU de un portatil.

El repositorio no se limita al reconocimiento de lineas: incluye un detector de lineas basado en PaddleOCR PP-OCRv5 mobile exportado a ONNX, un modelo de layout propio derivado de Docling Heron (RT-DETRv2) con 17 clases de region, un modelo de emparejamiento de coplas (pareados de la poesia persa), un reconocedor de tablas basado en PaddleOCR SLANet+ y un segundo lector para lineas en ingles pequenas o borrosas. Con todo ello el paquete `ketab-ocr` convierte un PDF escaneado en EPUB, HTML y PDF con capa de texto buscable.

Es relevante porque cubre un nicho poco atendido, el OCR de impresos persas con tipografias clasicas y moderna, con versiones encadenadas (`v10` como predeterminada actual, y `v3` a `v9` conservadas para fijar comportamiento) y con conversiones Core ML en precision completa para macOS 13+ e iOS 16+. El repositorio ocupa 0,9 GB y acumula 52.078 descargas y 24 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red CTC tipo CRNN para el lector de lineas; detector PP-OCRv5 mobile (book/lines.onnx); RT-DETRv2 fine-tuneado de Docling Heron para layout; transformer pequeno para emparejamiento de coplas; SLANet+ para tablas |
| Parametros totales | 5,6 M en el lector de lineas; resto de componentes no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; los ficheros ONNX y Core ML se distribuyen en FP32 (se descarto FP16 por perdida de precision) |
| Idiomas soportados | fa (persa) en el lector principal; en (ingles) en el lector auxiliar `book/english.onnx` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (inferencia) y safetensors (version PyTorch para fine-tuning); Core ML `.mlpackage` para Apple |

## Arquitectura y entrenamiento

El lector (archivos `models/v3.onnx` a `models/v10.onnx`) es un modelo de reconocimiento de linea con salida CTC: recibe una imagen de linea normalizada a 48 pixeles de alto `[1,1,48,W]` con anchos admitidos de 128 a 1600 pixeles (rellenando a la derecha) y emite log-probabilidades de forma `[1,W/4,182]`, donde el indice 0 es el caracter blanco y el indice k corresponde al alfabeto de 181 simbolos del fichero `coreml/v10_alphabet.json`. El paquete combina ese lector con un detector de lineas PP-OCRv5 mobile, un detector de layout propio sobre Docling Heron (RT-DETRv2) con salida de 300 regiones y 17 clases (texto, encabezado, nota al pie, imagen, tabla, etc.), un modulo de orden de lectura, un emparejador de coplas a partir de caracteristicas de linea `[1,n,59]` y pares `[1,n,n,10]` para n entre 2 y 256, y un modelo de rejilla de tablas derivado de SLANet+ de RapidAI.

El autor no publica el numero de tokens ni la composicion exacta del conjunto de entrenamiento, pero describe la evolucion por versiones y mediciones sobre conjuntos retenidos: `v5` fue la primera version entrenada con paginas de libros escaneados reales; `v8` mejoro los numeros (fechas, decimales, porcentajes, telefonos, separadores de millares y ceros impresos como anillo); `v9` redujo el error en texto de 12 pixeles de altura del 12,4 % al 9,0 %; y `v10` rebaja el error sobre lineas de prueba con fuentes nunca vistas del 3,1 % al 2,0 % en texto de navegador, del 4,1 % al 2,4 % en texto pequeno de pantalla, del 4,5 % al 2,1 % en fuentes web finas, del 2,3 % al 1,2 % en capturas reescaladas y del 2,4 % al 1,5 % en fotos de movil, mientras que IDPL-PFOD baja de 3,65 % a 3,39 % y Arshasb, OpenITI y libros escaneados se mantienen. No se especifican detalles de RLHF ni de ajuste por preferencias.

## Capacidades

- Reconocimiento de texto persa en lineas impresas: libros clasicos, texto de navegador, capturas de pantalla, formularios y fotos de movil.
- Procesamiento de pagina completa: deteccion de lineas, deteccion de regiones (texto, encabezado, nota al pie, imagen, tabla), orden de lectura, titulos, notas y coplas emparejadas.
- Reconocimiento de tablas: celdas, filas, columnas y celdas combinadas a partir de la imagen de la tabla.
- Manejo de numeros complejos: fechas, decimales, porcentajes, telefonos, separadores de millares y ceros dibujados como anillo.
- Texto sobre fondos oscuros (blanco sobre negro) e imagenes con varias lineas, que se leen en secuencia y se unen con saltos de linea.
- Numeros y texto pequeno: comportamiento declarado para alturas de 12 pixeles y fuentes finas.
- Lector auxiliar de ingles para lineas muy pequenas o borrosas.
- Generacion de salida estructurada: EPUB, HTML y PDF con texto buscable a partir de libros escaneados.
- Distribucion multiplataforma: ONNX para servidores y escritorio, Core ML FP32 para macOS 13+ e iOS 16+.

## Casos de uso

- Digitalizacion masiva de fondos persas: el pipeline `book` detecta lineas y regiones, fija el orden de lectura y genera EPUB, HTML y PDF buscable, de modo que una biblioteca puede convertir lotes de escaneos sin intervencion manual y con unas 50 lineas por segundo en CPU.
- Recuperacion de texto en archivos escaneados: al producir PDF con capa de texto, los documentos historicos pasan a ser indexables por buscadores internos y motores tipo Elasticsearch sin depender de OCR generico con baja cobertura del alfabeto persa.
- Edicion digital de poesia clasica: el modelo `book/couplets.onnx` empareja automaticamente los dos hemistiquios de cada copla, algo que un OCR plano no puede inferir, lo que simplifica la reestructuracion de divanes y poemarios.
- Extraccion de datos de formularios y documentos administrativos: las versiones desde la 1.3.0 mejoran fechas, telefonos, porcentajes y separadores de millares, por lo que el lector es adecuado para digitalizar impresos con campos numericos.
- Digitalizacion de tablas en publicaciones tecnicas: `book/tables.onnx` (SLANet+) reconstruye celdas, filas, columnas y celdas combinadas, util para pasar anexos estadisticos de PDF a hojas de calculo.
- Aplicaciones moviles nativas en Apple: los paquetes Core ML FP32 permiten OCR persa fuera de linea en iOS 16+ y macOS 13+, con verificacion declarada de texto identico en 300 de 300 lineas para `v10`.
- Extraccion de texto de capturas y fotos de movil: las mediciones de `v10` en fotos de movil (1,5 % de error) y capturas reescaladas (1,2 %) lo hacen viable para digitalizar apuntes o paginas fotografiadas.
- Pipelines de investigacion sobre corpus persas: los pesos safetensors permiten fine-tuning del lector sobre dominios concretos, y la conservacion de las versiones `v3` a `v10` permite fijar una version concreta para reproducibilidad.

## Benchmarks y rendimiento

Los datos publicados son tasas de error de caracteres sobre conjuntos retenidos, no benchmarks estandar tipo MMLU o HumanEval. Comparativa entre versiones del lector segun la model card:

| Conjunto / condicion | v8 | v9 | v10 |
|---|---|---|---|
| Texto de navegador (fuentes no vistas) | no disponible | 3,1 % | 2,0 % |
| Texto pequeno de pantalla | no disponible | 4,1 % | 2,4 % |
| Fuentes web finas | no disponible | 4,5 % | 2,1 % |
| Capturas reescaladas | no disponible | 2,3 % | 1,2 % |
| Fotos de movil | no disponible | 2,4 % | 1,5 % |
| IDPL-PFOD | no disponible | 3,65 % | 3,39 % |
| Arshasb, OpenITI, libros escaneados | mismo nivel | mismo nivel | mismo nivel |
| Altura de texto 12 px | 12,4 % | 9,0 % | no disponible |
| Lineas diversas (1200 lineas propias) | 7,6 % en 1.3.0 | 2,8 % en 1.4.0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Las verificaciones de paridad Core ML frente a ONNX son: texto identico en 300 de 300 lineas para `v10.mlpackage`, 301 de 301 en los paquetes de ancho fijo, 82 de 82 regiones en 8 paginas para layout, 179 de 179 lineas en emparejamiento de coplas y 90 de 90 lineas para el lector ingles, con diferencia maxima de 1e-7 en el detector de lineas.

## Requisitos de hardware

- Lector de lineas: 5,6 M de parametros; corre en la CPU de un portatil a unas 50 lineas por segundo segun el autor. No se publican cifras de VRAM, pero el tamano hace que quepa en cualquier GPU de consumo.
- Repositorio completo: 0,9 GB, de modo que el conjunto de modelos cabe en memoria de una GPU de gama media sin problemas.
- Detector de layout: entrada fija `[1,3,640,640]`; el detector de lineas admite resoluciones hasta 2048 en lados multiplos de 32.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU NVIDIA moderna o incluso una CPU de portatil es suficiente.
- Cabe en GPU de consumo: si; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (libreria `onnx`), Core ML en Apple (macOS 13+, iOS 16+), CLI `ketab-ocr` y API Python `KetabOCR.from_hub()` y `ketab_ocr.book.convert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: unas 50 lineas por segundo en CPU de portatil para el lector; no se publican latencias del detector ni del pipeline de libro completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ketab OCR (iw4p) | OCR de lineas + layout + tablas en ONNX | 5,6 M (lector) | no aplica | fa, en auxiliar | Apache-2.0 | Hugging Face, PyPI, Core ML |
| PaddleOCR PP-OCRv5 mobile (usado como detector) | Deteccion de lineas y reconocedor ingles | no disponible | no aplica | multiidioma | Apache-2.0 | PaddleOCR / ONNX |
| Docling Heron (RT-DETRv2) | Deteccion de layout | no disponible | no aplica | no aplica | Apache-2.0 | Docling |
| PaddleOCR SLANet+ (RapidAI) | Reconocimiento de estructura de tablas | no disponible | no aplica | no aplica | Apache-2.0 | RapidAI / ONNX |

La comparativa con otros OCR especificos de persa (por ejemplo modelos de Tesseract o soluciones propietarias) no esta disponible en la informacion proporcionada. Cabe senalar que Ketab OCR reutiliza PaddleOCR PP-OCRv5 y SLANet+ como componentes, y que su valor diferencial es el lector persa propio, el detector de layout fine-tuneado y el pipeline de libro a EPUB.

## Limitaciones y advertencias

- Regresion conocida en `v10`: en verso vocalizado con impresion muy apretada a veces une dos palabras donde la separacion impresa es muy estrecha.
- Idiomas: el lector principal solo cubre farsi y el auxiliar solo ingles; no hay soporte declarado para arabe, urdu ni otras lenguas de escritura arabe-persa.
- Precision de conversion: la cuantizacion a FP16 altero el texto en 13 de 200 lineas y rompio el modelo de layout, por lo que solo se distribuye FP32; no hay versiones cuantizadas oficiales (INT8 ni similares).
- Riesgo de confusion en numeros y glifos: la model card advierte que `v4` puede leer un cero dibujado como circulo pequeno como el digito persa 5 (۵); `v10` mejora numeros pero conviene validar en dominios concretos.
- Cambios entre versiones: el comportamiento no es identico entre `v3` y `v10`, de modo que fijar version es imprescindible en produccion para mantener el rendimiento esperado.
- Dependencias de terceros: el detector de lineas, el reconocedor ingles y el modelo de tablas proceden de PaddleOCR y RapidAI; sus limitaciones y condiciones pueden afectar al pipeline completo aunque la licencia declarada sea Apache-2.0.
- No se publican sesgos por subconjunto demografico, composicion del dataset de entrenamiento, ni evaluacion fuera del ambito persa; no hay garantia de exactitud en dominios no representados (manuscritos, periodicos con tipografia deteriorada, etc.).
- Licencia Apache-2.0: permite uso comercial sin royalties, pero exige conservar avisos de copyright y licencia; conviene revisar las licencias de los componentes de terceros incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/iw4p/ketab-ocr
- Repositorio GitHub: https://github.com/iw4p/ketab-ocr
- Paquete PyPI: https://pypi.org/project/ketab-ocr/
- Alfabeto Core ML `v10`: del propio repositorio de Hugging Face (fichero `coreml/v10_alphabet.json`)
- Articulos y demos adicionales: no disponibles en la informacion proporcionada
