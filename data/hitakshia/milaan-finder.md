# hitakshiA/Milaan-Finder

## Resumen

Milaan Finder es un modelo de deteccion de objetos basado en RF-DETR Small de Roboflow, afinado por hitakshiA para analizar paginas de libros de medicion manuscritos (measurement books) de obras de construccion en India. Su funcion no es leer el contenido, sino localizar y clasificar cada elemento de la pagina en una de dieciséis categorias (filas, cifras, longitudes, anchuras, profundidades, cantidades, totales, arrastres, tarifas, importes, numeros de tuberia, marcas de verificacion, tachones, sellos, firmas y tablas) para entregarselas a un modelo lector posterior, Milaan Reader 7B.

El modelo responde a un problema concreto de digitalizacion documental: en libros de medicion manuscritos, distinguir una cifra de una marca de verificacion o de un tachon es critico para no contaminar los datos extraidos. Milaan Finder actua como etapa de deteccion previa, devolviendo hasta 500 cajas con clase y confianza sobre imagenes de 1.024 x 1.024 pixeles.

Se distribuye como un unico fichero `finder.pth` de 135 MB bajo licencia Apache 2.0, con un repositorio de 0,1 GB. Es un fine-tuning ligero (RF-DETR Small) orientado a un dominio muy especifico, con 77,8 de mAP 50-95 en paginas sinteticas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer basado en DETR, fine-tuned) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1.024 x 1.024 px) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `finder.pth`, 135 MB) |
| Idiomas soportados | no disponible (el modelo detecta marcas manuscritas, no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`finder.pth`), SHA-256 `fb4c370f79052218cd7f756f4bd7ef571f4886b9aa19dc3d185f525d4d3ed173` |

## Arquitectura y entrenamiento

Milaan Finder parte de RF-DETR Small de Roboflow, un detector de objetos de la familia DETR (transformer con consultas de objeto) optimizado para deteccion en tiempo real. El fine-tuning configura `num_classes=16`, `resolution=1024`, `num_queries=500` y `num_select=500`, lo que permite devolver hasta 500 cajas por pagina. Las dieciséis clases son: `table`, `row`, `number`, `length`, `breadth`, `depth`, `quantity`, `total`, `carry`, `rate`, `amount`, `pipe_no`, `tick`, `struck_out`, `stamp` y `signature`.

El entrenamiento se realizo integramente sobre datos sinteticos: 4.000 paginas dibujadas con 276.052 cajas anotadas, a 1.024 puntos de resolucion, 5 rondas y tasa de aprendizaje 1e-4. Las paginas incluyen tablas con lineas, escritura a mano generada con trazos reales de lapiz, marcas de verificacion, filas tachadas, sellos, firmas, papel curvado e iluminacion deficiente. Los trazos manuscritos provienen de NIST Special Database 19 (dominio publico) y UCI Pen-Based Recognition of Handwritten Digits (CC BY 4.0). No se utilizo ninguna pagina real durante el entrenamiento.

## Capacidades

- Deteccion de objetos en paginas de libros de medicion manuscritos, con 16 clases especificas del dominio.
- Localizacion de filas de tabla y de la tabla completa (`table`, `row`).
- Deteccion de cifras y medidas: `number`, `length`, `breadth`, `depth`, `quantity`.
- Deteccion de totales y arrastres de pagina anterior (`total`, `carry`).
- Deteccion de tarifas e importes economicos (`rate`, `amount`).
- Deteccion de numeros de tuberia (`pipe_no`).
- Deteccion de marcas del oficial de verificacion: `tick`, `struck_out`, `stamp`, `signature`.
- Salida de hasta 500 cajas por pagina con clase y puntuacion de confianza.
- Entrada redimensionada automaticamente a 1.024 x 1.024 px.
- No realiza OCR ni lectura de texto: solo localiza y clasifica.
- No dispone de tool calling, agentes, modo pensamiento ni capacidades multimodales mas alla de vision.

## Casos de uso

