# jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202

## Resumen
WARMIND-GLM-5.4-DUO-FLARE-gb202 es un checkpoint cuantizado y empaquetado de GLM-5.4, un modelo de mezcla de expertos (MoE) de 754 000 millones de parametros desarrollado originalmente por zai-org, publicado por jcartu dentro del proyecto WARMIND. La entrada resuelve un problema operativo: ejecutar un modelo de ese tamano en una estacion de trabajo de cuatro GPU Blackwell de 96 GB mediante una cuantizacion calibrada de 3,25 bits por peso y un motor de inferencia especifico denominado Flare.

El checkpoint se publica en la variante Flagship, orientada a concurrencia moderada (hasta 16 solicitudes simultaneas), con ventana de contexto maxima declarada de 1 048 576 tokens y soporte de pipeline image-text-to-text. Incluye pesos en formato safetensors (332 ficheros companeros, 317,14 GiB en disco) con firma de publicador verificada y 300/300 fragmentos con SHA-256 comprobado.

Su relevancia radica en que documenta de forma medible la puesta en produccion de un MoE de 754B en hardware de escritorio de gama alta, con cuantizacion agresiva calibrada (EidoCal), kernels CUDA para SM120 y un control de steering ajustable por solicitud (escala 0,0 a 2,5). Es un lanzamiento inicial con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.4) con vision encoder, 3D MRoPE y decodificacion por NVDEC; no se detalla el tipo exacto de atencion |
| Parametros totales | 754 000 millones (dato declarado por el autor para el modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 8 bits en el modelo original; 3,25 bits objetivo en este checkpoint (3,249998 bpw alcanzadas, calibracion EidoCal) |
| Idiomas soportados | no disponible |
| Licencia | other (no se detalla el termino concreto) |
| Formato de pesos | safetensors; 332 ficheros companeros, 317,14 GiB en disco, integridad 300/300 SHA-256 |
| Libreria de inferencia | Flare v0.7.10 o superior |
| Pipeline | image-text-to-text |
| Hardware objetivo | 4x NVIDIA RTX PRO 6000 Blackwell (SM120 / gb202), tensor parallel TP=4 |
| Almacenamiento del core | Flagship 317,14 GiB; Rocket 312,24 GiB |
| Huella en VRAM cargada | 84,56-84,63 GiB por GPU (Flagship, incluye vision encoder y capas densas/auxiliares) |
| Asignacion fija por rango | 82,80-82,88 GiB + 3,01 GiB de peer views (Flagship); 88,50 GiB + 1,01 GiB (Rocket) |
| Firma del publicador | LocalInferenceLab, namespace jcartu, signatures_verified: true |
| Core ID | a2f8eda5b528730ce958f8b3053f86cc6c5378fedd0c683222f94c6dd71a8156 |

## Arquitectura y entrenamiento
GLM-5.4 es un modelo de mezcla de expertos de 754 000 millones de parametros, segun la model card. En esta entrada no se publican datos de entrenamiento (tokens vistos, composicion del dataset, fases de RLHF o DPO) ni detalles sobre el numero de expertos, la topologia de enrutamiento o el tipo de atencion del modelo base. Los datos disponibles se refieren al proceso de compresion y empaquetado posterior.

El proceso de construccion consta de tres piezas. La primera es un exprimido a 3,25 bits por peso con la calibracion EidoCal de D-Rock (Eidonix), que la model card describe como cuatro pasadas internas de construccion en el Black Armory, de las cuales las tres primeras se descartaron por desviacion respecto al original. La segunda es un motor de inferencia (Flare) con kernels CUDA para Blackwell, indices KV en no especificado y, en la variante Rocket, decodificacion MLA-IsoCast, con 111 grafos capturados por rango en Flagship y 41 en Rocket. La tercera es el mecanismo DUO: un steering configurable por solicitud entre 0,0 (desactivado, con diferencia nula en repeticion segun el autor) y 2,5, que puede fijarse como valor por defecto del servidor mediante el parametro de core steering_scale.

## Capacidades
- Generacion de texto y conversacion multiturno en un contexto de hasta 1 048 576 tokens.
- Entrada multimodal imagen-texto (pipeline image-text-to-text) con vision encoder incluido en la huella de VRAM.
- Procesamiento de video mediante 3D MRoPE y decodificacion acelerada por NVDEC (declarado en la variante Flagship).
- Serving concurrente: hasta 16 solicitudes simultaneas sobre una reserva de KV de 1M en la variante Flagship.
- Control de comportamiento por solicitud: la escala de steering DUO se envia en el campo core_parameters de la peticion de chat completions, sin reiniciar el servidor.
- Capacidad de ejecucion multiusuario y ajuste de generacion en caliente, declarada como dial en vivo.
- No se especifican capacidades de tool calling, agentes, codigo, matematicas o multilingues en la informacion proporcionada.
- No se ha publicado informacion sobre modos de razonamiento o etiquetas think para esta entrada.

## Casos de uso
- Atencion al cliente automatizada sobre documentos extensos: la ventana de 1M tokens permite mantener en contexto manuales, contratos o historiales completos sin recuperacion adicional, con hasta 16 conversaciones concurrentes en Flagship.
- Analisis de video para revision de calidad: la combinacion de 3D MRoPE y NVDEC permite procesar video en el servidor local de cuatro GPU, util en entornos sin salida a la nube.
- Revision de codigo asistida: el ejemplo oficial del autor solicita un cache LRU en Python con anotaciones de tipo, lo que indica un uso establecido en tareas de codigo, gestionadas con steering ajustable por peticion.
- Inferencia de baja latencia en laboratorio aislado: el despliegue mediante flare run en 127.0.0.1:8000 con publicador firmado y puntos de comprobacion SHA-256 encaja en entornos air-gapped con requisitos de integridad.
- Comparacion de comportamiento con/sin steering: el dial DUO (0,0 a 2,5) permite ejecutar pruebas A/B de estilo o comportamiento en produccion sin redeploy, util para equipos de evaluacion.
- Prototipado de aplicaciones de la industria grafica: la direccion de STEER, conocida por steered generative AI, encaja con la infraestructura de cuatro GPU Blackwell de 96 GB para trabajos de diseno asistido sobre descripciones e imagenes.
- Investigacion sobre cuantizacion de MoE extremos: el checkpoint es una referencia reproducible de un MoE de 754B en 3,25 bpw, con metricas de huella por rango que sirven para estudiar el equilibrio precision/memoria.

## Benchmarks y rendimiento
En la model card se enlazan dos ejecuciones de benchmark publicas en el laboratorio del autor (Flagship: PGsBaNlA9iWR; Rocket: XMcqvO8DnCTo), pero no se incluyen en la informacion proporcionada las puntuaciones obtenidas ni las tareas evaluadas. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

Si se conocen medidas de memoria: 84,56-84,63 GiB por GPU cargados en Flagship, 317,14 GiB en disco para el core y 111 grafos capturados por rango. No constan datos de latencia ni de throughput (tokens por segundo).

## Requisitos de hardware
- VRAM: 4 GPU NVIDIA de 96 GB como minimo obligatorio para esta variante Flagship; el autor indica requisito de 4x 96 GB NVIDIA RTX PRO 6000 Blackwell (SM120 / gb202).
- Huella viva: 84,56-84,63 GiB por GPU, mas 3,01 GiB de peer views por rango en Flagship.
- Asignacion fija reportada por flare inspect: 82,80-82,88 GiB por rango en Flagship; 88,50 GiB en Rocket.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de menos de 4x 96 GB segun los requisitos declarados.
- Configuracion de tensor parallel: TP=4, con GPUs 0,1,2,3 asignadas en el ejemplo de servir.
- Opciones de despliegue: Flare v0.7.10 o superior (comando flare run). No se menciona soporte de llama.cpp, vLLM, TGI ni Ollama.
- Gobierno de integridad: verificacion con publisher.json y claves del publicador; SHA-256 del fichero model.safetensors: feca8bd44bd92403d9558c4470c2ed819d30d605c9275ef7f00aab6f28a4b844.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware minimo | Benchmark |
|---|---|---|---|---|---|---|
| WARMIND-GLM-5.4-DUO-FLARE-gb202 (Flagship) | 754B (recuento no verificado) | 1 048 576 | 3,25 bpw EidoCal | other | 4x 96 GB Blackwell | Sin puntuaciones publicadas; solo enlaces a ejecuciones |
| WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202 | Base GLM-5.4, cuantizacion similar | no disponible en esta ficha | 3,25 bpw EidoCal | other | 4x 96 GB Blackwell | Sin puntuaciones publicadas; solo enlace a ejecucion |
| GLM-5.4 (zai-org) | 754B MoE | no disponible en esta ficha | 8 bits nativos | no disponible en esta ficha | No cabe en 4x 96 GB en precision nativa | No disponible en esta ficha |

Diferencia clave frente al modelo base: nativo en 8 bits no entra en cuatro tarjetas de 96 GB, segun el autor; el checkpoint WARMIND reduce la huella a 3,25 bits con calibracion EidoCal y kernels para SM120. No se dispone de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias
- Cuantizacion muy agresiva: 3,25 bits por peso frente a los 8 bits nativos implica perdida de precision; el autor reconoce que pasadas previas sin calibrar se desviaban mas del original, y no se publican metricas de degradacion en tareas.
- Licencia "other": no se especifica el termino, por lo que no puede afirmarse que el uso comercial este permitido; hay que consultar la ficha del modelo base zai-org/GLM-5.4 y los terminos de la entrada.
- Recuento de parametros no verificado: la plataforma indica explicitamente que el alcance del recuento no esta comprobado; no deben derivarse tamano de pesos ni VRAM de el (la cifra de 754B procede de la model card).
- Dependencia de la herramienta: requiere Flare v0.7.10 o superior y kernels CUDA para SM120; no hay ruta documentada para otras GPUs ni para runtimes habituales como vLLM, llama.cpp o Ollama.
- Requisitos de hardware muy estrictos: cuatro RTX PRO 6000 Blackwell de 96 GB y 317,14 GiB de disco para el core Flagship.
- Steering DUO entre 0,0 y 2,5: no se documentan los efectos de valores altos sobre coherencia o fidelidad, ni datos de comparacion frente a 0,0 mas alla de la diferencia nula en repeticion declarada por el autor.
- Idiomas y sesgos: no se publica cobertura linguistica ni evaluaciones de sesgo; el modelo base proviene de zai-org, sin detalles de composicion de datos que permitan valorarla.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasa de alucinacion.
- Estado del lanzamiento: 0 descargas y 1 like en el momento de la consulta, creado y actualizado el 2026-12-25; es un primer lanzamiento publico ("first public WARMIND release") con validacion limitada a benchmarks enlazados sin puntuaciones.
- Los enlaces de benchmarks y clave de publicacion apuntan a dominios o infraestructura del autor (docker.local-inference-lab.ai), no a resultados revisados independientemente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202
- Variante Rocket: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202
- WARMIND Hub (GitHub): https://github.com/jcartu/WARMIND
- Coleccion de cores SM120 en Hugging Face: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Ejecucion de benchmark Flagship: https://docker.local-inference-lab.ai/bench/runs/PGsBaNlA9iWR
- Ejecucion de benchmark Rocket: https://docker.local-inference-lab.ai/bench/runs/XMcqvO8DnCTo
- Modelo base: zai-org/GLM-5.4 (referenciado en la model card; no se aporta URL directa en la informacion suministrada)
