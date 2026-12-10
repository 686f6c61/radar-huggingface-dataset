# fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada del modelo OLMo-2-1124-7B-Instruct, desarrollado originalmente por el Allen Institute for AI (AI2). La cuantización ha sido realizada por el usuario fbaldassarri mediante la herramienta Intel AutoRound en su versión 0.16.1, aplicando cuantización de solo pesos (weights-only quantization, WoQ) en INT8 con tamaño de grupo 64 y esquema asimétrico. El resultado es un artefacto orientado a inferencia eficiente en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost de la serie Core Ultra) mediante OpenVINO.

OLMo-2 es la segunda generación de la familia de modelos abiertos de AI2, diseñada como alternativa completamente abierta a los modelos propietarios. El modelo base es un transformer causal de 7B parámetros con licencia Apache 2.0, entrenado principalmente en inglés y afinado para instrucciones y conversación. Esta versión cuantizada mantiene la licencia Apache 2.0 y el pipeline de text-generation.

La relevancia de esta ficha radica en que documenta un caso concreto de cuantización INT8 lista para producción sobre hardware Intel, con una receta de replicación detallada y telemetría de calidad por bloque. No obstante, conviene advertir que el repositorio declara `inference: false` en su model card, lo que indica que el autor no garantiza el funcionamiento listo para usar del artefacto tal cual, y que los datos de parámetros reportados por safetensors (2.568.097.792) no coinciden con los 7B nominales del modelo base, un extremo que debe verificarse antes de su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: olmo2), derivado de allenai/OLMo-2-1124-7B-Instruct |
| Parametros totales | 2.568.097.792 segun safetensors del repo (el modelo base se denomina 7B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, weights-only (WoQ), group_size 64, asimetrica (sym: false), metodo SignRound de AutoRound |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, formato auto_round) |

## Arquitectura y entrenamiento

El modelo base OLMo-2-1124-7B-Instruct es un transformer causal de la familia OLMo 2 de AI2, afinado para instrucciones y conversacion. La model card de esta version cuantizada no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de allenai/OLMo-2-1124-7B-Instruct y no se reproducen aqui.

La innovacion tecnica de este artefacto es el proceso de cuantizacion. Se aplico Intel AutoRound v0.16.1 con el algoritmo SignRound, que ajusta los pesos cuantizados mediante SignSGD durante 200 iteraciones sobre 128 muestras de calibracion de 512 tokens y batch size 4, partiendo de pesos en bfloat16 y calibrando en CPU. La cuantizacion es asimetrica con grupo de 64 y 8 bits. El proceso completo duro 21.935 segundos (365,6 minutos) y se ejecuto con transformers 4.55.3 y torch 2.15.0+cpu. La telemetria por bloque reporta un factor de mejora medio de 1,31x y mediano de 1,22x, con el peor bloque en el indice 31 (mejora 1,18x); no obstante, los valores de perdida inicial y final se registran como 0.00000 en el resumen, por lo que la telemetria no permite extraer conclusiones cuantitativas sobre la degradacion real.

## Capacidades

- Generacion de texto conversacional en ingles mediante plantilla de chat integrada (apply_chat_template).
- Respuesta a instrucciones y conversacion multi-turno, heredadas del modelo base Instruct.
- Razonamiento y generacion de codigo y matematicas segun las capacidades del modelo base (no verificadas en esta version cuantizada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta version.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Despliegue en CPU Intel para generacion de texto: el artefacto esta cuantizado explicitamente para inferencia en CPU Intel mediante intel-extension-for-pytorch, lo que permite servir el modelo en servidores sin GPU dedicada.
- Inferencia en iGPU Intel Arc: la cuantizacion esta pensada para aceleracion en iGPU Arc (por ejemplo Core Ultra 185H) mediante el flag --intel-xpu de la receta, adecuada para estaciones de trabajo ligeras.
- Ejecucion en NPU Intel (AI Boost): orientado a portatiles con Core Ultra, permite inferencia local de bajo consumo mediante OpenVINO.
- Asistente conversacional en ingles: al ser un modelo Instruct con plantilla de chat, puede integrarse en aplicaciones de chat de un solo idioma para responder consultas en ingles.
- Prototipado y evaluacion de cuantizacion: la receta de replicacion completa (setup.sh, runner.py, script standalone) permite reproducir la cuantizacion y comparar calidad frente al modelo en bfloat16.
- Educacion e investigacion sobre cuantizacion WoQ: la telemetria por bloque y los parametros de calibracion documentados sirven para estudiar el efecto de AutoRound en modelos de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria interna de perdida de reconstruccion por bloque durante la cuantizacion, con valores registrados como 0.00000 y factores de mejora de 1,18x a 1,61x segun el bloque, que no constituyen benchmarks de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 10,1 GB en safetensors, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: el artefacto esta orientado a CPU Intel, iGPU Intel Arc y NPU Intel (Core Ultra) mediante intel-extension-for-pytorch y OpenVINO; no se documentan GPU NVIDIA o AMD para esta version.
- Cabe en consumer GPU: no confirmado; el foco declarado es hardware Intel integrado, no GPU de consumo.
- Opciones de despliegue: transformers con device_map="auto", intel-extension-for-pytorch (CPU/iGPU Arc) y OpenVINO (NPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato auto_round.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym | 2.568.097.792 segun safetensors (base 7B) | no disponible | INT8 WoQ gs64 asim | apache-2.0 | Hugging Face |
| allenai/OLMo-2-1124-7B-Instruct (modelo base) | 7B | no disponible | bfloat16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 7B | no disponible | 4/8 bits | apache-2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a otras cuantizaciones no documentadas en la informacion disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El repositorio declara `inference: false` en la model card, lo que indica que el autor no garantiza que el artefacto funcione listo para usar sin verificacion previa.
- Discrepancia entre los 7B nominales del modelo base y los 2.568.097.792 parametros reportados por safetensors; debe confirmarse la integridad del checkpoint antes de usarlo en produccion.
- La telemetria de calidad registra perdidas de 0.00000, lo que impide validar cuantitativamente la degradacion introducida por la cuantizacion.
- Modelo entrenado y evaluado principalmente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta version.
- Sesgos conocidos del modelo base no documentados en esta model card; deben consultarse en la ficha original de allenai/OLMo-2-1124-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones del modelo base.
- Orientado a hardware Intel (CPU, iGPU Arc, NPU); el rendimiento en otras plataformas no esta documentado.
- Longitud de contexto no disponible en la informacion proporcionada, lo que limita la planificacion de cargas con contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_OLMo-2-1124-7B-Instruct-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Receta de replicacion (auto-round-pipeline): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
