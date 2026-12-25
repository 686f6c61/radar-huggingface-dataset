# bigattichouse/QwenMix3.8-9B

## Resumen

QwenMix3.8-9B es un modelo multimodal de tipo image-text-to-text publicado por el usuario bigattichouse sobre la base de Qwen/Qwen3.5-9B. Se trata de un ajuste fino orientado a razonamiento y esfuerzo de razonamiento (reasoning-effort), destilado a partir de un conjunto de datasets centrados en matematicas, codigo y function calling. El modelo se distribuye con pesos safetensors en formato transformers y licencia Apache 2.0.

Con 9.653.104.368 parametros almacenados en los metadatos del Hub, el modelo ocupa un repositorio de 19,3 GB y declara soporte unicamente para ingles. Su relevancia actual radica en que combina la arquitectura de la familia Qwen 3.5 con un mezclado de datos de razonamiento (OpenR1-Math, OpenMathReasoning, GSM8K, OpenCodeReasoning, code_contests, apps) y de tool calling (xlam-function-calling-60k), lo que lo hace interesante para pipelines de agentes y generacion de codigo verificable.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo fue creado el 22 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, con 324 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformers), multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura qwen3_5 definida en la libreria transformers y se presenta como un modelo image-text-to-text, es decir, admite entradas de imagen y texto y genera texto. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni si incorpora mecanismos de atencion lineal o decodificacion especulativa; tampoco se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset de ajuste fino.

Los tags del repositorio indican que el ajuste se ha realizado sobre el modelo base Qwen/Qwen3.5-9B y que se han utilizado, entre otros, los datasets OpenAssistant/oasst2, nvidia/HelpSteer3, nvidia/OpenMathReasoning, open-r1/OpenR1-Math-220k, openai/gsm8k, nvidia/OpenCodeReasoning, deepmind/code_contests, codeparrot/apps, bigcode/self-oss-instruct-sc2-exec-filter-50k y Salesforce/xlam-function-calling-60k. El tag "distillation" y "reasoning-effort" sugiere un proceso de destilacion de trazas de razonamiento con control del esfuerzo de razonamiento, aunque no se documenta la metodologia concreta ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con control de esfuerzo de razonamiento (reasoning-effort).
- Razonamiento matematico entrenado con datos de OpenMathReasoning, OpenR1-Math-220k y GSM8K.
- Generacion de codigo y resolucion de problemas de programacion con datos de OpenCodeReasoning, code_contests y apps.
- Function calling y tool calling entrenado con xlam-function-calling-60k.
- Capacidad multimodal image-text-to-text segun el pipeline declarado.
- Conversacion multi-turno (tag "conversational").
- Soporte de etiquetas think para separar el razonamiento de la respuesta final (segun los tags del repositorio).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues limitadas al ingles segun el campo de idiomas del Hub.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y combinar respuestas conversacionales con llamadas a herramientas para consultar sistemas internos gracias al entrenamiento con xlam-function-calling-60k.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD para sugerir parches o tests, apoyandose en el entrenamiento con OpenCodeReasoning, code_contests y apps.
- Tutoria matematica paso a paso: el modo de razonamiento con esfuerzo configurable permite exponer el desarrollo de problemas de aritmetica y algebra antes de la respuesta final.
- Agentes con uso de herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que encadenen consultas a APIs externas.
- Analisis de imagenes con preguntas en lenguaje natural: al ser image-text-to-text, puede recibir capturas, diagramas o graficos y responder preguntas sobre ellos.
- Evaluacion de datos de entrenamiento: util como modelo de referencia para comparar la calidad de trazas de razonamiento destiladas frente al modelo base Qwen3.5-9B.
- Generacion de documentacion tecnica en ingles a partir de fragmentos de codigo y capturas de pantalla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 19,3 GB solo de pesos, mas overhead de KV cache y activaciones, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas para precision completa: NVIDIA A100 40GB, H100 80GB, L40S 48GB o RTX 4090 24GB (esta ultima con margen ajustado).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB seria necesario cuantizar, aunque no se han publicado ficheros GGUF ni cuantizaciones en el repositorio.
- Opciones de despliegue: carga directa con transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QwenMix3.8-9B | 9.653.104.368 | no disponible | apache-2.0 | gated en Hugging Face | Ajuste multimodal con destilacion de razonamiento |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | Modelo base declarado en los metadatos |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan sesgos conocidos, pero al estar entrenado predominantemente con datasets en ingles de matematicas, codigo y conversacion, es previsible un sesgo hacia ese dominio.
- Riesgo de alucinacion en razonamiento matematico y de codigo: aunque se ha entrenado con datasets verificables, no se han publicado evaluaciones que cuantifiquen la tasa de error.
- La longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con ventanas largas.
- El acceso es restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade una dependencia operativa en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B puede tener condiciones adicionales que no se detallan en la informacion proporcionada.
- No se han publicado cuantizaciones (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware con menos de 24 GB de VRAM.
- El modelo tiene un historial muy reciente (creado el 22 de diciembre de 2026) con solo 324 descargas y 1 like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/bigattichouse/QwenMix3.8-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper referenciado en los tags (arxiv:2405.07987): https://arxiv.org/abs/2405.07987
