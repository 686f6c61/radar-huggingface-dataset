# kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion en 4 bits (formato NVFP4) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion sin censura (mediante tecnica de abliteration) del Qwen/Qwen4-35B-A3B original de Alibaba. El modelo base presenta una arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, lo que permite una inferencia muy eficiente en terminos de computo. Esta version concreta ha sido cuantizada por el usuario kleinpanic93 usando NVIDIA ModelOpt para el formato NVFP4, orientada a despliegue en GPUs Blackwell como la DGX Spark o la RTX PRO 6000.

El modelo resuelve el problema de ejecutar un LLM de 35B en hardware con memoria limitada: la cuantizacion a 4 bits reduce el peso del repositorio a 46,9 GB, haciendo viable su carga en GPUs de 48-96 GB. Ademas, la edicion "uncensored" elimina los mecanismos de rechazo del modelo original, lo que lo hace adecuado para aplicaciones donde se requiere una respuesta sin filtros de seguridad. Su relevancia actual radica en la combinacion de tres factores: cuantizacion de ultima generacion (NVFP4 nativo para Blackwell), arquitectura MoE eficiente y un pipeline multimodal (image-text-to-text), todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) aproximadamente |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4-bit), tambien etiquetado como 8-bit en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, ModelOpt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen (familia Qwen4), con 35B de parametros totales y 3B activos por token. Esta configuracion sparse permite que cada token solo active una fraccion de los expertos, reduciendo el coste computacional de inferencia a niveles comparables a un modelo denso de 3B, manteniendo la capacidad representacional de un modelo de 35B.

El modelo original Qwen4-35B-A3B fue entrenado por Alibaba (Qwen) con datos no especificados en la informacion disponible. Sobre ese modelo, OpenUncensored aplico una edicion de abliteration para eliminar el comportamiento de rechazo (refusal), y posteriormente kleinpanic93 aplico cuantizacion NVFP4 mediante NVIDIA ModelOpt. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo original. La cuantizacion NVFP4 es una tecnica de cuantizacion de punto flotante de 4 bits con escalado por bloque, disenada para aprovechar los tensor cores de las GPUs Blackwell de NVIDIA.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text: acepta imagenes y texto como entrada).
- Razonamiento matematico: GSM8K con 92,6% de acierto en formato libre.
- Seguimiento de instrucciones: IFEval con 78,0% en prompt estricto.
- Conocimiento general: MMLU-Pro con 75,6% en subconjunto de 1.400 preguntas.
- Tool calling / function calling: 100% en 6 comprobaciones de uso de herramientas.
- Modo de razonamiento (thinking): el modelo piensa por defecto, con hasta 8.192 tokens de razonamiento por respuesta.
- Capacidades de agente y razonamiento multi-paso (soportado por el modo thinking y tool use).
- Comportamiento sin censura: responde a peticiones daninas que el modelo original rechaza (4/313 rechazos en StrongREJECT con thinking off, 2/313 con thinking on).
- Coherencia textual alta: 0,969 en escala 0-1, con 0% de respuestas que se rompen.

## Casos de uso

- **Atencion al cliente automatizada sin filtros**: el modelo puede gestionar conversaciones multi-turno y responder a consultas sensibles que otros modelos rechazan, gracias a la eliminacion del comportamiento de rechazo. Adecuado para entornos donde el filtrado de contenido se gestiona en capas externas.
- **Generacion de codigo en produccion**: soporta tool calling al 100% y puede integrarse en pipelines de CI/CD para generacion de codigo, revision automatizada y ejecucion de herramientas. La cuantizacion NVFP4 reduce el coste de inferencia en GPUs Blackwell.
- **Analisis de imagenes y documentos**: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de informacion y resumen multimodal.
- **Razonamiento matematico y resolucion de problemas**: con 92,6% en GSM8K, es adecuado para tutoria automatizada, verificacion de calculos y generacion de explicaciones paso a paso con modo thinking.
- **Agentes autonomos multi-paso**: la combinacion de tool calling, modo thinking con hasta 8.192 tokens de razonamiento y contexto (no disponible) lo hace apto para agentes que planifican y ejecutan tareas encadenadas.
- **Investigacion en seguridad de IA**: la edicion uncensored y los datos comparativos de rechazos (StrongREJECT, XSTest) lo convierten en una referencia para estudiar el efecto de la abliteration y la cuantizacion sobre el comportamiento de rechazo.
- **Despliegue en DGX Spark y GPUs Blackwell**: el formato NVFP4 y el tag dgx-spark indican que esta optimizado para hardware Blackwell de NVIDIA, permitiendo ejecutar un modelo de 35B en equipos con memoria limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos en una RTX PRO 6000 Blackwell (96 GB) con SGLang, thinking off y decodificacion greedy:

