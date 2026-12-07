# eyes-ml/Ripple-65B-Preview

## Resumen

Ripple-65B Preview es un modelo Transformer denso de 65.000 millones de parametros desarrollado por Ricursive Intelligence (publicado bajo el identificador eyes-ml en Hugging Face). Se trata de un modelo preentrenado desde cero sobre 12 billones de tokens de texto y codigo, predominantemente en ingles, con una longitud de contexto que alcanza hasta 1.048.576 tokens (1M). El checkpoint disponible en este repositorio es la version instruction-tuned en BF16; el autor tambien publica una variante base y una cuantizacion NVFP4 en repositorios separados.

La relevancia del modelo radica en su enfoque de eficiencia: frente a la tendencia mayoritaria hacia arquitecturas Mixture-of-Experts (MoE), Ricursive opta por un Transformer denso modernizado con una relacion de aspecto "thin-and-deep" (d_model de 5120 y 80 capas), lo que permite entrenar y servir el modelo con infraestructura sencilla y sin kernels personalizados, manteniendo un MFU del 40% durante el preentrenamiento y postentrenamiento. El modelo esta disenado para tareas de razonamiento y codigo agentico, y su tamano permite desplegarlo en hardware de consumo como una NVIDIA DGX Spark.

El modelo se presenta como "Preview", con un postentrenamiento relativamente ligero centrado en codigo agentico. Declara superar en TerminalBench 2.1 (80,52) a modelos abiertos estadounidenses de mayor tamano como Reflection Beam 501B (80,1), Meta Muse Spark Open 816B (76,4), Thinking Machines Inkling 975B (63,8) y NVIDIA Nemotron 3 Ultra 550B (56,4). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (estilo Gemma 3N), thin-and-deep, atencion con ventana deslizante (SWA) y capas globales, NoPE global, gated attention, value residuals, FFN activation clipping |
| Parametros totales | 64.782.689.360 (aproximadamente 65B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); entrenamiento en fases de 8K, 64K, 128K y 2M |
| Tipos de cuantizacion | BF16 (este repo), NVFP4 (repo separado) |
| Idiomas soportados | Predominantemente ingles (corpus de preentrenamiento); no se detalla lista oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

Ripple-65B es un Transformer denso que abandona la arquitectura tipo Llama de Olmo 3 (su linea base inicial) en favor de una arquitectura inspirada en Gemma 3N para mejorar la estabilidad del entrenamiento a escala. Emplea una relacion de aspecto thin-and-deep con d_model de 5120 y 80 capas totales. Para mejorar el razonamiento, el autor sobredimensiona el numero de cabezas de atencion, incrementa la proporcion de capas con atencion de ventana deslizante (SWA) frente a capas globales y reduce la ventana SWA para compensar el coste. Ademas incorpora FFN activation clipping, gated attention, NoPE global y value residuals. El modelo se entreno y sirvio con sharding simple, sin kernels personalizados y sin cuantizacion durante el entrenamiento (BF16).

El preentrenamiento se realizo desde cero sobre 12 billones de tokens de un corpus eminentemente ingles y de codigo, con longitud de secuencia de 8K (877.500 pasos, batch de 1408 a 3072). El postentrenamiento sigue una receta estandar por etapas: midtraining (200B tokens, 64K de secuencia), long context (6,5B tokens, 2M de secuencia), SFT (183B tokens, 128K), long context SFT (13,5B tokens, 2M) y RL mixto por dominios (700 pasos, 128K, batch 2048). El checkpoint base es solo de preentrenamiento, sin midtraining ni datos QA sinteticos. El autor reporta una mejora de eficiencia computacional (CE) en codigo de 16x respecto a la escalera de Olmo 3, que llega a 55x en la ejecucion completa ("hero run").

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Codigo agentico: resolucion de tareas en terminal y entornos de desarrollo (TerminalBench, SWE-bench Pro, DeepSWE).
- Razonamiento multi-paso y ejecucion de agentes con contexto largo (hasta 1M tokens).
- Capacidad de manejar conversaciones y documentos extensos gracias a la ventana de contexto de 1M tokens.
- Entrenamiento orientado a tareas de codigo y agentes, con RL mixto por dominios.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.
- Modelo solo texto (text-only) segun la model card.

## Casos de uso

