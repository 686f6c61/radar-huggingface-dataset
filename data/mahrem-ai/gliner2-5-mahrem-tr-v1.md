# mahrem-ai/gliner2.5-mahrem-tr-v1

## Resumen

GLiNER2.5 Mahrem TR v1 es un modelo de extraccion de entidades (token-classification) especializado en la deteccion de datos personales en texto turco. Lo desarrolla mahrem-ai como componente del proyecto Mahrem, una herramienta que pseudonimiza texto turco antes de enviarlo a un LLM y restituye los valores reales en la respuesta aplicando los sufijos gramaticales correctos del turco. El modelo parte de `newmindai/gliner2.5-kvkk-tr-v2` y se ha afinado sobre las 32 etiquetas propias de Mahrem, que incluyen las diez categorias especiales del articulo 6 de la KVKK (ley turca de proteccion de datos personales), como salud, creencias o origen etnico.

La arquitectura subyacente es GLiNER2, un extractor de entidades de tipo zero-shot basado en un encoder transformer con una cabeza de prediccion de fronteras (boundary head) que puntua pares (consulta, inicio, fin) mediante logits y una sigmoid. El modelo cuenta con 287.355.159 parametros, trabaja exclusivamente en turco y se distribuye con pesos safetensors y una exportacion ONNX lista para produccion. Su relevancia actual radica en que aborda un problema regulatorio concreto: el cumplimiento de la KVKK en pipelines que procesan texto turco con modelos de lenguaje, donde la deteccion fiable de PII y categorias especiales es un requisito legal, no una mejora opcional.

