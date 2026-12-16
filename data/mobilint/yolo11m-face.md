# mobilint/YOLO11m-face

## Resumen

YOLO11m-face es un modelo de deteccion de rostros derivado de YOLO11m, publicado por Mobilint en formato ONNX/MXQ y optimizado para su despliegue en el acelerador ARIES-RB de la compania. El modelo parte del repositorio de codigo abierto yolo-face de akanametov, que adapta la familia YOLO11 de Ultralytics a la tarea especifica de deteccion facial, y se distribuye cuantizado en el formato propietario MXQv7 (variante vision-preset-reeval-d2) para ejecucion en hardware de inferencia de Mobilint.

La relevancia de esta ficha radica en que no es un modelo de lenguaje, sino un detector de objetos de vision por computador con una unica clase (rostro). La model card reporta un resultado de 0,85142 de hard AP sobre el conjunto de validacion completo de WIDER FACE (3226 muestras) y una retencion del 99,41 % respecto al modelo de referencia tras la cuantizacion, lo que sugiere una perdida de precision minima en el proceso de compilacion.

El modelo se publica bajo licencia GPL-3.0, con un unico fichero MXQ de aproximadamente 23,25 MB (23250870 bytes) y SHA-256 `a3b1bc345bc14580783d6a2435a14be6af3e1e3cc395195bd213eb8a30b71abb`. El repositorio ocupa 0,2 GB y tiene traccion muy baja en Hugging Face (3 descargas, 0 likes), lo que indica un uso orientado a un nicho muy concreto: despliegue en hardware Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, familia YOLO11 de Ultralytics) adaptado a deteccion facial mediante yolo-face |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion propietaria MXQv7 (variante vision-preset-reeval-d2); no se detallan esquemas como INT8/FP16 en la informacion disponible |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (fichero de 23250870 bytes); el repo tambien se etiqueta como ONNX |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del repositorio | 0,2 GB |
| SHA-256 del fichero MXQ | `a3b1bc345bc14580783d6a2435a14be6af3e1e3cc395195bd213eb8a30b71abb` |

## Arquitectura y entrenamiento

YOLO11m-face es un detector de objetos de una etapa basado en la arquitectura YOLO11 en su variante de tamano medio (m). La adaptacion a deteccion facial proviene del proyecto yolo-face de akanametov, que reentrena la familia YOLO11 sobre conjuntos de deteccion de rostros. La model card no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de aumento de datos especificas; solo indica que el modelo base es el YOLO11m-face de yolo-face y que la relacion con el modelo base es de cuantizacion (`base_model_relation: quantized`).

La innovacion tecnica destacable no esta en la arquitectura en si, sino en el pipeline de compilacion y cuantizacion de Mobilint: el modelo se convierte al formato MXQv7 y se ejecuta en el acelerador ARIES-RB con cuatro modos de inferencia (`single`, `multi`, `global4`, `global8`). La model card reporta que, tras la cuantizacion, se retiene el 99,41 % del hard AP del modelo de referencia, lo que indica que la perdida de precision por cuantizacion es inferior al 0,6 % en la metrica principal.

## Capacidades

- Deteccion de rostros en imagenes: salida de cajas delimitadoras y puntuaciones de confianza para una unica clase (rostro).
- Inferencia en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) sobre el acelerador ARIES-RB de Mobilint.
- Ejecucion en formato MXQv7, con compilacion previa mediante la libreria `mobilint`.
- Deteccion en escenarios de rostros pequenos y dificiles, segun el protocolo WIDER FACE hard.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matemáticas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.
- No se reportan capacidades de vision mas alla de la deteccion facial (no hay segmentacion, keypoints ni reconocimiento de identidad en la informacion disponible).

## Casos de uso

- Control de acceso y verificacion de presencia: el modelo detecta rostros en tiempo real para activar un flujo de autenticacion o desbloqueo, aprovechando su baja latencia esperada al ejecutarse en el acelerador ARIES-RB.
- Analisis de aforo y conteo de personas: en camaras de vigilancia, el detector localiza rostros para estimar el numero de personas en una escena, con un hard AP de 0,85142 en WIDER FACE que reduce falsos negativos en rostros dificiles.
- Preprocesado para pipelines de reconocimiento facial: el modelo actua como etapa de deteccion y recorte de rostros antes de un modelo de embeddings o verificacion, separando la localizacion de la identificacion.
- Edicion y retoque fotografico automatizado: deteccion de rostros para aplicar desenfoque, etiquetado o efectos localizados en aplicaciones de procesamiento de imagen por lotes.
- Anonimizacion de imagenes en entornos de privacidad: localizacion de rostros para aplicar pixelado o difuminado antes de publicar o almacenar imagenes, en cumplimiento de normativas de proteccion de datos.
- Analitica de retencion en comercio minorista: deteccion de rostros para medir el trafico de personas en tiendas o espacios publicos, integrada en un sistema de vision en el borde con hardware Mobilint.
- Moderacion de contenido en plataformas: deteccion de rostros para marcar imagenes que requieran revision humana o para aplicar politicas de contenido.

