# airagrp/Qwen4-35B-A3B-iq6-mlx

## Resumen

Qwen4-35B-A3B-iq6-mlx es una conversión cuantizada de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario airagrp. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto, desarrollado por el equipo Qwen (Alibaba). Esta versión está pensada específicamente para ejecutarse en Apple Silicon mediante la librería MLX, y reduce el peso original en BF16 de 105,8 GiB a 71 GiB en disco.

La conversión aplica 6 bits a los expertos enrutados de las capas 0 a 35, 8 bits a los expertos de las capas 36 a 39 y al resto de componentes del transformer (atención, atención lineal, expertos compartidos, proyecciones PLE, mezcladores de hiperconexión y lm_head), y mantiene en BF16 la torre de visión, las normas, los routers MoE, las convoluciones cortas, los embeddings de tokens, la cabeza MTP y la tabla N-gram PLE. Esta última, de 38 GiB, es el componente individual más grande del modelo.

El interés de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo Apple con memoria unificada de 128 GiB, manteniendo la decodificación especulativa a través de la cabeza MTP del propio modelo. La licencia Apache 2.0 facilita su uso comercial, aunque la información sobre idiomas y benchmarks públicos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención lineal, expertos compartidos, proyecciones PLE, mezcladores de hiperconexión y cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: 6-bit affine (grupo 32) en expertos enrutados de capas 0-35; 8-bit affine (grupo 32) en expertos de capas 36-39, atención, atención lineal, expertos compartidos, proyecciones PLE, mezcladores de hiperconexión y lm_head; BF16 en tabla N-gram PLE, embeddings, cabeza MTP, torre de visión, normas, routers MoE y convoluciones cortas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con arquitectura multimodal (procesa imagen y texto). Incorpora atención lineal junto con atención estándar, expertos compartidos, proyecciones PLE (probablemente "parallel linear experts" o similar), mezcladores de hiperconexión y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. El modelo cuenta con 40 capas, dado que la conversión distingue capas 0-35 (expertos a 6 bits) y 36-39 (expertos a 8 bits).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión cuantizada fue realizada el 2026-12-09 con la herramienta omlx 0.8.6rc1 mediante `quantize_oq_streaming`, con calibración en streaming sobre 4690 prompts renderizados (1024 muestras de 512 tokens), cuantización ponderada por imatrix y refinamiento de código en las 682 tensores cuantizados. Tres tensores pequeños (los dos mezcladores de hiperconexión del lado de salida y lm_head) se cuantizaron sin datos de calibración porque el proceso no registra estadísticas para ellos.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con un esfuerzo de razonamiento configurable (el autor emplea `xhigh` en su evaluación).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de comprensión visual y respuesta multimodal.
- Generación de código, según se desprende de las tareas de evaluación y del refinamiento de código aplicado durante la cuantización.
- Razonamiento matemático, evaluado con GSM8K en la model card.
- Decodificación especulativa mediante la cabeza MTP del propio modelo, activa en el servidor omlx.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y la decodificación especulativa son compatibles con flujos multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento en local para Apple Silicon: con 71 GiB en disco y unos 71 GB residentes en una máquina de 128 GiB, el modelo puede ejecutarse íntegramente en memoria unificada, lo que permite razonamiento de alta calidad sin depender de la nube.
- Análisis de documentos con imagen y texto: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, útil para extracción de información estructurada.
- Generación y revisión de código en entornos de desarrollo locales: el refinamiento de código aplicado a los tensores cuantizados y las tareas de evaluación sugieren un uso adecuado para autocompletado y revisión de código en estaciones de trabajo Mac.
- Resolución de problemas matemáticos y reasoning benchmarks: los resultados en GSM8K (97,0%) y MMLU (91,5%) lo hacen apto para tutoría o verificación de cálculos, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la pérdida de precisión entre 6 bits, 8 bits y BF16 en un MoE multimodal, dado que el autor publica una variante iq8 y los resultados del original.
- Prototipado de pipelines multimodales con MLX: al usar la librería MLX y safetensors, encaja en flujos de experimentación en macOS con Apple Silicon, incluyendo decodificación especulativa mediante MTP.
- Servicio interno de preguntas y respuestas sobre documentación técnica: con 8 peticiones concurrentes en la evaluación del autor, el modelo puede atender cargas moderadas en una sola máquina de 128 GiB.

