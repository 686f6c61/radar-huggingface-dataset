# MBARI-org/i2MAP-rfdetrl

## Resumen
i2MAP-rfdetrl es un detector de objetos basado en RF-DETR Large, entrenado por el Monterey Bay Aquarium Research Institute (MBARI) sobre imagenes submarinas del proyecto i2MAP. Su proposito es servir como primera etapa de un pipeline de dos fases (detectar y despues clasificar) para el analisis de imagenes capturadas por vehiculos autonomos submarinos (AUV) en misiones de transecto, con especial enfasis en la deteccion de objetos pequenos.

El modelo se ha entrenado con 34.205 cajas anotadas sobre 13.841 imagenes positivas y 488 imagenes negativas, procedentes de 73 inmersiones unicas realizadas entre 2016 y 2023 en un rango de profundidad de 100 a 1000 metros en la bahia de Monterrey (California, EE. UU.). Detecta una unica clase generica ("object") y se distribuye en formato PyTorch (.pth) y ONNX, con pesos derivados del modelo base Roboflow/rf-detr-large.

Su relevancia actual radica en la escasez de detectores preentrenados y publicos para dominios oceanicos profundos y de media agua, donde los modelos genericos de vision degradan su rendimiento por la turbidez, la iluminacion artificial y la escala reducida de los organismos y particulas. Este modelo cubre ese hueco con una licencia permisiva (Apache 2.0) y artefactos exportados a ONNX para despliegue rapido.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (DETR con backbone ayuda, capa de atencion sobre imagen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el repo contiene weights .pth y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | en (la model card indica "en"; las salidas son detecciones, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | .pth (PyTorch, checkpoint_best_total.pth) y .onnx (rfdetrl.onnx) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura RF-DETR Large, un detector transformer basado en la familia DETR (Detection Transformer) y derivado del modelo base Roboflow/rf-detr-large. No se dispone en la informacion proporcionada de detalles sobre el backbone exacto, el numero de capas ni las innovaciones de atencion empleadas por RF-DETR; la model card solo referencia la arquitectura RF-DETR Large.

El entrenamiento se realizo durante 35 epocas sobre 13.841 imagenes positivas y 488 negativas procedentes de 73 inmersiones de AUV del proyecto i2MAP en la bahia de Monterrey, con 34.205 cajas anotadas en un rango de profundidad de 100 a 1000 metros. La model card no detalla si hubo fases de ajuste fino, tecnicas de aumento de datos ni si se aplico algun esquema de regularizacion o decodificacion especulativa. Los datos de entrenamiento no se liberan por incluir material no publico. El modelo se cocono como base de un pipeline de dos etapas (detectar objetos y despues clasificarlos).

## Capacidades
- Deteccion de objetos genericos en imagenes submarinas de media agua (clase unica "object").
- Deteccion de objetos pequenos (la model card destaca que el modelo es "particularmente bueno" en este escenario).
- Inferencia sobre imagenes de AUV con movimiento de transecto y una unica deteccion por pasada.
- Exportacion a ONNX para integracion en pipelines de produccion con onnxruntime.
- Uso como primera etapa de un pipeline detectar y clasificar.
- No se reportan capacidades de generacion de texto, razonamiento, tool calling, agentes, vision general, audio ni modos "thinking".
- Soporte multilingue no aplica (modelo de vision; la model card solo declara el tag "en").

## Casos de uso
- Primera etapa de un pipeline detectar y clasificar en estudios de biodiversidad: el modelo localiza de forma rapida objetos genericos en imagenes de AUV y un clasificador posterior asigna la taxonomia.
- Analisis masivo de imagenes de inmersiones historicas de i2MAP (2016-2023): permite procesar lotes de imagenes entre 100 y 1000 metros de profundidad de forma automatizada.
- Monitorizacion de particulas y organismos de media agua en campanas de AUV: el enfasis en objetos pequenos encaja con detecciones de baja escala.
- Filtrado previo de imagenes negativas: las 488 imagenes negativas usadas en el entrenamiento ayudan a reducir falsos positivos en cuadros vacios durante revisiones manuales.
- Revision asistida por humanos en embarcaciones: el modelo prelocaliza candidatos para que el personal cientifico valide y etiquete, acelerando el proceso de anotacion.
- Despliegue en edge con ONNX: integrable en sistemas de procesamiento a bordo o en servidores compactos con onnxruntime para preprocesar imagenes antes de subirlas.
- Integracion en cuadernos y pipelines de investigacion en Python mediante el wrapper RFDETRLarge, con umbral de confianza configurable.

## Benchmarks y rendimiento
La model card publica las mejores metricas de validacion del modelo:

| Metrica | Valor |
|---|---|
| F1 | 0,7076 |
| Precision | 0,7446 |
| Recall | 0,7223 |
| mAP@50 | 0,7619 |
| mAP@75 | 0,5482 |
| mAP@50-95 | 0,4804 |

No se proporcionan resultados sobre conjuntos de referencia publicos (COCO, LVIS u otros) ni comparativas contra otros detectores en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint .pth y el ONNX suman un repositorio de aproximadamente 0,4 GB, por lo que el modelo cabe en GPU consumer de 8-12 GB sin cuantizacion adicional.
- GPU recomendadas: no disponibles en la informacion; para RF-DETR Large se emplean habitualmente GPU de gama alta, pero la model card no especifica requisitos concretos.
- GPU consumer: el tamano del repositorio (0,4 GB) sugiere que es desplegable en RTX 3060 o superiores, pero la informacion no confirma cifras de VRAM ni latencia.
- Despliegue: PyTorch (rfdetr), ONNX Runtime (rfdetrl.onnx); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i2MAP-rfdetrl | Roboflow/rf-detr-large | no disponible | no aplica | Apache 2.0 | HF: MBARI-org/i2MAP-rfdetrl |
| Roboflow/rf-detr-large | RF-DETR Large | no disponible | no aplica | no disponible | HF: Roboflow/rf-detr-large |
| Otros detectores de vision publicos | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de otros detectores oceanicos publicos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias
- Clase unica: solo detecta "object"; no clasifica taxonomia ni especies, lo que obliga a un clasificador posterior.
- Dominio restringido: entrenado exclusivamente con imagenes de i2MAP de la bahia de Monterrey entre 100 y 1000 metros; su rendimiento fuera de ese entorno (otras oceanografias, luces, camaras o rangos de profundidad) no esta garantizado.
- Riesgo de alucinacion: como cualquier detector, puede producir falsos positivos (precision 0,7446) y falsos negativos (recall 0,7223) en imagenes con turbidez, iluminacion artificial o texturas complejas.
- Datos de entrenamiento no disponibles: impide auditar sesgos por composicion del dataset y repartos geograficos o temporales.
- Metricas modestas en localizacion estricta: mAP@50-95 de 0,4804 implica que las cajas no son muy precisas cuando se exige un umbral alto de solapamiento.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero se pide citar el DOI y la referencia del autor.
- No se documentan sesgos conocidos ni cuantizaciones validadas; la exportacion a ONNX debe probarse en el entorno de produccion antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MBARI-org/i2MAP-rfdetrl
- DOI: https://doi.org/10.57967/hf/11929
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Repositorio rfdetr (referencia de uso): no disponible
- Paper de RF-DETR: no disponible en la informacion proporcionada
