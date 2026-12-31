# dronefreak/doclaynet-rfdetr-small

## Resumen

RF-DETR Small fine-tuned sobre DocLayNet es un modelo de deteccion de objetos especializado en analisis de maquetacion de documentos (document layout analysis). Lo publica el usuario dronefreak en Hugging Face partiendo del modelo base Roboflow/rf-detr-small, un detector en tiempo real basado en arquitectura transformer (RF-DETR, Real-Time Detection Transformer).

El modelo resuelve la tarea de localizar y clasificar los elementos estructurales de una pagina de documento (texto, titulos, tablas, figuras, encabezados, pies de pagina, formulas, listas, notas al pie y leyendas) sobre el dataset DocLayNet v1.2. Con 32,1 millones de parametros alcanza 91,03 mAP@50 y 75,38 mAP@50-95 en el split de test, con una latencia de 2,39 ms por imagen (419 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante porque combina precision cercana al acuerdo entre anotadores humanos (82-83 mAP@50-95 segun el paper de DocLayNet) con un coste computacional muy bajo, lo que lo hace apto para pipelines de extraccion de informacion de PDF a gran escala en produccion. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos en tiempo real (RF-DETR), sin NMS |
| Parametros totales | 32,1 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada 640 px en entrenamiento |
| Tipos de cuantizacion | bf16 (engine TensorRT); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible como modelo de lenguaje; aproximadamente el 95 % de los documentos de entrenamiento estan en ingles |
| Licencia | Apache 2.0 (el dataset DocLayNet es CDLA-Permissive-1.0) |
| Formato de pesos | checkpoint_best_total.pth (PyTorch); el repo usa Safetensors como tag y libreria rfdetr |

Otros datos tecnicos: FLOPs no disponibles; latencia de red 2,39 ms (419 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER; tamano del repo 0,3 GB.

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR (Real-Time Detection Transformer), un detector de objetos transformer presentado en ICLR 2026 (arXiv:2511.09554) que combina un backbone de caracteristicas visuales con un decodificador tipo DETR. Una de sus propiedades destacadas es que no requiere supresion de no maximos (NMS), lo que simplifica el postprocesado y reduce la latencia. El backbone se apoya en caracteristicas visuales tipo DINOv2 (arXiv:2304.07193). El modelo parte de los pesos preentrenados de Roboflow/rf-detr-small y se ajusta (fine-tuning) sobre el dataset DocLayNet v1.2.

El entrenamiento se realizo con la receta de DetectionBench: 15 epocas, paciencia de 5, batch de 9, resolucion de 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. Se desactivaron los volteos horizontales porque el texto espejado no aparece en documentos reales. Las imagenes de pagina se reescalaron a un cuadrado de 1025x1025 px. En la division de datos, las paginas de un mismo documento nunca aparecen simultaneamente en train y test. El modelo clasifica 11 clases de layout: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.

## Capacidades

- Deteccion de objetos en imagenes de documentos: localiza cajas delimitadoras y clasifica cada region en una de las 11 clases de layout de DocLayNet.
- Analisis de maquetacion de documentos (document layout analysis): identifica texto, titulos, tablas, figuras, encabezados, pies, formulas, listas, notas al pie y leyendas.
- Inferencia de alta velocidad: 419 FPS en GPU consumer con TensorRT bf16, sin necesidad de NMS.
- Procesamiento de paginas de PDF renderizadas a imagen y de imagenes de documentos en general.
- Salida de detecciones con umbral de confianza configurable (por ejemplo, threshold=0.25 en el ejemplo de la model card).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, audio ni vision general mas alla de la deteccion de layout.

## Casos de uso

- Extraccion de estructura de PDF a gran escala: renderizar cada pagina a imagen, ejecutar el detector a 640 px y usar las cajas resultantes para segmentar el texto por regiones (titulo, cuerpo, tabla, figura) antes de aplicar OCR o extraccion de texto. Los 419 FPS permiten procesar millones de paginas en horas.
- Digitalizacion de documentos financieros y facturas: la clase Table obtiene 91,69 mAP@50 y la clase Text 95,11 mAP@50, lo que permite aislar tablas y lineas de texto para su posterior extraccion estructurada.
- Construccion de indices RAG sobre documentos: usar las detecciones de Section-header y Title para dividir el documento en secciones semanticas antes de trocear el contenido para un sistema de recuperacion aumentada.
- Clasificacion y enrutado de documentos: detectar Page-header, Page-footer y Title permite extraer metadatos de cabecera (nombre de la organizacion, numero de pagina) para clasificar y enrutar documentos en un flujo de gestion documental.
- Analisis de articulos cientificos: las clases Formula (93,84 mAP@50) y Caption (85,89 mAP@50) permiten separar formulas y leyendas del cuerpo de texto para pipelines de extraccion cientifica.
- Deteccion de maquetacion en tiempo real en un visor de PDF: la latencia de 2,39 ms por pagina permite resaltar regiones o generar una vista estructurada interactiva mientras el usuario navega por el documento.
- Control de calidad de maquetacion: comprobar si un documento generado automaticamente contiene los elementos esperados (por ejemplo, ausencia de Page-header o presencia de Footnote) comparando las detecciones con una plantilla.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el split de test de DocLayNet v1.2 a 640 px, medidos con Supervision mAP en PyTorch:

| Metrica | Valor |
|---|---|
| mAP@50 | 91,03 % |
| mAP@50-95 | 75,38 % |
| Precision | 91,93 % |
| Recall | 87,01 % |
| Parametros | 32,1 M |
| FLOPs | No disponible |
| Latencia | 2,39 ms (419 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Precision y recall se miden en la confianza que maximiza F1 (IoU 0,5). La precision se midio en PyTorch, no sobre el engine bf16.

Comparativa dentro del zoo DocLayNet del mismo autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Large | 91,54 | 76,5 | 92,1 | 87,29 | 3,01 |
| RF-DETR Medium | 91,1 | 75,94 | 91,44 | 87,33 | 2,47 |
| RF-DETR Small | 91,03 | 75,38 | 91,93 | 87,01 | 2,39 |

La latencia se midio en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; RF-DETR Small y Medium a 640 px y RF-DETR Large a 704 px.

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Caption | 85,89 | 71,81 |
| Footnote | 87,03 | 73,0 |
| Formula | 93,84 | 64,45 |
| List-item | 94,2 | 82,24 |
| Page-footer | 92,31 | 63,34 |
| Page-header | 93,83 | 75,07 |
| Picture | 84,99 | 76,14 |
| Section-header | 92,79 | 71,94 |
| Table | 91,69 | 86,13 |
| Text | 95,11 | 86,12 |
| Title | 89,66 | 78,91 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 32,1 M de parametros (repositorio de 0,3 GB), por lo que cabe holgadamente en cualquier GPU consumer moderna; con bf16 el peso del modelo es de decenas de MB, si bien no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: el autor reporta latencia de 2,39 ms (419 FPS) en una RTX 4070 SUPER con TensorRT bf16, lo que indica que una GPU consumer de gama media-alta es suficiente. GPUs de datacenter como A100, H100 o L40S tambien son compatibles con TensorRT y PyTorch.
- Cabe en GPU consumer: si; la medicion oficial se hizo en una RTX 4070 SUPER. La arquitectura RF-DETR (32,1 M de parametros) es ligera para tarjetas de 8 GB o menos, aunque la carga exacta depende del backend y la resolucion (640 px en entrenamiento).
- Opciones de despliegue: libreria `rfdetr` (PyTorch), exportacion a TensorRT (bf16, sin NMS). No se documentan soporte directo de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no se aplican a un detector de objetos.
- Latencia y throughput: 2,39 ms por imagen en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (approx. 419 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 91,03 | 75,38 | 2,39 | Apache 2.0 | Hugging Face |
| RF-DETR Medium | No disponible | 91,1 | 75,94 | 2,47 | No disponible | Hugging Face (zoo del autor) |
| RF-DETR Large | No disponible | 91,54 | 76,5 | 3,01 | No disponible | Hugging Face (zoo del autor) |
| Anotadores humanos (referencia DocLayNet) | No aplica | No disponible | 82-83 | No aplica | No aplica | Publicacion de DocLayNet |

Las tres variantes de RF-DETR del zoo del autor compartidas en la model card usan la misma receta DetectionBench. RF-DETR Small ofrece la latencia mas baja (2,39 ms) con apenas 0,5 puntos de mAP@50-95 por debajo de Large. No se han incluido en la informacion disponible otros detectores de layout comparables (por ejemplo basados en segun qué arquitecturas) con metricas que permitan una comparacion directa.

## Limitaciones y advertencias

- Riesgo de alucinacion / detecciones espurias: como detector de objetos, puede producir cajas falsas o etiquetas erroneas, especialmente en clases con menor mAP@50-95 (Formula 64,45, Page-footer 63,34).
- Dominio limitado: entrenado solo sobre DocLayNet; el autor advierte que no se ha probado en fotografias ni en escaneos de papel, y que las paginas se reescalaron a un cuadrado de 1025x1025, lo que puede distorsionar de forma no trivial documentos con relaciones de aspecto extremas.
- Idiomas: aproximadamente el 95 % de los documentos de entrenamiento son en ingles; no se declara idioma de soporte como modelo de lenguaje (no disponible).
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); la precision se midio en PyTorch y no sobre el engine bf16 usado para la latencia.
- Las paginas de un mismo documento no aparecen a la vez en train y test, lo que evita fuga de datos, pero no garantiza generalizacion a estilos muy distintos de los presentes en DocLayNet.
- Licencia del modelo: Apache 2.0, permisiva para uso comercial. El dataset de entrenamiento DocLayNet es CDLA-Permissive-1.0; conviene revisar las condiciones derivadas de datos en uso comercial.
- No aplica como modelo de generacion: no hay capacidades de texto, agentes ni tool calling; su uso en produccion debe ir acompanado de OCR u otros modulos posteriores.
- La seccion de parametros del repo no esta verificada por Hugging Face (el propio aviso de conteo sin verificar lo indica); 32,1 M es la cifra declarada en la tabla de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/doclaynet-rfdetr-small
- Dataset DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Repositorio de entrenamiento y evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026, arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DocLayNet (arXiv:2206.01062): https://arxiv.org/abs/2206.01062
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
