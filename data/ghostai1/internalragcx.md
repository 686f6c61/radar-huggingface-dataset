# ghostai1/internalRAGCX

## Resumen

`ghostai1/internalRAGCX` es un repositorio publicado en Hugging Face como "modelo" que, en realidad, no contiene pesos de un modelo de lenguaje. Se trata de una demo de pipeline de preprocesamiento de datos para sistemas de generacion aumentada por recuperacion (RAG) y por contexto (CAG), desarrollada por el usuario `ghostai1` y orientada a la limpieza de datasets de centros de atencion al cliente (call centers).

La pieza central es un script en Python con Pandas que ingiere CSV con columnas `call_id`, `question`, `answer` y `language`, elimina filas nulas, duplicadas, demasiado cortas o malformadas, normaliza texto y exporta un fichero `cleaned_call_center_faqs.csv` listo para alimentar pipelines de busqueda de FAQ o de ajuste fino de modelos BERT, DistilBERT o distilgpt2. La demo se expone mediante una interfaz Gradio con tema oscuro y genera una grafica con Matplotlib (`cleanup_stats.png`) con los tiempos de ingesta, limpieza y salida, ademas de las metricas de descarte.

Su relevancia es limitada en terminos de evaluacion de modelos: no se publican pesos, configuracion, arquitectura de red ni resultados de benchmarks, y la model card no define parametros, contexto, idiomas ni licencia. Debe tratarse, por tanto, como una aplicacion de preprocesado reproducible en CPU y no como un modelo base para inferencia. La actividad reciente del repositorio (actualizaciones de diciembre de 2026) corresponde a mensajes de estado del propio autor, no a nueva documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene un pipeline de preprocesado en Pandas, no una red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona la columna `language` y el valor por defecto "en" para datos, no idiomas del modelo) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no contiene pesos; la salida del pipeline es un CSV) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni entrenamiento. El repositorio describe un pipeline de preprocesado compuesto por cuatro fases: ingesta de CSV con `pd.read_csv` e `io.StringIO` para datos embebidos, con `quotechar` y `escapechar` explicitos; limpieza de filas nulas con `dropna`; eliminacion de duplicados de la columna `question` mediante `df[~df['question'].duplicated()]`; filtrado por longitud minima (10 caracteres en pregunta y 20 en respuesta); y deteccion de entradas malformadas con la expresion regular `[!?]{2,}|(Invalid|N/A)`.

La normalizacion de texto incluye sustituciones simples (por ejemplo, "mo" a "month") y el relleno del campo `language` con "en" cuando falta. El pipeline registra tiempos con `time.perf_counter()` en milisegundos y genera una grafica de barras con Matplotlib con el numero de descartes por categoria. La model card propone usar el CSV resultante para ajustar modelos como `bert-base-uncased` para clasificacion de intenciones o recuperacion de FAQ, `DistilBERT` en Azure Machine Learning o `distilgpt2` para tareas generativas. No se informa de datos de entrenamiento, tokens procesados ni tecnicas de alineacion como RLHF o DPO, porque no hay modelo entrenado.

## Capacidades

- Ingesta de ficheros CSV de call center con las columnas `call_id`, `question`, `answer` y `language`, incluyendo datos embebidos en memoria mediante `io.StringIO`.
- Limpieza de filas nulas en pregunta o respuesta.
- Eliminacion de duplicados por texto de pregunta.
- Filtrado de entradas demasiado cortas (menos de 10 caracteres en pregunta, menos de 20 en respuesta).
- Deteccion de entradas malformadas mediante la regex `[!?]{2,}|(Invalid|N/A)`.
- Normalizacion basica de texto y relleno del campo `language` con "en".
- Exportacion del resultado a `cleaned_call_center_faqs.csv`.
- Generacion de estadisticas de descarte por categoria (nulos, duplicados, cortos y malformados).
- Visualizacion de metricas mediante una grafica de barras `cleanup_stats.png` con Matplotlib.
- Interfaz Gradio interactiva con tema oscuro (`#2a2a2a` y botones azules) para subir un CSV o utilizar el conjunto de demo embebido.
- Compatibilidad declarada con Amazon SageMaker (SageMaker JumpStart) y Azure Machine Learning para desplegar modelos BERT o DistilBERT aguas abajo.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento, vision, audio ni generacion de texto.

## Casos de uso

