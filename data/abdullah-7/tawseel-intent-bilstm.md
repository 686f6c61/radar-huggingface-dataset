# abdullah-7/tawseel-intent-bilstm

## Resumen

`abdullah-7/tawseel-intent-bilstm` es un clasificador de intenciones en arabe para mensajes de clientes de una aplicacion de reparto a domicilio. Lo desarrolla el usuario de Hugging Face abdullah-7 como proyecto academico de procesamiento de lenguaje natural, y distingue entre 13 intenciones distintas a partir del texto de la consulta.

El modelo combina una capa de embeddings FastText en arabe (preentrenada y congelada) con una red BiLSTM sobre un vocabulario de 20.000 tokens y una longitud maxima de 30 tokens. Cuenta con 6.188.557 parametros totales, de los cuales solo 188.557 son entrenables, ya que la capa de embeddings no se actualiza durante el ajuste.

Su relevancia es limitada: se trata de un modelo educativo con una precision de 0,491 sobre 389 frases de test, entrenado con datos generados sinteticamente y no listo para produccion. Resulta util como referencia de implementacion de transfer learning con Keras y FastText en arabe, no como componente de un sistema real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM sobre embeddings FastText congelados (Keras) |
| Parametros totales | 6.188.557 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 tokens (ventana fija de entrada, padding previo) |
| Tipos de cuantizacion | No disponible (modelo Keras en floats; version reducida en `model.bin` para navegador sin detalles de precision) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | `model.keras` (Keras/TensorFlow), `model.bin` + `meta.json` para ejecucion en navegador |

## Arquitectura y entrenamiento

El pipeline es: texto de entrada, tokenizador, padding a 30 tokens por la izquierda, capa de embedding de 20.000 x 300 inicializada con los vectores `cc.ar.300` de FastText y congelada, BiLSTM con 64 unidades, GlobalMaxPooling, Dropout de 0,5 y capa Dense de 13 salidas con softmax. El entrenamiento usa el optimizador Adam, funcion de perdida `sparse_categorical_crossentropy`, tamano de lote 32 y parada temprana.

El conjunto de entrenamiento consta de 521 frases originales del dataset `abdullah-7/tawseil-intent-dataset`, que segun la model card son datos generados y no reales. El autor documenta ademas dos experimentos previos con 260 frases originales: un SimpleRNN con 0,41 de precision de test y una BiLSTM con 0,52. La comparacion entre esos resultados y el modelo final no es directa porque el test final es distinto y de mayor tamano (389 frases).

## Capacidades

- Clasificacion de texto en arabe en 13 intenciones predefinidas relacionadas con reparto (el modelo no expone los nombres de las categorias en la informacion disponible, pero se sirven en `labels.json`).
- Clasificacion multiclase con probabilidad softmax por clase, que permite aplicar umbrales de confianza.
- Ejecucion en navegador mediante la version reducida `model.bin` + `meta.json` integrada en el Space del autor.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento.
- No se documenta soporte multilingue fuera del arabe.

## Casos de uso

- Clasificacion previa de mensajes entrantes en el chat de una aplicacion de reparto: el modelo etiqueta cada mensaje entre 13 intenciones antes de enrutarlo a un flujo o a un operador humano, descartando el fallo cuando la confianza cae por debajo de un umbral.
- Filtrado y triaje en un centro de soporte academico o demo: con el umbral de 0,7 el modelo acepta el 43% de las frases con un 75% de precision, lo que permite construir un primer filtro en prototipos de investigacion.
- Estudio comparativo de arquitecturas recurrentes con embeddings preentrenados en arabe: los codigos `train.py`, `tokenizer.json` y `labels.json` incluidos en el repo permiten reproducir y extender el experimento con SimpleRNN, LSTM y BiLSTM.
- Ejecucion local en navegador en un Space de Hugging Face para ensenar transfer learning en arabe: la version `model.bin` con `meta.json` reduce los requisitos de despliegue a estaticos y funciona sin GPU.
- Documentacion de referencia para preparacion de datos: el dataset `abdullah-7/tawseil-intent-dataset` sirve como ejemplo de generacion de un corpus sintetico para intenciones de dominio, que puede ampliarse con datos reales.
- Laboratorio de calibracion de umbrales: el modelo permite estudiar la relacion entre cobertura (69% a 0,5; 43% a 0,7; 11% a 0,9) y precision (62%, 75% y 74% respectivamente), una practica habitual antes de integrar clasificadores en un sistema productivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de test (389 frases) | 0,491 |
| Perdida de test | 1,514 |

