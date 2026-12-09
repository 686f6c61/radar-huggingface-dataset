# cmlaptr/distilbert-phishing-detector

## Resumen

`cmlaptr/distilbert-phishing-detector` es un modelo de clasificacion de texto publicado en Hugging Face por el usuario cmlaptr, construido sobre la arquitectura DistilBERT. Por su identificador y su tarea declarada (`text-classification`), esta pensado para detectar intentos de phishing, es decir, clasificar textos (probablemente correos, mensajes o URLs) como legitimos o maliciosos. El modelo cuenta con 66.955.010 parametros, lo que coincide con la configuracion estandar de DistilBERT-base (6 capas, 768 dimensiones ocultas), y se distribuye en formato safetensors con un tamano de repositorio de 0,3 GB.

La relevancia de este modelo radica en su aplicacion practica: la deteccion de phishing es un problema de seguridad recurrente y un clasificador compacto basado en DistilBERT puede desplegarse con latencia baja y coste minimo en comparacion con modelos generativos de gran tamano. Sin embargo, la model card esta practicamente vacia: es la plantilla autogenerada por Hugging Face, sin datos sobre desarrollador, datos de entrenamiento, metricas, licencia ni idiomas. Esto limita seriamente cualquier evaluacion rigurosa.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, lo que sugiere un artefacto reciente y sin validacion comunitaria. Cualquier uso en produccion deberia ir precedido de una evaluacion propia sobre un conjunto de datos representativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estandar admite 512 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido mediante destilacion por conocimiento de BERT-base, tal como describe el paper referenciado en las etiquetas del repositorio (arXiv:1910.09700, Sanh et al., 2019). El recuento de parametros (66,9 millones) es coherente con esa configuracion. Al ser un modelo de clasificacion, la cabeza superior es una capa lineal sobre el token `[CLS]` que produce logits para las clases definidas por el autor (probablemente binarias: phishing / no phishing, aunque no se especifica).

No hay informacion sobre el conjunto de datos de entrenamiento: ni numero de ejemplos, ni composicion, ni proceso de anotacion, ni si hubo ajuste fino adicional, RLHF o tecnicas de aumento de datos. Tampoco se documentan hiperparametros, regimen de precision ni infraestructura de computo. La model card es la plantilla autogenerada y todos los campos relevantes figuran como "More Information Needed". No se puede confirmar por tanto si el modelo fue realmente ajustado para la tarea de phishing o si se trata de un checkpoint base mal etiquetado.

## Capacidades

- Clasificacion de texto: produce etiquetas y puntuaciones de confianza para la tarea de deteccion de phishing declarada en el pipeline.
- Procesamiento de secuencias cortas y medias: al derivar de DistilBERT, esta limitado a entradas de hasta 512 tokens (valor estandar de la familia, no confirmado por el autor).
- Inferencia rapida en CPU y GPU de gama baja gracias a su tamano reducido.
- Compatibilidad con Text Embeddings Inference y con endpoints de Hugging Face, lo que facilita el despliegue como servicio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.

## Casos de uso

- Filtrado de correo entrante: clasificar automaticamente mensajes como sospechosos antes de que lleguen a la bandeja de entrada del usuario, usando el modelo como primera capa de un sistema de seguridad. Su tamano compacto permite procesar miles de mensajes por minuto en CPU.
- Moderacion de mensajes en plataformas de mensajeria: detectar enlaces o textos de ingenieria social en chats y foros, marcando conversaciones para revision humana.
- Enriquecimiento de alertas SOC: integrar el clasificador en un SIEM para priorizar alertas de phishing entre el ruido, reduciendo la carga de los analistas.
- Analisis de cuerpos de correo en pipelines de correo electronico transaccional: validar plantillas y contenidos antes de su envio masivo para evitar falsos positivos en filtros de destinatarios.
- Deteccion de smishing en SMS: clasificar mensajes de texto cortos que contengan URLs o solicitudes de credenciales, con umbral de confianza ajustable segun la politica de la organizacion.
- Investigacion academica sobre deteccion de phishing: servir como linea base ligera para comparar con modelos mas grandes o con enfoques basados en reglas, dado su bajo coste de inferencia.
- Pre-filtrado en navegadores o extensiones: clasificar el texto visible de una pagina o un formulario antes de enviar datos, siempre que la latencia y el contexto lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion, conjunto de test, metricas (precision, recall, F1, AUC) ni comparaciones. Tampoco hay datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB solo para pesos (66,9 M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en FP16: alrededor de 0,13 GB para pesos; en INT8, unos 0,07 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, T4, A10, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para estas ultimas.
- Cabe en GPU consumer y tambien en CPU: el modelo puede ejecutarse en un portatil convencional con latencias de milisegundos por muestra.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (declarado compatible), endpoints de Hugging Face, ONNX Runtime y potencialmente llama.cpp/GGUF si se convierte (no se ofrece conversion oficial). vLLM y TGI no estan pensados para clasificacion de texto de este tipo.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas. En CPU moderna se espera un throughput del orden de cientos a miles de muestras por segundo para secuencias cortas, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cmlaptr/distilbert-phishing-detector | 66,9 M | no disponible (512 estandar) | Clasificacion de phishing | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos especializados en phishing (p. ej. clasificadores sobre BERT/RoBERTa) | variable | 512 | Clasificacion de phishing | variable | Variable; requieren busqueda especifica |

La comparacion directa es dificil porque el modelo evaluado no publica metricas ni licencia. Frente a `distilbert-base-uncased`, comparte arquitectura y numero de parametros, pero anade una cabeza de clasificacion especifica cuya calidad no se puede verificar. Frente a `bert-base-uncased`, es mas ligero (66,9 M frente a 110 M) a costa de una ligera perdida de capacidad representacional, segun el paper de destilacion. No se dispone de datos para comparar el rendimiento en la tarea de phishing con alternativas especializadas.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto, lo que impide validar el modelo antes de usarlo.
- Licencia no especificada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o buscar una licencia explicita antes de integrarlo en produccion.
- Riesgo de alucinacion y falsos positivos/negativos: al ser un clasificador, el riesgo se traduce en clasificaciones erroneas; sin metricas publicadas no se puede estimar su tasa de error.
- Idiomas no declarados: probablemente entrenado en un unico idioma (posiblemente ingles, dado el identificador en ingles), pero no confirmado; el rendimiento en castellano es incierto.
- Contexto limitado a 512 tokens en el mejor caso: textos largos requeriran truncamiento o segmentacion, con perdida de informacion.
- Sin validacion comunitaria: 0 descargas y 0 likes; no hay evidencia de que el modelo funcione segun su nombre.
- Posible desactualizacion: las tecnicas de phishing evolucionan; un modelo sin fecha de entrenamiento documentada puede no reconocer ataques recientes.
- No apto para decisiones de seguridad automatizadas sin supervision humana: debe usarse como capa de apoyo, no como unico mecanismo de defensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmlaptr/distilbert-phishing-detector
- Paper de DistilBERT (referenciado en las etiquetas del repositorio): https://arxiv.org/abs/1910.09700
- Repositorio oficial de DistilBERT en GitHub: https://github.com/huggingface/transformers
- Documentacion de Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