## Benchmarks y rendimiento

Resultados publicados por el autor: 500 preguntas (MMLU 200, ARC-Challenge 200, GSM8K 100), esfuerzo de razonamiento `xhigh`, temperatura 1,0 con top_p 0,95 y top_k 20, 8 peticiones concurrentes.

| Modelo | MMLU | ARC-Challenge | GSM8K | Total | Tamano |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-iq6-mlx (este modelo) | 183/200 (91,5%) | 197/200 (98,5%) | 97/100 (97,0%) | 477/500 (95,4%) | 71 GiB |
| Qwen4-35B-A3B-iq8-mlx | 179/200 (89,5%) | 196/200 (98,0%) | 96/100 (96,0%) | 471/500 (94,2%) | 82 GiB |
| Qwen4-35B-A3B (BF16 original) | 182/200 (91,0%) | 196/200 (98,0%) | 97/100 (97,0%) | 475/500 (95,0%) | 106 GiB |

El autor advierte que las diferencias de pocas preguntas están dentro de la variación entre ejecuciones y deben interpretarse como "sin pérdida medible" más que como una clasificación. En esa ejecución, el modelo de 6 bits fue además el más rápido de los tres.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 71 GB residentes en una máquina de 128 GiB, con la tabla N-gram mantenida en memoria.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GiB (el autor menciona explícitamente una máquina de 128 GiB). No se indica compatibilidad con GPU NVIDIA ni CUDA.
- ¿Cabe en GPU de consumo? No en GPUs de consumo convencionales de 24 GB o 48 GB; requiere el entorno de memoria unificada de Apple Silicon de gama alta.
- Opciones de despliegue: servidor omlx (con la opción por modelo `trust_remote_code` activada, ya que el tokenizador se distribuye como código personalizado); la librería es MLX, por lo que llama.cpp, vLLM, TGI u Ollama no se mencionan como compatibles.
- Latencia y throughput: no se publican cifras concretas; el autor solo indica que en su ejecución el modelo de 6 bits fue el más rápido de los tres comparados, con 8 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (autor) | GSM8K (autor) | Licencia | Tamano |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-iq6-mlx | 35B totales / 3B activos (56,8B en safetensors) | no disponible | 91,5% | 97,0% | Apache 2.0 | 71 GiB |
| Qwen4-35B-A3B-iq8-mlx | 35B totales / 3B activos | no disponible | 89,5% | 96,0% | Apache 2.0 | 82 GiB |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 91,0% | 97,0% | Apache 2.0 | 106 GiB |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una conversión de un modelo base de terceros, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad ni de calibración.
- Longitud de contexto no disponible, lo que impide planificar cargas con documentos largos sin verificación previa.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluación propia.
- La cuantización a 6 bits de los expertos de las capas 0-35 puede degradar tareas sensibles a la precisión; el autor solo reporta evaluaciones agregadas de MMLU, ARC-Challenge y GSM8K, sin desglose por tarea.
- Tres tensores (los dos mezcladores de hiperconexión de salida y lm_head) se cuantizaron sin datos de calibración, lo que puede introducir artefactos no medidos.
- Requiere activar `trust_remote_code` en omlx porque el tokenizador se distribuye como código personalizado; conviene auditar ese código antes de desplegarlo en producción.
- Dependencia de Apple Silicon y de la librería MLX: no es portable a CUDA ni a otros runtimes sin conversión adicional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar que mantiene la misma licencia y condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/airagrp/Qwen4-35B-A3B-iq6-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante conservadora iq8: https://huggingface.co/airagrp/Qwen4-35B-A3B-iq8-mlx
