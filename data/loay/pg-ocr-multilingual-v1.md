# loay/pg-ocr-multilingual-v1

## Resumen

PG-OCR Multilingual v1 es un modelo de reconocimiento óptico de caracteres (OCR) desarrollado por el usuario loay bajo el paraguas del proyecto Pretty Good OCR (PG-OCR). Resuelve un problema concreto: transcribir texto impreso y de archivo en 17 sistemas de escritura (árabe, persa, urdu, latino, cirílico, devanagari, hebreo, griego, tailandés, bengalí, jemer, tamil, telugu, kannada, malayo, birmano y amárico) sin necesidad de indicar el idioma al modelo.

Su rasgo diferencial es que se ejecuta íntegramente en CPU mediante ONNX Runtime, sin PyTorch ni GPU, con un peso de 51,47 MB en cuantización INT8. El modelo combina un reconocedor CTC de aproximadamente 47 millones de parámetros con un vocabulario de 1957 clases y un runtime compartido (`pg-ocr-shared-v1`) que aporta detección de líneas, segmentación de layout, orden de lectura, extracción de tablas HTML y fórmulas LaTeX.

Es relevante ahora porque cubre el nicho de digitalización documental y archivística en entornos sin acelerador gráfico, con latencia de unos 7 ms por página para las etiquetas de calidad de página y la capacidad de derivar páginas manuscritas o complejas a un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR con decodificacion CTC; runtime auxiliar de layout compartido (`pg-ocr-shared-v1`) |
| Parametros totales | ~47 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR por imagen; anchura dinamica hasta 2048 px, H=80) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 51,47 MB) y FP16 (`model_fp16.onnx`, 89,81 MB) |
| Idiomas soportados | 17 sistemas de escritura: ar, fa, ur, en, fr, de, es, nl, tr, vi, ru, uk, bg, hi, mr, sa, he, el, th, bn, km, ta, te, kn, ml, my, am |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`) con `vocab.json`, `config.json` y `script_postproc.py` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto por imagen con decodificación CTC y 1957 clases de salida, diseñado para inferencia pura en ONNX Runtime. La anchura de entrada es dinámica hasta 2048 píxeles con altura fija de 80 píxeles, lo que permite alimentar líneas de texto de longitud variable sin recortes. El repo ocupa 0,1 GB e incluye dos precisiones (INT8 y FP16), el vocabulario de caracteres, la configuración de decodificación y un script de posprocesado.

Junto al reconocedor se distribuye `loay/pg-ocr-shared-v1` (v2.0.0), el componente compartido que resuelve detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX. El sistema expone además un enrutador CPU-a-VLM mediante las etiquetas de página `no_text`, `is_handwritten` y `hard_page_recommend_vlm`, calculadas en torno a 7 ms por página. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso y de archivo en 17 sistemas de escritura sin indicación previa de idioma, incluidas líneas bilingües de escritura mixta.
- Salida estructurada de página completa mediante el runtime compartido: detección de líneas, segmentación de layout, orden de lectura, tablas en HTML y fórmulas en LaTeX.
- Etiquetas de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para enrutar páginas en blanco o manuscritas hacia un VLM.
- Posprocesado de homóglifos entre escrituras (latina, cirílica, griega y árabe) mediante `script_postproc.py`.
- Inferencia pura en CPU con ONNX Runtime, sin dependencias de PyTorch ni CUDA.
- No dispone de generación de texto libre ni razonamiento multi-turno: es un modelo image-to-text especializado en reconocimiento.

## Casos de uso

- Digitalización de fondos archivísticos y libros históricos: con un CER medio del 1,62 % en las 2165 páginas del conjunto BHL y un 98,1 % de recuerdo de tokens, el modelo es adecuado para transcribir corpus completos en equipos sin GPU.
- Procesamiento de documentos árabes: alcanza un CER mediano del 2,99 % en el conjunto Eval50, lo que permite transcribir formularios y documentos administrativos en árabe, persa o urdu.
- Extracción de tablas en informes y facturas: el runtime compartido devuelve tablas en HTML con un TEDS del 73,9 % en el conjunto latino, suficiente para pipelines de extracción estructurada en servidores de bajo coste.
- Enrutado previo en pipelines híbridos OCR/VLM: las etiquetas de página calculadas en ~7 ms permiten descartar láminas en blanco y derivar únicamente páginas manuscritas o complejas a un modelo de visión-lenguaje.
- OCR embebido en entornos de escritorio o servidores sin acelerador: el archivo INT8 de 51,47 MB cabe en cualquier máquina y se ejecuta con `onnxruntime`, lo que facilita el despliegue local de digitalización documental.
- Procesamiento de documentos multilingües en Europa y Asia: la cobertura de latino, cirílico, griego, devanagari, hebreo, tailandés y escrituras del sudeste asiático reduce la necesidad de seleccionar un modelo distinto por idioma.

## Benchmarks y rendimiento

Los resultados proceden del model-index y de la model card del autor, y no están verificados de forma independiente.

| Benchmark | Conjunto | Metrica | Valor |
|---|---|---|---|
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | Baseer CER | 0,157 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | Plain Exact-Letter CER | 0,134 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | Plain Median CER | 0,051 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | chrF | 86,93 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | TEDS (tablas) | 43,21 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | MARS | 65,07 |
| OCR de documentos arabes | Misraj/Misraj-DocOCR (400 p) | Token-Multiset F1 | 87,97 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Reading CER (todas las paginas) | 0,0313 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Content CER | 0,0296 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Median Page CER | 0,0162 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Diplomatic CER | 0,066 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Token Recall | 0,9813 |
| OCR de libros historicos | finebooks/bhl-impact-gt (2165 p) | Over-Extraction | 0,0207 |

La model card incluye además una comparación en 179 páginas latinas frente a Indra OCR 1.3.1 (licencia OpenRAIL-M): PG-OCR obtiene un CER mediano del 9,92 % frente al 6,51 % de Indra, pero mejor TEDS (73,9 % frente a 71,3 %) con el mismo WER del 24,1 %. La comparación con Myna OCR 1.1.1 aparece truncada en la información disponible.

## Requisitos de hardware

- Inferencia pura en CPU: no requiere GPU ni CUDA; el requisito funcional es `onnxruntime`.
- Huella en disco y memoria: 51,47 MB en INT8 y 89,81 MB en FP16 para los pesos; el repo completo ocupa 0,1 GB.
- Cabe en cualquier PC de consumo, portátil o incluso entornos embebidos con CPU moderna, al tratarse de un modelo de ~47 M de parámetros.
- Opciones de despliegue: ONNX Runtime en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR ONNX.
- Latencia conocida: ~7 ms por página para el cálculo de `page_flags`; el resto de latencias y el throughput no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Multilingual v1 | ~47 M | Anchura dinamica hasta 2048 px | CER mediano 9,92 % y TEDS 73,9 % en 179 p latinas; 1,62 % CER mediano en BHL | Apache-2.0 | ONNX en Hugging Face |
| Indra OCR 1.3.1 (datalab-to) | No disponible | No disponible | CER mediano 6,51 %, TEDS 71,3 %, WER 24,1 % en el mismo conjunto latino | OpenRAIL-M | CPU, Hugging Face |
| Myna OCR 1.1.1 (greasebird) | No disponible | No disponible | Datos de comparativa truncados en la informacion disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados en el model-index no están verificados (`verified: false`) y proceden del propio autor.
- En páginas latinas el CER mediano (9,92 %) es peor que el de Indra OCR 1.3.1 (6,51 %), aunque el TEDS es algo superior.
- El modelo no genera texto libre ni mantiene conversaciones: es exclusivamente un reconocedor OCR.
- Las páginas manuscritas o de complexidad alta no son su dominio; la propia model card recomienda enrutarlas a un VLM mediante `hard_page_recommend_vlm`.
- El modelo requiere el runtime compartido `pg-ocr-shared-v1` para layout, tablas y fórmulas; sin él solo ofrece reconocimiento de línea.
- No se han publicado datos sobre sesgos por idioma ni sobre composición del corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del runtime compartido y de los conjuntos de evaluación empleados.
- La model card aparece truncada en la información disponible, por lo que pueden faltar comparativas y métricas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Coleccion PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Conjunto de evaluacion arabiga: https://huggingface.co/datasets/Misraj/Misraj-DocOCR
- Conjunto de evaluacion BHL: https://huggingface.co/datasets/loay/bhl-impact-gt-pg-ocr-v2
- Modelo comparable Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Modelo comparable Myna OCR: https://huggingface.co/greasebird/myna-ocr
