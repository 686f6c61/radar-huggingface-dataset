# ai-journey-india/sadak-suraksha-rtdetr

## Resumen

Sadak Suraksha RT-DETRv2 es un modelo de deteccion de objetos especializado en danos en la carretera (baches y tres tipos de grietas: longitudinal, transversal y piel de cocodrilo) a partir de fotografias de carretera. Lo desarrollan Raj y Bhavesh Patil dentro del proyecto ai-journey-india, y parte de los pesos preentrenados de PekingU/rtdetr_v2_r18vd (RT-DETRv2 con backbone ResNet-18), afinados sobre el conjunto de datos RDD2022.

El modelo resuelve la tarea de localizar y clasificar cuatro clases de dano viario en una sola pasada, sin necesidad de supresion de no maximos (NMS), devolviendo hasta 300 cajas con puntuacion por clase. Es relevante porque el proyecto compara explicitamente el rendimiento de dos arquitecturas (SSDLite frente a RT-DETRv2) y documenta de forma transparente la brecha de rendimiento entre India y otros paises, ademas de ofrecer una version ONNX cuantizada a 16 bits pensada para ejecucion en navegador.

El modelo tiene 20.077.024 parametros (20,1 M), un tamano de repositorio de 0,1 GB y entrada fija de 512 x 512 píxeles RGB. La model card lo describe explicitamente como una demostracion educativa y no como una herramienta apta para inspeccion oficial de carreteras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-18 (R18vd) y nuevas capas de clasificacion |
| Parametros totales | 20.077.024 (20,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 512 x 512 RGB) |
| Tipos de cuantizacion | ONNX con pesos en 16 bits (40,5 MB); pesos originales en safetensors |
| Idiomas soportados | en, hi (etiquetas de clase y demo) |
| Licencia | cc-by-sa-4.0 (codigo MIT) |
| Formato de pesos | safetensors, ONNX |
| Version | v0.1.0 |
| Entrada | Una foto RGB redimensionada a 512 x 512, valores 0 a 1 |
| Salida | 300 cajas con puntuacion para grieta longitudinal, grieta transversal, grieta piel de cocodrilo y bache; sin NMS |
| Modelo base | PekingU/rtdetr_v2_r18vd (Apache-2.0, preentrenado en COCO) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

RT-DETRv2 es un detector basado en transformer (DETR-like) que elimina la necesidad de NMS gracias a la prediccion directa de conjuntos de cajas mediante consultas aprendidas. El backbone es una ResNet-18 variante R18vd, y sobre el se anaden nuevas capas de clasificacion para las cuatro clases de dano viario. El modelo base fue preentrenado en COCO y afinado posteriormente sobre RDD2022.

El entrenamiento se realizo sobre RDD2022 (fotos de India, Japon, Chequia, Noruega, Estados Unidos y China): 21.455 imagenes de entrenamiento, 3.713 de validacion y 5.757 de test, tras descartar 1.533 imagenes casi duplicadas. Se uso una unica GPU RTX 3050 Ti de portatil (4 GB), precision fp16, batch size 8 con dos pasos de acumulacion de gradiente, optimizador AdamW (1e-4 para el modelo, 1e-5 para el backbone) con schedule coseno, durante 4 epocas y 63 minutos. Aumentacion: ventanas aleatorias, espejo y cambios ligeros de iluminacion. El 80% de las fotos de entrenamiento muestran dano y el 20% son carreteras limpias. Se conservo la epoca con mejor mAP@0.5 en validacion. No se menciona RLHF ni DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes de carretera: localiza baches y tres tipos de grieta (longitudinal, transversal, piel de cocodrilo).
- Salida directa de hasta 300 cajas con puntuacion por clase, sin NMS.
- Inferencia con Transformers (`AutoImageProcessor` + `AutoModelForObjectDetection`) y en navegador via ONNX (pesos en 16 bits).
- Etiquetas y demo disponibles en ingles e hindi.
- Capacidad educativa: sirve para mostrar como funciona la deteccion de objetos y como el rendimiento depende del pais de origen de los datos.
- No dispone de tool calling, agentes, modo de razonamiento, vision multimodal generativa ni audio.

## Casos de uso

- Aprendizaje y docencia sobre deteccion de objetos: el modelo se carga directamente con Transformers en unas pocas lineas y permite comparar arquitecturas (SSDLite frente a RT-DETRv2) con metricas publicadas.
- Demostracion interactiva en navegador: la version ONNX (40,5 MB, pesos en 16 bits) permite ejecutar la inferencia en cliente sin servidor, util para prototipos y talleres.
- Estudio de sesgo geografico en vision por computador: el modelo documenta una diferencia clara entre India (mAP@0.5 de 0,179) y el resto de paises (0,427), lo que lo convierte en un caso de estudio sobre generalizacion por pais.
- Prototipado de pipelines de inspeccion viaria: puede integrarse como primer eslabon para etiquetado asistido o generacion de candidatos, siempre con revision humana posterior.
- Investigacion sobre datos RDD2022: permite reproducir experimentos de afinado con el mismo esquema de entrenamiento (fp16, AdamW, 4 epocas) en hardware modesto.
- Filtrado de imagenes en conjuntos de datos: como detector de dano viario para separar fotos con carretera danada de fotos limpias en tareas de curación de datasets.
- No es adecuado para planes de reparacion, pagos a contratistas, seguros ni avisos a conductores, segun la propia model card.