El modelo esta pensado para ejecutarse junto con los reconocedores basados en reglas de Mahrem, que localizan numeros estructurados como TCKN, IBAN o numeros de tarjeta mediante sus checksums. La combinacion de ambos enfoques es la que produce los resultados publicados en la model card, no el modelo por si solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2: encoder transformer con cabeza de fronteras (boundary head) para extraccion de entidades |
| Parametros totales | 287.355.159 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la exportacion ONNX (prompt y texto juntos); en PyTorch se recomienda fragmentar en trozos de 600 caracteres como maximo |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`) |

## Arquitectura y entrenamiento

GLiNER2 es un extractor de entidades que no depende de un conjunto fijo de clases: recibe una lista de nombres de consulta (query names) y devuelve, para cada una, los tramos de texto que coinciden. Internamente, un encoder transformer procesa conjuntamente el prompt con las consultas y el texto de entrada; una cabeza de fronteras genera logits para cada par (consulta, palabra inicial, palabra final) y se aplica una sigmoid para decidir que candidatos superan el umbral. En la exportacion ONNX, encoder y cabeza de fronteras se fusionan en un unico grafo con entradas `input_ids`, `attention_mask`, `text_word_indices`, `text_word_mask`, `query_marker_indices` y `query_marker_mask`, y salidas `indices`, `pair_logits` y `valid_mask`. El preprocesado (construccion del prompt, division en palabras e indices de tokens) permanece en la libreria gliner2.

El afinamiento se realizo sobre el dataset train-v1 de Mahrem: 5.478 documentos de entrenamiento y 626 de validacion, bajo licencia CC BY 4.0, distribuidos en ocho tipos de texto. Los textos fueron generados por Qwen3.5 9B a traves de `mahrem-datagen`, que tambien coloco los valores y los spans de las etiquetas. El modelo se entreno con un unico nombre de consulta en turco por etiqueta, definido en `query-names.toml`; la model card advierte que otros nombres no fueron medidos. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni sobre el numero exacto de tokens de entrenamiento.

Una innovacion practica destacable es la exportacion ONNX con paridad verificada frente a PyTorch: en la parte abierta y en los casos dificiles del conjunto de evaluacion, los spans por encima del umbral 0,3 coinciden en 753 de 753 fragmentos y en 82 de 82. La exportacion tiene tres limites explicitos: maximo de 512 tokens para prompt y texto juntos, necesidad de rellenar con entradas enmascaradas hasta 31 palabras cuando el fragmento es mas corto, y un presupuesto de candidatos fijado en el momento de la exportacion valido para hasta 300 palabras por fragmento.

## Capacidades

- Extraccion de entidades nombradas (NER) en turco guiada por consultas: deteccion de personas, direcciones, organizaciones, edades y fechas.
- Deteccion de identificadores estructurados turcos: TCKN, YKN, VKN, IBAN, numero de tarjeta, pasaporte, permiso de conducir, numero SGK, MERSIS, identificador de cuenta, matricula de vehiculo y numero de serie.
- Deteccion de datos de contacto, red y secretos: telefono, correo electronico, direccion IP, direccion MAC y secretos.
- Deteccion de las diez categorias especiales del articulo 6 de la KVKK: origen etnico, opinion politica, creencia, indumentaria, pertenencia a organizaciones, salud, vida sexual, antecedentes penales, datos biometricos y datos geneticos.
- Extraccion con spans y puntuaciones de confianza (`include_spans=True`, `include_confidence=True`), lo que permite aplicar umbrales y auditar decisiones.
- Integracion con reconocedores basados en reglas para numeros validados por checksum, en un pipeline hibrido.
- Ejecucion en produccion mediante ONNX con paridad funcional respecto a PyTorch.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de clasificacion de tokens.

## Casos de uso

- Cumplimiento de la KVKK en pipelines de LLM: el modelo se situa delante del LLM para pseudonimizar el texto turco y detras para restituir los valores reales con los sufijos correctos. Es adecuado porque cubre tanto identificadores estructurados como las categorias especiales del articulo 6, que son las de mayor exposicion regulatoria.
- Anonimizacion de registros de atencion al cliente: procesar transcripciones y tickets en turco antes de almacenarlos o enviarlos a un proveedor externo, detectando nombres, telefonos, correos y datos de salud mencionados en la conversacion.
- Redaccion de documentos legales y expedientes: localizar antecedentes penales, pertenencia a organizaciones o creencias en textos juridicos antes de compartirlos con terceros, usando los spans y la confianza para revision humana selectiva.
- Enmascarado previo en entornos sanitarios: detectar menciones de salud, datos geneticos y biometricos en informes clinicos turcos, donde el coste de una fuga es especialmente alto.
- Auditoria de conjuntos de datos: pasar el modelo sobre corpus turcos para inventariar que categorias de PII contienen antes de usarlos en entrenamiento, con umbral ajustable segun la tolerancia a falsos positivos.
- Filtrado en pipelines de datos para entrenamiento: descartar o enmascarar documentos con datos personales antes de incorporarlos a un corpus, apoyandose en la exportacion ONNX para procesar lotes con latencia controlada.
- Integracion en aplicaciones de mensajeria: comprobacion en tiempo de escritura de que un mensaje no contiene identificadores turcos validos ni categorias especiales antes de enviarlo, combinando el modelo con los reconocedores por checksum.

## Benchmarks y rendimiento

Resultados medidos con `mahrem-bench` sobre el gold set v0 de Mahrem, con el modelo a umbral 0,3 y ejecutandose junto con los reconocedores basados en reglas. Un documento se considera "leak-free" solo si ninguno de sus datos personales queda sin cubrir. Los falsos positivos se miden sobre documentos sin datos personales en los que el modelo por si solo encuentra algo.

| Conjunto | Documentos leak-free | Leak-free de alto riesgo | Falsos positivos |
|---|---|---|---|
| Parte cerrada (474 documentos con datos personales) | 90,9% | 91,1% | 3,1% (4/129) |
| Parte abierta (560) | 94,8% | 95,6% | 5,0% (6/121) |
| Casos dificiles (71) | 76,1% | 64,5% | 36,4% (4/11) |

Con los mismos reconocedores, el modelo de partida alcanza un 59,5% en la parte abierta. Las etiquetas mas debiles en la parte cerrada son antecedentes penales (73,5%), pertenencia (76,7%) y origen etnico (81,5%).

## Requisitos de hardware

- VRAM estimada para inferencia: con 287 millones de parametros, la inferencia en fp32 requiere aproximadamente 1,2 GB de pesos; en fp16, unos 0,6 GB. El consumo real depende del tamano de lote y de la longitud de los fragmentos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente. Para lotes grandes o despliegue de alta concurrencia, una A100 o H100 aportan margen, aunque el modelo es pequeno y no las necesita.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: ONNX Runtime con el grafo exportado (recomendado para produccion por su paridad verificada), PyTorch con la libreria gliner2 (`gliner2==2.2.0`), o el propio pipeline de Mahrem. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| GLiNER2.5 Mahrem TR v1 | 287 M | 512 tokens (ONNX); fragmentos de 600 caracteres | Turco | Apache 2.0 | NER zero-shot guiado por consultas, 32 etiquetas KVKK |
| newmindai/gliner2.5-kvkk-tr-v2 | no disponible | no disponible | Turco | no disponible | Modelo base, mismo enfoque KVKK; 59,5% leak-free en la parte abierta |
| mahrem-ai/gliner2.5-mahrem-tr-v1 (este modelo) | 287 M | idem | Turco | Apache 2.0 | Afinado sobre las 32 etiquetas de Mahrem; 94,8% en la parte abierta |

No se dispone en la informacion proporcionada de datos sobre otros extractores de PII en turco comparables (por ejemplo, modelos NER genericos multilingues) que permitan una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente con texto sintetico: el gold set lo genero un LLM local (Gemma) mediante el generador de Mahrem y los datos de entrenamiento los genero otra familia (Qwen). Solo una muestra de 50 documentos fue revisada por una persona. No hay mediciones sobre trafico real.
- La parte cerrada del conjunto de evaluacion nunca se publica y se midio una sola vez, con este modelo, tras la seleccion. El checkpoint y el umbral se eligieron sobre la parte abierta, por lo que la cifra de la parte abierta es optimista.
- Los casos dificiles (texto sin caracteres turcos, nombres que tambien son palabras, numeros separados por espacios) apenas mejoran: del 71,8% al 76,1% leak-free.
- Tasa de falsos positivos elevada en casos dificiles (36,4%), lo que obliga a revision humana o a umbrales mas altos en ese tipo de entrada.
- El modelo solo funciona correctamente con los nombres de consulta definidos en `query-names.toml`; otros nombres no fueron medidos.
- Requiere fragmentar el texto en trozos de 600 caracteres como maximo, respetando limites de linea, frase o palabra, tal como se hizo en entrenamiento y evaluacion.
- En la exportacion ONNX, el limite de 512 tokens incluye prompt y texto juntos, y el presupuesto de candidatos solo es valido hasta 300 palabras por fragmento.
- Idioma unico: no hay soporte para castellano ni para otros idiomas, por lo que no es reutilizable fuera de textos turcos.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo efectivo depende de la combinacion con los reconocedores por reglas y de la validacion sobre el dominio concreto de despliegue.
- Riesgo de alucinacion en el sentido de falsos positivos: el modelo puede marcar como entidad tramos que no lo son, especialmente en textos atipicos o sin diacriticos turcos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahrem-ai/gliner2.5-mahrem-tr-v1
- Modelo base: https://huggingface.co/newmindai/gliner2.5-kvkk-tr-v2
- Repositorio del proyecto Mahrem: https://github.com/thebozturk/mahrem
- Informe de evaluacion del afinamiento: https://github.com/thebozturk/mahrem/blob/main/reports/finetune-gold-v0/README.md
- Guia de etiquetado: https://github.com/thebozturk/mahrem/blob/main/docs/gold-set/labeling-guideline.md
- Dataset train-v1: https://github.com/thebozturk/mahrem/tree/main/datasets/train-v1
- Codigo de fragmentacion y prediccion: https://github.com/thebozturk/mahrem/blob/main/tools/candidates/predict.py
- Script de validacion ONNX: https://github.com/thebozturk/mahrem/blob/main/tools/finetune/onnx_spike.py
