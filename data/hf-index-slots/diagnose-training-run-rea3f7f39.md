# hf-index-slots/diagnose-training-run-rea3f7f39

## Resumen

`work-order-lora` es un adaptador LoRA publicado en Hugging Face bajo el identificador `hf-index-slots/diagnose-training-run-rea3f7f39`. Se trata de un ajuste fino sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer decoder-only de 135 millones de parametros, orientado a una tarea muy concreta: transformar el texto libre de un informe de mantenimiento de una vivienda en una linea de orden de trabajo con formato fijo (`WO|unidad|zona|codigo de averia|prioridad`).

La tarea combina copia literal de campos (la vivienda y el electrodomestico o elemento afectado aparecen tal cual en el informe) con una recuperacion de codigos que el modelo debe deducir a partir de tablas del sistema de ticketing, presumiblemente incluidas en el contexto de entrenamiento o en el propio prompt. El resultado es una linea estructurada con separador de tuberia, lo que permite integrarla directamente en un pipeline de gestion de incidencias.

Su relevancia es de tipo practico y de bajo coste: el autor indica que el entrenamiento completo se ejecuta en unos seis minutos con dos nucleos de CPU sobre un fichero `data/train.jsonl`, lo que lo convierte en un ejemplo reproducible de adaptacion de un modelo pequeno a una tarea de extraccion estructurada. No obstante, la ficha del repositorio no publica informacion sobre licencia, idiomas, benchmarks ni metricas de evaluacion mas alla de la funcion de scoring de coincidencia exacta que ejecuta el script de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el modelo base tiene 135 millones de parametros; el tamano del adaptador LoRA no se detalla) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio describe un directorio `output_dir` generado por `train.py`; no se especifica el formato de los ficheros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer autoregresivo de 135 millones de parametros con plantilla de chat instructiva. La adaptacion LoRA anade matrices de bajo rango a las capas del modelo base, de modo que el entrenamiento solo actualiza esos parametros adicionales. El procedimiento de entrenamiento se invoca con `python train.py --config config.yaml`, consume `data/train.jsonl` y escribe los artefactos en `output_dir`; el autor indica que el proceso tarda aproximadamente seis minutos en dos nucleos de CPU.

Los datos de entrenamiento son un export del sistema de ticketing en formato JSON Lines, con un objeto por linea de la forma `{"input": report, "output": work-order line}`. La evaluacion durante el entrenamiento usa coincidencia exacta sobre `data/eval.jsonl`. La inferencia se realiza con `python infer.py <output_dir> "<report>"`, pasando el informe como unico mensaje de usuario de la plantilla de chat y empleando decodificacion greedy. No se informa del numero de tokens de entrenamiento, de la composicion del dataset, ni de si se aplico RLHF, DPO u otra fase de alineamiento o de decodificacion especulativa.

## Capacidades

