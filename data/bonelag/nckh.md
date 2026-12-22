# bonelag/NCKH

## Resumen

NCKH es un modelo de deteccion de objetos basado en la familia YOLO (etiquetado por el autor como yolo26) entrenado para detectar y localizar enfermedades en hojas de tomate a partir de fotografias tomadas en campo. Lo desarrolla el usuario `bonelag` como parte de un proyecto de investigacion cientifica estudiantil (NCKH, "Nghien cuu khoa hoc") y se publica en Hugging Face bajo licencia MIT.

El modelo parte de los pesos `yolo26s.pt` y se ha ajustado sobre el conjunto de datos `BuiTu07/tomato-leaf-disease-nckh`, con 597 imagenes de entrenamiento, 61 de validacion y 31 de test, todas capturadas en condiciones de campo. Distingue siete clases: `Early_Blight`, `Black_Spot`, `Late_Blight`, `Leaf_Mold`, `Bacterial_Spot`, `Target_Spot` y `Healthy`.

Su relevancia es practica: ofrece un detector ligero, ejecutable en GPU de consumo (el entrenamiento de 100 epocas se completo en unos 18 minutos en una RTX 5060) y con inferencia de pocos milisegundos por imagen, orientado a diagnostico fitosanitario asistido en agricultura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia ultralytics, etiquetada como yolo26); variante `s` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | vietnamita (`vi`) en documentacion y etiquetas |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `models/base/yolo26s.pt`, `models/trained/best.pt`, `models/trained/last.pt` |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia YOLO implementado con la libreria `ultralytics`. El autor indica que el punto de partida es `yolo26s.pt` y que el ajuste fino se realizo durante 100 epocas sobre el conjunto de datos `BuiTu07/tomato-leaf-disease-nckh`, empleando la particion de campo (597 imagenes de entrenamiento, 61 de validacion y 31 de test). El repositorio incluye `args.yaml`, `results.csv` y `results.png` con la configuracion y la curva de entrenamiento.

