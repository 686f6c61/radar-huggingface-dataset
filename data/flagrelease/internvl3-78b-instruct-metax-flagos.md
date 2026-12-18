# FlagRelease/InternVL3-78B-Instruct-metax-FlagOS

## Resumen

InternVL3-78B-Instruct-metax-FlagOS es una distribucion empaquetada del modelo multimodal InternVL3-78B-Instruct, publicada por FlagRelease (proyecto FlagOS, impulsado desde el ecosistema BAAI) para su ejecucion sobre aceleradores MetaX (GPU de fabricante chino) mediante la pila de software open source FlagOS. No se trata de un modelo entrenado desde cero por FlagRelease: el repositorio contiene los pesos de InternVL3-78B-Instruct adaptados y validados para funcionar con FlagGems (libreria de operadores universales), vllm-plugin-fl y el runtime MACA de MetaX, con una imagen Docker lista para desplegar.

El modelo subyacente es un modelo de lenguaje y vision de 78.408.318.336 parametros (unos 78,4 mil millones) con arquitectura `internvl_chat`, orientado a comprension de imagenes y documentos combinada con generacion de texto, razonamiento y codigo. El repo ocupa 156,8 GB en formato safetensors con codigo personalizado (`trust_remote_code`), y la configuracion de despliegue de referencia usa tensor parallelism de 4 GPUs y una longitud maxima de contexto de 32768 tokens.