- Digitalizacion de libros de medicion de obra publica: el modelo localiza cada cifra y cada marca de verificacion en la pagina escaneada, de modo que el pipeline posterior (Milaan Reader 7B u OCR) lee solo las regiones relevantes y no confunde un tick con un 1.
- Extraccion de mediciones de longitud, anchura y profundidad: al separar las columnas `length`, `breadth` y `depth` en cajas independientes, se puede validar que cada fila tiene las tres medidas antes de agregar cantidades.
- Control de integridad de totales y arrastres: la deteccion de `total` y `carry` permite comprobar automaticamente que los subtotales cuadran con las filas y que los arrastres de pagina anterior se han incorporado.
- Verificacion de firmas y sellos en actas de medicion: detectar `signature`, `stamp` y `tick` permite auditar que cada pagina ha sido revisada por el oficial correspondiente.
- Extraccion de importes economicos: las cajas `rate` y `amount` aislan las cifras monetarias de las medidas fisicas, evitando mezclar unidades en la base de datos resultante.
- Deteccion de filas tachadas para exclusion: aunque el modelo tiene debilidades en `struck_out`, la clase existe y puede combinarse con procesamiento de imagen para descartar filas anuladas antes de la suma.
- Catalogacion de numeros de tuberia: la clase `pipe_no` permite indexar elementos de infraestructura por su identificador pintado, util en inventarios de red.
- Etapa previa en pipelines de digitalizacion masiva: al ser un modelo de 135 MB y 1.024 px, puede ejecutarse en GPU de gama media o CPU para prefiltrar paginas antes de invocar modelos de lectura mas costosos.

## Benchmarks y rendimiento

Resultados sobre 160 paginas sinteticas no vistas en entrenamiento, medidos tras cada ronda:

| Ronda | mAP 50-95 | mAP 50 | Precision | Recall |
|---:|---:|---:|---:|---:|
| 1 | 64,9 | 82,8 | 81,5 | 77,3 |
| 2 | 71,1 | 88,0 | 84,7 | 83,9 |
| 3 | 73,4 | 90,1 | 87,0 | 86,4 |
| 5 (publicada) | 77,8 | no disponible | no disponible | no disponible |

Evaluacion cualitativa sobre dos paginas reales de un libro de medicion no visto:

| Metrica | Valor |
|---|---:|
| Cifras manuscritas con una caja propia | 52 de 57 |
| Cajas que contienen exactamente una cifra | 52 de 83 |

Las 31 cajas restantes corresponden mayoritariamente a palabras en columnas numericas (por ejemplo "RS" o "complete"). El autor senala errores de clasificacion, como confundir una profundidad con una anchura cuando la columna de anchura estaba vacia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con pesos de 135 MB y entrada de 1.024 x 1.024 px, RF-DETR Small es un modelo ligero; se estima que cabe holgadamente en GPU consumer de 8 GB o menos, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano de modelo y resolucion de entrada, es compatible con GPU consumer tipo RTX 3060, RTX 4060 o superiores; el autor no publica recomendaciones.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM; no confirmado en la model card.
- Opciones de despliegue: libreria `rfdetr==1.14.0` (PyTorch) y `huggingface_hub` para descarga de pesos. No se mencionan exportaciones a ONNX, TensorRT, GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI (son herramientas de LLM y no aplican a este detector).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores de layout documental (como YOLO, LayoutLMv3 o Donut), por lo que no se pueden aportar cifras contrastadas. Como referencia estructural, el modelo deriva de RF-DETR Small de Roboflow, que si dispone de benchmarks publicos en el repositorio de Roboflow, pero no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Las filas tachadas son el punto debil: en la pagina de muestra el modelo detecto las cifras de la fila tachada pero no marco la fila como `struck_out`. El pipeline de Milaan recurre a procesamiento de imagen para ese caso.
- Confunde numeros que aparecen en descripciones (por ejemplo "Ch 30 to 45" en una descripcion de carretera) con numeros de tuberia (`pipe_no`).
- En paginas reales tiende a clasificar palabras de columnas numericas como cifras y pierde muchas marcas de verificacion (en una de las dos paginas reales detecto una de mas de diez).
- Omite algunos totales arrastrados de pagina anterior.
- El modelo esta especializado en libros de medicion; en facturas, formularios u otras tablas las clases pierden sentido.
- Las fotos curvadas o inclinadas deben enderezarse antes de la inferencia.
- Entrenado solo con datos sinteticos: el rendimiento en paginas reales es inferior al reportado en el conjunto sintetico (77,8 mAP 50-95).
- Licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso. Roboflow no ha revisado ni respalda este fine-tuning.
- Riesgo de alucinacion de cajas: el modelo puede generar detecciones sobre regiones sin contenido relevante (31 de 83 cajas en la evaluacion real no contenian una cifra). Se recomienda umbral de confianza (el ejemplo usa 0,5) y filtrado posterior.
- No procesa texto ni idiomas; no debe usarse como OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Finder
- Demo y explicacion: https://milanpatram.vercel.app/
- Metodologia: https://milanpatram.vercel.app/#/research
- Modelo lector asociado (Milaan Reader 7B): https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- NIST Special Database 19: no disponible enlace directo en la informacion proporcionada
- UCI Pen-Based Recognition of Handwritten Digits: no disponible enlace directo en la informacion proporcionada
