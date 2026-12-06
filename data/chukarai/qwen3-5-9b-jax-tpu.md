# ChukarAI/Qwen3.5-9B-JAX-TPU

## Resumen

Qwen3.5-9B-JAX-TPU es un port de inferencia en JAX/XLA del modelo Qwen/Qwen3.5-9B, desarrollado por ChukarAI y orientado especificamente a TPU v5e-8 (8 chips TPU v5 lite con 16,9 GB de HBM por chip). No se trata de un modelo nuevo con pesos propios: el repositorio contiene unicamente la model card y la implementacion vive en la release v1.1.0 de GitHub, mientras que los pesos se cargan en streaming directamente desde el checkpoint original de Qwen. El objetivo es ofrecer una via de ejecucion en TPU sin dependencia de GPU ni de PyTorch en la ruta de forward.

El modelo base es un decoder hibrido de 32 capas que combina 24 capas Gated DeltaNet con 8 capas de atencion completa (atencion completa cada cuatro capas), tamano oculto 4096, FFN 12288, vocabulario de 248.320 tokens y dimension de cabeza 256. El port carga los 427 tensores de la ruta de texto (17,91 GB en BF16) y excluye los tensores visuales y de MTP, por lo que esta version es exclusivamente de texto.

La relevancia de esta ficha es acotada pero concreta: demuestra que es posible ejecutar un modelo de 9B con arquitectura hibrida en hardware TPU de gama de entrada con paridad numerica verificada frente a la referencia, con metricas publicadas de latencia y memoria. Es util para equipos que ya trabajan en TPU o que quieren evitar GPU en su pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa (atencion completa cada 4 capas) |
| Parametros totales | 9B (aproximado, segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (limite del port verificado; contexto del modelo base no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible; el port verificado usa pesos BF16 con activaciones FP32 |
| Idiomas soportados | en, eo, fa, de, fr, zh, ja, ko, it, es, ru, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint original de Qwen cargado en streaming); el repositorio no contiene pesos |
| Capas | 32 (24 GDN + 8 full attention) |
| Tamano oculto | 4096 |
| FFN | 12288 |
| Vocabulario | 248.320 |
| Dimension de cabeza | 256 |
| lm_head | untied |
| Tensores de texto | 427 |
| Payload de texto almacenado (BF16) | 17,91 GB |
| HBM de malla tras carga (TP=8) | 18,86 GB |
| TP validado | TP=8 |
| Revision fijada | c202236235762e1c871ad0ccb60c8ee5ba337b9a |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que intercala capas Gated DeltaNet con capas de atencion completa, con una capa de atencion completa cada cuatro capas. Las Gated DeltaNet son mecanismos de estado recurrente con compuertas que reducen el coste computacional y de memoria frente a la atencion completa en secuencias largas, mientras que las capas de atencion completa preservan la capacidad de recuperacion exacta de contexto. El port mantiene esta geometria sin modificaciones: 32 capas totales, hidden 4096, FFN 12288 y head dim 256.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El port de ChukarAI no reentrena ni ajusta el modelo: se limita a cargar los tensores de la ruta de texto en streaming y ejecutar el forward en JAX/XLA sobre una malla TP=8. La innovacion tecnica del repositorio es la implementacion de inferencia en JAX/XLA con paridad numerica verificada frente a la referencia, incluyendo un CLI de comparacion de logits y un conjunto de benchmarks publicado como dataset.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con batch size 1, segun el alcance verificado del port.
- Razonamiento y generacion de texto general, heredados del modelo base Qwen3.5-9B.
- Capacidades multilingues en 12 idiomas: ingles, esperanto, persa, aleman, frances, chino, japones, coreano, italiano, espanol, ruso e hindi.
- Soporte de contexto de hasta 4096 tokens en la configuracion verificada del port.
- No incluye vision: los tensores visuales se excluyen explicitamente de la carga.
- No incluye MTP (multi-token prediction): los tensores de MTP tambien se excluyen.
- Tool calling y function calling: no verificado en la informacion disponible para este port.
- Capacidades de agente y razonamiento multi-paso: no verificadas en la informacion disponible para este port.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en TPU sin GPU: equipos con acceso a TPU v5e-8 (Kaggle gratuito o Google Cloud TPU VM) pueden ejecutar el modelo sin ninguna GPU en el pipeline, usando el CLI v1.1.0 y los pesos originales de Qwen cargados en streaming. Es adecuado porque el port esta validado especificamente en esa topologia.
- Validacion de paridad numerica en migraciones: el repositorio incluye un CLI de comparacion de logits contra una referencia publicada, util para verificar que una implementacion JAX/XLA reproduce fielmente el comportamiento del checkpoint original antes de desplegarla en produccion.
- Generacion de texto en lote pequeno con latencia conocida: con 8,72 ms/token en decodificacion caliente y 73,90 ms de prefill para 512 tokens, encaja en tareas interactivas de baja concurrencia donde la latencia por token es el factor critico.
- Procesamiento de documentos en varios idiomas: al cubrir 12 idiomas, puede emplearse para resumen o extraccion de texto en ingles, espanol, aleman, frances, chino, japones, coreano, ruso, hindi, persa, italiano y esperanto, siempre dentro del limite de 4096 tokens.
- Evaluacion comparativa de hardware: las metricas publicadas de HBM pico (8,593 GB), RSS de host (12,451 GB) y tiempos de carga (26,747 s) permiten dimensionar despliegues en TPU v5e y comparar con alternativas en GPU.
- Reproduccion de benchmarks en entornos de investigacion: el dataset de benchmarks incluye informes de validacion, logits de referencia y sumas SHA256, lo que facilita reproducir y auditar los resultados en un entorno controlado.
- Prototipado de pipelines JAX: sirve como referencia de implementacion para portar otros modelos hibridos a JAX/XLA, dado que el codigo esta publicado y el patron de carga en streaming es reutilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son metricas de rendimiento del port en TPU v5e-8:

| Metrica | Valor |
|---|---|
| Tiempo de carga | ~26,747 s |
| RSS de host pico | ~12,451 GB |
| HBM pico | ~8,593 GB |
| Prefill BF16 (512 tokens) | 73,90 ms |
| Prefill BF16 (1024 tokens) | 143,17 ms |
| Decodificacion caliente BF16 | 8,72 ms/token |
| Topologia validada | TP=8, batch 1, greedy |

## Requisitos de hardware

- VRAM/HBM estimada: el port verificado requiere TPU v5e-8 (8 chips con 16,9 GB de HBM cada uno); el HBM pico medido es de 8,593 GB y el HBM de malla tras carga es de 18,86 GB en total con TP=8.
- Memoria de host: RSS pico de aproximadamente 12,451 GB durante la carga.
- GPU: no se requiere GPU en ninguna parte del pipeline verificado; no hay datos de rendimiento en GPU para este port.
- TPU compatibles: cualquier TPU v5e-8 funciona; la ruta verificada es Kaggle (gratuito). En Google Colab, la TPU gratuita es v2-8 con 8 GB de HBM por nucleo, y el pico de 8,59 GB del modelo queda justo por encima del limite, por lo que puede no caber; no se ha verificado ninguna ejecucion en Colab.
- Opciones de despliegue: CLI v1.1.0 desde la release de GitHub, con JAX/jaxlib/libtpu del entorno y el lector safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI para este port.
- Latencia y throughput: prefill de 73,90 ms para 512 tokens y 143,17 ms para 1024 tokens; decodificacion de 8,72 ms/token en caliente con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-JAX-TPU (este) | 9B | 4096 (verificado) | TPU v5e-8, JAX/XLA | Apache 2.0 | Solo model card; codigo en GitHub, pesos en Qwen |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | GPU/CPU con PyTorch | Apache 2.0 | Pesos completos en Hugging Face |
| ChukarAI/Qwen3.8-27B-JAX-TPU | 27B | no disponible | TPU v5e-8, JAX/XLA | no disponible | Model card y codigo en GitHub |

La comparativa con modelos de otros desarrolladores no esta disponible en la informacion proporcionada. Frente al modelo base, este port anade la ruta de ejecucion en TPU y la validacion de paridad, pero restringe el alcance a texto, batch 1, decodificacion greedy y contexto de 4096 tokens.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card. Los pesos se cargan en streaming desde Qwen/Qwen3.5-9B en la revision fijada, por lo que se depende de la disponibilidad y estabilidad de ese checkpoint.
- Alcance verificado muy restringido: batch size 1, decodificacion greedy unicamente, sin sampling, sin batch mayor que 1, solo texto y contexto de hasta 4096 tokens.
- Version exclusivamente de texto: los tensores visuales y de MTP se excluyen de la carga, por lo que no hay capacidades de vision ni de prediccion multi-token.
- No se han publicado benchmarks de calidad del modelo (razonamiento, codigo, matematicas) en la informacion disponible, lo que impide evaluar su rendimiento frente a alternativas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje generativos; no hay datos especificos publicados para este port.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base puede arrastrar sesgos de sus datos de entrenamiento, no descritos aqui.
- Limitacion de contexto: el port esta validado hasta 4096 tokens, aunque el modelo base podria soportar mas; no se especifica la ventana nativa del modelo base.
- Ejecucion en Colab no verificada: el pico de HBM de 8,59 GB supera los 8 GB por nucleo de la TPU v2-8 gratuita, por lo que puede no caber.
- Requiere un stack JAX/jaxlib/libtpu emparejado con la imagen del entorno; reinstalar o actualizar esas librerias puede romper la ejecucion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint original de Qwen, ya que este port no anade restricciones propias documentadas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ChukarAI/Qwen3.5-9B-JAX-TPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Release v1.1.0 en GitHub: https://github.com/ChukarAI/qwen3.8-27b-jax-tpu/releases/tag/v1.1.0
- Dataset de benchmarks: https://huggingface.co/datasets/ChukarAI/qwen-hybrid-jax-tpu-benchmarks
- Model card del 27B (patron de generacion libre): https://huggingface.co/ChukarAI/Qwen3.8-27B-JAX-TPU
