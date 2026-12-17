# BitGeek29/spell-talker-42m-moe

## Resumen

spell-talker-42m-moe es un modelo de lenguaje causal de tipo Transformer con arquitectura de mezcla dispersa de expertos (MoE), desarrollado por BitGeek29 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se presenta como un experimento de construccion desde cero en PyTorch, con un total de 42 millones de parametros (segun el identificador del repositorio) y una configuracion MoE que activa solo una fraccion de ellos por token mediante enrutamiento Top-2 sobre 4 expertos SwiGLU por capa.

El modelo esta orientado a generacion de texto en ingles y fue entrenado sobre el dataset TinyStories de Ronen Eldan, un corpus de historias cortas sinteticas disenado para estudiar el aprendizaje de lenguaje en modelos pequenos. Su relevancia radica en ser un ejemplo reproducible y de bajo coste de una arquitectura MoE con normalizacion RMSNorm y funciones de activacion SwiGLU, util para investigacion educativa y experimentacion con tecnicas de enrutamiento y balanceo de carga.

El contexto maximo es de 512 tokens y el vocabulario de 32.000 tokens. El modelo no cuenta con descargas ni likes en el momento de la consulta, lo que indica que es un proyecto reciente y de nicho, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla dispersa de expertos (MoE), SwiGLU, RMSNorm |
| Parametros totales | 42 millones (segun el identificador del repositorio; la model card describe una variante de 117,3 M) |
| Parametros activos | No disponible de forma consistente; la model card indica 67,0 M activos para la variante de 117,3 M (Top-2 sobre 4 expertos) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors no confirmado; el repositorio ocupa 0,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Transformer causal con atencion de producto escalar escalado (SDPA) causal, 8 capas, 8 cabezas de atencion con dimension de cabeza de 64 y dimension oculta de 512. La capa de alimentacion hacia adelante se sustituye por una mezcla dispersa de expertos con 4 expertos SwiGLU por capa y enrutamiento Top-2, lo que implica que cada token activa 2 de los 4 expertos. El enrutador utiliza logits en FP32 y se aplica una perdida auxiliar de balanceo de carga del tipo Switch/ST-MoE para evitar el colapso de expertos. La normalizacion se realiza con RMSNorm con epsilon 1e-6. Los embeddings estan atados a la capa de salida (weight tying).

El entrenamiento se realizo sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de historias cortas en ingles generado sinteticamente. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona metricas de perplejidad y perdida, pero no se proporcionan valores numericos. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, orientada a historias cortas y texto narrativo simple.
- Razonamiento basico y generacion de texto secuencial gracias a la arquitectura causal.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion educativa en arquitecturas MoE: el modelo permite estudiar el comportamiento de enrutamiento Top-2 y el balanceo de carga en un entorno de bajo coste computacional, reproduciendo el codigo de entrenamiento disponible en GitHub.
- Generacion de historias cortas sinteticas: dado su entrenamiento en TinyStories, es adecuado para generar narrativas simples en ingles con vocabulario controlado, util como banco de pruebas para pipelines de generacion de datos sinteticos.
- Experimentacion con tecnicas de cuantizacion y despliegue: su tamano reducido (42 M de parametros, repositorio de 0,8 GB) permite probar flujos de conversion a GGUF, cuantizacion y despliegue en CPU o GPUs consumer.
- Prototipado de sistemas de enrutamiento de expertos: sirve como base para comparar estrategias de balanceo (Switch/ST-MoE) frente a alternativas en modelos pequenos.
- Docencia y formacion en PyTorch: el codigo de entrenamiento y arquitectura accesible facilita explicar conceptos de MoE, RMSNorm y SwiGLU con un modelo ejecutable en hardware modesto.
- Evaluacion de perplejidad en corpus sinteticos: puede utilizarse como referencia para medir perplejidad y perdida en tareas de modelado de lenguaje de dominio restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de perplejidad y perdida, pero no incluye valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,8 GB) y los parametros (42 M), la inferencia en precision completa cabe holgadamente en cualquier GPU consumer, y en cuantizacion de 4 bits ocuparia menos de 100 MB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: al estar en PyTorch y no confirmarse formatos GGUF, el despliegue natural es mediante scripts de PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spell-talker-42m-moe | 42 M (segun ID) | 512 | Apache 2.0 | Hugging Face, pytorch |
| TinyStories baselines (p. ej. modelos de 33 M-70 M) | 33-70 M | 512 | Variable | Hugging Face |
| Modelos MoE pequenos de investigacion | Variable | Variable | Variable | Repositorios academicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en TinyStories, el modelo refleja el sesgo del corpus sintetico y su vocabulario limitado.
- Riesgo de alucinacion: alto en dominios fuera de historias cortas, dado el entrenamiento restringido.
- Limitaciones de contexto o idioma: contexto maximo de 512 tokens y soporte unicamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion.
- Caveats para produccion: no hay benchmarks publicados, no se documentan formatos de despliegue estandar (GGUF, vLLM) y la discrepancia entre el identificador (42 M) y la model card (117,3 M) sugiere que la documentacion puede no corresponder exactamente al artefacto publicado; se recomienda verificar los pesos antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/BitGeek29/spell-talker-42m-moe
- Codigo de entrenamiento y arquitectura: https://github.com/BitGeek29/spell-talker/tree/main/spell-talker-117m-a67m-moe-model
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
