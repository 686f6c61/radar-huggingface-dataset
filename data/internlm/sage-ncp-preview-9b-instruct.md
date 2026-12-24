# internlm/Sage-NCP-Preview-9B-Instruct

## Resumen

Sage-NCP-Preview-9B-Instruct es un modelo de lenguaje denso de 8,9 mil millones de parametros desarrollado por InternLM (Shanghai AI Laboratory) para generacion de texto en ingles y chino, con enfasis en razonamiento matematico, programacion y uso de herramientas. Se distribuye bajo licencia Apache 2.0 y esta disenado para despliegue en produccion mediante LMDeploy.

Su rasgo diferencial es el objetivo de entrenamiento Next Concept Prediction (NCP): el modelo aprende a predecir tanto el siguiente token como una representacion conceptual del grupo de los cuatro tokens siguientes. Este checkpoint se construyo fusionando cuatro ejecuciones independientes de ajuste supervisado (SFT), sin fase de refuerzo por RL.

La ventana de contexto alcanza 262.144 tokens combinados de entrada y salida gracias a un factor de escalado YaRN de 32x sobre la ventana original de 8.192 tokens. El modelo soporta modo de razonamiento explicito (etiquetas think activadas con `enable_thinking=True`) y llamadas a funciones, lo que lo posiciona como alternativa a modelos densos de tamano similar para agentes y asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con objetivo Next Concept Prediction (clase `SageNCPForCausalLM`, codigo personalizado) |
| Parametros totales | 8.896.602.394 (8,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens combinados entrada+salida (32x YaRN desde 8.192) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el despliegue documentado usa LMDeploy) |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 archivos, indice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 8,9B parametros. La innovacion principal es NCP (Next Concept Prediction), una segunda cabeza de prediccion que estima una representacion conceptual del grupo de cuatro tokens siguientes, complementando el objetivo clasico de predicion del siguiente token. Esta combinacion se implementa en la clase `SageNCPForCausalLM` incluida en el repositorio, lo que exige `trust_remote_code` en Transformers o el backend nativo de LMDeploy.

El checkpoint Instruct se genero mediante model merging de cuatro ejecuciones de SFT y, segun la model card, no se utilizo aprendizaje por refuerzo en la fase de instruccion. El contexto extendido a 262.144 tokens se obtiene aplicando escalado YaRN de 32x sobre los 8.192 tokens nativos. La model card menciona un kernel FlashMLA especifico de NCP con verificacion de checksum, pensado para GPUs Hopper, y recomienda PyTorch 2.10.0 con CUDA 12.8 en el entorno de referencia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico: el autor reporta una media de 78,65 en el grupo de benchmarks de matematicas.
- Programacion y uso de herramientas: media de 66,91 en el grupo Code & Tools.
- Modo de razonamiento opcional: respuestas directas por defecto; con `enable_thinking=True` se activa un bloque de razonamiento previo a la respuesta (etiquetas think).
- Soporte de tool calling / function calling, con argumentos validados en el chat template y en el cliente de ejemplo.
- Uso en agentes y conversaciones de contexto largo, hasta 262.144 tokens combinados.
- Capacidad de uso con definiciones de herramientas en el prompt mediante el chat template `chat_template.jinja`.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles y chino con hasta 262.144 tokens de contexto combinado, lo que permite mantener historicos extensos y politicas de negocio largas sin truncamiento.
- Generacion de codigo asistida: el modelo puede generar y revisar codigo en pipelines de desarrollo, con soporte de function calling para integrarse en herramientas tipo copiloto o CI/CD.
- Agentes con uso de herramientas: el servidor LMDeploy expone `/v1/chat/completions` con compatibilidad de templates y el modelo emite llamadas a funciones con argumentos validables, adecuado para flujos de varios pasos.
- Razonamiento matematico de contexto largo: el modo thinking y los 262k tokens permiten resolver problemas encadenados con demostraciones extensas o conjuntos de datos intermedios dentro del prompt.
- Analisis sobre documentos largos: resumen, extraccion y preguntas sobre informes de hasta 262k tokens combinados, orientado a informacion tecnica en ingles o chino.
- Asistentes de programacion internos: despliegue autoalojado en una H200 con LMDeploy (pipeline o servidor) para equipos que no pueden enviar datos a APIs externas, gracias a la licencia Apache 2.0.
- Evaluacion experimental de NCP: estudio de la cabeza de prediccion conceptual y su efecto en tareas de razonamiento o codigo, usando la clase `SageNCPForCausalLM` de referencia.

## Benchmarks y rendimiento