| Umbral de confianza | Porcentaje de mensajes aceptados | Precision sobre los aceptados |
|---|---|---|
| 0,5 | 69% | 62% |
| 0,7 | 43% | 75% |
| 0,9 | 11% | 74% |

| Experimento | Datos | Precision de test |
|---|---|---|
| SimpleRNN | 260 frases originales | 0,41 |
| BiLSTM | 260 frases originales | 0,52 |
| BiLSTM (este modelo) | 521 frases originales | 0,49 |

La referencia que cita la model card es que la clasificacion aleatoria entre 13 intenciones se situa alrededor de 0,08. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo tiene 6.188.557 parametros y una entrada de 30 tokens; los 0,3 millones de pesos por dimension de embedding (20.000 x 300) son la mayor parte del consumo, del orden de decenas de MB en float32.
- GPU: no son necesarias. Cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) ejecuta la inferencia sin cuello de botella; en CPU la latencia es suficiente para un uso interactivo con una o pocas frases.
- Cabe en cualquier portatil actual y tambien en entornos de navegador con la version `model.bin` + `meta.json`.
- Despliegue: TensorFlow/Keras con `load_model` y `tokenizer_from_json`, o el runtime JavaScript del Space del autor. La arquitectura no es compatible con vLLM, llama.cpp, Ollama ni TGI por ser un modelo denso de clasificacion en Keras, sin pesos en formato GGUF ni safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de clasificacion de intenciones en arabe (por ejemplo, variantes BERT arabe o clasificadores basados en FastText y SVM), ni de sus cifras de precision, licencia o disponibilidad. Se indica, por tanto, no disponible.

| Modelo | Parametros | Contexto | Precision de test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abdullah-7/tawseel-intent-bilstm` | 6,19 M | 30 tokens | 0,491 | CC BY-SA 3.0 | Hugging Face (Keras) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Precision baja: 0,491 sobre 389 frases de test, muy por debajo de lo aceptable para produccion. La model card lo describe explicitamente como modelo educativo.
- Datos sinteticos: el entrenamiento usa 521 frases generadas, no mensajes reales de clientes, por lo que el sesgo de distribucion frente a texto real es significativo.
- Ventana corta: la entrada se trunca a 30 tokens; mensajes mas largos pierden informacion.
- Unico idioma: solo arabe, sin traduccion ni normalizacion documentada. El preprocesado del ejemplo elimina puntuacion arabe y latina, pero no se indica si el modelo se entreno con esa misma normalizacion.
- Riesgo de alucinacion conceptual: aunque no genera texto, las etiquetas de intencion son inferidas con probabilidades poco calibradas; con umbral 0,9 solo se acepta el 11% de las frases con una precision del 74%, por lo que las clases confundidas son frecuentes.
- Restricciones de licencia: CC BY-SA 3.0, porque incluye vectores FastText publicados con esa licencia. Obliga a atribucion y a compartir obra derivada con la misma licencia; conviene revisar la compatibilidad con proyectos propietarios antes de integrarlo.
- Caveat operativo del autor: no debe usarse para ejecutar acciones sensibles como cancelaciones sin confirmacion explicita del usuario.
- Tamano del repositorio: 0,0 GB segun Hugging Face; solo 30 descargas y 0 likes en el momento de la consulta, lo que apunta a un uso muy reducido y sin mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-7/tawseel-intent-bilstm
- Dataset de intenciones: https://huggingface.co/datasets/abdullah-7/tawseel-intent-dataset
- Demo en Space: https://huggingface.co/spaces/abdullah-7/tawseel-intent-classifier
- Vectores FastText en arabe (`cc.ar.300`): https://fasttext.cc/docs/en/crawl-vectors.html
