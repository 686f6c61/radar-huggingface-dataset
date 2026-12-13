# baker76/pdftool-models

## Resumen

`baker76/pdftool-models` es un repositorio de modelos en formato ONNX pensado para ser consumido por `doctool`, una herramienta de linea de comandos escrita en C++ que convierte PDF a Markdown, traduce documentos en su sitio, identifica tipografias en imagenes, detecta campos de formulario y extrae palabras de paginas escaneadas. No es un modelo unico ni un entrenamiento propio: es una coleccion de siete carpetas autocontenidas, cada una con la conversion a ONNX (o copia sin modificar) de pesos de terceros, manteniendo la licencia del autor original.

El componente principal es la exportacion de DeepSeek-OCR-2, un modelo vision-lenguaje para OCR de documentos completo, disponible en tres precisiones: int4 (2,9 GB), fp16 (6,6 GB) y fp32 (13 GB). El resto de carpetas son modelos auxiliares mas pequenos: traduccion espanol-ingles de Helsinki-NLP (OPUS-MT), deteccion de campos de formulario con FFDetr, clasificacion de tipografias con EfficientNet-B3 y deteccion/reconocimiento de texto con PP-OCRv4 de PaddleOCR.

La relevancia practica esta en que todo el pipeline corre sobre ONNX Runtime sin dependencia de Python, lo que facilita el despliegue en entornos C++ y en produccion ligera. El autor documenta verificaciones de fidelidad: la exportacion fp32 reproduce token a token la salida de PyTorch en una pagina de prueba, y la fp16 produce el mismo texto con dos coordenadas de caja delimitadora distintas en una unidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: vision-lenguaje (DeepSeek-OCR-2 con encoder Qwen2 y decoder de 12 capas), transformer seq2seq (OPUS-MT), detector RF-DETR (FFDetr), EfficientNet-B3 (clasificador de fuentes), DBNet + CTC (PP-OCRv4) |
| Parametros totales | No disponible (no se declaran recuentos por carpeta) |
| Parametros activos | No disponible (el enrutamiento MoE del decoder se evalua de forma densa con mascara top-6) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (decoder) + int8 (vision encoder) via `MatMulNBits`; fp16; fp32 |
| Idiomas soportados | No disponible de forma explicita; OPUS-MT cubre espanol-ingles; PP-OCRv4 reconoce ingles, chino y alfabetos latinos |
| Licencia | Apache-2.0 (mayoria); MIT para `font-classify/` |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), mas `tokenizer.json`, `config.json`, `source.spm`, `target.spm`, `vocab.json`, YAML de configuracion |

## Arquitectura y entrenamiento

El autor no entrena ni afina ningun modelo: cada carpeta es una conversion de formato o una copia intacta de pesos publicados. La pieza central, DeepSeek-OCR-2, se descompone en grafos ONNX separados: dos etapas SAM (`vision_sam_1024.onnx` para la vista de pagina completa y `vision_sam_768.onnx` para los mosaicos), un `vision_encoder.onnx` basado en Qwen2 con proyector, y un `decoder.onnx` que agrupa embeddings de token, fusion de caracteristicas de imagen, un decoder de 12 capas con cache clave/valor y la cabeza de salida. El enrutamiento mixture-of-experts se evalua de forma densa (todos los expertos con mascara top-6), lo que el autor afirma equivalente al enrutamiento disperso original.

La cuantizacion int4 aplica `MatMulNBits` de ONNX Runtime a los pesos del decoder y deja el vision encoder en 8 bits, manteniendo los dos grafos SAM sin tocar. Los modelos auxiliares son conversiones directas: OPUS-MT con encoder y decoder sin cache (el decoder se reejecuta en cada paso) y logits que coinciden con PyTorch dentro de 1e-5; FFDetr exportado con RF-DETR 1.12 a su resolucion de entrenamiento de 1024 x 1024; el clasificador de fuentes es copia literal de `storia/font-classify-onnx` en la revision `86a4e77`; y PP-OCRv4 son copias sin modificar de las conversiones ONNX de RapidOCR de los modelos mobile de PaddleOCR. Los scripts de exportacion estan en el repositorio de `doctool`, bajo `tools/export/`.

## Capacidades

- Conversion de PDF a Markdown mediante OCR de documentos completo con DeepSeek-OCR-2, incluyendo deteccion de regiones (cajas delimitadoras) y estructura de pagina.
- Traduccion espanol-ingles con OPUS-MT, aplicable a PDFs en su sitio conservando el formato.
- Deteccion de campos de formulario PDF: cajas de texto, botones de eleccion y firmas (FFDetr devuelve 300 cajas con logits de clase; solo las tres primeras son clases entrenadas).
- Identificacion de tipografias en imagenes: clasificador sobre unas 3.470 Google Fonts con mapeo a familia y variante.
- Deteccion y reconocimiento de texto en paginas escaneadas mediante PP-OCRv4 (DBNet + clasificador de orientacion + CTC), con extraccion de cajas por palabra a partir de los timesteps del reconocedor.
- Ejecucion sobre ONNX Runtime en CPU o GPU, sin Python, integrable en herramientas C++.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalizacion de archivos PDF a Markdown en pipelines documentales: usar `deepseek-ocr2-int4` sobre CPU o GPU para convertir lotes de PDFs a texto estructurado, con la ventaja de que el grafo ONNX se integra directamente en una herramienta C++ sin capa Python.
- Traduccion automatica de documentacion espanola al ingles: OPUS-MT actua sobre el PDF en su sitio, util para editoriales o departamentos que reciben material en castellano y necesitan version inglesa manteniendo el diseno.
- Rellenado de formularios PDF: FFDetr detecta cajas de texto, botones y firmas en formularios planos (verificado sobre el IRS W-9, con los mismos 25 campos que PyTorch) para generar versiones rellenables.
- Catalogacion tipografica de material grafico: el clasificador de fuentes permite identificar la tipografia de un cartel o captura y mapearla a la familia de Google Fonts correspondiente, util en diseno y archivistica.
- Extraccion de palabras de libros escaneados: PP-OCRv4 con salida JSON de palabras y sus cajas, apropiado para indexacion de texto en buscadores o para construir corpus.
- Despliegue en entornos con restricciones de dependencias: al no requerir Python ni PyTorch, el conjunto encaja en servicios C++ contenerizados o en herramientas de escritorio que ya usan ONNX Runtime.
- Procesamiento en GPU de consumo: la variante int4 (2,9 GB) y la fp16 (6,6 GB) permiten ejecutar OCR de documentos en tarjetas de gama alta consumer, segun los datos de rendimiento que reporta el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de fidelidad y velocidad de inferencia:

