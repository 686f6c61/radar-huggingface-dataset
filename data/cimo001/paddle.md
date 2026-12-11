# cimo001/paddle

## Resumen

cimo001/paddle es un paquete de modelos ONNX derivados de la familia PaddlePaddle, orientado a la construccion de pipelines de OCR y analisis de documentos. No se trata de un modelo unico, sino de una coleccion de ocho redes especializadas que cubren las etapas tipicas de un sistema de document AI: deteccion de layout, reconocimiento de formulas, orientacion de pagina, clasificacion de tablas, deteccion y reconocimiento de texto y deteccion de celdas de tabla.

El repositorio lo publica el usuario cimo001 y empaqueta pesos oficiales de PaddleOCR/PaddleX exportados a ONNX con formas fijas, de modo que puedan ejecutarse con onnxruntime sin depender del framework PaddlePaddle en produccion. Esto lo hace relevante para equipos que necesitan desplegar OCR multilingue en entornos donde Paddle no esta disponible o donde se prefiere un runtime ONNX unificado.

El paquete incluye, para cada modelo, un script de construccion de sesion ONNX y un ejemplo completo de preprocesado, inferencia y postprocesado, lo que reduce el trabajo de integracion. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de CNNs y transformers especializados (PP-LCNet, PP-OCRv6, RT-DETR-L, PP-FormulaNet_plus-L, PP-DocLayout_plus-L) exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el decoder de formulas genera hasta 1024 tokens |
| Tipos de cuantizacion | no disponible (los pesos incluidos son FP32) |
| Idiomas soportados | multilingue (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` de estructura mas `.onnx_data` de pesos) |

## Arquitectura y entrenamiento

El paquete agrupa modelos con arquitecturas distintas segun la tarea. PP-DocLayout_plus-L realiza deteccion de layout sobre imagenes redimensionadas a 800x800 y devuelve cajas con 20 clases (header, doc_title, text, paragraph_title, image, table, chart, formula, entre otras); no aplica NMS internamente, por lo que el filtrado por score y la gestion de solapamientos queda del lado del usuario. PP-FormulaNet_plus-L es un modelo encoder-decoder para reconocimiento de formulas en LaTeX: el encoder procesa un recorte de 768x768 y produce una memoria de forma [1, 144, 512], mientras que el decoder genera un token por llamada con decodificacion voraz y un buffer de estados de forma [8, 1024, 512].

El resto de componentes son clasificadores y detectores ligeros: PP-LCNet_x1_0_doc_ori y PP-LCNet_x1_0_table_cls son clasificadores PP-LCNet sobre recortes de 224x224 con normalizacion ImageNet; PP-OCRv6_medium_det y PP-OCRv6_medium_rec cubren deteccion de lineas de texto y reconocimiento; y los dos RT-DETR-L detectan celdas de tabla para tablas con y sin lineas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion practica del repositorio es la exportacion a ONNX con formas fijas, que permite un coste de inferencia constante por llamada en el decoder de formulas.

## Capacidades

- Deteccion de layout de pagina completa con 20 clases de region y coordenadas devueltas en el espacio de la imagen original.
- Reconocimiento de formulas matematicas y salida en LaTeX sin delimitadores (el usuario debe anadir `$ ... $` o `$$ ... $$`).
- Deteccion de orientacion de pagina en cuatro angulos (0, 90, 180 y 270 grados en sentido horario) con salida softmax.
- Clasificacion de tablas en con o sin lineas (wired / wireless).
- Deteccion de lineas de texto y reconocimiento de texto mediante PP-OCRv6.
- Deteccion de celdas de tabla con RT-DETR-L para tablas con y sin lineas.
- Soporte multilingue declarado en la model card.
- Ejecucion sobre onnxruntime, con soporte de GPU mediante onnxruntime-gpu.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de facturas y albaranes: combinar PP-DocLayout_plus-L para localizar cabeceras, tablas y bloques de texto, y PP-OCRv6 para extraer el contenido textual de cada region, con las coordenadas ya normalizadas al espacio de la imagen original.
- Conversion de documentos cientificos a Markdown o LaTeX: usar el detector de layout para aislar las regiones de formula y PP-FormulaNet_plus-L para transcribirlas, anadiendo los delimitadores matematicos en la capa de postprocesado.
- Extraccion estructurada de tablas: encadenar la clasificacion wired/wireless de PP-LCNet_x1_0_table_cls con el detector RT-DETR-L correspondiente para obtener la rejilla de celdas y volcar los datos a CSV o bases de datos.
- Preprocesado de escaneos torcidos: aplicar PP-LCNet_x1_0_doc_ori antes del OCR para enderezar paginas rotadas, verificando el angulo con la puntuacion de reconocimiento en paginas con mucho espacio en blanco o texto vertical.
- Despliegue en entornos sin PaddlePaddle: al estar exportados a ONNX, los modelos pueden integrarse en servicios basados en onnxruntime, incluidos contenedores ligeros o entornos donde el framework original no esta permitido.
- Procesamiento por lotes en GPU: con onnxruntime-gpu y formas fijas, el pipeline completo puede ejecutarse en lotes sobre grandes volumenes de documentos escaneados.
- Enriquecimiento de buscadores documentales: generar texto plano y estructura de layout para indexar documentos con metadatos de region y tipo de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 2,5 GB en FP32; la VRAM necesaria depende de cuantos modelos del pipeline se carguen simultaneamente.
- PP-DocLayout_plus-L opera sobre entradas de 800x800; PP-FormulaNet_plus-L sobre 768x768 con un decoder de vocabulario de 50000 tokens; los clasificadores PP-LCNet sobre 224x224.
- Los clasificadores PP-LCNet y PP-OCRv6 son ligeros y previsiblemente caben en GPU de consumo como RTX 3060 o superiores; los detectores RT-DETR-L y PP-DocLayout_plus-L requieren mas memoria, aunque no se dispone de cifras exactas.
- GPU recomendadas: no disponible de forma explicita; por el tamano de los modelos, A100, H100 o RTX 4090 son opciones razonables para pipelines completos, sin datos de rendimiento publicados.
- Opciones de despliegue: onnxruntime (CPU) y onnxruntime-gpu (GPU); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| cimo001/paddle | Coleccion ONNX de OCR y document AI | Pipeline modular con layout, OCR, formulas y tablas | Apache 2.0 | Hugging Face |
| PaddleOCR (original) | Coleccion PaddlePaddle | Mismas capacidades, requiere framework Paddle | Apache 2.0 | GitHub y Hugging Face |
| Tesseract OCR | Motor OCR clasico | Reconocimiento de texto sin layout ni formulas | Apache 2.0 | Repositorios publicos |
| DocTR | OCR deep learning | Deteccion y reconocimiento de texto | Apache 2.0 | GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye benchmarks ni metricas de calidad; la evaluacion debe hacerse sobre el dominio concreto de uso.
- PP-DocLayout_plus-L no aplica NMS: las cajas se solapan por diseno y el filtrado por score y la gestion de contencion son responsabilidad del integrador.
- PP-FormulaNet_plus-L solo acepta un recorte de formula, no una pagina completa; es necesario usar previamente las cajas de clase formula del detector de layout.
- La deteccion de orientacion solo observa el centro de la pagina; en paginas mayoritariamente en blanco o con texto vertical el angulo puede ser incorrecto y conviene verificarlo.
- El decoder de formulas usa decodificacion voraz y un limite de 1024 tokens; formulas muy largas pueden truncarse.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser modelos de reconocimiento la salida puede contener errores de transcripcion en imagenes de baja calidad.
- El soporte multilingue se declara de forma generica; no se detalla la lista concreta de idiomas cubiertos por PP-OCRv6.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de PaddlePaddle de los que derivan.
- El repositorio tiene cero descargas y un solo like en el momento de la consulta, por lo que su madurez y mantenimiento no estan contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/cimo001/paddle
- Imagen de prueba de pagina completa: https://github.com/cimo/One_workspace/blob/main/file/test/invoice/jp_1.jpg
- Imagen de prueba de linea de texto: https://github.com/cimo/One_workspace/blob/main/file/test/string/1.jpg
- Imagen de prueba de tabla: https://github.com/cimo/One_workspace/blob/main/file/test/table/1.jpg
- Imagen de prueba de formula: https://github.com/cimo/One_workspace/blob/main/file/test/formula/1.jpg