Segun la model card, el modelo fue evaluado en 22 benchmarks y se resumen tres medias agregadas: 66,91 en Code & Tools, 76,70 en General y 78,65 en Math. La grafica comparativa incluye siete modelos en 12 benchmarks. En GSM8K el autor reporta 95,00 en las tablas detalladas (95,30 en la grafica original) y 94,24 para Olmo 3 en las tablas (94,16 en la grafica).

| Benchmark / agregado | Sage-NCP-Preview-9B-Instruct | Olmo 3 | Otros modelos |
|---|---|---|---|
| Code & Tools (media) | 66,91 | No disponible en el texto | No disponible |
| General (media) | 76,70 | No disponible en el texto | No disponible |
| Math (media) | 78,65 | No disponible en el texto | No disponible |
| GSM8K | 95,00 | 94,24 | No disponible |

Los resultados detallados, los conteos de muestras y las metricas se publican en `assets/results.csv` del repositorio. Para benchmarks individuales adicionales no incluidos en el texto de la model card, el dato no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan aproximadamente 17,8 GB; en una GPU de 80 GB (H200) caben con holgura. El entorno de referencia declarado usa una unica NVIDIA H200.
- GPU recomendadas segun la model card: NVIDIA H200 con CUDA 12.8; el instalador verifica dependencias de Hopper (FlashMLA). El modelo fue probado en Linux x86-64 con Python 3.12.
- Consumo de disco: unos 18 GB para pesos, mas el entorno de ejecucion y la cache de compilacion.
- Cabe en GPU de consumo: no hay datos publicados al respecto; la model card solo documenta despliegue en H200. Las cuantizaciones GGUF/4-bit no estan publicadas oficialmente.
- Opciones de despliegue: LMDeploy (servidor local con `deploy/serve.sh` o pipeline de Python) y Transformers con la clase `SageNCPForCausalLM`. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI.
- Limite de sesion: el lanzador de LMDeploy fija un limite inicial de 8.192 tokens combinados; se puede ampliar con `SAGE_SESSION_LEN` hasta 262.144 tokens si la memoria de GPU lo permite.
- Latencia y throughput: no disponibles. La model card advierte que la primera peticion puede tardar mas mientras se compilan los kernels CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Instruct | 8,9B denso | 262.144 | Math 78,65 / General 76,70 / Code&Tools 66,91; GSM8K 95,00 | Apache 2.0 | Hugging Face (internlm) |
| Olmo 3 | No disponible | No disponible | GSM8K 94,24 | No disponible en la informacion | No disponible |
| Otros modelos de la comparativa de 7 modelos | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparativa de siete modelos en 12 benchmarks, pero el texto extraido solo identifica a Olmo 3 y a Sage 9B. Para el resto de comparaciones el dato no esta disponible.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: es un modelo de lenguaje sin mecanismo de verificacion documentado; las llamadas a funciones dependen de validacion externa.
- Modo thinking desactivado por defecto: es necesario pasar `enable_thinking=True` en cada turno si se quiere razonamiento explicito; olvidarlo cambia el comportamiento de forma sustancial.
- Codigo personalizado: el repositorio incluye `custom_code` con la implementacion de NCP; requiere actualizaciones de dependencias (PyTorch 2.10.0, CUDA 12.8) y un kernel FlashMLA especifico, lo que complica el despliegue en entornos distintos a Hopper.
- Contexto condicionado a memoria: aunque NCP soporta 262.144 tokens, la sesion por defecto de LMDeploy es de 8.192 tokens combinados y debe configurarse explicitamente.
- Ausencia de cuantizaciones oficiales: no hay GGUF ni versiones cuantizadas publicadas en la informacion disponible, lo que dificulta el uso en GPUs de consumo.
- Sin RLHF/RL: el autor indica que la fase de instruccion no uso aprendizaje por refuerzo, lo que puede afectar a la alineacion en comparacion con modelos entrenados con RLHF o DPO.
- Licencia Apache 2.0: permite uso comercial, pero al ser codigo personalizado conviene revisar `LICENSE` y los scripts de despliegue, que fijan revisiones concretas de LMDeploy.
- Metadatos del Hub: el modelo registra 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin ecosistema de terceros verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Checkpoint Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Checkpoint Agent: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Checkpoint Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Coleccion de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Repositorio LMDeploy (revision fijada): https://github.com/InternLM/lmdeploy/tree/ac53d180ee4ada3cd349023b9f6814e8c3b1ae0e
- Paper (arXiv): arxiv:2609.10715
- Chat template en el repositorio: `./chat_template.jinja`
- Resultados detallados en CSV: `./assets/results.csv`
- Scripts de despliegue: `./deploy/install.sh`, `./deploy/runtime.sh`, `./deploy/serve.sh`, `./deploy/check.py`
