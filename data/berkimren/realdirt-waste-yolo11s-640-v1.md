# berkimren/realdirt-waste-yolo11s-640-v1

## Resumen

`realdirt-waste-yolo11s-640-v1` es un modelo de deteccion de objetos basado en YOLO11S (variante "small" de Ultralytics) entrenado por el usuario berkimren para detectar residuos sobre una cinta transportadora de una planta de reciclaje. Clasifica tres categorias: botellas de plastico (`plast_bot`), bolsas de plastico (`plast_bag`) y carton (`carton`). Parte de pesos preentrenados en COCO y se afina a 640 px durante hasta 100 epocas en una sola GPU.

El modelo resuelve un problema acotado de vision artificial industrial: la identificacion y localizacion en tiempo real de residuos en flujos de material reciclable. Su interes practico radica en que sirve como linea base reproducible (baseline) sobre el dataset publico RealDirt (CC BY 4.0, DOI 10.5281/zenodo.12517610), lo que permite comparar variantes de arquitectura, resolucion o estrategias de aumento de datos con una referencia comun. El rendimiento es modesto pero suficiente para prototipado y para medir mejoras incrementales frente a esta linea base.

La relevancia actual es limitada: se trata de un modelo recien publicado, con cero descargas y cero likes, y valores de mAP que dejan margen claro de mejora, especialmente en la clase carton (AP@50 de 25,1 %). Es, por tanto, un punto de partida experimental y no un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detector one-stage basado en CNN; sin datos detallados de capas en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch/Ultralytics; no se declaran exportaciones ONNX, TensorRT ni GGUF) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics, PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante small (`YOLO11S`), un detector de objetos one-stage propio de Ultralytics. Se inicializa desde pesos preentrenados en COCO y se afina para la tarea especifica de deteccion de residuos a una resolucion de entrada de 640 px, con un maximo de 100 epocas y un unico dispositivo GPU. La model card no detalla hiperparametros adicionales (batch size, learning rate, funcion de perdida, estrategias de aumento de datos ni optimizador).

El dataset de entrenamiento es `berkimren/realdirt-waste-yolo`, derivado de RealDirt (v1, 2024), orientado a deteccion de residuos. La model card indica que la composicion y los splits del dataset estan definidos en el repositorio enlazado, aunque el detalle no aparece en la informacion proporcionada. El entrenamiento se ejecuto en la plataforma EVREN. No se referencia ningun proceso de RLHF, DPO ni ajuste por preferencias, ya que no aplica a un detector de objetos. Tampoco se describen innovaciones tecnicas propias del autor: se trata de un afino estandar sobre la arquitectura YOLO11 y la receta de Ultralytics.

## Capacidades

- Deteccion de objetos en imagen con salida de cajas delimitadoras y clase (3 clases: `plast_bot`, `plast_bag`, `carton`).
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Localizacion y clasificacion de residuos sobre cinta transportadora, segun el dataset de entrenamiento.
- Compatible con el ecosistema Ultralytics (prediccion, validacion y potencial exportacion a otros formatos mediante las utilidades de la libreria, aunque no se incluyen artefactos exportados en el repositorio).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision-lenguaje ni audio.
- No dispone de modo "thinking" ni etiquetas think; es un detector puro.

## Casos de uso

- Clasificacion de residuos en cinta transportadora de planta de reciclaje: el detector localiza botellas, bolsas y carton en cada fotograma y permite activar actuadores de separacion (soplos de aire, brazos roboticos) en funcion de la clase detectada. Es el escenario para el que fue entrenado, aunque el mAP actual (51,2 % a 50) exige validacion exhaustiva antes de automatizar.
- Linea base para experimentacion en vision industrial: investigadores que trabajen con el dataset RealDirt pueden usar este modelo como referencia para medir la ganancia de variantes de mayor tamano (YOLO11M/L), resoluciones superiores, tecnicas de aumento de datos o mejoras en el pipeline de etiquetado.
- Auditoria de calidad de cintas de reciclaje: combinando las detecciones con un contador simple se obtiene la proporcion estimada de plasticos frente a carton en un lote, util para informes de trazabilidad.
- Deteccion de contaminantes en residuos preclasificados: las clases `plast_bot` y `plast_bag` permiten marcar presencia de plasticos en flujos que deberian contener solo carton, como control de calidad rapido.
- Prototipo de aplicacion movil o embebida de reciclaje asistido: al ser un YOLO11S de 640 px, puede exportarse a formatos ligeros (ONNX, TensorRT, NCNN mediante Ultralytics) y desplegarse en dispositivos con GPU integrada para demos de clasificacion en punto de recogida.
- Generacion de datos etiquetados asistida: usar las detecciones de alta confianza del modelo para preetiquetar imagenes nuevas de planta y acelerar el ciclo de ampliacion del dataset, revisando manualmente los falsos positivos.
- Monitorizacion de atascos o acumulaciones: la deteccion de multiples instancias de una misma clase en una region puede usarse como senal de acumulacion de bolsas de plastico en la cinta, si previamente se calibra con datos reales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y el model-index (no verificados de forma independiente). El conjunto de evaluacion corresponde al dataset "Waste detection on a recycling-plant conveyor (3 classes)" (`berkimren/realdirt-waste-yolo`).

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,51182 (51,2 %) |
| box mAP@50-95 | 0,37427 (37,4 %) |
| Precision (box) | 59,0 % |
| Recall (box) | 52,8 % |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| `plast_bot` | 72,1 % | 75,8 % | 64,7 % |
| `plast_bag` | 56,4 % | 55,6 % | 55,6 % |
| `carton` | 25,1 % | 44,1 % | 38,5 % |

