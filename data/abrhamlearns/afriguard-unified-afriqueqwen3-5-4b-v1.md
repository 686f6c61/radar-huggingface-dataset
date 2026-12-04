# abrhamLearns/afriguard-unified-afriqueqwen3.5-4b-v1

## Resumen

AfriGuard Unified AfriqueQwen3.5-4B v1 es un modelo de generacion de texto publicado por el usuario abrhamLearns en Hugging Face, derivado presumiblemente de la familia Qwen 3.5 (la etiqueta de arquitectura `qwen3_5_text` asi lo indica) y orientado, por su nombre, a tareas de moderacion o salvaguarda ("guard") en el contexto africano ("Afri"). El repositorio tiene 4.205.751.296 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos densos de aproximadamente 4B, y un tamano de repositorio de 8,4 GB compatible con pesos en precision bf16/fp16.

La relevancia de este lanzamiento es limitada por la escasez de documentacion: la model card es la plantilla automatica de Hugging Face sin rellenar, no declara licencia, idiomas, datos de entrenamiento ni resultados de evaluacion, y el modelo acumula cero descargas y cero likes en el momento de la consulta. Se trata, por tanto, de un checkpoint de investigacion sin validacion publica, cuyo interes principal radica en la posible especializacion multilingue africana y en su base Qwen 3.5, pero que no deberia adoptarse en produccion sin una evaluacion independiente.

Esta ficha describe exclusivamente lo que puede inferirse de los metadatos del repositorio y de la arquitectura declarada; cualquier dato no confirmado se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; al ser compatible con transformers y safetensors, es cuantificable a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | No disponible (el nombre sugiere cobertura de lenguas africanas, sin confirmar) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad | endpoints_compatible |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` y el pipeline `text-generation` indican que el modelo emplea la arquitectura de texto de Qwen 3.5, un transformer denso con atencion por causalidad estandar. Con 4,2B parametros y 8,4 GB de pesos, el checkpoint esta almacenado presumiblemente en bf16 o fp16 sin cuantizar. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion, uso de atencion lineal o hibrida, ni sobre la longitud de contexto nativa.

Respecto al entrenamiento, la model card no aporta ningun dato: se desconoce el volumen de tokens, la composicion del corpus, si hubo fases de supervised fine-tuning, RLHF o DPO, y si el ajuste se realizo sobre el modelo base Qwen 3.5 o sobre una variante ya instruida. El sufijo "unified" y el prefijo "afriguard" sugieren una agregacion de datasets de salvaguarda y un enfasis en lenguas africanas, pero se trata de una inferencia a partir del nombre, no de informacion documentada. Tampoco hay evidencia de innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en modo `text-generation`, segun el pipeline declarado.
- Razonamiento y respuesta multi-turno: esperable por herencia de la familia Qwen 3.5, aunque no verificado para este checkpoint.
- Generacion de codigo y matematicas: probable por la base Qwen, sin evaluacion publicada.
- Soporte de tool calling / function calling: no disponible; no se documenta plantilla de chat ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el nombre del modelo apunta a lenguas africanas, pero no se especifica cuales ni con que cobertura.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el tag `qwen3_5_text` excluye modalidades no textuales.

## Casos de uso

- Moderacion de contenido en lenguas africanas: el nombre "afriguard" sugiere un ajuste para clasificar o filtrar contenido dañino; se usaria como clasificador generativo en pipelines de moderacion, previa validacion con un conjunto de evaluacion propio, dado que no hay metricas publicadas.
- Prototipado de asistentes conversacionales multilingues: con 4,2B parametros cabe en una GPU de 24 GB en bf16 y permite iterar rapidamente sobre prompts y plantillas de chat en un entorno de desarrollo.
- Investigacion academica sobre equidad linguistica: util como punto de partida para estudiar el comportamiento de un modelo derivado de Qwen en lenguas de bajos recursos, comparandolo con el modelo base.
- Generacion aumentada por recuperacion (RAG) en dominios locales: integrable en pipelines con `transformers` o `vLLM` para responder preguntas sobre documentacion en idiomas africanos, siempre que se mida la calidad con datos propios.
- Fine-tuning posterior especifico: al ser un checkpoint denso de 4B con pesos safetensors, sirve como base para LoRA o QLoRA en tareas concretas (clasificacion, extraccion de entidades) con coste de computo moderado.
- Evaluacion comparativa de salvaguardas: util en laboratorios que auditan la robustez de modelos "guard" frente a jailbreaks y sesgos culturales, como sujeto de prueba y no como sistema de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8,5-9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos, viable en GPUs de 8 GB con contexto limitado.
- Cuantizacion a 4 bits (GGUF Q4_K_M o AWQ): alrededor de 2,5-3 GB de pesos, viable en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 2070).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o L40S para inferencia en bf16 con buena latencia; RTX 4060 Ti 16 GB como minimo comodo en consumer.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas usando cuantizacion de 4-8 bits.
- Opciones de despliegue: `transformers` (soporte nativo declarado), `vLLM` y `TGI` para servidores, `llama.cpp` y `Ollama` tras conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AfriGuard Unified AfriqueQwen3.5-4B v1 | 4,2B | No disponible | No disponible | Hugging Face, 0 descargas | Sin model card ni evaluacion |
| Qwen 2.5 3B Instruct | 3,1B | 32.768 tokens | Apache 2.0 (variantes) | Amplia, muy descargado | Base madura, benchmarks publicos |
| Qwen 2.5 7B Instruct | 7,6B | 32.768 tokens | Apache 2.0 (variantes) | Amplia | Mayor calidad a mayor coste de VRAM |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens | Llama 3.2 Community License | Amplia | Contexto largo, licencia con restricciones |

La comparacion con Qwen 3.5 no puede completarse porque no se dispone de especificaciones publicas verificadas de esa familia en la informacion proporcionada; los datos de la tabla para Qwen 2.5 y Llama 3.2 son de referencia general y deben contrastarse con las fichas oficiales.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, intencion de uso ni evaluaciones; el modelo no es auditable.
- Licencia no declarada: no puede asumirse uso comercial; en ausencia de licencia explicita, los derechos de uso quedan sin definir y el riesgo legal es alto.
- Riesgo elevado de alucinacion: sin datos de alineacion documentados, no hay garantia de calibracion ni de rechazo de peticiones dañinas.
- Sesgos desconocidos: al no documentarse el corpus, no puede evaluarse la representacion de lenguas, dialectos ni grupos culturales.
- Contexto e idiomas sin confirmar: la ventana de contexto y la lista de lenguas soportadas no estan publicadas, lo que impide planificar cargas reales.
- Cero traccion en el Hub (0 descargas, 0 likes): no hay evidencia de uso ni de validacion por terceros.
- Fecha de creacion futura (2026-12-04): metadato anomalo que sugiere un repositorio de prueba o un error de registro; conviene verificar la integridad de los pesos antes de cualquier uso.
- No apto para produccion sin evaluacion independiente: se recomienda tratarlo como checkpoint experimental y validar calidad, seguridad y robustez con conjuntos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abrhamLearns/afriguard-unified-afriqueqwen3.5-4b-v1
- Calculadora de impacto de carbono (Lacoste et al., 2019): https://mlco2.github.io/impact#compute
- Paper de referencia citado en la model card: https://arxiv.org/abs/1910.09700
- Repositorio de la familia Qwen (referencia de la arquitectura base): https://github.com/QwenLM/Qwen
- Documentacion de transformers: https://huggingface.co/docs/transformers
