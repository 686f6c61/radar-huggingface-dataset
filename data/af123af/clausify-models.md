# af123Af/clausify-models

## Resumen

Clausify models es un repositorio de dos checkpoints de distilbert-base-uncased afinados para tareas de analisis de contratos legales sobre el conjunto de datos CUAD (Contract Understanding Atticus Dataset). Lo desarrolla el usuario af123Af como componente del prototipo de aplicacion Clausify, y resuelve dos subtareas complementarias: deteccion de presencia de clausulas (clasificacion binaria por ventana de texto) y extraccion del span de la clausula (question answering extractivo). Ambos checkpoints se entrenaron sobre el split de 408 contratos de entrenamiento de CUAD con una particion 80/20 a nivel de contrato y semilla 42.

La relevancia del proyecto es practica: demuestra como un modelo encoder pequeno (DistilBERT, ~66 millones de parametros) puede resolver tareas de revision contractual con resultados razonables (micro-F1 de 0.692 en presencia y token-F1 de 0.764 en extraccion de span) sin necesidad de infraestructura de inferencia pesada. Es un ejemplo de destilacion aplicada a un dominio vertical regulado, donde la trazabilidad de la evaluacion (102 contratos de test reservados) importa tanto como la metrica.

Se trata de un prototipo de investigacion, no de un producto legal. El autor lo declara explicitamente en la model card: los resultados no constituyen asesoramiento juridico y el modelo no debe usarse como sustituto de revision profesional. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto incipiente y sin validacion externa por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | ~66 millones (DistilBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de DistilBERT); ventanas de 2.000 caracteres en la tarea de presencia |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | no disponibles (el modelo base es uncased en ingles; CUAD es un corpus en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,4 GB |
| Modelo base | distilbert-base-uncased |
| Dataset de entrenamiento | theatticusproject/cuad (408 contratos de train) |
| Tarea 1 | Clasificacion de presencia de clausula por ventana (max-pooling sobre ventanas) |
| Tarea 2 | Question answering extractivo (span de clausula) |

## Arquitectura y entrenamiento

Ambos checkpoints parten de distilbert-base-uncased, un encoder transformer de 6 capas y ~66 millones de parametros obtenido por destilacion de BERT-base. La tarea de presencia se formula como clasificacion binaria sobre ventanas de 2.000 caracteres: cada ventana se evalua de forma independiente y la prediccion final del documento se obtiene por max-pooling sobre las ventanas. La tarea de span se formula como question answering extractivo al estilo SQuAD: dada una pregunta de categoria y una ventana que contiene la respuesta, el modelo predice los indices de inicio y fin del fragmento.

El entrenamiento se realizo sobre el split de 408 contratos de CUAD, con una particion 80/20 a nivel de contrato (no a nivel de fragmento) y semilla 42, lo que evita fugas de informacion entre train y test. La evaluacion se reporta sobre 102 contratos reservados. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de CUAD, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en encoders de este tipo). Tampoco se detalla si hubo data augmentation, hard negative mining o ajuste de hiperparametros mas alla de lo indicado.

## Capacidades

- Clasificacion de presencia de clausulas contractuales: dado un par (pregunta de categoria, ventana de texto), predice si la ventana contiene la clausula.
- Extraccion de spans de clausulas: dado un par (pregunta de categoria, ventana con respuesta), devuelve los indices del fragmento que responde.
- Procesamiento por ventanas deslizantes: la tarea de presencia agrega predicciones por max-pooling, lo que permite cubrir documentos mas largos que el limite de 512 tokens.
- Dominio especializado en contratos legales en ingles (CUAD cubre 41 categorias de clausulas).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni modalidades distintas de texto.
- No dispone de modo de razonamiento explicito (thinking mode).
- Capacidades multilingues no documentadas; el modelo base es uncased en ingles.

## Casos de uso

