# mradermacher/GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF

## Resumen

GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF es una cuantizacion en formato GGUF del modelo GPT-OSS-120B-abliterated-v2-bf16, publicado por el usuario mradermacher. Se trata de una version "abliterated" (es decir, con la direccion de rechazo suprimida mediante tecnicas de abliteration) del modelo GPT-OSS-120B de OpenAI, un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 116.800 millones de parametros totales. El modelo base original es de OpenAI y se distribuye bajo licencia Apache 2.0.

El objetivo de esta variante es ofrecer una version del modelo con las respuestas de rechazo reducidas o eliminadas, orientada a investigadores que necesitan estudiar el comportamiento del modelo sin las capas de rechazo habituales. La cuantizacion i1 (imatrix) de mradermacher permite ejecutar el modelo en hardware mas modesto que el bf16 original, con una amplia gama de niveles de cuantizacion desde IQ1 hasta Q6_K.

El modelo conserva la arquitectura MoE, el modo de razonamiento y el formato de chat "harmony" del GPT-OSS original. Esta ficha describe la cuantizacion GGUF; los pesos originales en bf16 estan disponibles en el repositorio del modelo base. La fecha de creacion del repositorio es el 3 de diciembre de 2026 y cuenta con 6.712 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 116.829.156.672 (~116,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ1_S, IQ2_XXS, IQ2_XS, IQ2_M, IQ2_S, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1), bf16 en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del GPT-OSS-120B de OpenAI, un transformer con capas de Mixture-of-Experts. El modelo base ha sido modificado mediante tecnicas de abliteration (supresion de la direccion de rechazo en el espacio de activaciones) para producir la variante "abliterated-v2". La model card menciona tecnicas de "biprojection" y "refusal-direction", que son metodos habituales en el proceso de abliteration para identificar y restar la direccion de rechazo de los pesos del modelo.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card del cuantizador no incluye estos datos. La cuantizacion utiliza un fichero imatrix (0,4 GB) generado a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas. El modelo conserva el formato de chat "harmony" y el modo de razonamiento del GPT-OSS original.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de razonamiento (reasoning) con etiquetas think.
- Capacidad de codigo y matematicas, segun los tags del modelo y el dataset openai/gsm8k referenciado.
- Formato de conversacion "harmony" compatible con el GPT-OSS original.
- Soporte de tool calling / function calling (heredado del GPT-OSS original; no confirmado explicitamente en la model card del cuantizador).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Multilingue limitado: la model card solo declara ingles ("en").
- Ausencia de rechazo (uncensored/abliterated): el modelo no aplica las capas de rechazo del original.
- Compatibilidad con endpoints (tag "endpoints_compatible").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, util para analizar sesgos, direcciones de rechazo y mecanismos de seguridad en modelos MoE de gran tamano.
- Evaluacion de tecnicas de abliteration: sirve como referencia para comparar el efecto de la supresion de la direccion de rechazo frente al GPT-OSS-120B original en tareas de razonamiento y generacion.
- Generacion de codigo en entornos controlados: con cuantizaciones Q4_K_M (88 GB) o Q5_K_M (94 GB) puede desplegarse en servidores con suficiente VRAM para tareas de generacion y revision de codigo, aprovechando el modo de razonamiento.
- Razonamiento matematico y resolucion de problemas: el modelo conserva las capacidades del GPT-OSS original en tareas de GSM8K y similares, adecuado para pipelines de analisis que requieran cadenas de razonamiento largas.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones IQ2 e IQ3 (desde 66 GB) permiten ejecutar el modelo en estaciones de trabajo con 2-4 GPU consumer o en servidores con memoria unificada, para prototipado e investigacion.
- Experimentacion con el formato harmony: util para desarrolladores que quieran probar la integracion del formato de chat harmony en sus propios pipelines sin depender de la API de OpenAI.
- Analisis de robustez frente a jailbreaks: el dataset JailbreakBench/JBB-Behaviors referenciado sugiere su uso en evaluaciones de seguridad y comportamiento frente a prompts adversariales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~66 GB (IQ1/IQ2) hasta ~94 GB (Q5_K_M) y ~110+ GB para Q6_K (multiparte). La cuantizacion Q4_K_M ocupa 88 GB y Q4_K_S 81 GB.
- GPU recomendadas: para cuantizaciones bajas (IQ2/IQ3) se necesitan al menos 2 GPU de 48 GB (A6000, L40S) o 1 H100 de 80 GB con offload parcial; para Q4_K_M y superiores se recomienda 2x H100 80 GB o 4x A100 40 GB.
- No cabe en GPU consumer individuales (RTX 4090 24 GB, RTX 3090 24 GB). Requiere configuraciones multi-GPU o memoria unificada (Apple Silicon con 128 GB o superior, aunque el rendimiento sera limitado).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa para este modelo; para esos motores habria que usar el modelo base en bf16.
- Latencia y throughput estimados: no disponibles. Dependen en gran medida del hardware y del nivel de cuantizacion; las cuantizaciones IQ2/IQ3 ofrecen mayor velocidad a costa de calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF (este) | ~116,8 B (MoE) | no disponible | Apache 2.0 | GGUF i1 | Cuantizado por mradermacher, sin rechazo |
| GPT-OSS-120B-abliterated-v2-bf16 (base) | ~116,8 B (MoE) | no disponible | Apache 2.0 | safetensors bf16 | Modelo original sin cuantizar |
| GPT-OSS-120B-abliterated-v2-GGUF (static) | ~116,8 B (MoE) | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas del mismo autor |
| GPT-OSS-120B (original OpenAI) | ~116,8 B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con capas de rechazo |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina o reduce las capas de rechazo; esto puede producir contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de este tamano y agravado por la cuantizacion de baja precision en los niveles IQ1/IQ2.
- Las cuantizaciones IQ1 e IQ2 (66 GB) tienen calidad notablemente inferior; la model card las describe como "mostly desperate" o "for the desperate". Para uso serio se recomienda Q4_K_M o superior.
- Soporte limitado de idiomas: la model card solo declara ingles. El rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin capas de rechazo puede conllevar responsabilidad legal para el desplegador.
- No se dispone de informacion sobre la longitud de contexto ni sobre los parametros activos del MoE en la model card del cuantizador.
- El repositorio tiene 0 likes y fue creado recientemente (diciembre de 2026); no hay validacion comunitaria extensa.
- El tag "endpoints_compatible" sugiere compatibilidad con endpoints, pero no se detalla que infraestructura exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF
- Modelo base (bf16): https://huggingface.co/ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/GPT-OSS-120B-abliterated-v2-bf16-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
