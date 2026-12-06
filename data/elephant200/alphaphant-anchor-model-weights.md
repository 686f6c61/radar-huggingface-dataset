# Elephant200/alphaphant-anchor-model-weights

## Resumen

Alphaphant ear-anchor es un modelo de deteccion de keypoints basado en YOLO26n-pose, desarrollado por el usuario Elephant200 como componente del proyecto Alphaphant, un sistema de re-identificacion de elefantes a partir de fotografias. Su funcion concreta es localizar los dos puntos de anclaje (inferior y superior) donde la oreja de un elefante se une a la cabeza, trabajando siempre sobre un recorte de oreja previamente delimitado por SAM3. No es un modelo de lenguaje ni un modelo generativo: es un detector de puntos clave de proposito muy especifico dentro de un pipeline de vision por computador para vida salvaje.

El modelo resuelve un subproblema critico de la re-identificacion: normalizar la geometria de la oreja para que las comparaciones entre individuos sean invariantes a la pose y al encuadre. Al disponer de dos anclas anatomicas estables, el sistema puede rectificar el recorte antes de extraer descriptores de identidad. Es relevante porque demuestra como un modelo pequeno de la familia YOLO, afinado con datos especificos de dominio y pseudoetiquetado controlado, puede alcanzar precision subporcentual en una tarea de landmark detection con muy pocos datos manuales.

El modelo se publica con pesos en formato PyTorch (weights.pt), libreria Ultralytics 8.4.87 y licencia AGPL-3.0. No se dispone de informacion sobre parametros totales, longitud de contexto (no aplica) ni idiomas soportados (no aplica a un detector visual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-pose (Ultralytics), deteccion de keypoints sobre recorte de oreja |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos .pt; compatible con exportacion Ultralytics a ONNX, TensorRT, etc.) |
| Idiomas soportados | no aplica (modelo visual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), cargable con Ultralytics |

## Arquitectura y entrenamiento

El modelo parte de pesos COCO-pretrained de Ultralytics YOLO26 en su variante n-pose (la mas pequena de la familia), y se afina para predecir dos keypoints en el orden `[lower, upper]` en coordenadas del recorte de entrada. La entrada es un recorte de oreja generado por SAM3 a partir de la imagen original; la salida son las coordenadas de los dos puntos de anclaje sobre ese recorte. El pipeline completo Alphaphant encadena deteccion de oreja (SAM3), este modelo de anclas y una etapa posterior de re-identificacion.

El entrenamiento se realizo con Ultralytics 8.4.87 sobre la base de fotografias de Elephants Alive (no publica). El conjunto combina 441 orejas etiquetadas a mano de 371 elefantes y 4.236 orejas de 660 elefantes etiquetadas por un modelo profesor entrenado con las primeras. Las pseudoetiquetas solo se aceptaron si superaban comprobaciones automaticas de consistencia: proximidad al contorno de oreja de SAM3 y coherencia de los puntos bajo entradas espejadas. Ninguno de los elefantes del benchmark de retencion del paper de Alphaphant se uso en entrenamiento ni en test, lo que refuerza la validez de la evaluacion.

## Capacidades

- Deteccion de dos keypoints anatomicos (anclaje inferior y superior de la oreja) sobre recortes de oreja de elefante.
- Salida en coordenadas del recorte, con orden fijo `[lower, upper]`, lo que simplifica la integracion en pipelines.
- Seleccion de la deteccion de mayor confianza mediante `result.boxes.conf.argmax()`.
- Integracion nativa con el ecosistema Ultralytics (prediccion, exportacion, validacion).
- Uso como etapa de normalizacion geometrica dentro de un sistema mayor de re-identificacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector visual especializado.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Re-identificacion de elefantes en estudios de poblacion: el modelo proporciona las anclas necesarias para rectificar la oreja antes de comparar descriptores, permitiendo identificar individuos a lo largo del tiempo con independencia de la pose.
- Monitorizacion de fauna con camaras trampa: integrado tras un detector de orejas tipo SAM3, permite procesar lotes de imagenes y extraer landmarks de forma automatica para censos.
- Conservacion y seguimiento de individuos: al normalizar la geometria de la oreja, facilita el seguimiento de animales concretos en bases de datos fotograficas de organizaciones como Elephants Alive.
- Curacion de datasets de vida salvaje: el modelo puede preetiquetar orejas para revision humana, acelerando la anotacion de nuevos individuos.
- Investigacion en vision por computador aplicada a biologia: sirve como referencia de landmark detection con pseudoetiquetado controlado y validacion por consistencia.
- Despliegue en dispositivos de borde: al ser la variante n de YOLO26-pose, es candidato a inferencia en GPU de consumo o hardware embebido tras exportacion a ONNX o TensorRT.
- Automatizacion de pipelines de fotografia de campo: permite encadenar deteccion de oreja, anclaje y extraccion de caracteristicas sin intervencion manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error mediano, punto inferior | 0,86 % de la distancia entre ambos puntos |
| Error mediano, punto superior | 0,70 % de la distancia entre ambos puntos |
| Conjunto de test | 341 orejas etiquetadas a mano de 86 elefantes no vistos en entrenamiento |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de la variante n de YOLO26-pose, la huella es reducida y cabe previsiblemente en GPU de consumo, aunque no se confirma cifra concreta.
- GPU recomendadas: no especificadas por el autor; por tamano de la variante n, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es suficiente.
- Cabe en GPU de consumo: muy probablemente si, al ser la variante mas pequena de la familia, aunque no se aporta medicion.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT y otros formatos soportados por la libreria; no se mencionan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alphaphant ear-anchor (YOLO26n-pose) | Detector de keypoints de oreja de elefante | 2 (lower, upper) | AGPL-3.0 | Hugging Face |
| YOLO26n-pose base (Ultralytics) | Detector de pose humano generico | 17 (COCO) | AGPL-3.0 | Ultralytics |
| SAM3 | Segmentacion promptable | no aplica | no disponible en la informacion | Repositorio Facebook Research |

No se dispone de comparativas cuantitativas con otros modelos de landmark detection especificos de fauna en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo funciona sobre recortes de oreja de elefante generados por SAM3; no es un detector general.
- Dependencia del pipeline: la calidad del recorte de entrada condiciona la precision de los keypoints.
- Datos de entrenamiento no publicos (base de Elephants Alive), lo que limita la reproducibilidad completa del entrenamiento.
- Posibles sesgos hacia la distribucion de imagenes de esa base de datos (iluminacion, angulos, individuos), con riesgo de degradacion en condiciones distintas.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede restringir el uso comercial cerrado; revisar antes de integrar en productos propietarios.
- No se han publicado metricas de robustez ante oclusiones, movimiento o baja resolucion.
- Riesgo de falsos positivos si el recorte no contiene una oreja valida; conviene umbral de confianza y validacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elephant200/alphaphant-anchor-model-weights
- Repositorio del proyecto Alphaphant: https://github.com/Elephant200/alphaphant
- Paper de Alphaphant (referenciado en la model card): https://github.com/Elephant200/alphaphant
- SAM3 (Facebook Research): https://github.com/facebookresearch/sam3
- Ultralytics YOLO26 (modelo base): https://huggingface.co/Ultralytics/YOLO26
