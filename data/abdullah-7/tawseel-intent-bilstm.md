# abdullah-7/tawseel-intent-bilstm

## Resumen

`abdullah-7/tawseel-intent-bilstm` es un clasificador de intenciones en arabe desarrollado por el usuario abdullah-7 como trabajo academico de procesamiento de lenguaje natural. El modelo recibe el mensaje de un cliente de una aplicacion de reparto y lo asigna a una de 13 intenciones predefinidas (por ejemplo, consultar el estado de un pedido o solicitar una cancelacion). Se ha disenado con la libreria Keras y se publica en formato nativo `.keras` junto con un tokenizador y un fichero de etiquetas.

Tecnicamente es una red recurrente bidireccional (BiLSTM) de una sola capa con 64 unidades, alimentada por una capa de embeddings de 20.000 x 300 inicializada con los vectores FastText `cc.ar.300` y congelada durante el entrenamiento. El total de parametros es de 6.188.557, de los cuales solo 188.557 son entrenables. El contexto maximo de entrada es de 30 tokens, lo que limita el modelo a mensajes cortos.

Su relevancia es limitada y de caracter educativo: se publica con una accuracy de 0,491 sobre 389 frases de prueba, muy por encima del azar (aproximadamente 0,08 con 13 clases) pero lejos de un umbral de produccion. El propio autor advierte de que es un modelo docente y no listo para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (1 capa, 64 unidades) + GlobalMaxPooling + Dropout(0.5) + Dense(13, softmax) |
| Parametros totales | 6.188.557 |
| Parametros activos | no disponible (no es MoE); 188.557 parametros entrenables |
| Longitud de contexto | 30 tokens (padding previo, truncado posterior) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | Keras nativo (`model.keras`), tokenizador `tokenizer.json`, etiquetas `labels.json`, version reducida `model.bin` + `meta.json` para navegador |

## Arquitectura y entrenamiento

El pipeline es secuencial: tokenizacion de texto, padding a 30 posiciones, capa de embeddings de 20.000 entradas por 300 dimensiones inicializada con vectores FastText `cc.ar.300` y congelada, BiLSTM de 64 unidades, GlobalMaxPooling, Dropout de 0,5 y capa densa de salida con 13 neuronas y activacion softmax. El entrenamiento emplea el optimizador Adam, la funcion de perdida `sparse_categorical_crossentropy`, un tamano de lote de 32 y parada temprana.

El conjunto de datos asociado es `abdullah-7/tawseil-intent-dataset` (escrito como `tawseel-intent-dataset`), con 521 frases originales generadas sinteticamente, no extraidas de conversaciones reales. No se documenta en la informacion disponible el uso de tecnicas de alineacion como RLHF o DPO, ni detalles sobre el numero de epocas o la composicion exacta del corpus.

## Capacidades

- Clasificacion de texto en 13 clases de intencion para mensajes de clientes de una aplicacion de reparto.
- Procesamiento de texto en arabe con normalizacion basica de signos de puntuacion.
- Modelo compacto en parametros entrenables (188.557), pensado para inferencia en entornos modestos.
- Version reducida en navegador mediante `model.bin` y `meta.json`.
- Sin soporte de generacion de texto, razonamiento multi-paso, tool calling, vision, audio ni agentes.

## Casos de uso

- Prototipo docente de clasificacion de intenciones: utilizado para ilustrar el flujo completo de un pipeline NLP con transfer learning desde embeddings FastText.
- Enrutamiento basico de quejas en una demo: separar mensajes de "donde esta mi pedido" o "quiero cancelar" en un prototipo interactivo alojado en Hugging Face Spaces.
- Etiquetado preliminar de mensajes cortos en arabe antes de una revision humana, usando umbrales de confianza altos (a 0,9 se acepta un 11 % de las frases con una precision del 74 %).
- Obtencion de caracteristicas (features) mediante la penultima capa de la BiLSTM para entrenar clasificadores posteriores mas complejos.
- Validacion de mensajes en formularios de contacto: descartar mensajes fuera de dominio antes de pasarlos a un sistema de ticketing.
- Linea base (baseline) para comparar futuras implementaciones de clasificacion de intenciones en arabe con modelos mas grandes como AraBERT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test, 389 frases) | 0,491 |
| Loss (test) | 1,514 |
| Azar aleatorio (13 clases) | ~0,08 |

