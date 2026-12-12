# elajeff/greek-pii-redactor-ner-onnx

## Resumen

greek-pii-redactor-ner-onnx es la version cuantizada y exportada a ONNX del modelo elajeff/greek-pii-redactor-ner, un etiquetador de entidades nombradas (NER) especializado en la deteccion de informacion personal identificable (PII) en texto en griego. Lo desarrolla elajeff y resuelve un problema concreto: permitir la redaccion o anonimizacion de datos personales en documentos griegos sin necesidad de GPU ni de PyTorch en tiempo de inferencia.

El modelo se distribuye como un unico fichero ONNX de 561 MB pensado para ejecutarse en CPU. La cuantizacion es dinamica de 8 bits con `reduce_range=True` (pesos de 7 bits), una decision deliberada para evitar la saturacion en CPUs x86 sin instrucciones VNNI, que de otro modo degradaria la precision. Segun el autor, en su CPU de 12 hilos resulta entre 5,9 y 6,0 veces mas rapido que el modelo original en PyTorch, con una calidad practicamente identica.

La relevancia actual esta en el cumplimiento normativo: la redaccion de PII en griego es un requisito habitual en flujos de tratamiento de datos bajo el RGPD, y este modelo ofrece una via de despliegue ligera, sin dependencias pesadas y con licencia MIT, apta para entornos de produccion modestos o incluso para ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, segun el tag del repositorio) para token-classification |
| Parametros totales | no disponible (el modelo base en PyTorch ocupa 2,1 GB en pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX Runtime dynamic quantization de 8 bits con `reduce_range=True` (pesos de 7 bits) |
| Idiomas soportados | Griego (el) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico fichero de 561 MB) |

## Arquitectura y entrenamiento

El modelo base es un etiquetador de tokens basado en la familia XLM-RoBERTa (el tag del repositorio indica `xlm-roberta`), exportado a ONNX y cuantizado dinamicamente con ONNX Runtime. La exportacion y la cuantizacion se realizan mediante el script `eval/onnx_tagger.py` del repositorio del proyecto. El resultado es un grafo ONNX autocontenido que no requiere PyTorch para la inferencia.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la pagina del modelo en PyTorch para los datos de entrenamiento, los limites y la nota de licencia. Si se indica que el modelo no se entreno con Universal NER, lo que permite usar ese conjunto como prueba de generalizacion. La innovacion tecnica destacable es precisamente la eleccion de `reduce_range=True` para preservar la precision en CPUs sin VNNI.

## Capacidades

- Reconocimiento de entidades nombradas (NER) orientado a la deteccion de PII en griego.
- Etiquetado de nombres de persona con alta precision y recall (ver benchmarks).
- Clasificacion a nivel de token (pipeline `token-classification`).
- Ejecucion en CPU sin PyTorch, mediante el runtime de ONNX.
- Integracion con la herramienta greek-pii-redactor (version 0.3.0 o superior) para redaccion de documentos.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes; es un modelo discriminativo de etiquetado.

## Casos de uso

- Redaccion de PII en documentos legales y administrativos griegos: la herramienta greek-pii-redactor usa el modelo para sustituir nombres de persona por marcadores antes de compartir o archivar documentos, cumpliendo con requisitos de minimizacion de datos del RGPD.
- Anonimizacion previa a entrenamiento de modelos: antes de usar corpus griegos para ajuste fino, se pasa el etiquetador para eliminar nombres y reducir el riesgo de memorizacion de datos personales.
- Despliegue en entornos sin GPU: al ser un unico fichero ONNX de 561 MB y funcionar en CPU, encaja en servidores modestos, contenedores ligeros o incluso portatiles, sin necesidad de instalar CUDA ni PyTorch.
- Procesamiento por lotes de grandes volumenes de texto: la mejora de velocidad de 5,9 a 6,0 veces frente a PyTorch reduce el coste de ejecutar la redaccion sobre miles de documentos en pipelines nocturnos.
- Cumplimiento y auditoria de datos: integrado en flujos de revision para detectar y marcar PII en comunicaciones internas o expedientes antes de su publicacion o cesion a terceros.
- Preprocesado en sistemas de gestion documental: como paso previo a la indexacion o al analisis de texto, el modelo marca entidades de tipo persona para que el sistema decida si enmascararlas o restringir su acceso.
- Investigacion en NLP griego: sirve como referencia ligera para comparar tecnicas de cuantizacion y despliegue en CPU frente al modelo original en PyTorch.

