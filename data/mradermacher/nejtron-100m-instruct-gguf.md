# mradermacher/Nejtron-100M-Instruct-GGUF

## Resumen

Nejtron-100M-Instruct-GGUF es la version cuantizada en formato GGUF del modelo Jadro-ML/Nejtron-1-100M-Instruct, un modelo de lenguaje conversacional de 105.404.160 parametros (aproximadamente 100M) afinado para instrucciones y entrenado sobre datos tipo TinyStories. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos abiertos, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para entornos con recursos muy limitados: al tratarse de un modelo de ~100M de parametros, sus cuantizaciones ocupan entre 0,1 y 0,3 GB, lo que permite ejecutarlo en CPU, en microcontroladores con suficiente memoria o en GPUs de gama muy baja. Su relevancia radica en ser un ejemplo de modelo conversacional extremadamente pequeno, util para prototipado rapido, investigacion educativa sobre LLMs y despliegues en el borde (edge).

No obstante, conviene ser realista: por su tamano y por el dominio de entrenamiento declarado (TinyStories, historias infantiles sinteticas), su capacidad de razonamiento, codigo y conocimiento general es muy limitada en comparacion con modelos de varios miles de millones de parametros. La model card no proporciona datos detallados sobre arquitectura interna, contexto o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tags del repo: llama); detalles internos no disponibles |
| Parametros totales | 105.404.160 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/HF |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna del modelo. Los tags indican que se trata de un modelo tipo Llama (probablemente una implementacion de tipo Llama, no necesariamente el modelo original de Meta), y el modelo base es Jadro-ML/Nejtron-1-100M-Instruct. El tag "tinystories" sugiere que el entrenamiento se ha realizado sobre el corpus TinyStories, un dataset sintetico de historias cortas generadas para entrenar modelos de lenguaje muy pequenos con coherencia linguistica basica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Instruct" y el tag "chat" indican que el modelo ha pasado por un proceso de afinado para instrucciones, pero no se detalla el metodo. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con calidad limitada por el tamano y el dominio de entrenamiento.
- Afinado para instrucciones y formato de chat (tags "instruct" y "chat"), aunque sin documentacion sobre el template de prompt exacto.
- Capacidad muy basica de continuacion de historias o generacion de texto narrativo corto, gracias al entrenamiento sobre TinyStories.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- No se documenta modo de pensamiento (thinking), vision, audio ni otras modalidades.

## Casos de uso

- Prototipado educativo de pipelines de inferencia: permite probar rapidamente flujos con llama.cpp, Ollama o servidores GGUF en una maquina sin GPU, usando cuantizaciones de ~0,1-0,2 GB.
- Generacion de historias cortas y texto narrativo simple: su entrenamiento sobre TinyStories lo hace adecuado para tareas de continuacion de cuentos infantiles o ejercicios de generacion creativa muy acotados.
- Despliegue en dispositivos de borde (edge): al caber en decenas o cientos de MB, puede integrarse en aplicaciones moviles, Raspberry Pi o entornos embebidos donde no cabe un modelo mayor.
- Pruebas de integracion de servidores compatibles con GGUF: util como modelo "dummy" ligero para validar endpoints compatibles con OpenAI en infraestructura local antes de desplegar modelos mayores.
- Investigacion sobre cuantizacion y degradacion de calidad: al ofrecer tantos niveles de cuantizacion (Q2_K a f16), sirve para estudiar el impacto de la cuantizacion en modelos muy pequenos.
- Generacion de texto de bajo coste en aplicaciones de juguete o demos interactivas donde la latencia y el consumo de memoria son criticos y la calidad no es exigente.
- Filtrado o clasificacion muy basica de texto en ingles si se afina ligeramente, aunque su tamano limita la fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,1 GB (Q2_K) y ~0,3 GB (f16); en la practica, la cuantizacion Q4_K_M o Q8_0 ocupa ~0,2 GB, por lo que cabe en cualquier GPU moderna y en CPU con RAM suficiente.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso iGPU; tambien funciona en CPU pura.
- Cabe en consumer GPU: si, en practicamente todas; tambien en Raspberry Pi y dispositivos con poca RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (por ejemplo, llama-cpp-python, text-generation-webui). El repo indica "endpoints_compatible" en los tags.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera muy baja latencia incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-100M-Instruct-GGUF (este) | ~105M | No disponible | Apache 2.0 | GGUF en HF; base en transformers |
| TinyStories-33M / TinyStories-1M (Microsoft) | 1M-33M | No disponible | MIT (segun publicacion) | HF |
| SmolLM-135M-Instruct | 135M | 2K-8K (segun version) | Apache 2.0 | HF, GGUF disponible |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | Apache 2.0 | HF, GGUF disponible |

Los datos de contexto y benchmarks de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. En terminos practicos, Nejtron-100M se situa en la misma liga que SmolLM-135M o los modelos TinyStories, pero con mucha menos documentacion publica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre TinyStories (historias sinteticas), es probable que el modelo refleje patrones narrativos simples y vocabulario limitado.
- Riesgo de alucinacion: alto en terminos relativos, dado el tamano y el dominio de entrenamiento; no debe usarse para tareas que requieran precision factual.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, pero en modelos de este tamano suele ser corta (tipicamente 2K-4K tokens en arquitecturas tipo Llama, aunque no se confirma).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Jadro-ML/Nejtron-1-100M-Instruct), que tambien es Apache 2.0 segun los metadatos.
- Caveats para produccion: no hay benchmarks, ni documentacion de arquitectura, ni template de prompt; el modelo no es adecuado para tareas de codigo, matematicas o razonamiento complejo. Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.
- La model card del repo cuantizado advierte de que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nejtron-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Pagina de descargas del autor: https://hf.tst.eu/model#Nejtron-100M-Instruct-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