- Revision automatizada de contratos en pipelines de legal tech: el checkpoint de presencia permite filtrar documentos o secciones que contienen clausulas de interes (por ejemplo, limitacion de responsabilidad o renovacion automatica) antes de la revision humana, reduciendo el volumen de lectura.
- Extraccion de clausulas para bases de conocimiento contractual: el checkpoint de span devuelve el fragmento exacto que responde a una categoria, lo que facilita poblar un indice estructurado de obligaciones y derechos por contrato.
- Pre-revision en due diligence: dado un lote de contratos, el sistema marca que documentos contienen cada tipo de clausula y extrae el texto relevante para que el abogado valide, acelerando la fase de triaje.
- Alertas de riesgo contractual: combinando presencia y span, se pueden generar avisos sobre clausulas potencialmente problematicas (indemnizaciones, no competencia) con el texto de soporte citado.
- Anotacion asistida para equipos legales: el modelo propone spans que un revisor humano acepta o corrige, sirviendo como herramienta de etiquetado semiautomatico para construir datasets propios.
- Investigacion en NLP juridico: el par de checkpoints y su evaluacion reproducible (split semilla 42, contratos reservados) sirven como linea base para comparar tecnicas de extraccion de clausulas sobre CUAD.
- Clasificacion de contratos en entornos con recursos limitados: al ser DistilBERT, se puede desplegar en CPU o GPU consumer, lo que permite integraciones en herramientas internas sin infraestructura dedicada.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la model card, medidos sobre 102 contratos de test reservados:

| Tarea | Metrica | Resultado |
|---|---|---|
| Presencia de clausula (presence_mil/final) | micro-F1 | 0,692 |
| Presencia de clausula en ensemble AND con baseline TF-IDF | micro-F1 | 0,779 |
| Extraccion de span (span/final) | token-F1 (dada ventana con respuesta) | 0,764 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El token-F1 de span se mide condicionado a que la ventana contenga la respuesta, por lo que no es directamente comparable con metricas de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un solo checkpoint (~66 M de parametros); en fp16, aproximadamente 150 MB de pesos mas overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (GTX 1050 o superior, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; exportacion a ONNX Runtime o TorchScript para produccion; integracion con FastAPI o similares. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clausify models (este) | ~66 M | 512 tokens | Presencia y span de clausulas CUAD | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | ~66 M | 512 tokens | Representaciones generales en ingles | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Representaciones generales en ingles | Apache 2.0 | Hugging Face |
| Modelos generativos tipo Llama o Mistral | miles de millones | 8k-128k | Generacion y QA zero-shot | licencias variables | Hugging Face |

La comparativa con modelos generativos no es directa: Clausify es un encoder discriminativo especializado, no un modelo de generacion. Frente a distilbert-base-uncased, la diferencia es el afinamiento sobre CUAD; frente a bert-base-uncased, Clausify sacrifica capacidad representacional a cambio de menor coste de inferencia. No se dispone de resultados de benchmarks de modelos comparables sobre CUAD en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion: el autor declara explicitamente que no constituye asesoramiento juridico y que no debe usarse como sustituto de revision profesional.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre CUAD, hereda los sesgos de ese corpus (contratos en ingles, principalmente de jurisdiccion estadounidense).
- Riesgo de alucinacion: bajo en sentido estricto (es un encoder extractivo, no genera texto), pero puede producir falsos positivos en presencia y spans incorrectos en extraccion.
- Limitaciones de contexto: 512 tokens por ventana; documentos largos requieren segmentacion y agregacion, lo que puede perder clausulas que cruzan fronteras de ventana.
- Limitaciones de idioma: el modelo base es uncased en ingles y CUAD esta en ingles; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del dataset CUAD y de los contratos subyacentes debe verificarse por separado antes de un despliegue comercial.
- Caveat de produccion: el token-F1 de span se mide condicionado a que la ventana contenga la respuesta; en un pipeline real, los errores de la etapa de presencia se propagan a la de extraccion.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso independiente ni de replicacion de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/af123Af/clausify-models
- Repositorio de la aplicacion Clausify: https://github.com/afnanmz168/clausify-p3-app
- Repositorio de evaluacion y detalles: https://github.com/afnanmz168/clausify-p3
- Dataset CUAD en Hugging Face: https://huggingface.co/datasets/theatticusproject/cuad
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert/distilbert-base-uncased