## Benchmarks y rendimiento

Evaluacion sobre 1.155 fotos de test de India y 4.602 de los otros cinco paises:

| Metrica | SSDLite | RT-DETRv2 |
|---|---|---|
| India, mAP@0.5 | 0,208 (0,175-0,260) | 0,179 (0,162-0,204) |
| India, mAP@0.5:0.95 | 0,076 | 0,073 |
| India, AP@0.5 baches | 0,175 | 0,230 |
| India, AP@0.5 grieta piel de cocodrilo | 0,488 | 0,353 |
| India, AP@0.5 grieta longitudinal | 0,089 | 0,119 |
| Otros paises, mAP@0.5 | 0,297 (0,279-0,313) | 0,427 (0,409-0,446) |
| Otros paises, mAP@0.5:0.95 | 0,120 | 0,211 |
| Tiempo CPU por foto con ONNX, p95 | 35 ms | 176 ms |

Entre parentesis, el intervalo donde cae el 95% de las puntuaciones al remuestrear las fotos de test. En India ambos modelos no se distinguen con seguridad. El test indio solo tiene 13 grietas transversales, por lo que esa clase no es informativa alli.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 20,1 M de parametros; en fp32 ocupa aproximadamente 80 MB de pesos y en fp16 unos 40 MB. Con activaciones y el procesador de imagen, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se entreno en una RTX 3050 Ti de portatil (4 GB). Para produccion a gran escala, A100, H100 o RTX 4090 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (incluido en navegador), y exportacion a otros runtimes ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: con ONNX en CPU, p95 de 176 ms por foto para RT-DETRv2 y 35 ms para SSDLite. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | mAP@0.5 India | mAP@0.5 otros paises | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sadak Suraksha RT-DETRv2 | 20,1 M | Deteccion de dano viario | 0,179 | 0,427 | CC BY-SA 4.0 | Hugging Face, ONNX |
| Sadak Suraksha SSDLite | no disponible | Deteccion de dano viario | 0,208 | 0,297 | no disponible | Hugging Face |
| PekingU/rtdetr_v2_r18vd | no disponible | Deteccion de objetos generica (COCO) | no aplica | no aplica | Apache-2.0 | Hugging Face |

El modelo base RT-DETRv2 R18vd es el punto de partida; SSDLite es el competidor directo dentro del mismo proyecto, con mejor mAP@0.5 en India pero peor en el resto de paises y menor latencia en CPU.

## Limitaciones y advertencias

- En India, con el umbral de confianza optimo del 45%, detecta solo el 21% de los danos y el 21% de los baches; solo el 42% de sus cajas son correctas.
- Los baches pequenos son los mas dificiles: del quinto mas pequeno (menos del 6% del ancho de la foto) detecta el 14%.
- Confunde sombras, manchas humedas, lineas de carril desgastadas y regueros de aceite con dano.
- Nunca aprendio carreteras mojadas: casi todas las fotos indias son de dias secos y soleados.
- La representacion de India se limita a Delhi, Gurugram y Haryana vistos desde coche; faltan zonas de montana, costa y carreteras rurales.
- Las etiquetas de RDD2022 no son perfectas: hay dano sin etiquetar y zonas agrietadas con varias cajas, lo que hace las metricas algo estrictas.
- Puede haber fotos de la misma carretera en entrenamiento y test; en carreteras realmente nuevas el rendimiento sera algo menor.
- Alrededor del 7% de las cajas duplican el mismo dano.
- No entiende profundidad, trafico ni urgencia de reparacion; la prioridad de reparacion de la demo es una regla propia de los autores.
- Los nombres en hindi de la demo no han sido revisados por un ingeniero.
- Licencia CC BY-SA 4.0 (share-alike): cualquier trabajo derivado debe compartirse bajo los mismos terminos y acreditar el dataset RDD2022. El codigo es MIT.
- Uso desaconsejado por los propios autores para inspecciones oficiales, planes de reparacion, pagos, seguros o avisos a conductores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/sadak-suraksha-rtdetr
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Modelo competidor SSDLite: https://huggingface.co/ai-journey-india/sadak-suraksha-ssdlite
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/sadak-suraksha
- Repositorio del proyecto: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/04-sadak-suraksha
- Notebook de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/04-sadak-suraksha/notebooks/03_evaluation.ipynb
- Dataset RDD2022 (DOI): https://doi.org/10.6084/m9.figshare.21431547
- Paper RDD2022 (arXiv): https://arxiv.org/abs/2209.08538
