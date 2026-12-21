# alpha7x-ml/PP-LCNet_x1_0_doc_ori

## Resumen

PP-LCNet_x1_0_doc_ori es un clasificador de orientacion de documentos basado en la arquitectura PP-LCNet (x1_0), publicado originalmente por el equipo de PaddlePaddle dentro de PaddleOCR y replicado sin modificaciones por el usuario alpha7x-ml en Hugging Face. El modelo recibe una imagen de documento y predice su orientacion en cuatro clases discretas: 0°, 90°, 180° y 270°.

Su proposito es servir como modulo de preprocesado en pipelines OCR: antes de aplicar deteccion y reconocimiento de texto, el clasificador corrige la rotacion de la imagen para que las lineas de texto queden horizontales. Esto mejora de forma directa la precision de los motores OCR en documentos escaneados o fotografiados con orientaciones arbitrarias.

Es relevante porque los modelos de la familia PP-LCNet estan disenados para ser extremadamente ligeros y rapidos en CPU, lo que permite integrar la correccion de orientacion en pipelines de procesamiento masivo de documentos sin necesidad de GPU. El repositorio contiene unicamente los ficheros de inferencia de PaddlePaddle en el revision `6c44ddd0c7d4b4bfc3a13c8f595ca1745b933cd5`, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-LCNet (x1_0), red convolucional ligera para clasificacion de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagen, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de inferencia PaddlePaddle (PaddleOCR) |
| Entrada | Imagen de documento |
| Salida | 4 clases de orientacion (0°, 90°, 180°, 270°) |
| Libreria | paddleocr |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

PP-LCNet es una familia de redes neuronales convolucionales ligeras desarrolladas por el equipo de PaddlePaddle, optimizadas para clasificacion de imagenes con un coste computacional bajo. La variante x1_0 corresponde a la configuracion de ancho base de la familia. La arquitectura emplea bloques convolucionales con separables depthwise y mecanismos de atencion ligera (como SE) para maximizar la precision con pocos parametros.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni si se aplico alguna fase de ajuste fino o destilacion. La model card indica unicamente que el modelo predice la orientacion de documentos en cuatro clases y remite a la documentacion de PaddleOCR para su uso. El repositorio es una replica sin modificaciones de los ficheros de inferencia oficiales de PaddlePaddle.

## Capacidades

- Clasificacion de orientacion de imagenes de documentos en cuatro clases: 0°, 90°, 180° y 270°.
- Preprocesado para pipelines OCR: permite rotar la imagen al angulo correcto antes del reconocimiento de texto.
- Inferencia ligera apta para CPU, pensada para procesamiento de documentos a gran escala.
- Integracion nativa con la libreria PaddleOCR.
- No soporta generacion de texto, razonamiento, codigo ni tool calling: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues en el sentido de modelos de lenguaje.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: el modelo clasifica la orientacion de cada pagina y permite rotarla automaticamente antes de pasarla al motor OCR, reduciendo errores de reconocimiento en lotes de miles de documentos.
- Pipeline OCR en produccion con PaddleOCR: se integra como primer modulo del pipeline oficial de PaddleOCR para normalizar la orientacion de imagenes capturadas con movil o escaner.
- Procesamiento de formularios y facturas: en flujos de extraccion de datos estructurados, la correccion de orientacion evita fallos en la deteccion de campos y tablas.
- Archivado de documentos historicos: permite normalizar orientaciones heterogeneas en fondos documentales digitalizados sin intervencion manual.
- Aplicaciones moviles de escaneo: al ejecutarse en CPU con bajo coste, puede embeberse en apps de captura documental para orientar la imagen en el dispositivo antes de enviarla al servidor.
- Preprocesado en servidores sin GPU: al ser un modelo ligero, puede desplegarse en entornos de CPU para normalizar imagenes antes de etapas posteriores mas costosas.
- Control de calidad en pipelines de impresion o digitalizacion: detecta paginas mal orientadas en un flujo de escaneo y las marca para revision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo convolucional ligero de la familia PP-LCNet, es apto para ejecucion en CPU sin GPU.
- GPU recomendadas: no disponible; no requiere GPU dedicada.
- Cabe en cualquier GPU consumer y en CPU; el modelo esta disenado para entornos de bajos recursos.
- Opciones de despliegue: PaddleOCR (libreria oficial), PaddlePaddle Inference; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| PP-LCNet_x1_0_doc_ori (este) | Clasificacion de orientacion documental | 4 (0°, 90°, 180°, 270°) | Apache 2.0 | Hugging Face (replica de PaddlePaddle) |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori | Clasificacion de orientacion documental | 4 | Apache 2.0 | Hugging Face (original) |
| Otros clasificadores de orientacion en PaddleOCR | Clasificacion de orientacion documental | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue cuatro orientaciones discretas (0°, 90°, 180°, 270°); no corrige inclinaciones arbitrarias ni perspectivas.
- No se dispone de informacion sobre sesgos, dominios de entrenamiento ni comportamiento ante documentos en idiomas o alfabetos no vistos.
- Riesgo de clasificacion erronea en imagenes con poco texto, baja resolucion o fondos complejos; no hay datos publicados de tasa de error.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar el fichero LICENSE del repositorio.
- El repositorio es una replica no oficial de los ficheros de inferencia de PaddlePaddle; para uso en produccion se recomienda verificar la integridad frente al repositorio original.
- No es un modelo de lenguaje: no debe evaluarse con criterios de contexto, razonamiento o generacion de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alpha7x-ml/PP-LCNet_x1_0_doc_ori
- Repositorio original de PaddlePaddle: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori/tree/6c44ddd0c7d4b4bfc3a13c8f595ca1745b933cd5
- Documentacion de PaddleOCR sobre clasificacion de orientacion de documentos: https://www.paddleocr.ai/latest/en/version3.x/module_usage/doc_img_orientation_classification.html
