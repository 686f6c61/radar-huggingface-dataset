# mradermacher/Qwen3-14B-Recurse-GGUF

## Resumen

Qwen3-14B-Recurse-GGUF es la distribucion en formato GGUF del modelo Qwen3-14B-Recurse, un ajuste fino (fine-tuning) del modelo base Qwen3-14B de Alibaba Qwen, especializado en tool calling, function calling y recuperacion de errores en entornos agenticos. El modelo original fue desarrollado por el usuario Rumiii y esta cuantizado y publicado por mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad open source. Su proposito principal es servir como motor de agentes que necesitan invocar herramientas de forma fiable y recuperarse de fallos en las llamadas a funciones.

El modelo parte de la arquitectura transformer densa de Qwen3-14B, con aproximadamente 14.768 millones de parametros, y ha sido entrenado adicionalmente sobre los datasets `igidn/tool-failure-recovery` y `Salesforce/xlam-function-calling-60k`, lo que le confiere capacidades especificas para manejar errores en tool calling y para seguir el formato xLAM de invocacion de funciones. Mantiene las capacidades de razonamiento con modo thinking heredadas de Qwen3.

Esta ficha se centra en la version GGUF, que permite desplegar el modelo en hardware de consumo mediante llama.cpp, Ollama y otros runtimes compatibles con GGUF. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo esta declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 (~14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B, no confirmada) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre Qwen3-14B, un transformer denso de 14.768 millones de parametros. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento ni sobre la composicion completa del dataset mas alla de los dos conjuntos citados: `igidn/tool-failure-recovery`, orientado a la recuperacion tras fallos en llamadas a herramientas, y `Salesforce/xlam-function-calling-60k`, un dataset de 60.000 ejemplos de function calling con formato xLAM. No se indica si se emplearon tecnicas de RLHF o DPO en este ajuste.

La innovacion principal del modelo es su especializacion en escenarios agenticos con recuperacion de errores: el modelo esta entrenado para reconocer cuando una llamada a herramienta falla y generar una respuesta correctiva. Conserva el modo thinking de Qwen3 (etiquetas think) para razonamiento explicito antes de invocar funciones. Las cuantizaciones estaticas han sido generadas con la herramienta de mradermacher (convert_type hf, quantize_version 2), y existe una version con cuantizacion ponderada/imatrix en el repositorio `mradermacher/Qwen3-14B-Recurse-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Tool calling y function calling con formato compatible con xLAM.
- Recuperacion de errores en llamadas a herramientas (error-recovery): el modelo detecta fallos y propone correcciones.
- Razonamiento agentico multi-paso (agentic reasoning).
- Modo thinking con etiquetas think para razonamiento explicito antes de responder.
- Capacidades de razonamiento y codigo heredadas del Qwen3 base.
- Soporte de ingles como unico idioma declarado.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede orquestar llamadas a multiples herramientas (APIs, bases de datos, servicios web) y recuperarse de fallos en las invocaciones gracias a su entrenamiento especifico en error-recovery.
- Asistentes de soporte tecnico con acceso a herramientas: puede consultar sistemas de tickets o documentacion via function calling y reformular la llamada si la primera falla.
- Pipelines de integracion de APIs: util para generar y corregir llamadas a funciones en produccion, con capacidad de reintentar con parametros corregidos.
- Automatizacion de flujos RPA con LLM: el modelo decide que herramienta invocar en cada paso y maneja respuestas de error de los sistemas legacy.
- Prototipado de agentes en local: al estar en GGUF, permite desarrollar y probar agentes en estaciones de trabajo sin GPU de datacenter.
- Generacion de codigo asistida con tool use: integracion en editores o CI/CD donde el modelo invoca linters, compiladores o tests como herramientas y corrige errores.
- Investigacion en agentes y evaluacion de robustez: el modelo sirve como base para estudiar recuperacion de errores en tool calling con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~5,9 GB; Q4_K_M ~9,1 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB; F16 ~29,5 GB (estimado a partir del tamano de los ficheros GGUF).
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q5_K_M, Q6_K y Q8_0; RTX 4060 Ti 16 GB o RTX 4070 Ti SUPER 16 GB para Q4_K_M; GPUs de 8 GB pueden ejecutar Q2_K o Q3_K_S con offload parcial a CPU.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en GPUs de 16-24 GB; las cuantizaciones mayores requieren offload parcial o GPUs de 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-Recurse (este) | ~14,77B | no disponible | Tool calling, error-recovery, agentic | apache-2.0 | GGUF, safetensors |
| Qwen3-14B base | ~14,77B | no disponible | Proposito general, razonamiento | apache-2.0 | safetensors, GGUF |
| Salesforce xLAM (familia) | variable | no disponible | Function calling | variable | safetensors |
| Llama 3.1 8B | ~8B | 128K | Proposito general, tool calling | Llama 3.1 Community | safetensors, GGUF |

La comparativa con Llama 3.1 8B se incluye como referencia de tamano inferior con soporte de tool calling; no se dispone de datos de rendimiento comparativo para este modelo.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas agenticas no esta cuantificado.
- Riesgo de alucinacion inherente a los modelos de 14B, especialmente en llamadas a herramientas con parametros complejos.
- La longitud de contexto no se confirma en la informacion disponible; conviene verificar la del modelo base Qwen3-14B antes de usarlo en produccion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar la fiabilidad del tool calling; se recomienda Q4_K_M o superior para uso agentico.
- Aunque la licencia es Apache 2.0, el modelo base y los datasets de entrenamiento pueden imponer condiciones adicionales; revisar las licencias de `Rumiii/Qwen3-14B-Recurse` y de los datasets.
- El modelo esta especializado en tool calling; para tareas generales puede ser preferible el Qwen3-14B base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3-14B-Recurse-GGUF
- Modelo base: https://huggingface.co/Rumiii/Qwen3-14B-Recurse
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3-14B-Recurse-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-14B-Recurse-GGUF
- Dataset de recuperacion de errores: https://huggingface.co/datasets/igidn/tool-failure-recovery
- Dataset xLAM function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