No se proporcionan resultados comparativos con otros modelos ni en otros conjuntos (COCO, HumanEval, GSM8K, etc. no aplican o no estan disponibles).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Un YOLO11S a 640 px en FP32 suele requerir del orden de 1-2 GB de VRAM por lote pequeno, pero este dato debe medirse; no aparece en la informacion proporcionada.
- GPU recomendadas: no se especifican. El entrenamiento se realizo en 1 GPU durante hasta 100 epocas, segun la model card.
- Cabe en GPU de consumo: previsiblemente si (tarjetas tipo RTX con 6-8 GB), dado el tamano small y la resolucion 640 px, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: inferencia mediante la libreria `ultralytics` cargando `best.pt`. No se incluyen artefactos exportados ni configuraciones para vLLM, TGI, llama.cpp u Ollama (no aplican a un detector YOLO). Exportaciones a ONNX/TensorRT/etc. se delegarian en las utilidades de Ultralytics, no probadas por el autor en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de la misma familia (Ultralytics YOLO11), cabe senalar los modelos YOLO11N, YOLO11M y YOLO11L, pero no se dispone de sus resultados en el mismo dataset para comparar.

| Modelo | Parametros | Contexto / entrada | mAP (dataset waste) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| realdirt-waste-yolo11s-640-v1 | no disponible | 640 px | 51,2 % mAP@50 / 37,4 % mAP@50-95 | AGPL-3.0 | Hugging Face (0 descargas) |
| YOLO11N (Ultralytics, COCO) | no disponible | 640 px | no disponible | AGPL-3.0 | Repositorio Ultralytics |
| YOLO11M / YOLO11L (Ultralytics, COCO) | no disponible | 640 px | no disponible | AGPL-3.0 | Repositorio Ultralytics |

## Limitaciones y advertencias

- Rendimiento limitado: mAP@50 de 51,2 % y precision de 59,0 %; el recall de 52,8 % implica que aproximadamente la mitad de los objetos reales no se detectan. La clase `carton` es especialmente debil (AP@50 de 25,1 %).
- Sesgos conocidos: no disponibles. Al haberse entrenado solo con imagenes del dataset RealDirt, es probable que generalice mal fuera de la distribucion de ese conjunto (condiciones de iluminacion, angulo de camara o tipo de cinta), pero no hay evidencia publicada.
- Riesgo de alucinacion: aplica el de cualquier detector; en el angulo practico, puede producir falsos positivos y falsos negativos. La clase `carton` y los objetos ocluidos son candidatos principales a errores.
- Dominio muy acotado: no detecta categorias fuera de las tres clases entrenadas ni objetos en escenas distintas a la cinta de reciclaje.
- Sin capacidades de lenguaje ni de vision general: no procesa texto, no responde preguntas y no incluye informacion sobre idiomas.
- Restricciones de licencia para uso comercial: los pesos son AGPL-3.0 al derivar del codigo de Ultralytics. El uso comercial exige una licencia Enterprise de Ultralytics segun la model card. El dataset de entrenamiento es CC BY 4.0 y requiere citar a los autores (Ershov, Lysenko, Karasev y Startsev, 2024).
- Tamano del repositorio informado como 0,0 GB: conviene verificar que el archivo `best.pt` se haya subido correctamente antes de integrarlo en un pipeline.
- No verificado: las metricas del model-index aparecen con `verified: false`; conviene reproducir la validacion en el conjunto de test antes de tomar decisiones de despliegue.
- Uso en produccion: con estos valores y sin validacion externa, el modelo es adecuado solo como linea base o demo, no como pieza critica de un sistema industrial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/realdirt-waste-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/realdirt-waste-yolo
- DOI del dataset RealDirt (Zenodo): https://doi.org/10.5281/zenodo.12517610
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/realdirt-geri-donusum-tesisinde-atik-tespiti-yolo11s