- Agentes de codigo autonomos: el modelo esta optimizado para tareas de terminal y resolucion de issues en repositorios, con puntuaciones destacadas en TerminalBench 2.1 y SWE-bench Pro, lo que lo hace adecuado para pipelines de agentes que ejecutan comandos y editan codigo.
- Revision y refactorizacion de codebases grandes: con 1M tokens de contexto puede ingerir repositorios completos o multiples ficheros y razonar sobre dependencias sin trocear el codigo.
- Asistente de desarrollo integrado en IDE: su capacidad de razonamiento multi-paso y su tamano (desplegable en una DGX Spark) permiten ejecucion local con baja latencia para autocompletado y explicacion de codigo.
- Analisis de documentacion tecnica extensa: la ventana de 1M tokens permite procesar manuales, especificaciones y logs completos en una sola pasada.
- Automatizacion de tareas de CI/CD: el modelo puede integrarse en pipelines para generar parches, interpretar fallos de tests y proponer correcciones, dado su enfoque en codigo agentico.
- Despliegue en entornos con requisitos de privacidad: al caber en hardware de consumo (DGX Spark) y ofrecerse en NVFP4, permite inferencia local sin enviar codigo a servicios externos.
- Investigacion en eficiencia de entrenamiento: la publicacion de la escalera de modelos y la receta detallada sirven como referencia para estudiar leyes de escala y eficiencia computacional en modelos densos.

## Benchmarks y rendimiento

| Benchmark | Ripple-65B Preview | Nemotron 3 Ultra 550B | Inkling 975B | Muse Spark Open 816B | Reflection Beam 501B |
|---|---|---|---|---|---|
| TerminalBench 2.1 | 80,52 | 56,4 | 63,8 | 76,4 | 80,1 |

El autor indica que los resultados se obtuvieron en BF16 a maxima precision y con el maximo esfuerzo. Para SWE-bench Pro v2.0 Hard y DeepSWE 1.1 se uso el harness Terminus 2; en otros casos, OpenCode. La model card advierte que la replicacion de benchmarks agenticos es dificil y que los resultados son un intento de comparacion justa. No se proporcionan en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 130 GB de pesos (el repositorio ocupa 129,6 GB), por lo que requiere al menos 2 GPU de 80 GB o una configuracion equivalente.
- VRAM estimada en NVFP4: aproximadamente 32-40 GB, lo que permite desplegarlo en una sola GPU de 48 GB o en hardware como NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA B200 (el autor reporta 250 tok/s en 2xB200 con batch=8 antes de cuantizacion o kernels personalizados), H100, A100 80 GB.
- Cabe en GPU de consumo en cuantizacion NVFP4 (por ejemplo, RTX 4090 de 24 GB podria no ser suficiente para el modelo completo; se requiere al menos 32 GB, como una RTX 5090 o una DGX Spark).
- Opciones de despliegue: al usar custom_code y safetensors, se requiere el codigo del repositorio; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 250 tok/s en 2xB200 con batch=8 en BF16 sin cuantizacion ni kernels personalizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TerminalBench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-65B Preview | 65B (denso) | 1M | 80,52 | Apache 2.0 | Hugging Face (BF16, NVFP4, base) |
| Reflection Beam 501B | 501B | no disponible | 80,1 | no disponible | no disponible |
| Meta Muse Spark Open 816B | 816B | no disponible | 76,4 | no disponible | no disponible |
| Thinking Machines Inkling 975B | 975B | no disponible | 63,8 | no disponible | no disponible |
| NVIDIA Nemotron 3 Ultra 550B | 550B | no disponible | 56,4 | no disponible | no disponible |

Ripple-65B destaca por ofrecer rendimiento comparable o superior a modelos abiertos de 8 a 15 veces mas parametros, con la ventaja de ser desplegable en hardware de consumo y con licencia Apache 2.0. No se dispone de datos de contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "Preview" con postentrenamiento ligero: puede presentar un comportamiento menos pulido en dominios fuera del codigo agentico.
- Entrenado predominantemente en ingles; el rendimiento en castellano y otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o funciones inexistentes.
- No se documentan sesgos especificos, pero al ser un corpus predominantemente ingles y de codigo, puede reflejar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con custom_code, lo que exige revisar el codigo asociado para su despliegue.
- No se confirma soporte en frameworks de inferencia estandar (vLLM, llama.cpp, TGI); la integracion puede requerir trabajo adicional.
- El contexto de 1M tokens implica un coste computacional elevado en atencion; el throughput real puede degradarse con secuencias muy largas.
- Los benchmarks agenticos son sensibles al harness y a la configuracion; los resultados reportados pueden no replicarse exactamente.

## Enlaces

- Hugging Face (BF16 instruct): https://huggingface.co/eyes-ml/Ripple-65B-Preview
- Hugging Face (BF16, repo del autor): https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Hugging Face (NVFP4): https://huggingface.co/ricursiveAI/Ripple-65B-Preview-NVFP4
- Hugging Face (base): https://huggingface.co/ricursiveAI/Ripple-65B-Base-Preview
- Hugging Face (DFlash2): https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Blog de lanzamiento: https://www.ricursive.com/ripple
- Licencia: https://huggingface.co/ricursiveAI/Ripple-65B-Preview/blob/main/LICENSE
