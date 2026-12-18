# mradermacher/French-Alpaca-Phi-3-mini-4k-instruct-beta-GGUF

## Resumen

French-Alpaca-Phi-3-mini-4k-instruct-beta-GGUF es la version cuantizada en formato GGUF del modelo jpacifico/French-Alpaca-Phi-3-mini-4k-instruct-beta, un ajuste fino de Phi-3-mini-4k-instruct de Microsoft orientado al idioma frances. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF para su uso en llama.cpp y herramientas compatibles.

El modelo base parte de Phi-3-mini, un transformer denso de 3.821.079.552 parametros con una ventana de contexto de 4.096 tokens (indicada por el sufijo "4k" del nombre). El ajuste fino se realizo sobre el dataset jpacifico/French-Alpaca-dataset-Instruct-110K, orientado a instrucciones en frances. La licencia MIT del modelo base y del ajuste facilita su uso comercial y su redistribucion.

Su relevancia practica reside en ofrecer un asistente conversacional en frances de pequeno tamano, ejecutable en hardware de consumo gracias a las cuantizaciones GGUF (desde 1,5 GB en Q2_K hasta 7,7 GB en f16), lo que permite despliegues locales sin GPU dedicada de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-3-mini-4k-instruct) |
| Parametros totales | 3.821.079.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (segun el sufijo 4k del nombre; no se detalla en la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica del ajuste fino jpacifico/French-Alpaca-Phi-3-mini-4k-instruct-beta, que a su vez se basa en Phi-3-mini-4k-instruct de Microsoft. Phi-3-mini es un transformer denso de 3.821.079.552 parametros, disenado originalmente para instrucciones en ingles con una ventana de contexto de 4.096 tokens. El ajuste fino se realizo sobre el dataset jpacifico/French-Alpaca-dataset-Instruct-110K, un conjunto de instrucciones en frances.

La cuantizacion la lleva a cabo mradermacher mediante su flujo habitual de conversion a GGUF (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1). La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion, por lo que solo se ofrecen cuantizaciones estaticas. No se detallan en la informacion disponible el numero de tokens de entrenamiento del ajuste fino, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en frances e ingles, orientada a instrucciones (formato Alpaca).
- Razonamiento y respuesta a preguntas en frances, heredado del ajuste sobre el dataset French-Alpaca.
- Generacion de codigo y matematicas basicas, como capacidad heredada de Phi-3-mini-4k-instruct (no verificada especificamente en la model card para el ajuste en frances).
- Soporte multilingue limitado a frances e ingles.
- Conversacion multi-turno dentro de la ventana de contexto del modelo base.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en frances: el modelo puede gestionar conversaciones multi-turno en frances en equipos de escritorio o portatiles sin GPU dedicada, usando cuantizaciones Q4_K_M (2,5 GB) con llama.cpp u Ollama, gracias a sus 3.821 millones de parametros y su ventana de 4.096 tokens.
- Generacion de respuestas en frances para aplicaciones de atencion al cliente: integrable en backends que necesiten respuestas en frances con baja latencia y sin coste de API, siempre que las conversaciones no requieran contexto muy largo.
- Prototipado rapido de aplicaciones NLP en frances: util para desarrolladores que quieran probar pipelines de instrucciones en frances en local antes de escalar a modelos mayores.
- Traduccion y reescritura frances-ingles: el soporte bilingue permite tareas de traduccion y parafraseo entre ambos idiomas, aunque con la calidad limitada de un modelo de 3.8B.
- Educacion y experimentacion: adecuado para investigacion sobre ajuste fino y cuantizacion en idiomas distintos del ingles, con licencia MIT que permite redistribucion en entornos academicos.
- Despliegue en entornos con restricciones de conectividad o privacidad: al ejecutarse en local en formato GGUF, permite procesar texto en frances sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con cuantizaciones Q4_K_S/Q4_K_M (2,3-2,5 GB de fichero); 3,2 GB con Q6_K; 4,2 GB con Q8_0; 7,7 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones Q4; GPU de 8 GB o mas (RTX 3060, RTX 4060 Ti) para Q8_0 o f16. En GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y no aprovecha su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM usando Q4_K_M; tambien es viable en CPU con RAM suficiente (2-8 GB segun cuantizacion).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base tambien puede usarse con transformers y vLLM en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| French-Alpaca-Phi-3-mini-4k-instruct-beta-GGUF | 3,82B | 4.096 tokens | fr, en | MIT | GGUF |
| Phi-3-mini-4k-instruct (base) | 3,82B | 4.096 tokens | en (principalmente) | MIT | safetensors, GGUF |
| Qwen2-1.5B-Instruct | 1,5B | 32.768 tokens | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | multilingue | Llama 3.2 Community License | safetensors, GGUF |

Nota: los datos de Qwen2-1.5B-Instruct y Llama-3.2-3B-Instruct son referencias generales de sus respectivas familias y no proceden de la informacion proporcionada; se incluyen solo como contexto comparativo de categoria.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Modelo de 3,82B parametros: calidad inferior a modelos de 7B o mayores en razonamiento complejo, codigo y matematicas.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas factuales.
- Sesgos desconocidos: no se documenta analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.
- El ajuste fino se realizo sobre un dataset de instrucciones en frances (110K ejemplos); el rendimiento en ingles puede degradarse respecto al Phi-3-mini original.
- Solo cuantizaciones estaticas disponibles; no hay versiones imatrix/ponderadas, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K_S).
- La cuantizacion Q2_K (1,5 GB) tiene calidad notablemente inferior; se recomienda Q4_K_M o superior para produccion.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base Phi-3-mini de Microsoft para usos concretos.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/French-Alpaca-Phi-3-mini-4k-instruct-beta-GGUF
- Modelo base del ajuste fino: https://huggingface.co/jpacifico/French-Alpaca-Phi-3-mini-4k-instruct-beta
- Dataset de instrucciones: https://huggingface.co/datasets/jpacifico/French-Alpaca-dataset-Instruct-110K
- Pagina de descarga y vision general: https://hf.tst.eu/model#French-Alpaca-Phi-3-mini-4k-instruct-beta-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa de mradermacher: https://www.nethype.de/
