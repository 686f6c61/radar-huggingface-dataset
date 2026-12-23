# LoayALtyyar/arabic-car-fault-classifier

## Resumen

El modelo `arabic-car-fault-classifier` es un clasificador de texto en arabe desarrollado por el usuario LoayALtyyar que mapea la descripcion de un problema de un coche a uno de ocho sistemas del vehiculo (aire acondicionado, bateria y electricidad, frenos, refrigeracion, motor y combustible, direccion, neumaticos y suspension, y transmision). No es un modelo de lenguaje neuronal: se trata de un pipeline clasico de procesamiento de lenguaje natural compuesto por normalizacion de texto arabe, extraccion de caracteristicas TF-IDF sobre palabras, bigramas y n-gramas de caracteres, y un clasificador de regresion logistica multinomial.

Su relevancia practica radica en su extrema ligereza: el conjunto de pesos ocupa 353 kilobytes, se ejecuta exclusivamente en Python (o en JavaScript en el navegador) y no requiere GPU ni bibliotecas de aprendizaje profundo. Esta pensado como un primer filtro de triaje para descripciones de averias escritas en arabe, con un rendimiento moderado (macro F1 de 0,741 en validacion cruzada de cinco particiones) y una licencia MIT permisiva.

Los datos de descargas y likes en Hugging Face son cero en el momento de la consulta, lo que indica que es un proyecto reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal: TF-IDF (palabras, bigramas y n-gramas de caracteres de 3 y 4) + regresion logistica multinomial (C=10) |
| Parametros totales | No disponible en terminos de parametros neuronales; el fichero de pesos ocupa 353 KB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; no es un modelo generativo, procesa documentos completos mediante bolsa de n-gramas |
| Tipos de cuantizacion | No aplica (los pesos se almacenan en `model.json`, formato textual seguro) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`), acompanado de `arabic_clf.py` en Python y `classifier.js` en JavaScript |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. Primero, una normalizacion del texto arabe que unifica alef y ya, normaliza ta marbuta, elimina diacriticos (tashkil) y homogeniza numeros y enlaces. Segundo, extraccion de caracteristicas con TF-IDF sobre palabras individuales, pares de palabras y n-gramas de caracteres de longitud 3 y 4. Tercero, clasificacion mediante regresion logistica multinomial con parametro de regularizacion `C=10`.

El entrenamiento se realizo sobre el dataset publicado por el propio autor, `LoayALtyyar/arabic-car-faults`, compuesto por descripciones de problemas de coche en arabe etiquetadas con uno de ocho sistemas. El autor indica que el conjunto de datos es sintetico y que no se ha probado con mensajes reales. No se reporta el numero total de ejemplos ni la composicion exacta del dataset en la informacion disponible. El script de reentrenamiento (`train.py`) se distribuye junto con los pesos.

## Capacidades

- Clasificacion de texto en arabe en ocho categorias de sistemas del automovil.
- Normalizacion de texto arabe (alef, ya, ta marbuta, diacriticos, numeros y URLs).
- Inferencia sin GPU y sin dependencias de aprendizaje profundo, solo Python estandar o JavaScript en navegador.
- Prediccion con probabilidades por clase, lo que permite consultar las dos mejores opciones (cobertura del 85 % en el conjunto de test).
- Capacidad de reentrenamiento a partir de los datos publicados.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes ni vision.

## Casos de uso

- Triaje inicial en aplicaciones de asistencia vial: el clasificador recibe la descripcion del conductor en arabe y devuelve el sistema del coche mas probable, permitiendo dirigir la consulta al taller o al especialista adecuado sin coste computacional.
- Integracion en formularios web o chatbots de talleres: al ejecutarse en JavaScript en el navegador (`classifier.js`), puede ofrecer una sugerencia instantanea de categoria antes de enviar la solicitud al servidor.
- Enrutamiento de tickets de soporte: en una mesa de ayuda de una aseguradora o flota de vehiculos, clasificar automaticamente los mensajes entrantes en arabe por sistema afectado para asignarlos a la cola correspondiente.
- Analisis de opiniones y reseñas de propietarios: agregar descripciones de averias en arabe para estimar la distribucion de problemas por sistema en un modelo de coche concreto.
- Filtro previo en pipelines de mantenimiento predictivo: combinar la categoria predicha con datos de telemetria para priorizar inspecciones.
- Prototipado rapido y educacion: ejemplo reproducible de un pipeline NLP clasico (TF-IDF + regresion logistica) con datos y codigo abiertos, util para ensenar tecnicas de procesamiento de texto arabe.
- Despliegue en entornos con recursos muy limitados (dispositivos embebidos, Raspberry Pi o funciones serverless) donde un modelo neuronal seria inviable por tamano y latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion cruzada de 5 particiones (macro F1) | 0,741 ± 0,037 |
| Test (320 mensajes), accuracy | 0,825 |
| Test (320 mensajes), macro F1 | 0,824 |
| Validacion (320 mensajes), accuracy | 0,722 |
| Validacion (320 mensajes), macro F1 | 0,728 |
| Test, respuesta correcta entre las dos primeras opciones | 0,850 |
| Baseline de palabras individuales (test), accuracy | 0,822 |
| Baseline de palabras individuales (test), macro F1 | 0,823 |

Rendimiento por clase en el conjunto de test:

| Categoria | Precision | Recall | F1 |
|---|---|---|---|
| Aire acondicionado | 1,00 | 1,00 | 1,00 |
| Bateria y electricidad | 0,80 | 0,60 | 0,69 |
| Frenos | 1,00 | 1,00 | 1,00 |
| Sistema de refrigeracion | 1,00 | 0,80 | 0,89 |
| Motor y combustible | 0,76 | 0,80 | 0,78 |
| Direccion | 0,80 | 0,80 | 0,80 |
| Neumaticos y suspension | 0,56 | 0,60 | 0,58 |
| Transmision | 0,76 | 1,00 | 0,86 |

Todas las metricas se calcularon sobre formulaciones no vistas durante el entrenamiento, segun el autor.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia es puramente CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier GPU de consumo y tambien en CPU, Raspberry Pi o navegador.
- Opciones de despliegue: script Python (`arabic_clf.py`) cargado desde `model.json`, o `classifier.js` en el navegador. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no se han publicado mediciones; por el tamano de los pesos (353 KB) y la naturaleza lineal del clasificador, se espera una latencia de milisegundos por peticion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `arabic-car-fault-classifier` | TF-IDF + regresion logistica | 353 KB de pesos | No aplica | Macro F1 0,741 (CV 5) | MIT | Hugging Face |
| Modelos BERT multilingues ajustados (p. ej. `bert-base-multilingual-cased` fine-tuned) | Transformer encoder | ~178 M | 512 tokens | No disponible | Apache 2.0 / MIT segun variante | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-msa` | Transformer encoder en arabe | ~110 M | 512 tokens | No disponible | MIT | Hugging Face |
| Clasificador spaCy con `xx` o `ar` | Pipeline estadistico | Decenas de MB | No aplica | No disponible | MIT | GitHub / PyPI |

