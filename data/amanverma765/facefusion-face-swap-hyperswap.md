# amanverma765/FaceFusion-Face-Swap-Hyperswap

## Resumen

FaceFusion-Face-Swap-Hyperswap es un Space de Hugging Face (aplicacion Gradio) que empaqueta el pipeline de face swapping de FaceFusion v3.3.2 en una version modificada, con procesamiento exclusivo en CPU y un comprobador de calidad facial previo al intercambio. Lo publica el usuario amanverma765 bajo licencia MIT y su funcion es ofrecer una interfaz web autocontenida para sustituir rostros en imagenes usando los modelos ONNX Hyperswap (1a y 1b, 256 px) e Inswapper-128, con un paso opcional de mejora facial mediante GPEN-BFR-512.

No se trata de un modelo de lenguaje ni de un modelo fundacional entrenado por el autor: el repositorio es una aplicacion de inferencia que orquesta pesos ONNX de terceros (Hyperswap e Inswapper, procedentes del ecosistema FaceFusion) sobre runtime CPU. Por tanto, no hay parametros, contexto, tokenizador ni dataset de entrenamiento propios que reportar; la ficha describe la aplicacion, sus modelos componentes y sus implicaciones practicas.

Su relevancia es acotada pero concreta: elimina la dependencia de GPU y de cuotas de inferencia, permite duplicar el Space en una cuenta privada y anade una capa de validacion (desenfoque, iluminacion, tamano y angulo de rostro, oclusion) que reduce iteraciones fallidas. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion Gradio 5.50.0 sobre FaceFusion v3.3.2 (edicion modificada); modelos de face swap en ONNX |
| Parametros totales | no disponible (los pesos concretos de Hyperswap 1a/1b e Inswapper-128 no se detallan en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en formato ONNX para ejecucion en CPU |
| Idiomas soportados | no disponible (la interfaz esta en ingles; el procesamiento es de imagen, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (Hyperswap_1b_256.onnx, Hyperswap_1a_256.onnx, Inswapper-128) y modelos de mejora facial (GPEN-BFR-512) |
| Entorno de ejecucion | Python 3.12, Gradio 5.50.0, CPU sin GPU |
| Formato de salida | PNG sin compresion, preservando dimensiones de la imagen original |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Es una aplicacion de inferencia que encadena tres etapas: deteccion y seleccion de rostro (con control de orden e indice cuando hay varias caras), intercambio facial mediante un modelo ONNX (Hyperswap 1b de 256 px como opcion por defecto, Hyperswap 1a de 256 px como alternativa mas estable, o Inswapper-128) y, opcionalmente, mejora del resultado con GPEN-BFR-512. Todo el pipeline corre en CPU, lo que condiciona la latencia pero elimina la necesidad de VRAM.

La model card no aporta informacion sobre los datos de entrenamiento de los modelos ONNX subyacentes (composicion del dataset, numero de identidades, resolucion de entrenamiento mas alla de los 256 px declarados, ni si hubo etapas de refinamiento perceptual). Tampoco documenta innovaciones tecnicas propias mas alla del comprobador de calidad, que aplica heuristicas de nitidez, exposicion, tamano minimo de rostro, angulo frontal y oclusion antes de ejecutar el swap. Cualquier afirmacion sobre el entrenamiento de Hyperswap o Inswapper requeriria consultar las fuentes originales de FaceFusion, no incluidas en la informacion disponible.

## Capacidades

- Intercambio de rostro imagen a imagen con salida en PNG sin perdida de calidad y preservacion de dimensiones.
- Soporte de tres modelos de swap: Hyperswap_1b_256 (recomendado por el autor), Hyperswap_1a_256 (mas estable, menos artefactos) e Inswapper-128 (pensado para combinarse con el enhancer).
- Mejora facial opcional con GPEN-BFR-512, con fuerza recomendada del 70-80 %.
- Selector de rostro por orden e indice cuando la imagen objetivo contiene varias caras.
- Comprobador de calidad de la imagen fuente: deteccion de desenfoque, calidad de iluminacion, tamano de rostro, angulo y oclusion, con informe en verde, amarillo o rojo y recomendaciones.
- Ejecucion en CPU sin cuota de GPU, con posibilidad de duplicar el Space en una cuenta privada.
- Interfaz web Gradio con carga de imagenes, seleccion de modelo y descarga del resultado.
- No incluye generacion de texto, codigo, matematicas, vision general, tool calling, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Prototipado de efectos visuales sin GPU: un estudio pequeno puede duplicar el Space y generar pruebas de sustitucion de rostro en CPU antes de invertir en un pipeline de produccion con GPU.
- Prevalidacion de material grafico: el comprobador de calidad permite descartar imagenes desenfocadas, mal iluminadas o con rostros pequenos antes de enviarlas a un pipeline de swap mas costoso, ahorrando ejecuciones fallidas.
- Anonimizacion controlada de imagenes en entornos con restricciones de GPU: al no requerir acelerador, puede desplegarse en servidores modestos para sustituir rostros en conjuntos de imagenes internos, siempre con consentimiento y base legal.
- Demostraciones educativas de tecnicas de manipulacion facial: util para explicar en un curso como funcionan los modelos de swap y que heuristicas de calidad se aplican, con la ventaja de que todo corre en CPU y es replicable.
- Evaluacion comparativa de modelos de swap: el selector permite contrastar Hyperswap 1b, 1a e Inswapper-128 sobre la misma imagen para decidir cual encaja mejor en un flujo concreto.
- Generacion de material para pruebas de robustez de sistemas de reconocimiento facial: equipos de seguridad pueden usar el Space para crear variantes de rostro y medir la resistencia de sus detectores, en un entorno aislado y con datos autorizados.
- Integracion en flujos de postproduccion de baja escala: para retoques puntuales donde la latencia en CPU es aceptable y no se dispone de estacion con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad de swap (por ejemplo, identidad, naturalidad o artefactos) ni comparaciones con otros modelos. Solo menciona cualitativamente que Hyperswap_1b ofrece la mejor calidad en la mayoria de casos, que 1a es mas estable y que Inswapper-128 funciona bien con el enhancer.

## Requisitos de hardware

- VRAM estimada: 0 GB; el pipeline esta disenado para ejecutarse integramente en CPU.
- GPU recomendadas: no aplica segun la model card; no se documenta soporte GPU en esta edicion.
- Cabe en cualquier equipo consumer: el requisito es CPU y memoria RAM suficiente para cargar los modelos ONNX y las imagenes; no se especifica el minimo de RAM.
- Opciones de despliegue: Space de Hugging Face (publico o duplicado en cuenta privada), ejecucion local con Python 3.12 y Gradio 5.50.0 siguiendo el `app.py` del repositorio.
- Latencia y throughput: no disponibles de forma numerica. La model card advierte que si el procesamiento supera los 30 segundos el Space puede congelarse (bug conocido de Gradio) y recomienda reiniciarlo desde Settings, lo que indica latencias del orden de decenas de segundos en CPU para una sola imagen.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos de swap | Ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| FaceFusion-Face-Swap-Hyperswap (este Space) | Aplicacion Gradio sobre FaceFusion v3.3.2 | Hyperswap 1a/1b 256, Inswapper-128 | CPU | MIT | Incluye comprobador de calidad facial |
| FaceFusion (proyecto original) | Pipeline de manipulacion facial | Conjunto amplio de modelos de swap y enhancers | CPU y GPU | Consultar licencia del proyecto original | Base sobre la que se construye esta edicion |
| InsightFace / Inswapper | Libreria y modelo de referencia | Inswapper-128 | CPU y GPU | Consultar licencia de InsightFace | Modelo clasico citado como componente |
| Roop / FaceFusion forks | Aplicaciones de swap | Inswapper y variantes | CPU y GPU | Variables segun fork | Ecosistema previo con enfoques similares |

La comparativa se limita a nivel de herramienta porque la model card no aporta parametros, contexto ni benchmarks de los modelos ONNX, y no se dispone de datos verificables de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; cualquier expectativa en ese sentido es incorrecta.
- Ausencia total de datos de entrenamiento de los modelos ONNX: no se puede auditar sesgo, composicion del dataset ni calidad por demografia facial.
- Riesgo elevado de artefactos en rostros con angulos extremos, oclusiones (gafas, manos, sombreros) o tamanos inferiores a 200 px, segun las propias recomendaciones del autor.
- Hyperswap_1b falla ocasionalmente en rostros concretos; el autor recomienda 1a como respaldo.
- La edicion esta pensada para CPU, por lo que la latencia puede superar los 30 segundos y provocar el congelamiento del Space (bug conocido de Gradio).
- Uso dual: la suplantacion de identidad y la generacion de contenido enganoso son riesgos reales; la licencia MIT no exime de obligaciones legales sobre proteccion de datos, derecho a la propia imagen y normativa sobre contenidos sinteticos.
- No se documentan limitaciones de idioma porque la aplicacion no procesa lenguaje; la interfaz esta en ingles.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado; el repositorio fue creado y actualizado el mismo dia.
- La licencia MIT cubre el codigo de la aplicacion, pero los pesos de terceros (Hyperswap, Inswapper, GPEN-BFR-512) pueden tener condiciones propias no detalladas en la model card; conviene verificarlas antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amanverma765/FaceFusion-Face-Swap-Hyperswap
- Documentacion de FaceFusion: https://docs.facefusion.io
- Documentacion del comprobador de calidad (referenciada en el repo): FACE_QUALITY_CHECKER.md
- Resumen de implementacion (referenciado en el repo): IMPLEMENTATION_SUMMARY.md
- Licencia del repositorio: LICENSE.md