Umbral de confianza:

| Umbral | Porcentaje de mensajes aceptados | Precision en ese subconjunto |
|---|---|---|
| 0,5 | 69 % | 62 % |
| 0,7 | 43 % | 75 % |
| 0,9 | 11 % | 74 % |

Comparacion interna entre variantes (fases del proyecto):

| Modelo | Datos | Accuracy test |
|---|---|---|
| SimpleRNN (enfoque de clase) | 260 frases originales | 0,41 |
| BiLSTM | 260 frases originales | 0,52 |
| BiLSTM (modelo final) | 521 frases originales | 0,49 |

El autor advierte de que las dos ultimas filas no son directamente comparables porque se midieron sobre conjuntos de test distintos y de distinto tamano.

## Requisitos de hardware

- El modelo emplea `model.keras` con TensorFlow/Keras, y las especificaciones no estan publicadas. Con 6,19 millones de parametros, una implementacion en memoria se situa en el orden de decenas de megabytes (no disponible el dato oficial).
- Inferencia en CPU: viable para uso individual, con latencia del orden de milisegundos a decenas de milisegundos por frase (no disponible el valor medido).
- GPU: no se reportan GPU de referencia; al tratarse de una BiLSTM pequena de 64 unidades, no es necesaria GPU dedicada.
- Compatibilidad con GPUs de consumo: si, cabe sobradamente en cualquier GPU de consumo e incluso en CPU. No se probo en CUDA/ROCm de forma documentada.
- Despliegue: cargable via TensorFlow/Keras; la version reducida `model.bin` apunta a despliegue web en el navegador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| abdullah-7/tawseel-intent-bilstm | 6.188.557 (188.557 entrenables) | 30 tokens | CC BY-SA 3.0 | Publicado, uso academico |
| Modelos Basados en AraBERT (no se dispone de referencia concreta en la informacion) | no disponible | no disponible | no disponible | no disponible |
| Clasificadores basados en reglas o FastText supervisado | no disponible | no aplica | no disponible | no disponible |

No se han proporcionado resultados de comparativas frente a modelos externos. El propio proyecto documenta una comparacion interna SimpleRNN vs. BiLSTM con los valores de la tabla anterior.

## Limitaciones y advertencias

- El autor declara explicitamente que es un modelo docente, no apto para produccion.
- Accuracy de 0,491 sobre 389 frases de test: insuficiente para uso real en la mayoria de escenarios.
- Entrenado sobre datos generados sinteticamente, no sobre conversaciones reales de clientes.
- Ventana de contexto de solo 30 tokens: los mensajes largos se truncan y pierden informacion.
- Sin soporte de idiomas distintos al arabe.
- No debe emplearse en acciones sensibles como cancelaciones sin confirmacion del usuario.
- Licencia CC BY-SA 3.0: obliga a mantener el mismo tipo de licencia en obras derivadas y a atribuir; comprobar compatibilidad con tu proyecto comercial.
- Al ser CC BY-SA 3.0, tal como senala el autor, la licencia deriva de los vectores FastText `cc.ar.300` incrustados.
- Riesgo de alucinacion: no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas por falta de precision.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdullah-7/tawseel-intent-bilstm
- Dataset: https://huggingface.co/datasets/abdullah-7/tawseel-intent-dataset
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/abdullah-7/tawseel-intent-classifier
- Vectores FastText arabes `cc.ar.300`: https://fasttext.cc/docs/en/crawl-vectors.html