La ventaja principal del modelo evaluado frente a los transformers es su tamano (tres ordenes de magnitud menor) y la ausencia de dependencias pesadas; la desventaja es un techo de rendimiento inferior en tareas con vocabulario abierto o descripciones ambiguas.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos; no se ha validado con mensajes reales de conductores, por lo que el rendimiento en produccion puede degradarse.
- El rendimiento por clase es desigual: neumaticos y suspension (F1 0,58) y bateria y electricidad (F1 0,69) son las categorias mas debiles.
- El baseline de palabras individuales obtiene un rendimiento casi identico al modelo completo (accuracy 0,822 frente a 0,825), lo que sugiere que las caracteristicas adicionales aportan poco en este conjunto de datos.
- Solo soporta arabe; no hay capacidad multilingue.
- Las categorias de frenos, refrigeracion y direccion tienen implicaciones de seguridad: el autor advierte explicitamente que el resultado es una orientacion preliminar y no sustituye una inspeccion tecnica especializada.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en descripciones fuera de distribucion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Al ser un clasificador cerrado de ocho clases, no puede identificar averias fuera de esas categorias ni proporcionar explicaciones detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoayALtyyar/arabic-car-fault-classifier
- Dataset: https://huggingface.co/datasets/LoayALtyyar/arabic-car-faults
- Demo (Space): https://huggingface.co/spaces/LoayALtyyar/arabic-car-fault-checker
