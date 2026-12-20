# F010110/bert-disaster-tweets-classifier

## Resumen

`F010110/bert-disaster-tweets-classifier` es un modelo de clasificación binaria de texto obtenido mediante ajuste fino de `google-bert/bert-base-uncased` sobre el conjunto de datos de la competición de Kaggle "NLP with Disaster Tweets". El autor, F010110, lo publica en Hugging Face con licencia Apache 2.0 y lo orienta al despliegue en el navegador mediante Transformers.js y WebAssembly, para lo cual incluye una versión ONNX cuantizada a INT8.

La tarea que resuelve es distinguir si un tuit describe un desastre real (`1`) o no (`0`), un problema clásico de clasificación de texto corto con ambigüedad léxica (por ejemplo, "fire" como incendio o como despido). Con 109,48 millones de parámetros, arquitectura BERT-base y una ventana de contexto de 512 tokens, es un modelo pequeño y desplegable en entornos con recursos limitados.

Su relevancia práctica reside en que combina un checkpoint PyTorch estándar (`model.safetensors`) con un ONNX cuantizado listo para inferencia en cliente, lo que permite integrar un clasificador de alertas en aplicaciones web sin servidor de inferencia dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional) |
| Parametros totales | 109.483.778 (109,48 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base admite 512 tokens como maximo) |
| Tipos de cuantizacion | INT8 (version ONNX `model_quantized.onnx`); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (PyTorch/Transformers) y ONNX cuantizado INT8 para Transformers.js/WebAssembly |

Otros datos del repositorio: tamano aproximado de 0,6 GB, libreria `transformers.js`, pipeline `text-classification`, modelo base `google-bert/bert-base-uncased`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `bert-base-uncased`: un transformer encoder de 12 capas, 12 cabezas de atencion y dimension oculta de 768, con tokenizador WordPiece en minusculas. Sobre el embedding de la representacion `[CLS]` se anade una cabeza de clasificacion de dos clases, sustituyendo la cabeza original de enmascaramiento de lenguaje y prediccion de siguiente frase.

El ajuste fino se realizo sobre el conjunto de datos de "NLP with Disaster Tweets" de Kaggle, con una particion indicada por el autor de 6.090 ejemplos de entrenamiento, 1.523 de validacion y 3.263 de test. La model card no detalla hiperparametros (tasa de aprendizaje, epocas, tamano de lote), funcion de perdida, ni si se aplico algun tipo de regularizacion o aumento de datos. Tampoco se documenta el uso de tecnicas como RLHF o DPO, algo esperable en un modelo de clasificacion supervisada. La innovacion tecnica relevante es operativa mas que arquitectonica: la exportacion a ONNX con cuantizacion INT8 para ejecucion en WebAssembly mediante Transformers.js.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve la etiqueta `0` (`Non-Disaster`) o `1` (`Real Disaster`).
- Clasificacion de textos cortos, tipicamente tuits, con una ventana de contexto de 512 tokens como maximo.
- Inferencia en cliente (navegador) mediante Transformers.js y ONNX Runtime Web, gracias al archivo ONNX cuantizado a INT8.
- Inferencia en servidor con la libreria Transformers de Hugging Face usando `model.safetensors`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni agentes.
- No dispone de capacidades de vision, audio ni modo "thinking".
- Multilingue: no; solo ingles.

## Casos de uso

