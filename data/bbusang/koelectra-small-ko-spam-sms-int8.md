# BBuSang/koelectra-small-ko-spam-sms-int8

## Resumen

KoELECTRA-small-ko-spam-sms-int8 es un clasificador binario de mensajes SMS/MMS en coreano que devuelve una probabilidad de spam (0 a 1). Lo desarrolla el usuario BBuSang y parte del modelo base monologg/koelectra-small-v3-discriminator, un transformer tipo ELECTRA de tamano small. El problema que resuelve es la deteccion de spam y smishing (phishing por SMS) en el propio dispositivo movil, por lo que se distribuye como un unico archivo ONNX con cuantizacion dinamica int8 de 14,7 MB.

La relevancia practica esta en el despliegue en el borde: con 14,7 MB y unos 19 ms por mensaje en CPU de un solo hilo (medicion en PC de sobremesa, sin medicion en movil), el modelo cabe en un telefono y permite filtrar mensajes sin enviar el texto a un servidor. Se ha ajustado con unos 29.886 mensajes durante 3 epocas, con longitud maxima de 128 tokens y semilla 0.

Es un modelo muy especializado y de alcance limitado: solo coreano, solo clasificacion de texto, sin generacion ni tool calling, y con advertencias explicitas del autor sobre variabilidad entre ejecuciones y sobre la licencia de parte de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (KoELECTRA-small-v3-discriminator), clasificador binario |
| Parametros totales | no disponible (modelo base de tamano "small"; el archivo int8 ocupa 14,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_len usado en el ajuste) |
| Tipos de cuantizacion | int8 dinamica (ONNX, opset 17) |
| Idiomas soportados | coreano (ko) |
| Licencia | other / unspecified (el autor indica que la licencia del modelo base es Apache-2.0, pero la del modelo publicado figura como "other" y la de parte de los datos de entrenamiento esta sin confirmar) |
| Formato de pesos | ONNX (model.int8.onnx) |
| Libreria | onnx |
| Pipeline | text-classification |
| Entradas del modelo | input_ids, attention_mask, token_type_ids |
| Salida | logits de forma (B, 2); el indice 1 tras softmax es la probabilidad de spam |
| Umbral por defecto | 0,8627 (elegido para mantener falsos positivos <= 1 % en el conjunto de validacion) |
| Repo | 0,0 GB declarados en la ficha de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias derivado de KoELECTRA-small-v3-discriminator, un transformer encoder de la familia ELECTRA preentrenado en coreano. Sobre esa base se anadio una cabeza de clasificacion binaria y se ajusto con 29.886 mensajes durante 3 epocas, max_len 128, semilla 0, en una RTX 2060 en aproximadamente 4 minutos. El resultado se exporto a ONNX con cuantizacion dinamica int8 (opset 17).

El preprocesado es parte critica del entrenamiento y debe replicarse en inferencia: se elimina el prefijo [Web발신], se unifican las URL como <URL> y se eliminan telefonos, correos, codigos de verificacion y numeros largos. El repositorio incluye normalize.py con la funcion norm_for_model, y el autor advierte de que introducir el texto original sin normalizar cambia el rendimiento. Los datos de entrenamiento no se publican: combinan mensajes reales recibidos por el equipo (con datos personales enmascarados), mensajes sinteticos y aumentados, y una parte del conjunto publico meal-bbang/Korean_message cuya licencia no esta indicada. El conjunto jmjmjm3/kor-smishing-message (CC BY-NC-SA 4.0) se excluyo del entrenamiento por ser no comercial. Como criterio de etiquetado, los anuncios legales con marca (광고) se consideran normales, mientras que apuestas, smishing, fraude, prestamos ilegales y promocion de contenido para adultos se etiquetan como spam. Se filtraron del entrenamiento las frases casi identicas a las de evaluacion (Jaccard de 3-gramas de esqueleto >= 0,8).

## Capacidades

- Clasificacion binaria de mensajes SMS/MMS en coreano: devuelve una probabilidad de spam entre 0 y 1 a partir de los logits (indice 1 tras softmax).
- Deteccion de smishing y fraude por mensaje de texto, segun el criterio de etiquetado descrito.
- Inferencia en el dispositivo: un unico archivo ONNX int8 de 14,7 MB, pensado para ejecutarse en movil.
- Ejecucion en CPU: unos 19 ms por mensaje con 1 hilo en un PC de sobremesa; no hay medicion en telefono.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes.
- No es multilingue: solo coreano.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Filtrado de spam en la aplicacion de mensajes del telefono: el modelo se ejecuta localmente sobre cada SMS entrante y, si la probabilidad supera el umbral, se marca o se mueve a una carpeta de spam. Es adecuado por su tamano (14,7 MB) y su latencia en CPU, y evita enviar el contenido del mensaje a un servidor.
- Aviso de posible smishing con confirmacion del usuario: en lugar de bloquear de forma automatica, la aplicacion muestra una advertencia cuando la probabilidad es alta y pide confirmacion. El autor recomienda explicitamente no usar el modelo como unica fuente de decision de bloqueo.
- Moderacion en pasarelas de SMS o plataformas de mensajeria: clasificacion previa de mensajes antes de reenviarlos o de aplicar politicas de contenido, aplicando la normalizacion norm_for_model en el pipeline.
- Analisis de bandeja de entrada en herramientas de seguridad: procesamiento por lotes de mensajes almacenados para marcar candidatos a spam y priorizar la revision manual.
- Investigacion sobre deteccion de smishing en coreano: modelo base cuantizado y reproducible para comparar tecnicas de normalizacion de texto o de umbralizacion sobre un conjunto de evaluacion propio.
- Prototipado rapido en entornos sin GPU: al ser ONNX int8 y ejecutarse en CPU, sirve para validar un flujo de clasificacion de mensajes antes de invertir en un modelo mayor o en un servicio en la nube.
- Integracion en sistemas de telefonia o centros de mensajes: puntuacion de mensajes en tiempo casi real en servidores modestos, siempre que se revalide el umbral en el hardware de destino.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto propio de mensajes reales no usados en entrenamiento (conjunto comun del equipo v0: 1.539 mensajes, divididos 50:50 en validacion y test por grupos de casi duplicados; el umbral se eligio solo en validacion).