- Preparacion de FAQ para un asistente RAG de atencion al cliente: el pipeline elimina preguntas repetidas y respuestas vacias antes de indexarlas en un almacen vectorial, de modo que el recuperador no devuelva documentos duplicados ni fragmentos inservibles.
- Depuracion de exportaciones de un contact center: si el CRM exporta transcripciones como CSV con columnas `question`/`answer`, el script filtra registros nulos y entradas demasiado cortas para evitar ruido en analisis posteriores.
- Construccion de un corpus para ajuste fino de un clasificador de intenciones: el CSV limpio se carga en SageMaker para entrenar `bert-base-uncased`, y la deteccion de entradas malformadas reduce el numero de etiquetas incorrectas en el conjunto de entrenamiento.
- Evaluacion de calidad de datos en un entorno SaaS: el archivo `cleanup_stats.png` con el numero de nulos, duplicados, cortos y malformados sirve como indicador rapido de la salud de la fuente antes de firmar un contrato de ingesta.
- Prototipado de una API de preprocesado: al estar disenado para ser envuelto en FastAPI o desplegarse en AWS Lambda o Azure Functions, el mismo pipeline puede exponerse como endpoint HTTP que acepta un CSV y devuelve el fichero limpio y las metricas.
- Demo interactiva para clientes en HealthTech, FinTech o eCommerce: la interfaz Gradio permite al cliente subir sus propios datos, ver el numero de registros descartados y descargar el resultado sin instalar nada ni disponer de GPU.
- Auditoria de conjuntos de datos pequenos de demo: el conjunto de ejemplo de 10 FAQ (2 nulos, 1 duplicado y 1 entrada corta) permite validar el comportamiento del pipeline antes de aplicarlo a ficheros mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente informa de tiempos de ejemplo para el conjunto de demo: ingesta 50 ms, limpieza 30 ms y salida 10 ms, lo que da un total de 90 ms en CPU. No hay datos de MMLU, HumanEval, GSM8K ni de cualquier otra evaluacion de razonamiento o generacion, dado que el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- Ejecucion en CPU exclusivamente; la model card indica explicitamente dependencias ligeras sin GPU.
- VRAM estimada: 0 GB.
- No requiere A100, H100 ni RTX 4090; funciona en cualquier maquina con Python 3.9 o superior.
- Despliegue: aplicacion Gradio local o en Hugging Face Spaces, script de Python, y opcionalmente AWS Lambda, Azure Functions o un contenedor con FastAPI.
- Dependencias declaradas en la model card: `gradio==4.44.0`, `pandas==2.2.3`, `matplotlib==3.9.2` y, para el envio al navegador, un entorno compatible con Python 3.9+.
- Latencia de referencia: 90 ms en total para el conjunto de demo de 10 registros (sin que se especifique hardware).
- Opciones como vLLM, llama.cpp, TGI u Ollama no aplican, puesto que no existe modelo de pesos.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje y la model card no menciona alternativas, datos comparativos ni evaluaciones frente a otros pipelines.

| Proyecto | Contenido | Pesos | Requiere GPU | Licencia |
|---|---|---|---|---|
| `ghostai1/internalRAGCX` | Pipeline de preprocesado CSV en Pandas + Gradio | No | No | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio se anuncia como "model" y tiene tags de modelo en Hugging Face, pero no contiene pesos, configuracion ni tokenizador; quien busque un LLM para inferencia debe descartarlo de inmediato.
- La licencia no esta declarada en la model card ni en los metadatos; no es posible confirmar los terminos de uso comercial o de redistribucion.
- No se informa de idiomas soportados ni de un esquema de verificacion de idioma; el relleno del campo `language` con "en" puede etiquetar incorrectamente respuestas no inglesas.
- La regla de longitud minima (10 y 20 caracteres) y la regex `[!?]{2,}|(Invalid|N/A)` son heuristicas basicas: pueden descartar respuestas breves pero validas (por ejemplo, importes o codigos) y dejar pasar entradas malformadas con otras expresiones.
- La normalizacion es escasa (sustituciones puntuales como "mo" a "month") y no hay control de codificacion, BOM ni caracteres de control; en ficheros con encodings distintos del UTF-8 el resultado puede degradarse.
- El pipeline no elimina datos sensibles; si se procesan datos personales de call centers (nombres, telefonos, identificadores), el responsable del tratamiento debe aplicar seudonimizacion antes de usar el CSV en un pipeline RAG.
- No hay control de versiones de la configuracion: la propia model card advierte de un "Configuration missing in update.ini" el 28 de mayo de 2025, lo que sugiere falta de validacion de las actualizaciones automaticas del repositorio.
- Las entradas de "Latest Update" de diciembre de 2026 no contienen informacion tecnica; no debe interpretarse su actividad como mejoras verificadas.
- No se incluye suite de pruebas ni documentacion de manejo de errores (ficheros sin cabeceras, columnas ausentes, CSV enormes en memoria): `pd.read_csv` sobre un fichero grande puede agotar la RAM.
- El conjunto de demo es muy pequeno (10 registros), por lo que las cifras de limpieza no son representativas de un corpus real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ghostai1/internalRAGCX
