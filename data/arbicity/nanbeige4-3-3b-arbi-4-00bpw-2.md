# arbicity/Nanbeige4.3-3B-arbi-4.00bpw

## Resumen

Nanbeige4.3-3B-arbi-4.00bpw es una cuantizacion de 4 bits (concretamente 4,0035 bits por peso efectivos) del modelo base Nanbeige4.3-3B, publicada por el usuario arbicity. Se trata de un checkpoint cuantizado con el formato propietario arbi v1 en su variante trellis_2d_l16_r8, que combina rotacion de Walsh-Hadamard por bloques de 128, puntuacion de sensibilidad mediante Hessianos de segundo orden y busqueda de Viterbi exacta con codebook de 20 bits (w20lloyd-tb). El resultado ocupa aproximadamente 2,7 GiB en disco, lo que permite ejecutar el modelo en GPU NVIDIA consumer de 8 GB o mas.

El modelo base, Nanbeige4.3-3B, cuenta con 2.340.827.143 parametros (unos 2,34 mil millones) y esta orientado a generacion de texto y conversacion de contexto largo. La relevancia actual de esta ficha radica en que demuestra una alternativa a las cuantizaciones escalares por bloques (GGUF, EXL3) mediante asignacion de tasas de bits guiada por capas: 89 capas lineales reciben 4,5 bpw, 33 reciben 4,0 bpw, 32 reciben 3,5 bpw y una sola recibe 3,0 bpw, sobre un total de 155 lineales agrupadas en 89 grupos de sensibilidad.

