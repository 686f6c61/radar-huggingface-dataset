# kenantabak/yolo26m-retail-receipt-fields-6class-tr

## Resumen

YOLO26m-retail-receipt-fields-6class-tr es un modelo de deteccion de objetos basado en la arquitectura YOLO26m, entrenado para localizar y recortar seis campos estructurados en tickets de compra minoristas antes de pasarlos a un motor OCR. Lo desarrolla el usuario kenantabak sobre la plataforma EVREN, con un entrenamiento de 80 epocas en una unica GPU NVIDIA H200 y validacion de inferencia en CPU mediante ONNX Runtime.

El modelo resuelve un problema concreto de automatizacion documental: en lugar de aplicar OCR sobre la imagen completa del ticket, detecta las regiones correspondientes a fecha, hora, importe total, direccion, nombre de empresa y numero de factura, de modo que el OCR posterior trabaja sobre recortes limpios y se reduce el ruido de reconocimiento. Las seis clases son `Date`, `Time`, `total`, `address`, `company` e `invoiceNo`.

Es relevante por su caracter de modelo de produccion pequeno y desplegable en CPU: se distribuye en formato ONNX (76,53 MB) y PyTorch (38,62 MB) bajo licencia Apache 2.0, con metricas de validacion publicadas (mAP@50 de 75,21%, F1 de 75,63%) y una latencia mediana de 562,4 ms por imagen en un Intel Xeon. Su ambito linguistico declarado es turco e ingles, coherente con el dominio de tickets turcos para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de la familia YOLO, variante mediana) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen redimensionada a 640x640) |
| Tipos de cuantizacion | no disponible (se publican pesos FP32 en `best.pt` y `best.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, 38,62 MB) y ONNX (`best.onnx`, 76,53 MB) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO, en su variante YOLO26m, orientado a deteccion en una sola pasada. La entrada del grafo ONNX tiene forma `[batch, 3, height, width]` y la salida `[batch, Concatoutput0_dim_1, anchors]`, el esquema habitual de las cabezas de deteccion YOLO exportadas a ONNX. El modelo se entreno durante 80 epocas sobre una unica GPU NVIDIA H200 en la plataforma EVREN.

No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. El autor publica un dataset Parquet asociado en Hugging Face (`kenantabak/evren-retail-receipt-fields-6class-tr`) que presumiblemente contiene las anotaciones de las seis clases. La validacion de inferencia se realizo con ONNX Runtime sobre CPU Intel Xeon, con un umbral de confianza de 0,25.

## Capacidades

- Deteccion de objetos en imagenes de tickets de compra con seis clases: `Date`, `Time`, `total`, `address`, `company` e `invoiceNo`.
- Localizacion de regiones (bounding boxes) para recorte previo a OCR, no reconocimiento de texto: el modelo no transcribe caracteres.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU en produccion.
- Exportacion a ONNX con entrada dinamica de batch, altura y anchura.
- Ambito linguistico declarado turco e ingles, orientado a tickets en turco.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Digitalizacion de tickets en aplicaciones de gestion de gastos: el modelo detecta el importe total y la fecha para recortarlos y pasarlos a un OCR especializado, reduciendo errores de lectura en tickets con maquetacion densa.
- Automatizacion contable en PYMES: extraccion del campo `invoiceNo` y `company` para conciliar facturas y tickets con el sistema de contabilidad, usando el recorte como entrada a un pipeline OCR existente.
- Procesamiento por lotes en servidores sin GPU: al validarse en CPU con 562,4 ms por imagen, encaja en colas de procesamiento nocturno de grandes volumenes de tickets sin coste de GPU.
- Verificacion de documentos en aplicaciones moviles o de escritorio: el modelo ONNX de 76,53 MB puede embeberse en un servicio ligero que preprocesa la imagen antes de enviar solo los recortes a un OCR en la nube, reduciendo ancho de banda y coste por llamada.
- Extraccion de direcciones y datos de empresa para CRM: deteccion del bloque `address` y `company` para poblar fichas de clientes a partir de tickets escaneados.
- Control de calidad en pipelines OCR: uso de las detecciones como comprobacion de que el ticket contiene los campos esperados antes de aceptarlo, marcando como incompletos los documentos sin `total` o `Date`.
- Prototipado rapido de sistemas de lectura de tickets en turco: el modelo sirve como bloque de deteccion previo a un OCR comercial, con licencia Apache 2.0 que permite modificacion y uso comercial.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor (plataforma EVREN, 1x NVIDIA H200, 80 epocas):

| Metrica | Valor |
|---|---|
| mAP@50 | 75,21% |
| mAP@50-95 | 32,85% |
| Precision | 83,39% |
| Recall | 69,53% |
| F1 | 75,63% |

Validacion de inferencia en CPU (ONNX Runtime, Intel Xeon, conf >= 0,25):

| Metrica | Valor |
|---|---|
| Imagenes validadas | 13 de 15 con detecciones |
| Detecciones totales | 236 |
| Latencia mediana | 562,4 ms por imagen |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (38,62 MB en `best.pt`, 76,53 MB en ONNX) el consumo es muy bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA H200, pero la inferencia se valida en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (RTX 3060, RTX 4090, etc.), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: ONNX Runtime (validado por el autor), PyTorch con los pesos `best.pt`, y en general cualquier runtime compatible con ONNX. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 562,4 ms por imagen en CPU Intel Xeon con ONNX Runtime; en GPU la latencia seria sustancialmente menor, aunque no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la misma categoria (deteccion de objetos generica exportable a ONNX), podrian considerarse variantes de la familia YOLO de otros autores, pero no se aportan metricas comparables para este dominio concreto de tickets.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-retail-receipt-fields-6class-tr | no disponible | no aplica | mAP@50 75,21% | Apache 2.0 | Hugging Face |
| Alternativas YOLO genericas | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- El modelo detecta regiones, no transcribe texto: requiere un motor OCR posterior para obtener el contenido de cada campo.
- El recall es relativamente bajo (69,53%), lo que implica que aproximadamente un 30% de los campos reales pueden no detectarse; en produccion conviene combinarlo con heuristicas o un umbral de confianza ajustado.
- Entrenado sobre tickets turcos: el rendimiento en tickets de otros paises o idiomas no esta validado, pese a declarar soporte de ingles.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, por lo que no puede evaluarse el riesgo de sesgo hacia determinadas cadenas o formatos de ticket.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y falsos negativos en las detecciones.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se imponen restricciones adicionales conocidas.
- Validacion limitada a 15 imagenes en CPU, un tamano de muestra reducido para extrapolar el rendimiento a produccion.
- No se publican variantes cuantizadas ni pesos en formato GGUF, lo que limita su uso en algunos runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26m-retail-receipt-fields-6class-tr
- Dataset asociado: https://huggingface.co/datasets/kenantabak/evren-retail-receipt-fields-6class-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/perakende-satis-fisi-tarih-firma-ve-tutar-alani-tespiti-6-sinif-yolo26m
- GitHub del autor: https://github.com/kenantabak
