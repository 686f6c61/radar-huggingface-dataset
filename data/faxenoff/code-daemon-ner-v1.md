# faxenoff/code-daemon-ner-v1

## Resumen

code-daemon-ner-v1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en prosa tecnica de ingenieria de software: READMEs, documentos de diseno, hilos de issues y mensajes de commit. Lo desarrolla el autor independiente faxenoff como componente del proyecto Code-Daemon, donde los spans que emite se convierten en nodos de concepto que enlazan documentacion con el codigo al que se refiere. A diferencia de un parser de codigo, que extrae identificadores de forma exacta, este modelo lee una frase como "the IVF rescoring path in faiss_index.zig regressed nDCG@10 by 4 points" y distingue que IVF es un algoritmo, faiss_index.zig una ruta de fichero y nDCG@10 una metrica.

El modelo parte del backbone nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large (MiniLM multilingue destilado de XLM-RoBERTa-Large) y tiene 117.499.409 parametros, 12 capas y 384 dimensiones ocultas. Trabaja sobre ventanas de 128 tokens, lo que cubre una o dos frases por llamada, y esta entrenado para prosa en ingles y ruso. Su interes practico es que no existe un modelo publico para este conjunto de etiquetas y los enfoques zero-shot fallan en las convenciones especificas del dominio, mientras que este se ejecuta en CPU mas rapido de lo que los alternativos corren en GPU.

La relevancia actual radica en su enfoque de weak supervision: ante la ausencia de un corpus etiquetado para estas categorias, varios etiquetadores independientes votaron sobre cada fragmento y los votos se reconciliaron en una unica secuencia BIO, sobre la que se ajusto el backbone con calibracion de temperatura. El resultado es un modelo pequeno, con licencia MIT y exportado a ONNX, Core ML y TensorRT, pensado como generador de candidatos detras de un filtro mas que como etiquetador autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (MiniLM destilado), 12 capas x 384 hidden |
| Parametros totales | 117.499.409 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | INT8 (TensorRT, OpenVINO), INT4 (NPU OpenVINO), b32 (Core ML) |
| Idiomas soportados | code, en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, Core ML |
| Tarea | token-classification (NER) |
| Etiquetas | 8 tipos en formato BIO (17 etiquetas id2label) |
| Entrada ONNX | 2 inputs: input_ids, attention_mask |
| Salida ONNX | logits [batch, seq, 17] |
| Temperatura de calibracion | 0.665 |
| Tamano del repo | 8.4 GB |
| Descargas | 67 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa, concretamente el backbone mMiniLMv2-L12-H384, un MiniLM multilingue destilado de XLM-RoBERTa-Large con vocabulario SentencePiece multilingue. Sobre el se anade una cabeza de clasificacion token a token que emite 17 etiquetas en esquema BIO, correspondientes a 8 tipos de entidad: cuatro "Core" (component, api_endpoint, file_path, tool) y cuatro "Soft" (algorithm, data_structure, config, metric). La salida es un tensor de logits [batch, seq, 17] a partir de dos entradas, input_ids y attention_mask.

El entrenamiento se basa en weak supervision: al no existir un corpus para este conjunto de etiquetas, varios etiquetadores independientes votaron sobre cada fragmento y los votos se reconciliaron en una unica secuencia BIO. El backbone se ajusto despues sobre esas anotaciones y su salida se calibro en temperatura (T = 0.665), de modo que las probabilidades son utilizables dividiendo los logits por T antes del softmax. El conjunto de evaluacion son 1.500 frases revisadas manualmente a nivel de entidad, exigiendo coincidencia exacta de span y tipo. El modelo se entreno con identificadores pre-segmentados (camelCase y snake_case convertidos a palabras) y longitud de secuencia 128, y la model card advierte que evaluarlo de otra forma da numeros mas bajos.

## Capacidades

- Reconocimiento de entidades de ingenieria de software en prosa: componentes, endpoints de API, rutas de fichero, herramientas, algoritmos, estructuras de datos, configuraciones y metricas.
- Deteccion de nombres de modelos como componentes (por ejemplo, mMiniLMv2) y de nombres de herramientas de agente como api_endpoint.
- Procesamiento bilingue de prosa en ingles y ruso, con etiqueta de idioma "code" para contenido tecnico.
- Salida con probabilidades calibradas mediante temperatura, apta para umbralizar y filtrar candidatos.
- Inferencia ligera en CPU: 68 chunks por segundo en CPU segun la model card.
- Exportaciones optimizadas: ONNX (TensorRT INT8, OpenVINO CPU/iGPU INT8, OpenVINO NPU INT4) y Core ML (b32 s128).
- No soporta tool calling, function calling, generacion de texto, agentes ni razonamiento multi-paso: es exclusivamente un modelo de etiquetado de tokens.
- No tiene vision ni audio ni modo de razonamiento.

## Casos de uso