La licencia es Apache 2.0 y el repositorio esta empaquetado para la libreria arbi-serve, que expone endpoints compatibles con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Nanbeige4.3-3B (detalles de atencion y MLP no disponibles); cuantizacion trellis 2D L=16 con rotacion Walsh-Hadamard de bloque 128 |
| Parametros totales | 2.340.827.143 (2,34 mil millones) |
| Parametros activos | No procede (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card (etiqueta long-context presente; la ventana se dimensiona automaticamente segun VRAM en arbi-serve) |
| Tipos de cuantizacion | arbi v1 (trellis_2d_l16_r8), codebook w20lloyd-tb, 4,0035 bpw efectivos; asignacion por capas: 4,5 bpw (89 lineales), 4,0 bpw (33), 3,5 bpw (32), 3,0 bpw (1); compresion KV calibrada (tkv) en tiempo de servicio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en repo de 2,9 GB (checkpoint de aproximadamente 2,7 GiB); empaquetado para arbi-serve |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 2,34 mil millones de parametros. El checkpoint analizado no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento de los pesos BF16 del original. El esquema arbi sustituye la cuantizacion escalar por bloques por una cuantizacion trellis en dos dimensiones con L=16 estados, aplicada tras una rotacion de Walsh-Hadamard de tamano 128 que dispersa los valores atipicos. Para asignar el presupuesto de bits, se calcula la traza del Hessiano (sensibilidad de segundo orden) de cada capa lineal y se distribuyen 155 lineales en 89 grupos de sensibilidad, con tasas que van de 3,0 a 4,5 bpw. La seleccion de codewords se realiza mediante busqueda de Viterbi con cierre circular (tail-biting) sobre un codebook de 20 bits entrenado con el algoritmo de Lloyd (w20lloyd-tb).

No se dispone de datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Como innovacion tecnica de la cuantizacion, la model card menciona kernels nativos de INT8 con single-MMA en prefill y decodificacion trellis fusionada implementados en arbi-kernels, que requieren GPU NVIDIA de arquitectura Ampere (sm_80) o superior.

## Capacidades

- Generacion de texto conversacional y multi-turno (pipeline text-generation).
- Manejo de contexto largo (etiqueta long-context); la ventana concreta se calcula en arbi-serve a partir de la VRAM disponible.
- Compresion de la cache KV calibrada (tkv) activada por defecto en arbi-serve, lo que reduce el consumo de memoria en sesiones largas y multiusuario.
- Servicio con API compatible con OpenAI (/v1/chat/completions, /v1/responses) y con Anthropic (/v1/messages).
- Inferencia paralela de multiples usuarios con dimensionado automatico de concurrencia.
- Soporte de tool calling, razonamiento multi-paso o capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo sirve conversaciones multi-turno mediante los endpoints compatibles con OpenAI y Anthropic, y la compresion tkv de la cache KV permite mantener historiales largos sin agotar la VRAM en GPUs de 8 GB.
- Asistente de documentacion tecnica: al tratarse de un modelo de 2,34 mil millones de parametros con cuantizacion de 4 bpw, resulta viable desplegarlo en estaciones de trabajo con una RTX 3060 de 8 GB para resumir y responder sobre documentos extensos dentro de la ventana de contexto.
- Prototipado de agentes conversacionales: la API /v1/messages con formato Anthropic facilita integrar el modelo en flujos de agentes existentes sin reescribir el codigo cliente.
- Servicio multiusuario de bajo coste: con un checkpoint de 2,7 GiB y dimensionado automatico de concurrencia, arbi-serve puede atender varias sesiones simultaneas en una unica GPU Ampere consumer.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible frente a GGUF/llama.cpp y EXL3 en experimentos de perplejidad y throughput (la propia autora remite a sus fichas de Qwen4-35B-A3B y Qwen3.8-27B para tablas ya publicadas).
- Despliegue en entornos con restricciones de memoria: en contenedores Docker con GPU compartida, el bajo consumo de pesos deja margen para el contexto y reduce el riesgo de OOM durante el prefill de secuencias largas.
- Generacion de texto por lotes en pipelines internos: al exponer una API HTTP estandar, puede conectarse a colas de tareas de resumen, extraccion o clasificacion sin infraestructura propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones de KL y perplejidad (BF16 frente a arbi frente a EXL3) y las mediciones de throughput en RTX 4090 y RTX 5090 estan pendientes de publicacion.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 2,7 GiB solo para pesos; con cache KV y overhead de ejecucion, la model card especifica que funciona en cualquier GPU NVIDIA de 8 GB o mas (sm_80, Ampere o posterior).
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A100, H100; tambien GPUs de 8 GB como RTX 3060 o RTX 4060 para contextos cortos.
- Compatibilidad consumer: si, en cualquier GPU NVIDIA de 8 GB con arquitectura Ampere o superior. No se menciona soporte para AMD, Apple Silicon ni CPU.
- Opciones de despliegue: arbi-serve (Docker con imagen registry.arbicity.com/arbi-serve, o CLI via uvx arbi-serve) y arbi-kernels desde PyPI. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-arbi-4.00bpw | 2,34 mil millones | No disponible | arbi v1 trellis, 4,0035 bpw, ~2,7 GiB | Apache 2.0 | Publicado (2026-12-27) |
| Qwen4-35B-A3B-arbi-4.15bpw | No disponible | No disponible | arbi 4,15 bpw | No disponible | Publicado por arbicity, referencia comparativa |
| Qwen3.8-27B-arbi-4.05bpw | No disponible | No disponible | arbi 4,05 bpw | No disponible | Publicado por arbicity, referencia comparativa |
| Nanbeige4.3-3B en BF16 | 2,34 mil millones | No disponible | safetensors BF16 | No disponible | Modelo base del cual deriva este checkpoint |

La comparativa con alternativas de cuantizacion GGUF/llama.cpp y EXL3 se menciona en la model card, pero las tablas no estan publicadas en este repositorio.

## Limitaciones y advertencias

- No hay evaluacion publicada de la perdida de calidad respecto al modelo BF16: las metricas KL y de perplejidad estan anunciadas pero no disponibles, por lo que el impacto de la cuantizacion en tareas reales no puede verificarse.
- La degradacion es especialmente probable en las capas asignadas a 3,0 y 3,5 bpw, aunque la asignacion guiada por Hessianos pretende concentrar el error en capas menos sensibles.
- El modelo base puede presentar sesgos y alucinaciones propias de un modelo de 2,34 mil millones de parametros; no se proporciona informacion sobre datos de alineacion.
- La model card no detalla los idiomas soportados, por lo que el rendimiento fuera del ingles o del chino (idioma habitual de la familia Nanbeige) debe validarse por el usuario.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se ofrece garantia alguna sobre el comportamiento del modelo en produccion.
- El checkpoint requiere kernels propietarios (arbi-kernels) y GPU NVIDIA Ampere o superior; no es portable a otros backends de inferencia como llama.cpp o vLLM.
- Repositorio con 0 descargas y 0 likes en el momento de la captura: no hay evidencia publica de usuarios que lo validen.
- El campo de idiomas no esta declarado por el autor y la longitud de contexto exacta no se indica en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arbicity/Nanbeige4.3-3B-arbi-4.00bpw
- Repositorio arbi-serve: https://github.com/arbicity/arbi-serve
- Paquete arbi-kernels en PyPI: https://pypi.org/project/arbi-kernels/
- Referencia comparativa Qwen4-35B-A3B-arbi-4.15bpw: https://huggingface.co/arbicity/Qwen4-35B-A3B-arbi-4.15bpw
- Referencia comparativa Qwen3.8-27B-arbi-4.05bpw: https://huggingface.co/arbicity/Qwen3.8-27B-arbi-4.05bpw
