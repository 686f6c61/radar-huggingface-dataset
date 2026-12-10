# gia3or/vlm-ocr-lora-v1

## Resumen

`gia3or/vlm-ocr-lora-v1` es un adaptador LoRA publicado en Hugging Face por el usuario `gia3or`, concebido como entrega para el concurso Hội thi Kỹ thuật AI 2026. El repositorio no contiene un modelo completo, sino un adaptador de bajo rango que se acopla a un VLM base de 2.500 millones de parametros o menos, orientado a una tarea muy concreta: leer imagenes de documentos administrativos y devolver un JSON estructurado.

El problema que aborda es la extraccion de informacion estructurada a partir de imagenes de documentos, dividida en dos subtareas: un escenario guiado por esquema (parte 1, donde se proporciona el esquema JSON de destino) y un escenario de induccion de esquema (parte 2, donde el modelo debe inferir la estructura a partir de la imagen). La evaluacion combina ambas con un peso de 0,4 y 0,6 respectivamente, lo que indica que la induccion de esquema es la parte mas critica del reto.

La relevancia del artefacto es acotada: se trata de un adaptador de competicion, no de un modelo de proposito general. No se especifica el modelo base, no hay datos publicados de benchmarks y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Resulta util como referencia de pipeline (formato de datos, scorer, integracion con vLLM) mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un VLM base no especificado (transformer multimodal con encoder de vision y decoder de lenguaje) |
| Parametros totales | Restriccion del concurso: ≤ 2.500 millones (incluyendo el modelo base); el adaptador LoRA en si tiene un numero de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el pipeline menciona carga mediante vLLM con `--enable-lora`; no se detallan cuantizaciones) |
| Idiomas soportados | No disponible; la documentacion esta en vietnamita y el escenario del concurso es vietnamita, pero no se declara el conjunto de idiomas del modelo |
| Licencia | No disponible |
| Formato de pesos | Adaptador LoRA (formato de pesos concreto no disponible); se espera compatibilidad con vLLM mediante `--enable-lora` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, una actualizacion de bajo rango sobre las matrices de un VLM preentrenado que no se distribuye en este repositorio. La model card no identifica el modelo base, por lo que no es posible determinar la arquitectura exacta del encoder visual ni del decoder. El entrenamiento se realiza en Google Colab o Kaggle mediante el notebook `train_colab.ipynb` incluido en el repositorio, con un pipeline de datos propio del equipo.

Los datos de entrenamiento siguen un contrato JSONL con los campos `sample_id`, `task` (`part1_schema_guided` o `part2_schema_induction`), `image_path`, `schema_json` (solo en la parte 1, `null` en la parte 2), `ground_truth_json` (como cadena, no como objeto) y `difficulty` (L1, L2, L3). No se indica el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es de proceso, no de arquitectura: el prompt de inferencia debe coincidir exactamente con el prompt de entrenamiento, y en la parte 1 el `user_prompt_template` debe incluir el marcador `{schema}`.

## Capacidades

- Extraccion de campos desde imagenes de documentos y serializacion a JSON valido.
- Modo guiado por esquema: recibe un esquema JSON y rellena sus campos con los valores leidos de la imagen.
- Modo de induccion de esquema: infiere la estructura del documento sin esquema previo y genera el JSON correspondiente.
- Manejo explicito del valor `null`, con regla de evaluacion estricta (solo coincide con `null`; inventar un valor cuenta como falso positivo).
- Procesamiento de tablas, con emparejamiento tipo Hungarian en la evaluacion.
- Integracion con vLLM mediante `--enable-lora` para servir el adaptador.
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de formularios administrativos: el adaptador recibe la imagen del documento y un esquema JSON predefinido, y devuelve los campos rellenos listos para insertar en una base de datos, reduciendo el trabajo de transcripcion manual.
- Extraccion de datos de facturas y recibos: con un esquema fijo de campos (emisor, fecha, importe, lineas de detalle), el modo guiado por esquema permite poblar sistemas de contabilidad sin definir un parser distinto por proveedor.
- Procesamiento de tablas en documentos escaneados: la evaluacion con emparejamiento Hungarian sugiere que el modelo esta entrenado para reproducir filas y columnas, util en extractos bancarios o inventarios en papel.
- Induccion de esquema para documentos desconocidos: en la parte 2 el modelo genera la estructura sin plantilla previa, lo que sirve para explorar lotes de documentos heterogeneos y descubrir que campos contienen antes de disenar un esquema definitivo.
- Preprocesado para pipelines RAG sobre archivos fisicos: convertir imagenes de documentos en JSON estructurado antes de indexar el contenido en un sistema de recuperacion.
- Evaluacion comparativa de VLMs pequenos: el repositorio incluye `scorer.py` con las reglas oficiales del concurso (ANLS ≥ 0,9 con Levenshtein, coincidencia exacta para cadenas de menos de 10 caracteres), lo que permite reutilizarlo como banco de pruebas para otros adaptadores sobre la misma tarea.
- Prototipado rapido en Colab o Kaggle: el notebook de entrenamiento y evaluacion permite reproducir el ciclo completo con recursos gratuitos, util para equipos que quieren validar un enfoque LoRA antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las reglas de puntuacion del concurso (0,4 × P1 + 0,6 × P2, con P1 = Value F1 y P2 = 0,3 × F1_schema + 0,7 × F1_pair) pero no incluye puntuaciones obtenidas por este adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se identifica el modelo base. Para un VLM de hasta 2.500 millones de parametros en precision FP16 se necesitan aproximadamente 5 GB solo para los pesos, mas el coste del encoder visual y la cache KV; en cuantizacion de 8 bits el peso baja a unos 2,5 GB y en 4 bits a unos 1,3 GB, sin contar overhead.
- GPU recomendadas: no disponibles. Por el limite de 2.500 millones de parametros, el modelo deberia caber en GPUs de consumo con 8-16 GB de VRAM, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: probablemente si, dado el limite de tamano del concurso, aunque el modelo base concreto no se especifica.
- Opciones de despliegue: vLLM con `--enable-lora` es la via documentada y validada por el checklist del concurso. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica el modelo base ni ofrece puntos de comparacion con otros adaptadores o VLMs de la misma categoria. Como referencia de categoria, la tarea se situa en el espacio de modelos de extraccion documental de menos de 3.000 millones de parametros, pero no hay datos objetivos para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autonomo: es un adaptador LoRA y requiere el modelo base, que no se especifica, para poder ejecutarse.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se declaran idiomas soportados; la documentacion y el escenario del concurso son vietnamitas, y el rendimiento en castellano u otros idiomas es desconocido.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- El prompt de inferencia debe coincidir exactamente con el prompt de entrenamiento; cualquier desviacion degrada la salida, segun el propio checklist del autor.
- La regla de evaluacion penaliza la invencion de valores: un campo inventado cuenta como falso positivo, por lo que el riesgo de alucinacion en campos ausentes es un problema directo de metricas, no solo de calidad.
- No hay informacion sobre sesgos, volumen de datos de entrenamiento ni procedencia del dataset, lo que impide evaluar la robustez ante dominios distintos al del concurso.
- El artefacto esta disenado para una competicion concreta con un contrato de datos cerrado; su generalizacion a documentos fuera de ese contrato no esta demostrada.
- No se han publicado benchmarks, por lo que no es posible comparar su calidad con alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gia3or/vlm-ocr-lora-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
