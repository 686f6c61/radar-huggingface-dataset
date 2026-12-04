# mradermacher/Flammades-Qwen2.5-32B-GGUF

## Resumen

Flammades-Qwen2.5-32B-GGUF es la version cuantizada en formato GGUF del modelo Flammades-Qwen2.5-32B, un ajuste fino (fine-tune) del conocido Qwen2.5-32B de Alibaba. Las cuantizaciones han sido generadas por mradermacher, un prolífico creador de versiones GGUF de la comunidad, a partir de los pesos originales publicados por flammenai. El modelo base hereda la arquitectura transformer densa de Qwen2.5 con 32.759.790.592 parametros (unos 32,8 mil millones).

El ajuste fino se ha orientado a preferencias conversacionales, empleando los datasets Date-DPO-NoAsterisks (de flammenai) y truthy-dpo-v0.1 (de jondurbin), lo que sugiere un entrenamiento con DPO (Direct Preference Optimization) para mejorar la veracidad y el estilo de respuesta, evitando el uso de asteriscos en la salida. El resultado es un modelo de chat en ingles con licencia Apache 2.0.

La relevancia de esta ficha radica en que ofrece el modelo en multiples niveles de cuantizacion (desde Q2_K de 12,4 GB hasta Q8_0 de 34,9 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con VRAM limitada hasta estaciones de trabajo con aceleradores profesionales. Es una opcion practica para quienes quieren ejecutar un modelo de 32B en local sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B) |
| Parametros totales | 32.759.790.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de tipo decoder-only con 32.759.790.592 parametros, heredado directamente de la arquitectura Qwen2.5-32B. No se trata de una arquitectura MoE ni hibrida, sino de un transformer clasico con atencion completa. La model card no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion, por lo que esos datos no estan disponibles en la informacion proporcionada.

El ajuste fino realizado por flammenai se apoya en dos datasets de preferencias: Date-DPO-NoAsterisks y truthy-dpo-v0.1. El primero parece orientado a mejorar el formato de las respuestas (evitando asteriscos, probablemente para un estilo mas limpio en texto plano), y el segundo, de jondurbin, es un dataset conocido de DPO centrado en la veracidad (truthfulness). Esto indica que el entrenamiento posterior al preentrenamiento se ha realizado mediante DPO, no mediante RLHF clasico con recompensa explicita. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de estos dos conjuntos.

La innovacion tecnica destacable no esta en la arquitectura (que es la estandar de Qwen2.5) sino en el proceso de cuantizacion de mradermacher, que ofrece tanto cuantizaciones estaticas (este repositorio) como cuantizaciones ponderadas con imatrix (en el repositorio i1-GGUF), estas ultimas de mayor calidad a igual tamano segun las notas del autor.

## Capacidades

- Generacion de texto conversacional en ingles, con un estilo de respuesta entrenado para evitar asteriscos y priorizar la veracidad.
- Razonamiento y respuesta a preguntas, heredado de las capacidades del Qwen2.5-32B base.
- Generacion de codigo y matematicas, aunque el ajuste fino se ha centrado en preferencias conversacionales, no en tareas tecnicas especificas.
- Soporte multilingue limitado: la model card solo declara ingles, aunque el modelo base Qwen2.5 soporta mas idiomas; no se garantiza su calidad tras el fine-tune.
- No se documenta soporte explicito de tool calling ni function calling en la informacion proporcionada.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidad de ejecucion en local mediante llama.cpp y herramientas compatibles con GGUF.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno con un estilo de respuesta limpio (sin asteriscos) gracias al dataset Date-DPO-NoAsterisks, adecuado para interfaces de chat en texto plano.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con cuantizaciones como Q4_K_M (19,9 GB) o Q5_K_M (23,4 GB) puede ejecutarse en GPUs de consumo de gama alta, permitiendo prototipado y uso personal sin coste de API.
- Generacion de contenido verificado: el entrenamiento con truthy-dpo-v0.1 busca reducir afirmaciones falsas, por lo que es util en tareas de redaccion donde la exactitud factual es prioritaria, siempre con supervision humana.
- Investigacion sobre DPO y preferencias: al estar disponibles los datasets de entrenamiento, sirve como caso de estudio para analizar el efecto del DPO en el estilo y la veracidad de un modelo de 32B.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de salida para un mismo modelo, util en trabajos de investigacion sobre eficiencia.
- Chatbot de soporte interno en ingles: para equipos que necesitan un asistente privado sin enviar datos a terceros, ejecutable con llama.cpp en hardware propio.
- Fine-tuning posterior sobre dominio especifico: al ser Apache 2.0 y estar disponible en safetensors (modelo base), puede servir como punto de partida para ajustes adicionales en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~12,4 GB; Q3_K_M ~16,0 GB; IQ4_XS ~18,0 GB; Q4_K_M ~19,9 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB. Añadir entre 2 y 8 GB adicionales para la ventana de contexto y el estado de la KV cache.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente. Para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB solo con Q3_K_S o Q3_K_M, con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flammades-Qwen2.5-32B-GGUF (este) | 32,8B | no disponible | Apache 2.0 | GGUF | Fine-tune DPO en ingles, 11 cuantizaciones |
| Qwen2.5-32B-Instruct | 32,8B | 131.072 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo oficial de Alibaba, multilingue, con tool calling |
| Qwen2.5-32B (base) | 32,8B | 131.072 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors | Modelo base sin ajuste de instrucciones |

La comparacion con Qwen2.5-32B-Instruct es la mas directa: este Flammades es un fine-tune comunitario del mismo tamano, pero con un ajuste DPO especifico en ingles y sin documentacion de soporte de tool calling ni de contexto largo. El modelo oficial de Qwen ofrece contexto de 131.072 tokens y capacidades multilingues y de function calling documentadas, por lo que para produccion general suele ser preferible el oficial; el Flammades puede interesar por su estilo de respuesta especifico.

## Limitaciones y advertencias

- Idioma: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior al del Qwen2.5 original.
- Riesgo de alucinacion: aunque el entrenamiento con truthy-dpo-v0.1 busca reducirla, ningun modelo de este tamano esta libre de afirmaciones falsas; requiere verificacion en produccion.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al heredar el preentrenamiento de Qwen2.5 y añadir datasets de preferencias, puede arrastrar sesgos de ambos.
- Contexto: no se especifica la longitud de contexto soportada en esta ficha; el modelo base Qwen2.5 soporta contextos largos, pero el fine-tune y las cuantizaciones pueden afectar al comportamiento en ventanas extensas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5 y de los datasets de entrenamiento (jondurbin/truthy-dpo-v0.1) por si imponen restricciones adicionales.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- Sin soporte documentado de tool calling ni agentes: no se debe asumir que el fine-tune conserva estas capacidades del Qwen2.5-Instruct.
- Repositorio con pocas descargas (192) y sin likes: menor validacion comunitaria que los modelos oficiales.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/mradermacher/Flammades-Qwen2.5-32B-GGUF
- Modelo base original: https://huggingface.co/flammenai/Flammades-Qwen2.5-32B
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Flammades-Qwen2.5-32B-i1-GGUF
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Flammades-Qwen2.5-32B-GGUF
- Dataset Date-DPO-NoAsterisks: https://huggingface.co/datasets/flammenai/Date-DPO-NoAsterisks
- Dataset truthy-dpo-v0.1: https://huggingface.co/datasets/jondurbin/truthy-dpo-v0.1
- Guia de uso de GGUF (README de TheBloke referenciado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
