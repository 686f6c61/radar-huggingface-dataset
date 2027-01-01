# Annukh/dhivehi-ocr

## Resumen

Annukh/dhivehi-ocr es un modelo de reconocimiento optico de caracteres (OCR) publicado por el usuario Annukh en Hugging Face, orientado al idioma dhivehi (maldivo), escrito con el alfabeto thaana. El modelo se presenta como un ajuste fino (finetune) sobre los checkpoints de deteccion y reconocimiento de la familia PP-OCRv6 de PaddlePaddle, en concreto sobre PP-OCRv6_medium_det_safetensors y PP-OCRv6_medium_rec_safetensors. Su proposito es resolver la deteccion de texto y el reconocimiento de glifos thaana, un sistema de escritura de derecha a izquierda con una alta variabilidad tipografica y de ligaduras que los modelos OCR genericos no cubren bien.

El repo ocupa 0.5 GB y declara los idiomas dhivehi (dv) e ingles (en), lo que sugiere un uso bilingue tipico de documentos administrativos y comerciales de Maldivas, donde el thaana convive con el latin. En el momento de redactar esta ficha el modelo tiene 0 descargas y 1 "like", lleva la marca `region:us` y se distribuye como acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La relevancia practica es acotada pero clara: el OCR de thaana es un nicho poco cubierto por los modelos entrenados masivamente en latin, cirilico y CJK.

No se dispone de informacion sobre el procedimiento de entrenamiento, el conjunto de datos de ajuste, los hiperparametros ni el numero de ejemplos utilizados, ya que la model card disponible no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en PaddlePaddle PP-OCRv6 (modulo de deteccion y modulo de reconocimiento; red neuronal convolucional de deteccion de lineas de texto y reconocedor asociado). No se especifican detalles internos del pipeline |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo OCR basado en imagen; no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | No disponible (checkpoints en formato safetensors nativo de Paddle; no se documentan variantes cuantizadas) |
| Idiomas soportados | Dhivehi (dv) mediante escritura thaana; ingles (en) |
| Licencia | No disponible (el acceso esta restringido en el repo) |
| Formato de pesos | safetensors (PaddlePaddle) |
| Tamano del repositorio | 0.5 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo se distribuye como un ajuste fino sobre los checkpoints `PP-OCRv6_medium_det_safetensors` y `PP-OCRv6_medium_rec_safetensors` de PaddlePaddle, segun los campos `base_model` del repositorio. PP-OCRv6 es la generacion mas reciente documentada de la familia de pipelines OCR de PaddlePaddle, que combina un detector de regiones de texto y un reconocedor que producen transcripciones a partir de imagenes. Al estar etiquetado con `base_model:finetune`, cabe deducir que los cabezales de deteccion y reconocimiento se han adaptado al alfabeto thaana y a los datos especificos de dhivehi, aunque no se detalla el grado de congelacion, el numero de pasos ni el conjunto de datos empleado.

No hay informacion publica en la model card sobre el volumen de datos de entrenamiento, la composicion del dataset, la tecnica de ajuste (por ejemplo, congelacion de backbone, congelacion selectiva o ajuste completo), ni sobre el uso de tecnicas de aumento de datos. Tampoco se documenta si se emplearon datos bilingues dhivehi/ingles, aunque la etiqueta de idiomas sugiere que el modelo puede procesar cabeceras o campos en latin ademas del thaana. Al ser un modelo de la familia PP-OCRv6, es razonable asumir que el backbone hereda el preentrenamiento general de PaddlePaddle, pero conviene tratarlo como una inferencia no verificada.

## Capacidades

- Deteccion de lineas o regiones de texto en imagenes (modulo de deteccion heredado de PP-OCRv6).
- Reconocimiento de caracteres en alfabeto thaana (dhivehi) con direccion de escritura de derecha a izquierda.
- Reconocimiento de texto en ingles y digitos latinos, segun la etiqueta de idiomas del repositorio.
- Flujo de OCR end-to-end: deteccion de regiones y transcripcion de las mismas.
- Captura de variantes tipograficas de thaana (ligaduras, diacriticos), si bien no se documento el alcance exacto de cobertura.
- Compatibilidad con el ecosistema PaddleOCR/PaddlePaddle, siempre que se adapte el diccionario de caracteres al thaana.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision generativa ni modo de pensamiento; es exclusivamente un modelo de OCR discriminativo.
- No se declara pipeline estandar en la metadata (`Pipeline: no disponible`), por lo que la integracion requiere construir el flujo de inferencia a mano a partir de los pesos.

## Casos de uso

