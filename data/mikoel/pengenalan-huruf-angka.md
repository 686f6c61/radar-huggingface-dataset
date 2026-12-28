# mikoel/pengenalan-huruf-angka

## Resumen

`mikoel/pengenalan-huruf-angka` es un modelo de clasificacion de imagenes para reconocimiento optico de caracteres (OCR) de digitos 0-9 y letras mayusculas A-Z, desarrollado por el usuario mikoel (Kelompok 9, asignatura de Reconocimiento de Patrones, Informatica UTY, Indonesia). A diferencia de los modelos neuronales habituales, se trata de un pipeline clasico de vision por computador construido con scikit-learn: extraccion de caracteristicas HOG (Histogram of Oriented Gradients), reduccion de dimensionalidad mediante PCA y clasificacion con una maquina de vectores soporte (SVM).

El modelo resuelve un problema acotado pero frecuente en digitalizacion documental: leer caracteres impresos sobre fondo uniforme. Alcanza un 97,6 % de exactitud sobre 4.140 imagenes procedentes de 115 fuentes tipograficas no vistas durante el entrenamiento, segun declara el autor. Se distribuye como artefacto joblib de 0,0 GB (repo vacio o practicamente vacio en el momento de la consulta), con licencia MIT y soporte declarado unicamente para indonesio en los metadatos.

Su relevancia es limitada frente a los OCR basados en transformer, pero resulta ilustrativa como referencia de linea base ligera: no requiere GPU, el modelo puede cargarse con joblib y su licencia MIT permite uso comercial sin restricciones. La descarga y los likes registrados son 0, lo que indica un proyecto academico sin adopcion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico: HOG + PCA + SVM (scikit-learn) |
| Parametros totales | No disponible (no es una red neuronal con parametros entrenables en el sentido habitual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | id (indonesio, declarado en metadatos) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de vision por computador. Cada imagen de entrada se describe con descriptores HOG, que capturan la distribucion de orientaciones de gradiente en celdas locales; a continuacion una etapa PCA proyecta esos vectores a un subespacio de menor dimension, y finalmente un clasificador SVM (tipo de kernel y valores de C no disponibles) asigna la clase entre los 36 posibles (10 digitos y 26 letras mayusculas).

El entrenamiento se realizo sobre el dataset publico "Standard OCR dataset" alojado en Kaggle, publicado bajo licencia CC0. El autor informa de una exactitud del 97,6 % evaluada sobre 4.140 imagenes de 115 fuentes tipograficas que no aparecen en el conjunto de entrenamiento, lo que sugiere una division por fuente tipografica para medir generalizacion a tipografias nuevas. No se documenta el numero de imagenes de entrenamiento, la composicion exacta del dataset, ni si hubo ajuste de hiperparametros. La version registrada de la libreria es scikit-learn 1.10.0.

## Capacidades

- Clasificacion de imagenes de un unico caracter recortado en una de 36 clases: digitos 0-9 y letras mayusculas A-Z.
- Extraccion de caracteristicas HOG y reduccion con PCA integradas en el pipeline serializado.
- Inferencia en CPU con dependencias minimas (scikit-learn, joblib, scikit-image u OpenCV para el preprocesado HOG).
- No dispone de generacion de texto, razonamiento, codigo, vision semantica ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso ni modo de pensamiento (etiquetas think inexistentes).
- Sin capacidades multilingues mas alla del reconocimiento de caracteres ASCII en mayusculas.

## Casos de uso

- Digitalizacion de formularios sencillos: recorte de casillas con un caracter y clasificacion individual; el SVM devuelve la etiqueta directamente sobre imagenes de fondo liso, que es el dominio para el que fue entrenado.
- Linea base en proyectos academicos de OCR: sirve como referencia para comparar la exactitud de un pipeline HOG+PCA+SVM frente a un CNN o un OCR comercial sin entrenar nada.
- Preprocesado de codigos cortos impresos: lectura de codigos alfanumericos en etiquetas sobre fondo plano (por ejemplo, codigos de inventario), siempre que la segmentacion previa de caracteres se realice con umbralizacion.
- Prototipado en entornos sin GPU: al ser un artefacto scikit-learn, se ejecuta en cualquier CPU y puede desplegarse en una funcion lambda o un contenedor minimo sin acelerador.
- Validacion de canalizacion de vision: el pipeline completo (segmentacion, extraccion HOG, clasificacion) permite ensenar o depurar cada etapa de forma aislada por ser determinista.
- Clasificacion de FUENTES de digitos en contextos educativos: lectura de digitos manuscritos escaneados no es su dominio; solo es adecuado para caracteres impresos y erectos.

## Benchmarks y rendimiento

El unico dato publicado en la model card es la exactitud declarada por el autor:

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Exactitud (accuracy) | 97,6 % | 4.140 imagenes de 115 fuentes tipograficas no vistas en entrenamiento |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y estos no aplican a un clasificador de imagenes.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna. El cuello de botella es el calculo de HOG sobre CPU.
- Cabe en cualquier CPU domestica o servidor sin acelerador; el coste depende del tamano de las imagenes de entrada.
- Despliegue: carga directa con `joblib.load` dentro de un script de Python con scikit-learn; no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Se espera del orden de milisegundos por imagen en CPU para imagenes pequenas de un caracter, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Enfoque | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| mikoel/pengenalan-huruf-angka | HOG + PCA + SVM (scikit-learn) | 36 (0-9, A-Z) | MIT | Hugging Face, joblib |
| Tesseract OCR (LSTM) | Red LSTM + segmentacion de lineas | Alfabeto completo, multiples idiomas | Apache 2.0 | Instalable via apt/pip |
| EasyOCR (CRNN + detector) | CNN + RNN/CTC | Multiples alfabetos | Apache 2.0 | Paquete PyPI |
| PaddleOCR | Deteccion + reconocimiento (CRNN, SVTR) | Multiples alfabetos | Apache 2.0 | Paquete PyPI |

No se dispone de comparativas cuantitativas publicadas entre este modelo y las alternativas citadas en la informacion disponible. En la practica, Tesseract y EasyOCR ofrecen mayor cobertura de alfabetos y entradas (lineas, paginas completas), mientras que este modelo se restringe a un caracter recortado y erecto.

## Limitaciones y advertencias

- Dominio muy restringido: solo caracteres impresos, erectos y sobre fondo plano. Imagenes rotadas, con ruido, iluminacion no uniforme o texto manuscrito probablemente degraden la exactitud de forma severa.
- Confusion documentada entre la letra O y el digito 0, segun el propio autor.
- Sin evaluacion de sesgos: no hay analisis de rendimiento por fuente tipografica, grosor de trazo ni resolucion.
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea silenciosa: el SVM siempre asigna una de las 36 clases aunque la imagen no contenga un caracter.
- El repositorio tiene un tamano registrado de 0,0 GB y 0 descargas; verificar la disponibilidad real de los archivos joblib antes de integrarlo en un proyecto.
- Licencia MIT permite uso comercial y modificacion, pero no hay garantia de soporte ni mantenimiento.
- No dispone de segmentacion de palabras ni de lineas: el usuario debe recortar cada caracter antes de la inferencia.
- Idioma declarado "id", aunque el reconocimiento se limita a caracteres ASCII mayusculas y digitos, por lo que el idioma es practicamente irrelevante en la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikoel/pengenalan-huruf-angka
- Dataset de entrenamiento (Standard OCR dataset): https://www.kaggle.com/datasets/preatcher/standard-ocr-dataset
