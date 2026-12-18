# jacobwendling/malconv-antivirus

## Resumen

MalConv+ Antivirus es un clasificador binario de malware para ficheros PE de Windows (`.exe`, `.dll`) desarrollado por jacobwendling como proyecto de la asignatura CSIS 582. A diferencia de los antivirus basados en firmas o en analisis estatico de secciones, el modelo lee directamente los bytes en bruto del fichero, sin parsear su estructura interna, y emite una probabilidad de que el binario sea malicioso. Parte de la arquitectura MalConv de Raff et al. (2018) y anade mejoras en el embedding, la convolucion con compuertas y el pooling.

El modelo final, MalConv+, tiene 2.642.705 parametros entrenables, una longitud de entrada maxima de 1.048.576 bytes (1 MiB) y se distribuye con pesos en PyTorch (`model/model.pt`) junto a una aplicacion Gradio para arrastrar y soltar ficheros. Se entreno sobre un subconjunto limpio de DikeDataset con 9.932 ficheros (962 benignos y 8.970 maliciosos), con particiones agrupadas por familias para evitar fugas entre conjuntos.

Su relevancia practica esta en que demuestra que un detector basado en bytes crudos puede alcanzar buen rendimiento con menos de 3 millones de parametros, lo que permite ejecutarlo en CPU y en GPUs de consumo. No obstante, es un artefacto academico: no hay licencia declarada, el repositorio tiene 0 descargas y el desequilibrio de clases del dataset (9,3 muestras maliciosas por cada benigna) exige cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional sobre bytes crudos (MalConv+), con embedding de bytes, convolucion con compuertas de dos ramas y pooling max/mean |
| Parametros totales | 2.642.705 (modelo final MalConv+); 1.042.953 en la linea base MalConv |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.048.576 bytes (1 MiB) de entrada; cada byte `b` se convierte en el token `b + 1`, con relleno a 0 o truncado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la entrada son bytes de ficheros, no texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model/model.pt`) con configuracion en `model/config.json` |

## Arquitectura y entrenamiento

MalConv+ es una red convolucional 1D que opera directamente sobre la secuencia de bytes del fichero. El embedding proyecta los 257 valores posibles (256 bytes mas el token de relleno) a vectores de dimension 16, frente a los 8 de la linea base MalConv. La capa de convolucion con compuertas se divide en dos ramas: una con kernel 500 y stride 500, y otra con kernel 128 y stride 64, lo que permite capturar patrones a dos escalas distintas. El pooling combina maximo y media globales ignorando el relleno, y el clasificador es una MLP de 512 a 128 con dropout 0,3 hasta una unica salida logit.

El entrenamiento se realizo sobre 6.951 ficheros de entrenamiento (673 benignos, 6.278 maliciosos) procedentes de DikeDataset, tras descartar 1.971 documentos de Office, 12 ficheros con extension `.exe` que no eran programas y 8 con cabeceras PE corruptas. La perdida es `BCEWithLogitsLoss` con `pos_weight = n_benign / n_malware ≈ 0,107` para compensar el desequilibrio. Se aplico early stopping: mejor epoca 4 de 8 en MalConv+, con tasa de aprendizaje 0,001. El umbral de decision se fijo en 0,665, elegido como el mayor recall de validacion con una tasa de falsos positivos de validacion de como maximo el 1 %, asumiendo que un falso positivo es el error mas costoso en un antivirus. Los ficheros casi identicos (distancia TLSH <= 30) se agruparon en familias para que ninguna familia apareciera en mas de una particion. El entrenamiento se hizo en una GPU T4 de Google Colab.

## Capacidades

- Clasificacion binaria de ficheros PE de Windows (`.exe`, `.dll`) en malware o benigno, con probabilidad asociada.
- Deteccion basada en bytes crudos: no requiere parsear la estructura PE, por lo que funciona aunque las cabeceras esten manipuladas (si bien los ficheros con cabecera PE invalida se rechazan en la aplicacion).
- Gestion de entradas de hasta 1 MiB; los ficheros mayores se truncan.
- Aplicacion web con Gradio para arrastrar y soltar un fichero y obtener veredicto, probabilidad, tamano y SHA-256.
- Mensajes explicitos para ficheros vacios, no ejecutables o con cabecera PE danada.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un clasificador de un solo paso sobre bytes.

## Casos de uso

- Triaje previo en un pipeline de analisis de muestras: el modelo puede actuar como primer filtro sobre ficheros PE recien recibidos, descartando rapidamente los que tienen alta probabilidad de malware antes de pasar a analisis dinamico en sandbox, gracias a su inferencia sobre bytes crudos y a un coste computacional bajo.
- Clasificacion por lotes en un entorno aislado de Linux: con los pesos en `model/model.pt` y `model/config.json`, se puede ejecutar el modelo sobre directorios enteros de muestras sin abrir ni ejecutar ningun fichero, solo leyendo bytes.
- Demostracion educativa de deteccion basada en aprendizaje profundo: los notebooks `part1_data_exploration.ipynb` y `part2_model.ipynb` documentan el flujo completo de exploracion, limpieza, particion por familias, entrenamiento y evaluacion, utiles para cursos de seguridad o de machine learning.
- Investigacion sobre atajos en datasets de malware: el proyecto evalua explicitamente el riesgo de que tamano, entropia o el hecho de ser de 64 bits separen las clases, con pruebas adicionales sobre ficheros de 32 bits y de tamano emparejado; sirve como caso de estudio metodologico.
- Prototipo de herramienta de escritorio para un laboratorio: la aplicacion Gradio permite a un analista arrastrar un fichero y obtener veredicto, probabilidad y SHA-256, borrando la copia subida tras el escaneo.
- Punto de partida para modelos propios: al ser codigo abierto en el repositorio, se puede reentrenar MalConv+ sobre otro corpus de PE y ajustar el umbral segun la tasa de falsos positivos tolerable en el entorno de despliegue.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de test sobre 1.490 ficheros, pero el contenido proporcionado esta truncado en la columna de metricas: solo se ve el encabezado "Model | AUC | Balanced accurac...". No se dispone de los valores numericos, por lo que no se pueden reproducir aqui.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 2,64 millones de parametros en `float32`, los pesos ocupan aproximadamente 10 MB; el cuello de botella es la secuencia de entrada de hasta 1 MiB de bytes, que se procesa por tramos segun el stride de las convoluciones.
- GPU recomendadas: no se especifica ninguna en la documentacion; el entrenamiento se realizo en una T4 de Google Colab, lo que indica que una GPU de gama media es suficiente.
- GPU de consumo: el modelo cabe con holgura en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) y es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch (`model/model.pt`) y la aplicacion Gradio incluida (`python app/app.py`, con `--share` para enlace publico en Colab). No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MalConv+ (este) | 2.642.705 | 1 MiB de bytes crudos | CNN con compuertas sobre bytes | no disponible | Hugging Face, 0 descargas |
| MalConv (linea base, Raff et al., 2018) | 1.042.953 | bytes crudos | CNN con compuertas, una rama | no disponible en esta ficha | Paper arXiv:1710.09435 |
| MalConv variante (Krueger et al., 2018) | no disponible | bytes crudos | Mejoras sobre MalConv | no disponible en esta ficha | Paper arXiv:1804.04637 |

La comparativa se limita a las variantes de MalConv citadas en las etiquetas del repositorio; no se dispone de datos de rendimiento de ninguna de ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo de clases en el dataset: 8.970 ficheros maliciosos frente a 962 benignos (9,3 a 1), lo que puede sesgar el modelo hacia la clase malware y aumentar los falsos positivos en entornos reales.
- Riesgo de atajos: la propia model card reconoce que tamano, entropia y el hecho de ser de 64 bits separan las clases con facilidad en este dataset; el rendimiento puede degradarse en ficheros fuera de esa distribucion.
- Entrada truncada a 1 MiB: los binarios mayores pierden informacion y pueden clasificarse de forma poco fiable.
- Riesgo de alucinacion no aplica como tal, pero si el riesgo de falsos positivos y falsos negativos; el umbral 0,665 se optimizo para una tasa de falsos positivos de validacion <= 1 %, no para el equilibrio global.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion; debe contactarse con el autor antes de cualquier despliegue.
- Proyecto academico con 0 descargas y 0 likes: no hay evidencia de mantenimiento, soporte ni validacion independiente.
- Advertencia de seguridad del autor: reconstruir el dataset descarga malware real de DikeDataset; debe hacerse solo en Linux (Colab, maquina de laboratorio o VM aislada sin Wine), nunca en Windows ni en carpetas sincronizadas en la nube, y nunca ejecutando las muestras.
- El repositorio no contiene malware, solo codigo, hashes, etiquetas, caracteristicas numericas y pesos; cualquier uso que implique manejar las muestras debe hacerse en un entorno aislado.
- No hay soporte multilingue, de vision, de audio ni de agentes; no debe emplearse fuera de la tarea de clasificacion de ficheros PE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jacobwendling/malconv-antivirus
- DikeDataset: https://github.com/iosifache/DikeDataset
- Paper MalConv (Raff et al., 2018): https://arxiv.org/abs/1710.09435
- Paper variante MalConv (Krueger et al., 2018): https://arxiv.org/abs/1804.04637