No se documentan detalles sobre la composicion exacta del dataset, tecnicas de aumento de datos ni si hubo etapas de preentrenamiento adicionales. El autor senala que otros subconjuntos del dataset (`PlantDoc_Tomato_YOLO` con 746 imagenes, `PlantVillage_YOLO` con 15.079 imagenes y `PlantWild_Tomato_Raw` con 902 imagenes) no se incorporaron al entrenamiento por requerir una revision y sincronizacion previa de etiquetas.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica regiones de hoja de tomate afectadas por enfermedad.
- Clasificacion en siete clases: `Early_Blight`, `Black_Spot`, `Late_Blight`, `Leaf_Mold`, `Bacterial_Spot`, `Target_Spot` y `Healthy`.
- Inferencia rapida: el autor reporta pocos milisegundos por imagen en GPU.
- Ejecucion en entornos de notebook: incluye un notebook para Google Colab y Kaggle (`notebooks/train_yolo26_colab.ipynb`) con modo `run` y modo de entrenamiento.
- Interfaz web de demostracion mediante Gradio (`app.py`), con despliegue temporal en `.gradio.live`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes; es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Diagnostico asistido en campo: un agricultor fotografia una hoja con el movil y el modelo devuelve las regiones afectadas y la clase de enfermedad, lo que permite decidir un tratamiento inicial sin esperar a un tecnico.
- Aplicacion movil o web de demostracion: el `app.py` con Gradio permite desplegar una interfaz de subida de imagen en minutos, util para talleres de formacion o validacion con usuarios finales.
- Monitorizacion en invernadero: integrado en un pipeline que procesa imagenes capturadas periodicamente por camaras fijas, el modelo puede marcar la aparicion de focos de `Late_Blight` o `Leaf_Mold`, enfermedades que el autor senala como las mejor detectadas.
- Triaje en laboratorio fitosanitario: como primera pasada sobre lotes de fotografias para priorizar las muestras que requieren revision humana, aprovechando la inferencia de pocos milisegundos por imagen.
- Investigacion agronomica y docencia: el repositorio incluye 31 imagenes de campo y ejemplos con predicciones dibujadas, lo que facilita reproducir el experimento y comparar resultados en trabajos academicos.
- Base para ampliacion del propio modelo: al estar bajo licencia MIT y con los scripts de entrenamiento incluidos, otros equipos pueden reanudar el entrenamiento con `last.pt` e incorporar los subconjuntos de datos pendientes (`PlantVillage_YOLO`, `PlantDoc_Tomato_YOLO`).
- Sistemas de alerta temprana en explotaciones: combinado con un servidor de inferencia, el modelo puede generar avisos cuando la proporcion de detecciones de una clase concreta supera un umbral en una parcela.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (mAP, precision, recall) en la informacion disponible. El autor indica unicamente que, sobre imagenes de campo no vistas durante el entrenamiento, el modelo mantiene aproximadamente un 70 % de precision de deteccion general, y que las clases `Early_Blight`, `Bacterial_Spot` y `Target_Spot` presentan mas omisiones por escasez de muestras. Los archivos `results.csv` y `confusion_matrix_normalized.png` del repositorio contienen las metricas detalladas por epoca y la matriz de confusion, pero sus valores no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la variante `s` de YOLO, es esperable que quepa en cualquier GPU con 4 GB o mas.
- GPU recomendadas: el autor entreno en una RTX 5060; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: si, segun el entrenamiento realizado en RTX 5060.
- Opciones de despliegue: libreria `ultralytics` (inferencia en Python), Gradio (`app.py`) y ejecucion en Google Colab o Kaggle mediante el notebook incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor reporta "pocos milisegundos por imagen" en maquina con tarjeta grafica; no se proporcionan cifras de throughput ni latencia en CPU.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la informacion disponible. Como referencia de categoria, podrian considerarse otros detectores YOLO ajustados a fitopatologia o los propios pesos base de la familia YOLO, pero no hay cifras en la informacion facilitada para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonelag/NCKH | no disponible | no aplica | ~70 % de deteccion en campo segun el autor | MIT | Hugging Face |
| Alternativas YOLO para enfermedades de plantas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Clases con pocas muestras: `Early_Blight`, `Bacterial_Spot` y `Target_Spot` se omiten con frecuencia segun el propio autor.
- Precision limitada: alrededor del 70 % de deteccion general en imagenes de campo no vistas, insuficiente para uso clinico o decisiones agronomicas sin supervision humana.
- Entrenamiento parcial: solo se uso el subconjunto de campo (597 imagenes); los conjuntos mas grandes del dataset no se incorporaron por desajustes de etiquetas.
- Dominio restringido: disenado para hojas de tomate fotografiadas en campo; no se ha validado en otras especies, condiciones de iluminacion extremas ni imagenes de laboratorio.
- Idioma: la documentacion y las etiquetas estan en vietnamita; no hay version en castellano.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y sin soporte del autor.
- Sin metricas publicadas: no hay mAP ni curvas precision-recall en la informacion disponible, lo que dificulta una evaluacion objetiva frente a alternativas.
- Modelo de vision: no procesa texto ni mantiene contexto conversacional; cualquier uso como asistente requiere envolverlo en una aplicacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bonelag/NCKH
- Dataset de entrenamiento: https://huggingface.co/datasets/BuiTu07/tomato-leaf-disease-nckh
- Notebook de entrenamiento y ejecucion: https://huggingface.co/bonelag/NCKH/blob/main/notebooks/train_yolo26_colab.ipynb
- Apertura directa en Google Colab: https://colab.research.google.com/#fileId=https://huggingface.co/bonelag/NCKH/blob/main/notebooks/train_yolo26_colab.ipynb
- Apertura directa en Kaggle: https://www.kaggle.com/kernels/welcome?src=https://huggingface.co/bonelag/NCKH/resolve/main/notebooks/train_yolo26_colab.ipynb
