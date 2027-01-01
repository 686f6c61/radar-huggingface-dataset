# goodmai/Qwen3-0.6B-Q4_K_M-GGUF

## Resumen

goodmai/Qwen3-0.6B-Q4_K_M-GGUF es una cuantizacion en formato GGUF con esquema Q4_K_M del modelo Qwen3-0.6B, concretamente derivada del checkpoint Qwen/Qwen3-0.6B-FP8 publicado por Alibaba Qwen. El modelo original pertenece a la familia Qwen3, una serie de modelos de lenguaje de tipo transformer denso orientada a generacion de texto y conversacion, con 751.632.384 parametros de pesos completos segun los metadatos del Hub. Esta exportacion GGUF esta pensada para ejecucion local en CPU y GPU con llama.cpp y con el runtime basalt, y tambien se referencia MLX como destino de despliegue en Apple Silicon.

La relevancia practica de esta ficha es que ofrece un modelo de menos de mil millones de parametros listo para inferencia local con cuantizacion de 4 bits, con un archivo de 990.954.464 bytes generado en 5,54 segundos. El autor ha verificado la disposicion de 311 tensores (112 Q4_K, 56 Q6_K, 30 F16 y 113 F32) y ha medido en un Apple M4 Pro de 24 GB 123,16 tokens por segundo en decodificacion y 764,17 tokens por segundo en prefill, con un pico de GPU de 1,24 GB.

