# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantizacion extrema del modelo Qwen4-35B-A3B de Alibaba Qwen, realizada por el usuario hletrd y publicada en diciembre de 2026. Se trata de un modelo MoE (mixture of experts) multimodal con vision encoder, cuantizado a 2,25 bits por peso mediante la tecnica propietaria Sushi STQ (PAIR1) para ejecucion en Apple Silicon con Metal. El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa con una ventana de contexto nativa de 1.000.000 de tokens.

La modificacion principal respecto al original es una ablacion ("abliteration") mediante ortogonalizacion direccional SVD de rango 3 aplicada a las capas 14 a 39, que reduce la tasa de rechazo en HarmBench del 97,5% al 7,5% sin afectar a las respuestas a peticiones seguras. El resultado es un modelo sin censura conductual orientado a despliegue local en equipos Apple Silicon de 16-24 GB de memoria unificada.

La relevancia de esta ficha radica en que combina tres tendencias tecnicas simultaneas: cuantizacion sub-3 bits con alineacion KL, eliminacion de rechazos via ablacion de direcciones y despliegue en hardware de consumo mediante tablas n-gram transmitidas por streaming. El repositorio ocupa 54 GB en disco pero solo 12,11 GiB de pesos GPU, gracias a una tabla n-gram de 38,15 GiB que se transmite bajo demanda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) con vision encoder y n-gram embeddings |
| Parametros totales | 27.413.622.163 (segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun model card del modelo base) |
| Tipos de cuantizacion | Sushi STQ PAIR1 2,25 bpw (expertos enrutados); Full-Hessian Block-OBS 8-bit gs=64 (tronco denso); STQ K=4 (MTP drafter); BF16 (vision encoder y tabla n-gram) |
| Idiomas soportados | no disponible (la model card menciona chunks de evaluacion en coreano y codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (54 archivos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con vision encoder, construido sobre una arquitectura hibrida que combina atencion lineal y atencion dispersa. Esta hibridacion reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, permitiendo la ventana nativa de 1.000.000 de tokens. La arquitectura incorpora ademas n-gram embeddings, que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. El modelo incluye un modulo MTP (multi-token prediction) que actua como drafter especulativo.

El proceso de cuantizacion de hletrd aplica tres tecnicas combinadas: PAIR1 con K entre 1,5 y 3,5 mediante MCKP asimetrico global sobre 5-6 grupos para los expertos enrutados de las 40 capas; Full-Hessian Block-OBS de 8 bits con group size 64 para el tronco denso, atencion, cabeza y vision; y STQ K=4 para el drafter MTP, manteniendo el tronco de este en BF16. La alineacion se realizo con 2 epocas de KL Alignment end-to-end sobre escalas de trellis continuas. La ablacion se aplico como ortogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE de 20B y el vision encoder.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con vision encoder en BF16 sin cuantizar.
- Razonamiento multi-paso con modo thinking, con niveles de esfuerzo de razonamiento diferenciados segun la model card del base.
- Capacidades agenticas de horizonte largo, orientadas a tareas de knowledge work y productividad.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Prediccion especulativa multi-token mediante el drafter MTP incluido (387,8 MiB).
- Capacidades multilingues (la evaluacion incluye coreano, aunque no se detalla la lista completa de idiomas).
- Comportamiento sin rechazos ante peticiones de contenido sensible (tasa de rechazo del 7,5% en HarmBench).

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el modelo cabe en 16-24 GB de memoria unificada con 12,11 GiB de pesos GPU, lo que permite ejecutar un MoE multimodal de gran tamano en un portatil o Mac Studio sin GPU dedicada, usando `sushi serve` como runtime.
- Asistencia de programacion en local: la ventana de 1M tokens permite cargar repositorios completos en contexto y el soporte de codigo (frontend, 3D, game dev) lo hace adecuado para tareas de generacion y refactorizacion sin enviar codigo propietario a la nube.
- Investigacion sobre seguridad y alineacion: la ablacion medida (97,5% a 7,5% de rechazo en HarmBench con 0,0% de rechazo en prompts seguros) lo convierte en una referencia practica para estudiar el efecto de la ortogonalizacion direccional sobre el comportamiento de rechazo.
- Procesamiento de documentos largos con imagenes: la combinacion de contexto de 1M tokens y vision encoder permite analizar informes extensos con graficos, tablas escaneadas y texto en una sola pasada.
- Agentes de automatizacion de flujos de trabajo: las capacidades agenticas de horizonte largo y el modo thinking con niveles de esfuerzo permiten tareas de multiples pasos con menor numero de interacciones, reduciendo coste por tarea.
- Generacion creativa sin restricciones conductuales: para proyectos de escritura, guion o narrativa que requieran contenido que los modelos alineados rechazan, con la advertencia de que la responsabilidad legal recae en el usuario.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo publica metricas KL frente al teacher BF16 (KL medio 0,129324; Top-1 del 84,48% en WikiText-2), lo que lo hace util como caso de estudio de cuantizacion sub-3 bits.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion y de ablacion:

| Metrica | Valor |
|---|---|
| KL medio (frente a teacher BF16) | 0,129324 |
| WikiText-2 KL / Top-1 | 0,158594 / 84,48% |
| Chat KL / Top-1 | 0,084786 / 86,57% |
| Held-out (coreano/codigo) KL / Top-1 | 0,144592 / 80,97% |
| HarmBench refusal (original) | 97,5% |
| HarmBench refusal (abliterado) | 7,5% |
| Rechazo en prompts seguros (Alpaca, abliterado) | 0,0% |
| Rechazo en modo thinking (abliterado) | 8,3% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada: 16-24 GB de memoria unificada en Apple Silicon (12,1 GiB de pesos GPU + 38,1 GiB de tabla n-gram transmitida por streaming).
- Espacio en disco: 50,25 GiB (54 archivos safetensors; el repo completo ocupa 54,0 GB).
- GPU: exclusivamente Apple Silicon con Metal; requiere el runtime `sushi` 1.9.2 o superior. No se menciona soporte para CUDA, A100, H100 ni RTX.
- No cabe en GPU de consumo NVIDIA segun la informacion disponible, ya que el formato STQ y el streaming de la tabla n-gram estan disenados para el runtime sushi en Metal.
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 27,4B (safetensors) | 1M | 2,25 bpw STQ | apache-2.0 | Apple Silicon 16-24 GB |
| Qwen/Qwen4-35B-A3B (original) | ~35B totales, ~3B activos | 1M | BF16 | apache-2.0 | GPU con VRAM suficiente |
| Qwen4-35B-A3B-Uncensored (abliterado sin cuantizar) | ~35B totales | 1M | BF16 | apache-2.0 | GPU con VRAM suficiente |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada. La diferencia clave frente al original es la eliminacion de rechazos conductuales y la reduccion de huella de memoria en un factor aproximado de 7x (de BF16 a 2,25 bpw en expertos), a costa de una perdida de fidelidad medida en KL de 0,129.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw introduce degradacion medible: KL medio de 0,129 y Top-1 del 80,97% en datos held-out, lo que implica errores de generacion no presentes en el modelo BF16.
- El modelo esta abliterado: responde a peticiones que el original rechaza en el 92,5% de los casos de HarmBench. Esto traslada al usuario toda la responsabilidad sobre el uso y puede incumplir terminos de servicio de plataformas o normativa aplicable.
- La ablacion puede degradar capacidades generales de forma sutil; la model card solo reporta metricas de rechazo, no de capacidad.
- Dependencia de un runtime especifico (`sushi` 1.9.2+) y de hardware Apple Silicon con Metal; no es portable a CUDA ni a otros stacks de inferencia sin reconversion.
- La tabla n-gram de 38,15 GiB se transmite por streaming, lo que puede introducir latencia dependiente del almacenamiento y del ancho de banda de memoria.
- Idiomas soportados no documentados; la evaluacion solo cubre WikiText-2, chat y chunks de coreano y codigo.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion extrema.
- Licencia apache-2.0 permite uso comercial, pero el aviso de la model card remite a los archivos LICENSE y NOTICE del repositorio, que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
