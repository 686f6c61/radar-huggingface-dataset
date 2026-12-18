# berkimren/citrus6-yolo26s-640-v1

## Resumen

`citrus6-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para identificar seis clases de enfermedades y plagas en huertos de citricos: Canker, Red_Mite, HLB_Fruit, Cracking, Rust_Mite y Anthracnose. El modelo parte de pesos preentrenados en COCO y se ajusta durante 100 epocas a resolucion de 640 px sobre el conjunto de datos Citrus-Orchard-6, con una particion oficial sin fugas de datos.

La relevancia practica reside en su aplicacion agricola: permite automatizar la inspeccion visual de frutos y hojas en campo mediante vision por computador, con un rendimiento declarado de 88,2 % de mAP@50 y 80,1 % de mAP@50-95. Al estar construido sobre YOLO26, hereda la licencia AGPL-3.0 de Ultralytics, lo que condiciona su uso comercial.

El modelo es pequeno (variante S de la familia YOLO26), esta empaquetado en formato `.pt` de Ultralytics y se distribuye a traves de Hugging Face con un tamano de repositorio practicamente nulo (0,0 GB declarados), lo que sugiere que los pesos no estan subidos o el repositorio solo contiene metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, red de deteccion de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo `.pt`; no se documentan variantes ONNX, TensorRT ni INT8) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 en su variante S, inicializado desde pesos preentrenados en COCO y ajustado durante 100 epocas a 640 px sobre una unica GPU. La arquitectura concreta (backbone, cuello y cabeza) no se detalla en la model card, mas alla de la referencia a Ultralytics YOLO26S.

El entrenamiento emplea el conjunto Citrus-Orchard-6 (licencia CC BY 4.0, DOI 10.5281/zenodo.24974425), con la particion oficial sin fugas declarada por el autor. No se documenta el numero de imagenes, la composicion por clase, el uso de aumentos de datos ni si hubo tecnicas de regularizacion o ajuste fino adicional. El modelo se preparo y entreno en la plataforma EVREN (evren.ssyz.org.tr).

## Capacidades

- Deteccion de objetos en imagenes de huertos de citricos con seis clases: Canker, Red_Mite, HLB_Fruit, Cracking, Rust_Mite y Anthracnose.
- Inferencia a resolucion de 640 px mediante la API de Ultralytics (`YOLO.predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de procesamiento de audio o video nativo (aunque puede aplicarse cuadro a cuadro sobre video).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Inspeccion automatizada de frutos en campo: el modelo detecta HLB_Fruit y Cracking en imagenes capturadas por camaras de movil o drones, permitiendo priorizar la revision manual de las parcelas afectadas.
- Monitorizacion de plagas en tiempo real: con Red_Mite y Rust_Mite como clases, se pueden desplegar camaras fijas en invernaderos o huertos para alertar de infestaciones tempranas.
- Triaje fitosanitario en aplicaciones moviles: integrado en una app de campo, el modelo ofrece una primera clasificacion de la enfermedad o plaga para orientar al agricultor antes de consultar a un especialista.
- Control de calidad en centrales citricolas: la deteccion de Cracking y Anthracnose en linea de envasado permite descartar fruta danada de forma automatica.
- Agricultura de precision con drones: el modelo se puede embarcar en un dron para mapear la distribucion espacial de sintomas en una parcela y generar mapas de severidad.
- Investigacion agronomica y datasets: sirve como linea base reproducible sobre Citrus-Orchard-6 para comparar arquitecturas de deteccion o entrenar modelos derivados con mayor precision en clases debiles (Anthracnose y Rust_Mite).
- Sistemas de alerta temprana: combinado con un pipeline de captura periodica, permite registrar la evolucion de la enfermedad a lo largo de la campana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto Citrus-Orchard-6 (particion oficial sin fugas). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,88205 (88,2 %) |
| mAP@50-95 (box) | 0,80099 (80,1 %) |
| Precision | 86,5 % |
| Recall | 84,4 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Canker | 97,4 % | 88,1 % | 100,0 % |
| Red_Mite | 97,3 % | 88,8 % | 93,6 % |
| HLB_Fruit | 94,0 % | 84,6 % | 90,5 % |
| Cracking | 90,1 % | 70,6 % | 94,3 % |
| Rust_Mite | 80,3 % | 77,9 % | 61,2 % |
| Anthracnose | 68,8 % | 82,8 % | 56,7 % |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante S de YOLO26 a 640 px, es un modelo ligero apto para GPU de consumo, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible. Por tamano de la variante S, cabria esperar ejecucion en GPUs de consumo tipo RTX 3060/4060/4090, aunque el autor no lo confirma.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el modelo se entreno en una unica GPU no especificada.
- Opciones de despliegue: Ultralytics (libreria `ultralytics` con `YOLO.predict`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el propio autor cita la implementacion FSD-DETR asociada al dataset Citrus-Orchard-6 en la publicacion de Zenodo, pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citrus6-yolo26s-640-v1 | no disponible | no aplica | mAP@50 88,2 % / mAP@50-95 80,1 % (Citrus-Orchard-6) | AGPL-3.0 | Hugging Face |
| FSD-DETR (dataset Citrus-Orchard-6) | no disponible | no aplica | no disponible en la informacion | no disponible | Zenodo (dataset) |
| Otros detectores YOLO26 | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Rendimiento desigual por clase: Anthracnose (AP@50 68,8 %, recall 56,7 %) y Rust_Mite (AP@50 80,3 %, recall 61,2 %) son las clases mas debiles, con riesgo de falsos negativos en esas enfermedades.
- Sesgo de dominio: el modelo se entreno exclusivamente sobre Citrus-Orchard-6; su generalizacion a otras variedades, condiciones de iluminacion, camaras o regiones no esta documentada.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos y falsos negativos, especialmente en imagenes con oclusion, baja resolucion o sintomas atipicos.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics; integrarlo en productos cerrados puede obligar a liberar el codigo bajo AGPL.
- Obligacion de atribucion de datos: los datos de entrenamiento son CC BY 4.0, por lo que debe citarse a los autores del dataset (Li, Chen, Liu & Wang, 2026) en trabajos derivados.
- Repositorio con tamano declarado 0,0 GB y 0 descargas: no hay evidencia de que los pesos `best.pt` esten realmente disponibles para descarga; conviene verificar antes de planificar su uso en produccion.
- Metricas no verificadas: los resultados de mAP y por clase son declaraciones del autor (`verified: false`), sin validacion independiente.
- No se documentan requisitos de hardware, latencias ni procesos de exportacion, lo que complica la planificacion de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/citrus6-yolo26s-640-v1
- Dataset Citrus-Orchard-6 (Zenodo): https://doi.org/10.5281/zenodo.24974425
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/citrus6-yolo26s-640-v1
- Ultralytics (libreria YOLO): https://github.com/ultralytics/ultralytics