- Construccion de grafos de conocimiento sobre documentacion: el modelo extrae spans de un README o un documento de diseno y esos spans se convierten en nodos que enlazan el parrafo con el codigo que menciona, que es precisamente el uso para el que se diseno en Code-Daemon.
- Enriquecimiento de issues y mensajes de commit: al procesar hilos de issues o commits, identifica que ficheros, funciones y metricas se mencionan, lo que permite indexar y buscar por entidad tecnica.
- Generacion de candidatos para un pipeline de extraccion con filtro posterior: dado que prioriza recall sobre precision (P 0.38-0.41, R 0.68-0.72 en los tipos fuertes), encaja como primera etapa que propone candidatos y deja a un segundo modelo o a reglas la validacion.
- Vinculacion de metricas y configuraciones en documentacion de rendimiento: detecta metricas como nDCG@10 o p95 latency y flags como --epochs o journal_mode=MEMORY, util para construir paneles o alertas sobre cambios documentados.
- Procesamiento masivo en CPU sin GPU: con 68 chunks/s en CPU y un modelo de 117M, permite etiquetar grandes volumenes de documentacion en infraestructura sin acelerador, por ejemplo en un job nocturno que recorra un monorepo.
- Despliegue en el borde o en dispositivos: las exportaciones Core ML (b32 s128) y OpenVINO NPU INT4 permiten ejecutar el etiquetado localmente en portatiles o dispositivos con NPU.
- Preprocesado para asistentes de documentacion: al convertir prosa tecnica en entidades tipadas, facilita que un sistema de busqueda o un asistente recupere el fichero o la API relevante a partir de una descripcion en lenguaje natural.

## Benchmarks y rendimiento

Evaluacion a nivel de entidad (span exacto y tipo) sobre 1.500 frases revisadas manualmente. Los modelos zero-shot se ejecutaron con la mejor de cuatro configuraciones de prompt y umbral.

| Modelo | Parametros | Core macro-F1 | Precision / Recall | chunks/s |
|---|---:|---:|---:|---:|
| code-daemon-ner-v1 | 117M | 0.426 | 0.38 / 0.55 | 68 en CPU |
| gliner-multitask-v1.0 | 909M | 0.284 | 0.23 / 0.41 | 10 en GPU |
| gliner_multi-v2.1 | 289M | 0.155 | 0.17 / 0.23 | 39 en GPU |

F1 por tipo Core:

| Tipo | code-daemon-ner-v1 | gliner-multitask | gliner_multi |
|---|---:|---:|---:|
| api_endpoint | 0.521 | 0.382 | 0.006 |
| file_path | 0.497 | 0.300 | 0.248 |
| tool | 0.425 | 0.312 | 0.286 |
| component | 0.263 | 0.143 | 0.080 |

Datos adicionales de la model card: los tipos Soft tienen macro-F1 de 0.21, con config en 0.12. En los tipos mas fuertes el modelo sobrepredice (P 0.39-0.41, R 0.68-0.72). En el daemon sobre TensorRT, un lote de 32 frases tarda 3 ms de GPU y 15 ms de tokenizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 117M, la inferencia en FP32 requiere aproximadamente 0,5 GB de pesos; las exportaciones INT8 e INT4 reducen aun mas el consumo. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. La model card reporta 68 chunks/s en CPU; en GPU con TensorRT se miden 3 ms por lote de 32 frases, dominado por los 15 ms de tokenizacion.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU mediante OpenVINO.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), TensorRT INT8 con perfil unico de secuencia 128, OpenVINO (CPU/iGPU INT8 a batch 32, NPU INT4 a batch 8), Core ML (b32 s128). La model card incluye un ejemplo con onnxruntime y transformers AutoTokenizer.
- Latencia y throughput: 68 chunks/s en CPU; 3 ms de GPU por lote de 32 frases mas 15 ms de tokenizacion en TensorRT. La model card recomienda paralelizar el tokenizador antes de buscar un motor mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core macro-F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| code-daemon-ner-v1 | 117M | 128 tokens | 0.426 | MIT | Hugging Face, ONNX, Core ML |
| gliner-multitask-v1.0 | 909M | no disponible | 0.284 | no disponible en la informacion | Hugging Face |
| gliner_multi-v2.1 | 289M | no disponible | 0.155 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos zero-shot incluidos en la model card. El modelo propio gana en macro-F1 global y en cada tipo Core, con la mayor ventaja en api_endpoint (0.521 frente a 0.382 y 0.006), donde la convencion de etiqueta propia del proyecto hace colapsar a los zero-shot. La ventaja se reduce en file_path y tool, etiquetas cuyo nombre se explica por si mismo. En coste computacional, el modelo es 2,5 veces mas pequeno que gliner_multi-v2.1 y 7,8 veces mas pequeno que gliner-multitask-v1.0, y corre en CPU a mayor velocidad que ambos en GPU.

## Limitaciones y advertencias

- Prioriza recall sobre precision: en los tipos fuertes sobrepredice (P 0.39-0.41, R 0.68-0.72). Debe usarse como generador de candidatos detras de un filtro, no como etiquetador sin supervision.
- Los tipos Soft son debiles (macro-F1 0.21; config 0.12) y los spans multi-palabra suelen devolverse como tokens individuales.
- Ventana de contexto muy corta: 128 tokens, una o dos frases por llamada. Requiere trocear la entrada y no puede razonar sobre parrafos largos.
- Solo cubre prosa en ingles y ruso; no hay soporte declarado para castellano.
- Fuera de alcance por diseno: simbolos dentro de codigo fuente (para eso hace falta un parser), NER de dominio general y cualquier decision automatica de alto riesgo.
- El rendimiento depende del preprocesado: hay que pre-segmentar identificadores camelCase y snake_case y mantener secuencia 128; evaluar de otra forma da numeros mas bajos.
- Las probabilidades requieren calibracion: dividir los logits por T = 0.665 antes del softmax para obtener probabilidades calibradas.
- El modelo tiene 67 descargas y 0 likes, lo que indica validacion externa practicamente nula.
- Licencia MIT, que permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de evaluacion.
- La model card esta truncada en la informacion disponible, por lo que pueden existir detalles adicionales de entrenamiento no recogidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faxenoff/code-daemon-ner-v1
- Proyecto Code-Daemon: https://code-daemon.dev
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L12-H384-distilled-from-XLMR-Large