## Benchmarks y rendimiento

La model card reporta un unico resultado de evaluacion, obtenido en el release check 1.5.1 (run `20261205T091500Z-4c765f2b`, toolchain `2ce0bc8a4676`) sobre el conjunto de validacion completo de WIDER FACE (3226 muestras):

| Metrica | Valor |
|---|---|
| Hard AP (WIDER FACE val, 3226 muestras) | 0,85142 |
| Protocolo | widerface/widerface-hard-ap@1 |
| Conjunto de evaluacion | widerface/val/all-3226 |
| Retencion de hard AP tras cuantizacion | 99,4092 % |

No se han publicado resultados de benchmarks adicionales (easy AP, medium AP, latencia o throughput) en la informacion disponible. Tampoco se proporcionan comparaciones con otros detectores en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero MXQ ocupa 23250870 bytes (aproximadamente 22,2 MiB), por lo que el modelo es muy ligero en memoria, pero no se especifica el consumo de VRAM en el acelerador ARIES-RB ni en GPU.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con otras plataformas en la informacion disponible.
- Cabe en GPU consumer: no disponible. Al estar en formato MXQv7 propietario, no se garantiza su ejecucion en GPU consumer sin un paso de conversion previo.
- Opciones de despliegue: la libreria `mobilint` y el acelerador ARIES-RB son el entorno de ejecucion documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a otros detectores de rostros de una etapa (como las variantes de YOLOv8-face o RetinaFace), pero no se han publicado en la model card metricas de esos modelos ni comparaciones directas. Los unicos datos numericos disponibles son el hard AP de 0,85142 en WIDER FACE y la retencion del 99,41 % tras cuantizacion.

| Modelo | Parametros | Contexto | Hard AP WIDER FACE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11m-face (Mobilint) | no disponible | no aplica | 0,85142 | GPL-3.0 | Hugging Face (formato MXQv7) |
| Alternativas de la misma categoria | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demograficos ni de iluminacion en la model card; al ser un detector entrenado sobre WIDER FACE, puede presentar sesgos de rendimiento segun etnia, genero, edad, oclusion o condiciones de iluminacion, pero no hay datos publicados al respecto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en deteccion, el riesgo equivalente son falsos positivos y falsos negativos, no cuantificados en la informacion disponible.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente linguistico.
- Restricciones de licencia: GPL-3.0 es una licencia copyleft fuerte. El uso comercial es posible, pero cualquier distribucion de software que incorpore el modelo o trabajos derivados debe publicarse bajo la misma licencia y ofrecer el codigo fuente, lo que puede ser incompatible con productos propietarios.
- Dependencia de hardware propietario: el formato MXQv7 y el acelerador ARIES-RB limitan la portabilidad; no se documenta un camino de conversion a ONNX estandar ni a formatos ejecutables en GPU convencional, pese a la etiqueta `onnx` del repositorio.
- Traccion y soporte: el modelo tiene 3 descargas y 0 likes en Hugging Face, lo que sugiere un soporte limitado y una comunidad reducida; la documentacion disponible es escasa (sin parametros, sin dataset de entrenamiento detallado, sin latencias).
- Uso en produccion: la evaluacion se limita a un unico protocolo (hard AP en WIDER FACE val); no hay datos de robustez en dominios distintos (camaras de vigilancia, baja resolucion, vision nocturna) ni de calibracion de umbrales.
- Consideraciones legales: la deteccion de rostros esta sujeta a regulaciones de proteccion de datos (RGPD en la UE, entre otras); su uso en espacios publicos o para identificacion requiere base legal y evaluacion de impacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11m-face
- Repositorio del modelo base (yolo-face): https://github.com/akanametov/yolo-face
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLO11m_face
- Repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv
