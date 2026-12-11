# mradermacher/flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF

## Resumen

flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base espressocheese/flipper-one-assistant-gemma-4-26b-a4b. Se trata de un ajuste fino de tipo asistente conversacional construido sobre una arquitectura Gemma 4 con 26B de parametros totales y 4B activos, lo que indica un diseno de mezcla de expertos (MoE) con activacion dispersa. El repositorio contiene unicamente pesos cuantizados en formato GGUF, pensados para inferencia local con llama.cpp y derivados.

El modelo base se presenta como un asistente conversacional ("assistant"), y el sufijo "gemma-4" sugiere que parte de una familia Gemma de cuarta generacion. El numero real de parametros reportado en la metadata de safetensors es de 25.233.142.046 (aproximadamente 25,2B), ligeramente por debajo de los 26B nominales del nombre. El repositorio ocupa 38,6 GB e incluye un amplio conjunto de cuantizaciones, desde IQ1_S hasta Q6_K, generadas con imatrix (matriz de importancia) para preservar calidad en regimenes de baja precision.

La relevancia de esta ficha es acotada: el repositorio no tiene descargas ni likes, no declara licencia, idiomas ni pipeline, y la model card es practicamente un volcado de metadatos del proceso de cuantizacion. Cualquier evaluacion de capacidades, benchmarks o entrenamiento debe considerarse no disponible a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere Gemma 4 con MoE, 26B totales / 4B activos) |
| Parametros totales | 25.233.142.046 (segun metadata de safetensors); 26B nominales en el nombre |
| Parametros activos | 4B (inferido del sufijo "a4b" del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card proporcionada. El identificador del modelo base (flipper-one-assistant-gemma-4-26b-a4b) apunta a un transformer basado en Gemma 4 con mezcla de expertos, dado el patron "26b-a4b" que indica 26B parametros totales y 4B activos por token. El conteo real de parametros en safetensors (25,2B) es coherente con esa lectura, aunque no se confirma en la documentacion.

Respecto al entrenamiento, la model card no aporta informacion sobre volumen de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica disponible es el proceso de cuantizacion: las cuantizaciones se generaron con imatrix (matrices de importancia ponderadas), usando una version de quantize_version 2, output_tensor_quantised 1 y convert_type hf, con un conjunto de cuantizaciones que cubre desde IQ1_S hasta Q6_K.

## Capacidades

- Generacion de texto conversacional: el modelo base se etiqueta como "assistant" y "conversational", lo que sugiere uso en dialogos multi-turno.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local eficiente: las cuantizaciones GGUF con imatrix permiten ejecutar el modelo en hardware de consumo, aunque el tamano total (25B) limita los escenarios.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama para dialogos multi-turno en entornos sin conectividad, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y memoria. Es adecuado por su etiqueta "conversational" y su formato GGUF listo para inferencia.
- Prototipado de agentes en estacion de trabajo: con 4B parametros activos (segun el nombre), la latencia por token es menor que la de un modelo denso de 25B, lo que facilita iteraciones rapidas en pipelines de agentes, siempre que se valide el soporte de tool calling.
- Evaluacion de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite estudiar el impacto de la precision (desde IQ1_S hasta Q6_K) en la calidad de salida para un mismo modelo base, util en investigacion de compresion.
- Despliegue en hardware con VRAM limitada: las variantes IQ2 e IQ3 permiten ejecutar el modelo en GPUs de consumo con 8-12 GB, a costa de degradacion de calidad, para tareas de generacion de texto no criticas.
- Generacion de texto en lote sin GPU: las cuantizaciones Q4_0 y Q4_1 pueden ejecutarse en CPU con llama.cpp para tareas de procesamiento de texto por lotes donde la latencia no es critica.
- Base para ajuste fino posterior: los pesos GGUF no son ideales para reentrenamiento, pero el modelo base en safetensors (referenciado en la model card) puede servir como punto de partida para adaptaciones con LoRA en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para Q4_K_M, el peso ronda los 15-16 GB; para IQ2_M, alrededor de 8-9 GB; para Q6_K, en torno a 20-21 GB. Estas cifras son estimaciones a partir del tamano del repo (38,6 GB) y del numero de parametros, no datos confirmados por el autor.
- GPU recomendadas: A100 40GB o H100 para las cuantizaciones altas (Q5_K_M, Q6_K) sin offload; RTX 4090 (24 GB) para Q4_K_M y Q5_K_S; RTX 3090/4080 (16-24 GB) para Q4_K_S e IQ4_XS; GPUs de 8-12 GB (RTX 3060, RTX 4060 Ti) para IQ2 e IQ3.
- Cabe en GPU de consumo: si, en las variantes IQ2, IQ3 y Q4 de menor tamano, con degradacion de calidad esperable en las mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requeririan los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con 4B activos (segun el nombre), se espera un throughput superior al de un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni caracteristicas verificables de este modelo, por lo que no es posible establecer una comparacion rigurosa con alternativas de la misma categoria (por ejemplo, otros asistentes MoE de ~25B o modelos Gemma de la misma generacion). Se recomienda consultar la model card del modelo base (espressocheese/flipper-one-assistant-gemma-4-26b-a4b) para obtener datos comparables.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo legal relevante para produccion.
- Idiomas no declarados: no se puede garantizar soporte multilingue ni la calidad en castellano.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, por lo que las capacidades reales son desconocidas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin datos de alineacion (RLHF/DPO) no se puede estimar su magnitud.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 degradan notablemente la calidad; no se recomiendan para tareas de razonamiento o codigo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.
- Model card escasa: la documentacion se limita a metadatos del proceso de cuantizacion; no hay informacion sobre sesgos, contexto maximo ni restricciones de uso.
- Fecha de creacion futura (2026-12-11): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-gemma-4-26b-a4b
