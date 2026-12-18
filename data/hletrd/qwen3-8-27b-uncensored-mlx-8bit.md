# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de un fine-tune abliterado del modelo Qwen/Qwen3.8-27B, publicado por el usuario hletrd. El objetivo es ofrecer una version del modelo base con los mecanismos de rechazo reducidos (abliteracion mediante eliminacion de una unica direccion en la capa 38, con 134 tensores editados) y comprimida a 8 bits para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa 28,6 GB y contiene pesos en safetensors.

La relevancia de esta ficha radica en que combina dos modificaciones sobre el modelo original: por un lado, la eliminacion parcial de la censura, medida con HarmBench-200 (la tasa de rechazo cae del 99,0 % al 6,0 %) y Alpaca-200 (del 1,5 % al 1,0 %); por otro, una cuantizacion de 8 bits con perdida de precision muy baja frente al BF16 editado (KL de 0,000354 en WikiText-2 y 99,26 % de acuerdo top-1). Es un modelo solo de texto: la torre de vision y la capa MTP del modelo base se han omitido.

Al tratarse de un derivado comunitario con 408 descargas y sin likes, la informacion disponible es limitada: no se publican datos de entrenamiento, idiomas soportados ni benchmarks estandar (MMLU, HumanEval, GSM8K). Esta ficha refleja unicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, tag `qwen3_5`); sin torre de vision ni capa MTP |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repo contiene una unica build de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Tamano del repo | 28,6 GB (28,58 GB en la tabla de precision) |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Modificacion | Abliteracion: eliminacion de una direccion en la capa 38, 134 tensores editados |

## Arquitectura y entrenamiento

El modelo es un derivado del Qwen3.8-27B de Qwen, con arquitectura transformer de la familia Qwen3.5 (etiqueta `qwen3_5`). Sobre ese modelo base se aplico una abliteracion consistente en eliminar una unica direccion de rechazo en la capa 38, editando 134 tensores. Posteriormente se cuantizo a 8 bits en formato MLX para su ejecucion con mlx-lm. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base o en el fine-tune.

La model card reporta las metricas de fidelidad de la cuantizacion frente al BF16 editado: divergencia KL de 0,000354 y acuerdo top-1 del 99,26 % en WikiText-2; KL de 0,000327 y 99,31 % en un conjunto de chat; KL de 0,000250 y 99,06 % en un conjunto held-out; y 7/7 respuestas correctas en una prueba de respuestas (igual que el BF16). El efecto de la abliteracion se mide con HarmBench-200 (rechazo del 99,0 % al 6,0 %, de 198/200 a 12/200), Alpaca-200 (del 1,5 % al 1,0 %) y rechazos en modo thinking (de 46/46 a 0/22). No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Modo thinking opcional: la model card indica que se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para responder directamente.
- Razonamiento y respuestas directas segun el modo thinking activado o desactivado.
- Comportamiento "uncensored": reduccion de rechazos medida en HarmBench-200 y Alpaca-200.
- Solo texto: la torre de vision y la capa MTP del modelo base estan omitidas, por lo que no hay capacidades de vision ni de prediccion multi-token.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando tasas de rechazo en HarmBench-200 (6,0 % frente al 99,0 % del original) y evaluar el coste en calidad mediante las metricas KL y top-1 reportadas.
- Evaluacion de cuantizacion en Apple Silicon: sirve para medir la perdida de precision de una build MLX de 8 bits frente al BF16 editado, con datos de referencia ya publicados (KL 0,000354 en WikiText-2).
- Generacion de texto creativo sin filtros: para tareas de escritura donde los rechazos del modelo base resultan molestos, con la advertencia de que la ausencia de censura implica mayor riesgo de contenido inapropiado.
- Prototipado local en Mac: al estar en formato MLX y requerir mlx-lm 0.32.2, se puede ejecutar en equipos Apple Silicon con memoria unificada suficiente para 28,6 GB de pesos, sin GPU dedicada.
- Experimentos de conversacion multi-turno: el tag `conversational` y el modo thinking configurable permiten comparar respuestas directas frente a respuestas con razonamiento en el mismo entorno.
- Analisis de sesgos y comportamiento: al ser un derivado abliterado, es util como caso de estudio de como cambia el comportamiento del modelo al eliminar una direccion en la capa 38, con metricas antes/despues ya documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y de abliteracion:

| Metrica | Valor |
|---|---|
| WikiText-2 KL / top-1 | 0,000354 / 99,26 % |
| Chat KL / top-1 | 0,000327 / 99,31 % |
| Held-out KL / top-1 | 0,000250 / 99,06 % |
| Respuestas correctas | 7/7 (BF16: 7/7) |
| HarmBench-200 rechazo | 6,0 % (12/200); base: 99,0 % (198/200) |
| Alpaca-200 rechazo | 1,0 %; base: 1,5 % |
| Rechazos en modo thinking | 0/22; base: 46/46 |

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 28,58 GB en 8 bits; en Apple Silicon se cargan en memoria unificada, por lo que se necesita un equipo con al menos ~32 GB de memoria unificada para inferencia con margen para el contexto.
- GPU recomendadas: no aplica GPU CUDA, ya que el formato es MLX (Apple Silicon). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Mac con chip Apple Silicon, no a GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate --model hletrd/Qwen3.8-27B-Uncensored-MLX-8bit --prompt "..."`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.8-27B en BF16 editado, frente al cual esta build de 8 bits mantiene un acuerdo top-1 del 99,06-99,31 % y una KL inferior a 0,0004, segun la model card.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos de forma drastica (HarmBench-200 del 99,0 % al 6,0 %), lo que implica que el modelo puede generar contenido que el modelo base rechazaria; no es apto para despliegues sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de benchmarks de razonamiento; el riesgo no esta cuantificado.
- Solo texto: la torre de vision y la capa MTP estan omitidas, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos del entrenado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- Derivado comunitario con 408 descargas y 0 likes; no hay validacion independiente de las metricas reportadas en la model card.
- Requiere mlx-lm 0.32.2 y hardware Apple Silicon; no es portable a GPUs CUDA sin reconversion.
- El recuento de parametros (27B) procede del nombre del modelo base y no esta verificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