Su relevancia practica es de infraestructura: demuestra que un modelo multimodal de 78B puede ejecutarse sobre hardware no NVIDIA con una diferencia de rendimiento muy pequena frente a la linea base NVIDIA (MMStar 68,33 frente a 69; MMBench 88,7 frente a 88,2), lo que interesa a equipos que evaluan alternativas de silicio o que necesitan portabilidad entre aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `internvl_chat` (modelo multimodal vision-lenguaje, codigo personalizado) |
| Parametros totales | 78.408.318.336 (aprox. 78,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor configurado en el despliegue de referencia con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en safetensors sin cuantizar; no se documentan variantes GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 156,8 GB |
| Hardware objetivo | GPUs MetaX (runtime MACA 3.8), 4 dispositivos con tensor parallelism |
| Stack de inferencia | vLLM 0.24.0 + vllm-plugin-fl 0.3.0 + FlagGems 5.5.0 + FlagTree 0.7.0 |
| Entorno de contenedor | Ubuntu 24.04.4 LTS, Docker 29.1.3, Python 3.12, PyTorch 2.10 |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como `internvl_chat`, la familia de modelos multimodales de InternVL que combina un codificador visual con un modelo de lenguaje de gran escala para tareas de comprension de imagen, documento y video. Los metadatos del Hub confirman 78.408.318.336 parametros y la necesidad de `trust-remote-code`, lo que implica que la definicion de la arquitectura viaja en el propio repositorio y no en una clase estandar de transformers.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas concretas del modelo base (mecanismos de atencion, estrategias de resolucion dinamica de imagen, decodificacion especulativa). Lo que si se detalla es la capa de sistema: FlagOS unifica las capas de modelo, sistema y chip mediante FlagScale (framework distribuido de entrenamiento e inferencia), FlagGems (libreria universal de operadores), FlagCX (comunicacion colectiva) y vllm-plugin-fl, con el objetivo de permitir un flujo "desarrollar una vez, ejecutar en cualquier acelerador". En la configuracion de referencia se activan `FLAGOS_PREFIX_CACHING=on`, tensor parallelism 4, `FLAGOS_THINKING=False` y una lista negra de operadores (`masked_fill`, `masked_fill_`, `clone`) que se delegan fuera de FlagGems.

## Capacidades

- Comprension de imagenes y documentos: el pipeline `internvl_chat` y los benchmarks MMStar y MMBench confirman evaluacion en tareas de percepcion visual y razonamiento multimodal.
- Generacion de texto y respuesta a preguntas de opcion multiple con razonamiento paso a paso (el ejemplo de invocacion solicita "Think step by step before answering").
- Razonamiento multimodal de un solo turno y multiturno a traves de la API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de contexto largo: hasta 32768 tokens configurados, util para documentos extensos o conversaciones con historial amplio.
- Servido como endpoint HTTP con cache de prefijos activada, lo que acelera peticiones con prompts repetidos.
- Integracion con clientes de terceros: la model card documenta explicitamente la integracion con AnythingLLM como interfaz de chat.
- Capacidades de tool calling, function calling y uso de agentes: no disponibles en la informacion proporcionada.
- Modo thinking: el despliegue de referencia lo desactiva (`FLAGOS_THINKING=False`) y el parser de razonamiento se deja vacio (`FLAGOS_REASONING_PARSER=''`).
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis documental con imagenes: el modelo puede recibir capturas, escaneos o paginas de PDF renderizadas y responder preguntas sobre su contenido, aprovechando la ventana de 32768 tokens para incluir varias paginas en una misma peticion.
- Asistencia en entornos con hardware MetaX: equipos que ya operan aceleradores MetaX pueden desplegar un VLM de 78B sin reescribir su pila, usando la imagen Docker preconfigurada y arrancando el servidor en minutos.
- Evaluacion comparativa de stacks de software: al exponer la misma API que vLLM sobre NVIDIA, permite medir la degradacion real de rendimiento al migrar cargas multimodales entre proveedores de GPU (los datos publicados muestran menos de 1 punto de diferencia en MMStar y MMBench).
- Chat multimodal interno con AnythingLLM: la guia de integracion incluida permite conectar el endpoint a una interfaz de escritorio para consultas sobre imagenes y documentos por parte de equipos no tecnicos.
- Clasificacion y respuesta a cuestionarios visuales: el ejemplo de la model card (pregunta de opcion multiple con formato de respuesta `ANSWER: [LETTER]`) es directamente aplicable a generacion de datasets de evaluacion y a tareas de QA sobre material grafico.
- Backend de inferencia para prototipos de agentes visuales: la API compatible con OpenAI y el servido con cache de prefijos facilitan integrar el modelo en pipelines donde se reenvia la misma imagen con preguntas distintas.
- Validacion de portabilidad en CI: el contenedor y los scripts de evaluacion incluidos permiten montar una comprobacion automatizada de que los pesos cargan y responden correctamente tras actualizar el stack FlagOS.

## Benchmarks y rendimiento

| Benchmark | NVIDIA (linea base) | FlagOS sobre MetaX |
|---|---|---|
| MMStar | 69 | 68,33 |
| MMBench | 88,2 | 88,7 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los dos anteriores. No hay datos de MMLU, HumanEval, GSM8K, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, 78,4B parametros en BF16 requieren del orden de 157 GB de pesos, coherente con el tamano del repo (156,8 GB); el despliegue de referencia reparte la carga entre 4 GPUs (`--tensor-parallel-size 4`), lo que implica del orden de 40 GB de pesos por dispositivo mas memoria para KV cache y activaciones.
- GPU recomendadas: GPUs MetaX con runtime MACA 3.8 y `/dev/mxcd` como dispositivo; no se especifica el modelo concreto de acelerador.
- GPU de consumo: no disponible. Con 78,4B parametros en safetensors sin cuantizar, el modelo no cabe en una GPU de consumo; no se documentan variantes cuantizadas que lo permitan.
- Opciones de despliegue: vLLM 0.24.0 con vllm-plugin-fl 0.3.0 dentro de la imagen Docker `harbor.baai.ac.cn/flagrelease-project/internvl3-78b-instruct-metax001-...`; descarga de pesos via ModelScope. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion fija `FLAGOS_MAX_MODEL_LEN=32768`, `FLAGOS_TP=4`, `FLAGOS_GPU_COUNT=4` y `FLAGOS_GPU_WAIT_SECONDS=900`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMStar | MMBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InternVL3-78B-Instruct-metax-FlagOS | 78,4B | 32768 | 68,33 | 88,7 | no disponible | Hugging Face + imagen Docker MetaX |
| InternVL3-78B-Instruct (linea base NVIDIA, segun la propia model card) | 78,4B | no disponible | 69 | 88,2 | no disponible | no disponible en la informacion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es la del propio autor entre la linea base NVIDIA y la ejecucion sobre MetaX con FlagOS. No se proporcionan datos de otros modelos multimodales de tamano comparable.

## Limitaciones y advertencias

- Licencia no disponible: el repo no declara licencia en los metadatos, por lo que no puede asumirse permiso de uso comercial sin consultar la licencia del modelo base InternVL3-78B-Instruct.
- Idiomas no disponibles: no se especifica cobertura linguistica, por lo que no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion; en tareas de lectura de documentos e imagenes conviene verificar las respuestas contra la fuente.
- Dependencia fuerte del stack: la ejecucion requiere `trust-remote-code`, el runtime MACA de MetaX, FlagGems y una lista negra de operadores concreta; actualizar cualquiera de esas piezas puede romper el despliegue.
- Configuracion de referencia muy especifica: tensor parallelism 4, contexto 32768 y modo thinking desactivado; no hay guia para otros valores de TP o contextos mayores.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que sugiere poca validacion por parte de la comunidad.
- La documentacion de la model card es fundamentalmente operativa (Docker, curl, AnythingLLM) y no aporta informacion sobre sesgos, datos de entrenamiento ni limitaciones conocidas del modelo.
- Uso de imagenes de contenedor alojadas en un registro externo (`harbor.baai.ac.cn`): conviene revisar la procedencia y fijar el tag exacto para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/InternVL3-78B-Instruct-metax-FlagOS
- Imagen Docker (registro BAAI): `harbor.baai.ac.cn/flagrelease-project/internvl3-78b-instruct-metax001-gems5.5.0-tree3.6.0-cxnone-plugin0.3.0-vllm0.24.0-cp312-pt210-maca38-x64-3.9.25:202611270306-v3`
- AnythingLLM: https://anythingllm.com/
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