- Monitorizacion de redes sociales para alertas de emergencia: el modelo puede clasificar en tiempo real un flujo de tuits y filtrar los que describen un desastre real, gracias a su tamano reducido (109,48 M de parametros) y a la version ONNX cuantizada, que permite ejecutarlo en el navegador o en un servidor modesto.
- Clasificacion en cliente dentro de una aplicacion web: con Transformers.js y el archivo `model_quantized.onnx`, se puede integrar la inferencia directamente en el navegador, sin enviar el texto a un servidor, lo cual es util en aplicaciones de privacidad o en entornos con conectividad intermitente.
- Filtrado previo de contenido en plataformas de comunicacion: uso como primera etapa de un pipeline que separa mensajes potencialmente criticos de mensajes cotidianos antes de pasarlos a un modelo mayor o a un operador humano.
- Etiquetado asistido de conjuntos de datos: aplicar el modelo a corpus de tuits no etiquetados para generar etiquetas preliminares que luego revisa un anotador, acelerando la construccion de datasets de desastres.
- Prototipado rapido de clasificadores de texto en entornos educativos: sirve como ejemplo de ajuste fino de BERT sobre una tarea binaria con metricas de validacion publicadas (accuracy 84,70 %, F1 82,20 %).
- Deteccion de crisis en cuadros de mando de analitica: combinado con un agregador de datos, permite calcular proporciones de tuits sobre desastres por region o franja horaria en paneles de seguimiento.
- Pruebas de regresion de pipelines de despliegue: al incluir dos formatos (safetensors y ONNX INT8), resulta util para validar que la version cuantizada reproduce el comportamiento de la version PyTorch en un entorno CI.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor (N = 1.523):

| Metrica | Valor |
|---|---|
| Accuracy | 84,70 % |
| Precision | 82,14 % |
| Recall | 82,26 % |
| F1-Score | 82,20 % |
| ROC-AUC | 0,9053 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos en tareas estandar (MMLU, GLUE, etc.), ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32, ~440 MB de pesos): aproximadamente 1 GB, incluyendo activaciones y tokenizador.
- VRAM estimada con la version ONNX INT8 (~110 MB): inferior a 500 MB, apta para CPU y para ejecucion en navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo consumer como RTX 3060, RTX 4090 o superiores lo ejecuta sin problema, aunque el modelo es demasiado pequeno para aprovechar su capacidad.
- Cabe en cualquier GPU consumer y en CPU de portatil; tambien en WebAssembly en navegador.
- Opciones de despliegue: Transformers.js (navegador/Node.js con ONNX Runtime Web), Hugging Face Transformers con PyTorch, ONNX Runtime (Python, C++, etc.), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| F010110/bert-disaster-tweets-classifier | 109,48 M | 512 tokens (maximo de BERT-base) | Clasificacion binaria de desastres | Apache 2.0 | Hugging Face, ONNX INT8 |
| google-bert/bert-base-uncased | 109,48 M | 512 tokens | Modelo base preentrenado (MLM/NSP) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base preentrenado | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base preentrenado | MIT | Hugging Face |

La comparativa se limita a arquitecturas base de la misma familia, ya que no se dispone de otros clasificadores de desastres publicados en la informacion proporcionada. Frente a `bert-base-uncased`, este checkpoint anade la cabeza de clasificacion y el formato ONNX cuantizado, pero pierde las cabezas de preentrenamiento. Frente a `distilbert-base-uncased` es mas grande y lento, aunque no hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no es util para textos en castellano u otros idiomas.
- Entrenado sobre un conjunto de datos pequeno (6.090 ejemplos de entrenamiento) y especifico de tuits de desastres, por lo que puede degradarse fuera de ese dominio o con textos mas largos o de otro registro.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos: con precision y recall en torno al 82 %, aproximadamente uno de cada cinco casos se clasifica mal en la validacion.
- Sensibilidad a la ambiguedad lexica propia de los tuits (palabras como "fire", "crash" o "storm" usadas en sentido figurado), que es precisamente el reto del dataset.
- La version ONNX cuantizada a INT8 puede presentar una ligera perdida de precision frente a los pesos PyTorch; el autor no publica metricas de la version cuantizada.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- No se documentan sesgos demograficos ni geograficos del conjunto de entrenamiento, aunque al proceder de tuits de Kaggle es previsible un sesgo hacia eventos y vocabulario anglofonos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento posterior.
- No dispone de informacion sobre hiperparametros de entrenamiento ni sobre reproducibilidad del ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/F010110/bert-disaster-tweets-classifier
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/F010110/bert-disaster-tweets-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