## Benchmarks y rendimiento

Precision y recall de span exacto para nombres de persona, en CPU, segun la model card:

| Conjunto de prueba | Este modelo (P / R) | Modelo PyTorch 2,1 GB (P / R) |
|---|---|---|
| WikiANN `el` test, 2000 frases, 894 nombres | 0,920 / 0,936 | 0,913 / 0,931 |
| elNER4 test, 2000 frases, 1012 nombres | 0,958 / 0,965 | 0,955 / 0,964 |
| Universal NER Greek, 2521 frases, 509 nombres | 0,914 / 0,900 | 0,919 / 0,917 |
| Universal NER, mismas frases en minusculas | 0,907 / 0,898 | 0,897 / 0,912 |

En cuanto a velocidad, en una CPU de 12 hilos el modelo fue de 5,9 a 6,0 veces mas rapido que PyTorch: 32,1 s frente a 191,8 s para las frases de WikiANN (una ejecucion cada uno). El autor senala que en Universal NER encuentra menos nombres que el modelo PyTorch (458 frente a 467 tal cual, y 457 frente a 464 en minusculas), mientras que en WikiANN encuentra 5 mas.

## Requisitos de hardware

- Inferencia en CPU sin GPU; el fichero ONNX ocupa 561 MB y el repositorio completo 1,1 GB.
- No requiere PyTorch ni CUDA; solo ONNX Runtime y la herramienta greek-pii-redactor 0.3.0 o superior.
- Funciona en CPUs x86; el autor solo valido la precision en una CPU con VNNI, y advierte que sin `reduce_range` los pesos de 8 bits pueden saturar en CPUs sin VNNI.
- Despliegue mediante `pip install "greek-pii-redactor[onnx]"` y descarga del modelo con `hf download`.
- Latencia de referencia: 32,1 s para 2000 frases en una CPU de 12 hilos (aproximadamente 16 ms por frase).
- No se documentan requisitos de VRAM porque el modelo esta pensado para ejecucion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| elajeff/greek-pii-redactor-ner-onnx | 561 MB (ONNX) | no disponible | MIT | ONNX | Version cuantizada para CPU, 5,9-6,0x mas rapida que PyTorch |
| elajeff/greek-pii-redactor-ner | 2,1 GB (PyTorch) | no disponible | MIT | safetensors/PyTorch | Modelo base, misma calidad, requiere PyTorch |
| Modelos NER multilingues genericos (p. ej. XLM-R NER) | no disponible | no disponible | variable | variable | No especializados en PII griega; no se dispone de comparacion directa en la informacion |

No se dispone de datos de benchmarks de terceros para una comparacion cuantitativa con alternativas; la comparacion mas directa y documentada es con el modelo base en PyTorch.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para griego; no es fiable en otros idiomas.
- Solo se han publicado metricas para nombres de persona; el rendimiento en otras categorias de PII (direcciones, telefonos, identificadores) no se detalla en la informacion disponible.
- En Universal NER el modelo detecta algo menos de entidades que la version PyTorch (458 frente a 467), por lo que puede haber falsos negativos en textos fuera de dominio.
- La validacion de precision de la cuantizacion se hizo solo en una CPU con VNNI; en CPUs sin VNNI el comportamiento puede diferir.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la deteccion de entidades.
- Licencia MIT, que permite uso comercial, pero el autor remite a la pagina del modelo base para la nota de licencia completa y los datos de entrenamiento.
- No se documentan sesgos especificos; al tratarse de un modelo entrenado con corpus griegos, puede heredar sesgos de representacion de los mismos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Modelo base en PyTorch: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio del proyecto greek-pii-redactor: https://github.com/elajeff/greek-pii-redactor