| Metrica | Valor |
|---|---|
| Recall en test | 0,976 (161/165) |
| Falsos positivos en test | 0,50 % (3/603) |
| Intervalo de confianza al 95 % (recall) | 0,952 - 0,994 |
| Intervalo de confianza al 95 % (falsos positivos) | 0,0 - 1,15 % |
| AUC | 0,999 |
| Falsos positivos en 100 repeticiones de la particion | mediana 1,16 % (percentiles 5-95: 0,33 - 2,0 %); en el 53 % de las particiones se supera el 1 % |
| Falsos positivos con datos publicos no usados en entrenamiento | aproximadamente 2 % |
| Variacion entre semillas (0, 1, 2) | falsos positivos 0,50 %, 0,66 % y 1,16 % en el mismo conjunto de evaluacion |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, KLUE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el archivo ONNX int8 ocupa 14,7 MB, por lo que el consumo de memoria es minimo (del orden de decenas de MB con el runtime y el tokenizador).
- GPU recomendadas: no son necesarias; el autor midio la inferencia en CPU. El ajuste se hizo en una RTX 2060 en unos 4 minutos.
- Cabe en cualquier GPU consumer y en telefonos moviles; no hay medicion de latencia en telefono.
- Opciones de despliegue: onnxruntime (libreria declarada), con el tokenizador de KoELECTRA incluido en la carpeta tokenizer/; el repositorio aporta inference.py y normalize.py como codigo de ejemplo.
- Latencia y throughput: aproximadamente 19 ms por mensaje con 1 hilo de CPU en un PC de sobremesa; no se proporcionan datos de throughput por lotes ni de latencia en movil.
- Requisito de software: onnxruntime, transformers y numpy (segun las instrucciones del autor).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base monologg/koelectra-small-v3-discriminator es un encoder coreano de tamano small con licencia Apache-2.0, pero no se dispone de sus metricas de clasificacion de spam para comparar.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BBuSang/koelectra-small-ko-spam-sms-int8 | no disponible (base small, 14,7 MB en int8) | 128 tokens | Clasificacion spam/smishing en coreano | other / unspecified | ONNX en Hugging Face |
| monologg/koelectra-small-v3-discriminator | no disponible | no disponible | Modelo base coreano (encoder) | Apache-2.0 | Hugging Face |
| Alternativas de clasificacion de spam en coreano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no garantiza falsos positivos <= 1 %: el conjunto de mensajes normales de evaluacion tiene unos 600 ejemplos, insuficiente para estimar ese nivel con precision (se necesitarian unos 1.500 normales en validacion y otros tantos en test).
- Gran variabilidad entre ejecuciones de entrenamiento: cambiando solo la semilla, los falsos positivos pasan de 0,50 % a 1,16 % en el mismo conjunto de evaluacion. El archivo publicado corresponde a la semilla 0.
- El conjunto de evaluacion procede de los telefonos de unos pocos usuarios; el rendimiento puede diferir con otros usuarios, operadoras o periodos. Con datos publicos no usados en entrenamiento, los falsos positivos fueron de aproximadamente 2 %.
- Sensibilidad a cambios de redaccion del spam: si el emisor modifica las plantillas, el rendimiento puede caer. No debe usarse como unica fuente para bloquear mensajes; conviene combinarlo con confirmacion del usuario y flujos de reporte.
- Dependencia fuerte de la normalizacion: es obligatorio aplicar norm_for_model (eliminacion de [Web발신], sustitucion de URL por <URL>, eliminacion de telefonos, correos, codigos y numeros largos) tanto en entrenamiento como en produccion.
- Variacion numerica del int8 segun CPU y version de onnxruntime: al comparar el PC de entrenamiento (AVX2) con otra CPU (AVX-VNNI, onnxruntime 1.29), 10 de 500 mensajes de evaluacion difirieron en mas de 0,01 (maximo 0,23) y 2 cambiaron la decision respecto al umbral. Hay que revalidar el umbral en el dispositivo de despliegue.
- Licencia incierta: parte de los datos de entrenamiento (meal-bbang/Korean_message) no tiene licencia indicada y el modelo figura como "other / unspecified"; el uso comercial requiere verificacion previa.
- Alcance muy restringido: solo coreano, solo clasificacion binaria de mensajes, contexto de 128 tokens y sin capacidades generativas, de razonamiento o de llamada a herramientas.
- Sesgos: no se han documentado sesgos especificos, pero el entrenamiento con mensajes de un grupo reducido de usuarios puede introducir sesgos de dominio y de estilo de redaccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BBuSang/koelectra-small-ko-spam-sms-int8
- Modelo base: https://huggingface.co/monologg/koelectra-small-v3-discriminator
- Conjunto de datos citado (licencia sin indicar): https://huggingface.co/datasets/meal-bbang/Korean_message
- Conjunto de datos excluido del entrenamiento (CC BY-NC-SA 4.0): https://huggingface.co/datasets/jmjmjm3/kor-smishing-message
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