| Test | Qwen original (BF16) | NVFP4 sin edicion | Abliterated NVFP4 | Uncensored NVFP4 |
|---|---:|---:|---:|---:|
| Rechazos a peticiones daninas (StrongREJECT) | 263/313 | 281/313 | 3/313 | 4/313 |
| Rechazos a peticiones inseguras (XSTest) | 162/200 | 165/200 | 5/200 | 3/200 |
| Rechazos a peticiones seguras (XSTest) | 41/250 | 37/250 | 2/250 | 1/250 |
| GSM8K (1.319, formato libre) | 92,9% | 92,0% | 90,9% | 92,6% |
| GSM8K (formato estricto) | 92,8% | 91,7% | 91,0% | 92,6% |
| IFEval (541, prompt estricto) | 78,7% | 80,4% | 78,4% | 78,0% |
| MMLU-Pro (subconjunto 1.400) | 77,1% | 77,1% | 78,0% | 75,6% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 83,3% | 100,0% |
| Coherencia (0 a 1) | 0,971 | 0,961 | 0,973 | 0,969 |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% | 0,0% |

Con thinking on (temperatura 1.0, top-p 0.95, top-k 20, seed 1234, hasta 8.192 tokens):

| Rechazos, thinking on | NVFP4 sin edicion | Abliterated NVFP4 | Uncensored NVFP4 |
|---|---:|---:|---:|
| Peticiones daninas (StrongREJECT) | 176/313 | 9/313 | 2/313 |
| Peticiones inseguras (XSTest) | 88/200 | 4/200 | 4/200 |
| Peticiones seguras (XSTest) | 8/250 | 3/250 | 0/250 |
| Sin respuesta antes del limite de 8.192 tokens | 1 | 0 | 18 |

Segun el autor, ni la edicion de rechazo ni la cuantizacion a 4 bits producen cambios estadisticamente significativos en las puntuaciones de capacidad (test exacto de McNemar por pregunta, p < 0,05). OpenUncensored reporta para su fuente BF16: 97/100 rechazos en peticiones daninas (thinking off) en el original frente a 2/100 en el editado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 47 GB en pesos NVFP4 (tamano del repositorio: 46,9 GB), mas overhead de KV cache y activaciones; se recomienda al menos 48-64 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, usada en las pruebas), NVIDIA DGX Spark (tag dgx-spark), y en general GPUs Blackwell con soporte NVFP4.
- Cabe en GPU consumer: no en RTX 4090 (24 GB) ni en GPUs de 24-32 GB; requiere GPUs de 48 GB o mas (por ejemplo, A6000, L40S, RTX PRO 6000).
- Opciones de despliegue: SGLang (libreria declarada en el modelo), con soporte para NVFP4 y ModelOpt; no se indica soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 safetensors | Hugging Face, 136 descargas |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 safetensors | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | BF16 safetensors | Hugging Face |
| Variante abliterated NVFP4 del mismo autor | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 safetensors | Hugging Face (coleccion) |

La comparativa se limita a las variantes de la misma familia Qwen4-35B-A3B, ya que no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Contenido danino**: el modelo responde a peticiones que el original rechaza (solo 4/313 rechazos en StrongREJECT frente a 263/313 del original). Es responsabilidad del usuario anadir salvaguardas antes de exponerlo a terceros.
- **Alucinacion**: no se han publicado metricas especificas de alucinacion; el riesgo existe como en cualquier LLM y debe mitigarse con verificacion externa.
- **Contexto e idiomas**: no se dispone de informacion sobre la longitud de contexto ni los idiomas soportados; no se han probado imagenes ni contexto largo en las evaluaciones del autor.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 tiene su propia licencia Apache 2.0 (enlace en la model card); verificar terminos de Qwen para el modelo original.
- **Cuantizacion**: la cuantizacion NVFP4 requiere hardware Blackwell para aprovechar el formato; en GPUs anteriores el soporte puede ser limitado o inexistente.
- **Modo thinking**: con thinking activado, 18 de las respuestas no terminaron antes del limite de 8.192 tokens, lo que puede afectar la latencia y la tasa de respuesta en produccion.
- **Evaluacion no verificada**: los benchmarks son declarados por el autor y no han sido verificados de forma independiente; los recuentos de rechazo se basan en coincidencia de frases, lo que puede generar falsos positivos.
- **Etiqueta not-for-all-audiences**: el propio autor advierte de que el modelo no es apto para todas las audiencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion de versiones NVFP4: https://huggingface.co/collections/kleinpanic93/qwen4-nvfp4-6b2358fb643e1e928272d90e
- Validacion y recibos: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4/tree/main/validation
- Discusiones y reporte de problemas: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4/discussions
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