- Digitalizacion de documentos administrativos maldivos: extraccion de texto thaana de formularios escaneados, actas o registros publicos. La especializacion en dv evita el uso de OCR generico, que falla con glifos thaana y con la direccion de escritura de derecha a izquierda.
- Digitalizacion de prensa y boletines en dhivehi: conversion de paginas de periodicos o boletines a texto plano para archivado o busqueda. El tamano de repo (0.5 GB) permite desplegarlo en servidores modestos para procesos en lote.
- Extraccion de campos en documentos bilingues (dhivehi + ingles) de comercio o aduanas: el modelo puede reconocer etiquetas en latin y contenido en thaana en la misma imagen, algo comun en facturas y documentos de Maldivas.
- Reconocimiento de documentos historicos o colecciones de archivo: OCR sobre escaneos con tipografia tradicional thaana, util para digitalizacion patrimonial siempre que el ajuste fino haya cubierto la variabilidad tipografica.
- Procesado de formularios y cedulas para sector financiero o de seguros en Maldivas: lectura automatica de campos manuscritos o impresos, con revision humana en los campos de mayor riesgo.
- Pipeline de accesibilidad: transcripcion automática de imagenes con texto thaana para lectura por voz, dado que el reconocimiento habilita la generacion de salida en texto.
- Preprocesado para sistemas de traduccion o busqueda: el OCR genera el texto que despues alimenta un indice de busqueda o un traductor, un caso tipico donde el ajuste especifico de alfabeto reduce el error de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se reportan metricas de precision de reconocimiento (CER/WER), recall de deteccion ni comparaciones cuantitativas con otros modelos OCR. El repositorio no incluye resultados del conjunto de evaluacion ni informacion sobre latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Por el tamano del repositorio (0.5 GB) y la naturaleza de la familia PP-OCRv6, es esperable que la inferencia quepa en GPUs de consumo con pocos GB de VRAM, pero esto es una aproximacion no verificada.
- GPU recomendadas: no documentadas. La familia PP-OCR permite inferencia en CPU y en GPU de gama media; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si, con reservas, dado el peso total de los checkpoints (0.5 GB), pero no confirmado.
- Opciones de despliegue: PaddlePaddle/PaddleOCR (entorno natural dado el origen del checkpoint); otras alternativas como ONNX Runtime requeririan conversion no documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Annukh/dhivehi-ocr | OCR PP-OCRv6 ajustado a thaana | dv, en | No disponible (repo 0.5 GB) | No disponible | Restringido (gated) |
| PaddlePaddle PP-OCRv6_medium_det/rec | OCR generalista de PaddlePaddle | Multi-idioma (no especificado thaana) | No disponible en la informacion | No disponible | Publico en Hugging Face |
| Tesseract OCR (v5) | OCR con modelos de idioma | Incluye thaana (tessdata_best) | No disponible | Apache 2.0 (software) | Publico |
| EasyOCR | OCR con reconocedores por script | Multi-script, sin thaana especifico | No disponible | Apache 2.0 (software) | Publico |

No se dispone de datos de benchmark para comparar el rendimiento real de Annukh/dhivehi-ocr con PP-OCRv6 generalista ni con Tesseract sobre textos thaana. La tabla compara cobertura idiomatica, licencia y disponibilidad; cualquier afirmacion sobre calidad relativa seria especulativa.

## Limitaciones y advertencias

- Licencia no disponible: al no figurar la licencia en el repositorio, no se puede asumir uso comercial sin consultar al autor; ademas, el acceso es restringido (gated), lo que impone aceptar condiciones adicionales.
- Repositorio recien creado (2026-12-30) y con 0 descargas: no hay evidencia de uso en produccion ni de validacion independiente.
- Sin benchmarks: no se conoce el CER/WER real sobre thaana, ni la tasa de falsos positivos del detector en documentos complejos.
- Sin model card detallada: se desconoce la tecnica de ajuste, el conjunto de datos y la cobertura tipografica de thaana; el modelo puede degradarse con tipografias no vistas.
- Idioma limitado: declarado solo para dv y en; no se asegura rendimiento en otros alfabetos o en texto mixto complejo.
- Sesgos: posibles sesgos derivados de las fuentes de entrenamiento (tipo de documentos, regiones y estilos tipograficos), no documentados.
- Riesgo de alucinacion: como todo OCR, propenso a errores en imagenes de baja resolucion, ruido, iluminacion deficiente o diacriticos similes en thaana, lo que puede alterar el significado del texto.
- Integracion: al no existir pipeline estandar ni diccionario de caracteres documentado, requiere esfuerzo adicional de configuracion y alineacion con el vocabulario thaana.
- Direccion de escritura: el procesamiento de thaana RTL puede requerir postprocesado si el pipeline PaddleOCR asume idiomas LTR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Annukh/dhivehi-ocr
- Modelo base (deteccion): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_safetensors
- Modelo base (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