- Generacion de texto estructurado con un formato de salida estricto separado por barras verticales: `WO|unidad|zona|codigo de averia|prioridad`.
- Extraccion de entidades literales del informe de entrada, en particular la unidad (por ejemplo, `20A`) y el elemento afectado (por ejemplo, `ceiling-light`).
- Clasificacion a partir de tablas de referencia: asignacion de zona (`W4` en el ejemplo), codigo de averia (`GN-31` en el ejemplo) y prioridad (`P1` en el ejemplo), deducidas de las filas del sistema de ticketing.
- Normalizacion de la prioridad expresada en lenguaje natural (por ejemplo, "Priority: urgent") a un codigo de prioridad.
- Capacidad multilingue: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible; la tarea descrita es una transformacion de un solo salto.
- Modo de razonamiento explicito: no disponible; no se mencionan etiquetas think en la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Canalizacion de incidencias de mantenimiento a ticketing: el modelo recibe el texto de un informe de un inquilino y devuelve la linea de orden de trabajo que acepta el sistema, incluida la unidad, la zona, el codigo de averia y la prioridad, eliminando la introduccion manual de los campos.
- Clasificacion automatica de averias por codigo: el modelo aprende a mapear descripciones en lenguaje natural ("The ceiling light in the bathroom is making a loud noise") a codigos internos como `GN-31`, util para normalizar categorias en un helpdesk de propiedad inmobiliaria.
- Enrutamiento por zona y prioridad: a partir de la salida estructurada, un sistema de asignacion puede dirigir la orden al tecnico responsable de la zona `W4` con la prioridad `P1` sin intervencion humana.
- Extraccion de campos en un formulario de entrada: la salida con separador de tuberia se puede parsear trivialmente para rellenar filas de una base de datos o de una hoja de calculo a partir de correos o mensajes en texto libre.
- Prototipado y coste minimo en CPU: el entrenamiento de unos seis minutos en dos nucleos de CPU permite iterar sobre la plantilla de salida o sobre las tablas de codigos sin GPU, util para validar un flujo de datos antes de escalar a un modelo mayor.
- Evaluacion de formatos de extraccion estructurada: el repositorio sirve como referencia reproducible para medir la tasa de coincidencia exacta de un modelo de 135 millones de parametros en una tarea de conversion a registro estructurado.
- Anonimizacion o preprocesado de informes: al sustituir el texto libre por una linea de codigos, se reduce la exposicion de texto no estructurado en el sistema receptor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona unicamente que el script de entrenamiento puntua coincidencia exacta sobre `data/eval.jsonl`, pero no se incluyen las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia del modelo base de 135 millones de parametros, la inferencia en precision de 16 bits ocupa del orden de 0,3 GB de pesos, y en cuantizaciones de 4 a 8 bits, menos de 0,2 GB; no obstante, estos valores no proceden de la ficha del modelo.
- GPU recomendadas: no disponibles. El autor ejecuta el entrenamiento en dos nucleos de CPU, lo que indica que no se requiere GPU ni para entrenar ni para inferir en este caso.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; por tamano del modelo base cabria en cualquier GPU de consumo, pero no se aporta medicion.
- Opciones de despliegue: el repositorio proporciona `infer.py`, que carga la carpeta indicada en `output_dir`, aplica la plantilla de chat con el informe como unico mensaje de usuario y usa decodificacion greedy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El unico dato temporal publicado es el del entrenamiento completo, unos seis minutos en dos nucleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| work-order-lora (este repositorio) | Base de 135 M + LoRA | No disponible | Extraccion estructurada a linea de orden de trabajo | No disponible | Publicado en Hugging Face |
| SmolLM2-135M-Instruct | 135 M | No disponible en la ficha proporcionada | Instrucciones generales | No disponible en la ficha proporcionada | Modelo base sobre el que se aplica el LoRA |
| Modelos similares de extraccion NER o relacional | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; la unica referencia solida es el modelo base `SmolLM2-135M-Instruct`, del que no se detallan cifras en esta ficha.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica la licencia del adaptador ni la del modelo base, por lo que no se puede confirmar la legalidad de un uso comercial en produccion sin consultar los terminos de `HuggingFaceTB/SmolLM2-135M-Instruct`.
- Idiomas no declarados: no se especifica que idiomas cubre el ajuste; el unico ejemplo de la model card esta en ingles, y el propio entrenamiento puede degradar el rendimiento fuera de ese idioma.
- Tarea hiperespecializada: el modelo esta ajustado para un unico formato de salida y un unico esquema de tablas de ticketing; fuera de ese dominio cabe esperar salidas mal formadas o codigos inventados.
- Riesgo de alucinacion en los codigos: los campos de zona, codigo de averia y prioridad no aparecen literalmente en el informe, por lo que el modelo puede generar codigos plausibles pero incorrectos si las filas de referencia no estan presentes en el contexto o no figuran en los datos de entrenamiento.
- Tamano reducido del modelo base (135 M parametros): la capacidad de razonamiento y de generalizacion es limitada, lo que aumenta el riesgo de fallos ante informes con ambiguedad, varias averias en el mismo texto o formatos desconocidos.
- Contexto maximo no documentado: al no publicarse la longitud de contexto, no se garantiza que informes largos ni tablas de referencia extensas quepan en una sola llamada.
- Decodificacion greedy fija en `infer.py`: la configuracion de inferencia no se ha probado con muestreo ni con decodificacion restringida por gramatica, opcion que suele mejorar la adherencia a formatos estrictos.
- Ausencia de metricas: no se publica la tasa de coincidencia exacta obtenida en `data/eval.jsonl`, por lo que no hay evidencia cuantitativa del rendimiento en produccion.
- Dependencia de un script propio: no se documenta compatibilidad con servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que puede limitar el despliegue escalado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/diagnose-training-run-rea3f7f39
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