| Medicion | Resultado |
|---|---|
| Fidelidad fp32 vs PyTorch | Salida token a token identica en una pagina de prueba |
| Fidelidad fp16 vs PyTorch | Mismo texto, dos coordenadas de caja difieren en 1 unidad |
| Fidelidad int4 vs fp16 | Mismo texto en cuatro paginas, con algunas diferencias de formato |
| Velocidad fp16 en RTX 4090 | ~80 tokens/s |
| Velocidad int4 en RTX 4090 | ~50 tokens/s |
| OPUS-MT vs PyTorch | Logits con diferencia maxima de 1e-5 |
| FFDetr vs PyTorch (IRS W-9, pagina 1) | Mismos 25 campos detectados |

## Requisitos de hardware

- VRAM estimada: int4 requiere aproximadamente 2,9 GB de pesos; fp16 unos 6,6 GB; fp32 unos 13 GB. Hay que sumar memoria de activaciones y cache clave/valor, no cuantificada en la informacion disponible.
- GPU recomendadas: el autor cita explicitamente la RTX 4090 para las mediciones de velocidad. No se documentan resultados en A100 ni H100.
- Cabe en GPU consumer: si, al menos las variantes int4 y fp16; la fp32 (13 GB) tambien cabe en tarjetas de 16 GB o mas.
- Despliegue: ONNX Runtime exclusivamente; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La integracion natural es la CLI `doctool` o un binario C++ propio.
- Throughput: ~80 tokens/s en fp16 y ~50 tokens/s en int4 sobre RTX 4090. No se aportan latencias por pagina ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `baker76/pdftool-models` (DeepSeek-OCR-2 ONNX) | No disponible | No disponible | ONNX | Apache-2.0 | Exportacion lista para ONNX Runtime, sin Python; int4/fp16/fp32 |
| DeepSeek-OCR-2 original | No disponible en la informacion | No disponible | PyTorch | Apache-2.0 | Pesos de referencia; requiere stack Python |
| PaddleOCR PP-OCRv4 | No disponible | No aplica (OCR clasico) | ONNX/Paddle | Apache-2.0 | Solo deteccion y reconocimiento de texto, sin comprension de estructura |
| Helsinki-NLP/opus-mt-es-en | No disponible | No disponible | PyTorch/safetensors | Apache-2.0 | Traduccion es-en; aqui incluido como ONNX |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo entre estas opciones.

## Limitaciones y advertencias

- El repositorio no contiene modelos entrenados por el autor: cualquier sesgo o fallo proviene de los pesos originales de DeepSeek-OCR-2, OPUS-MT, FFDetr, el clasificador de fuentes y PP-OCRv4. No se documentan sesgos especificos.
- Riesgo de alucinacion inherente al decoder de DeepSeek-OCR-2 al generar Markdown; el autor no cuantifica tasas de error.
- La cuantizacion int4 introduce diferencias de formato frente a fp16 y reduce la velocidad en GPU (50 frente a 80 tokens/s), por lo que no es la opcion optima si se busca maxima fidelidad o velocidad en GPU.
- El decoder de OPUS-MT no usa cache y se reejecuta en cada paso, lo que penaliza la latencia en secuencias largas.
- FFDetr solo tiene entrenadas tres clases (caja de texto, boton de eleccion, firma); el resto de logits no son utilizables.
- El reconocedor PP-OCRv4 incluido por defecto es el ingles; el modelo chino esta disponible pero debe seleccionarse explicitamente.
- Las carpetas deben descargarse completas y conservar los nombres de fichero: un `.onnx` carga sus pesos del `.onnx.data` adyacente, por lo que descargas parciales rompen la carga.
- Licencias mixtas: la mayoria Apache-2.0, pero `font-classify/` es MIT; hay que respetar la licencia de cada subcarpeta en uso comercial.
- No se documentan idiomas soportados de forma global ni longitud de contexto, lo que limita la planificacion de cargas en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baker76/pdftool-models
- DeepSeek-OCR-2: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Helsinki-NLP/opus-mt-es-en: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- FFDetr: https://huggingface.co/jbarrow/FFDetr
- Dataset CommonForms: https://huggingface.co/datasets/jbarrow/CommonForms
- storia/font-classify-onnx: https://huggingface.co/storia/font-classify-onnx
- Repositorio de entrenamiento del clasificador de fuentes: https://github.com/Storia-AI/font-classify
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- RapidOCR en ModelScope: https://www.modelscope.cn/models/RapidAI/RapidOCR