Al tratarse de una cuantizacion derivada, el comportamiento funcional depende del modelo base Qwen/Qwen3-0.6B-FP8, que activa la etiqueta conversational y la libreria gguf. La model card de esta exportacion no documenta la ventana de contexto, los idiomas soportados ni datos de entrenamiento, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (heredada del modelo base Qwen/Qwen3-0.6B-FP8); disposicion de tensores GGUF verificada con 311/311 spans alineados: 112 Q4_K, 56 Q6_K, 30 F16 y 113 F32 |
| Parametros totales | 751.632.384 (metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M: 112 tensores Q4_K, 56 Q6_K, 30 F16 y 113 F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con archivo de 990.954.464 bytes (SHA-256 ca827bba208648d93c0c29bc1346dd61254b1b8b275012f4c1f15762d5499841) |

## Arquitectura y entrenamiento

La exportacion reproduce la arquitectura del modelo base Qwen/Qwen3-0.6B-FP8, un modelo transformer denso de la familia Qwen3 con 751.632.384 parametros. La cuantizacion se ha realizado con la herramienta basalt (commit 692556b8124c) mediante un exportador GGUF escrito en Swift, que genera un archivo de 990.954.464 bytes en 5,54 segundos. La mezcla Q4_K_M combina 112 tensores Q4_K y 56 tensores Q6_K con 30 tensores F16 y 113 tensores F32, lo que permite mantener en alta precision los tensores mas sensibles y comprimir el resto a 4 bits. El autor indica que la disposicion de tensores esta verificada en los 311 spans del archivo.

La model card de esta exportacion no aporta informacion sobre datos de entrenamiento, volumen de tokens, composicion del dataset ni fases de RLHF o DPO del modelo original. Tampoco describe innovaciones tecnicas propias del modelo base, como decodificacion especulativa o atencion lineal; dichos datos corresponderian a la ficha del modelo Qwen3-0.6B original y no estan disponibles en la informacion facilitada.Goodmai's GGUF card solo documenta la compatibilidad de ejecucion en dos runtimes.

## Capacidades

- Generacion de texto en modo autoregresivo, con la etiqueta text-generation del repo.
- Soporte de conversacion segun la etiqueta conversational del modelo base.
- Inferencia compatible con runtime basalt (servidor REST con `basalt serve --rest --model`) y con llama.cpp (`llama-completion`).
- Ejecucion en Apple Silicon con kernels Metal nativos: la prueba proporcionada registra 8.064 aciertos de kernel Metal GGUF y 0 fallbacks.
- Prefill y decodificacion medidos en Apple M4 Pro: 764,17 tok/s en prefill y 123,16 tok/s en decodificacion.
- Compatibilidad con modelos MLX como destino del ecosistema Apple.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede ejecutarse con llama.cpp o basalt en un portatil con Apple Silicon sin depender de un servidor externo, gracias a su tamano sub-gigabyte en disco y a su memoria de GPU de 1,24 GB en la prueba realizada.
- Generacion de texto en el borde para aplicaciones embebidas: su huella de 990.954.464 bytes y sus 751,6 millones de parametros permiten integrarlo en herramientas de escritorio o scripts de linea de comandos que autocompletan plantillas.
- Validacion de despliegue GGUF en pipelines: el autor ha verificado la disposicion de tensores y la compatibilidad entre basalt y llama.cpp, por lo que sirve como referencia para pruebas de humo de nuevos runtimes o kernels Metal.
- Ejecucion en entornos sin GPU dedicada: el formato GGUF Q4_K_M permite inferencia en CPU con llama.cpp, lo que resulta adecuado para entornos de desarrollo y pruebas de integracion.
- Generacion de texto a alta tasa en Apple Silicon: con 764,17 tok/s en prefill y 123,16 tok/s en decodificacion en un M4 Pro de 24 GB, es util para tareas de reescritura o resumen de textos cortos en local.
- Experiencias educativas y demostraciones: un modelo de menos de 1 GB con licencia Apache 2.0 y salida coherente (la prueba reporta "The capital of France is Paris.") facilita ejemplos reproducibles en talleres y laboratorios.
- Comparativa de cuantizaciones: sirve como punto de referencia Q4_K_M frente a otras cuantizaciones del mismo modelo base para estudiar el impacto de la cuantizacion en perplejidad y latencia.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Los unicos datos cuantitativos disponibles son las medidas de humo del autor en un Apple M4 Pro de 24 GB:

| Runtime | Metrica | Resultado |
|---|---|---|
| basalt serve --rest --model (GGUF) | Prueba de modelo | ModelProbe PASS |
| basalt serve --rest --model (GGUF) | Perplejidad | 3,48 |
| basalt serve --rest --model (GGUF) | Entropia | 1,07 nats |
| basalt serve --rest --model (GGUF) | Tasa de decodificacion | 123,16 tok/s |
| basalt serve --rest --model (GGUF) | Tasa de prefill | 764,17 tok/s |
| basalt serve --rest --model (GGUF) | Pico de memoria GPU | 1,24 GB |
| basalt serve --rest --model (GGUF) | Kernels Metal GGUF | 8.064 aciertos / 0 fallbacks |
| basalt serve --rest --model (GGUF) | Salida exacta | "The capital of France is Paris." |
| llama-completion --no-conversation --simple-io --temp 0 | Codigo de salida | RC=0 |
| llama-completion --no-conversation --simple-io --temp 0 | Salida | "Paris, and the capital of Italy is Rome..." (prueba de compatibilidad) |

El autor advierte de que llama.cpp registra 7 anulaciones de tokens de control (128247, 151659..151664) durante la prueba de compatibilidad, que califica como smoke test unicamente.

## Requisitos de hardware

- Inferencia en Apple Silicon: la prueba del autor se realizo en un Apple M4 Pro de 24 GB con un pico de memoria GPU de 1,24 GB.
- VRAM estimada para GPU NVIDIA: no se proporcionan medidas; como referencia, el archivo GGUF ocupa 990.954.464 bytes y los pesos efectivos tras la cuantizacion Q4_K_M son inferiores a 1 GB, por lo que deberia caber en GPU consumer de 4 GB o superiores, aunque no hay mediciones que lo confirmen.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: presumiblemente compatible con RTX 3060, RTX 4060 y similares por el tamano del archivo, sin datos medidos que lo verifiquen.
- Opciones de despliegue: basalt (`basalt serve --rest --model <file.gguf>`), llama.cpp (`llama-completion --no-conversation --simple-io --temp 0`) y MLX segun el autor.
- Latencia y throughput: 123,16 tok/s de decodificacion y 764,17 tok/s de prefill en Apple M4 Pro 24 GB con basalt; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3-0.6B-Q4_K_M-GGUF | 751.632.384 | No disponible | Q4_K_M (GGUF) | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen/Qwen3-0.6B-FP8 (modelo base) | 751.632.384 | No disponible | FP8 | No disponible en la informacion | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comprobar el rendimiento relativo frente a otras cuantizaciones del mismo modelo base ni frente a otros modelos de similar tamano. La fuente de la comparativa es la metainformacion del modelo base y la ficha de esta exportacion.

## Limitaciones y advertencias

- Al ser una cuantizacion Q4_K_M, el modelo puede perder precision frente al modelo base FP8 en tareas sensibles a la cuantizacion, aunque no hay datos comparativos publicados.
- Riesgo de alucinacion inherente a un modelo de aproximadamente 751 millones de parametros; no se documenta en la model card de la exportacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada; tradas la ficha del modelo base para confirmarlo.
- La prueba de compatibilidad con llama.cpp registra 7 anulaciones de tokens de control (128247, 151659..151664) y el autor la califica como meramente smoke test, por lo que conviene validar el modelo antes de uso en produccion.
- Licencia Apache 2.0 en la ficha de esta exportacion; confirmar las condiciones de uso comercial del modelo base Qwen/Qwen3-0.6B-FP8.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no debe asumirse su soporte.
- El modelo esta etiquetado con `base_model: Qwen/Qwen3-0.6B-FP8`; la existencia de esta exportacion no garantiza que haya sido revisada tecnicamente por el equipo de Alibaba Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3-0.6B-Q4_K_M-GGUF
- Repositorio basalt: https://github.com/goodmai/basalt
- Modelo base de referencia: Qwen/Qwen3-0.6B-FP8 (no se ha incluido enlace directo en la informacion proporcionada)
