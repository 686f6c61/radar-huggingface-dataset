# kc8yho/Bonsai-27B-unpacked-abliterated-uncensored

## Resumen

Bonsai-27B-unpacked-abliterated-uncensored es una variante "decensored" del modelo prism-ml/Bonsai-27B-unpacked, un modelo de 27.356.728.560 parámetros (unos 27,4 mil millones) de la familia Qwen 3.5 según los metadatos del Hub. El autor de esta versión es kc8yho, que aplicó un proceso de abliteration con Heretic v1.4.0 para eliminar los mecanismos de rechazo de la versión original.

El interés de esta ficha reside en dos capas: por un lado, el modelo base Bonsai 27B de PrismML es un modelo de atención híbrida de 1 bit pensado para ejecutarse en portátiles y teléfonos (3,9 GB de memoria en su formato nativo Q1_0_g128, con 44 tok/s en un M5 Pro y 11 tok/s en un iPhone 17 Pro Max); por otro, este repositorio concreto es la versión "desempaquetada" en safetensors FP16 (~54,7 GB), pensada para frameworks que aún no soportan pesos de 1 bit. La licencia es Apache 2.0.

Es relevante ahora porque muestra el estado del arte en modelos de pesos ultracomprimidos (1 bit) y, a la vez, documenta un caso real de abliteration con métricas de divergencia KL y tasa de rechazos, lo que permite evaluar el coste de calidad de ese tipo de intervenciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (según la model card: "1-bit hybrid-attention kernels"); familia qwen3_5 en los metadatos |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 1 bit nativo (formato Q1_0_g128 en GGUF y MLX 1-bit); esta versión está desempaquetada en FP16; existe variante ternaria de 2 bits (~7,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16, formato HuggingFace); el modelo base también ofrece MLX y GGUF |

## Arquitectura y entrenamiento

La model card describe Bonsai 27B como un modelo de 27B con atención híbrida y cuantización de 1 bit nativa. El repositorio de PrismML mantiene forks de MLX, mlx-swift y llama.cpp con los kernels de atención híbrida de 1 bit, lo que indica que la innovación técnica principal es la combinación de cuantización extrema (1 bit) con un esquema de atención que mantiene la calidad en un modelo de clase 27B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La versión de kc8yho aplica abliteration con Heretic v1.4.0 sobre el modelo base. Los parámetros publicados incluyen direction_index = 29.58, pesos máximos y mínimos para attn.o_proj (1.43 / 0.91) y mlp.down_proj (1.39 / 1.38), junto con sus posiciones y distancias. El resultado declarado es una divergencia KL de 0.0033 respecto al original y una reducción de rechazos de 81/100 a 6/100 en el conjunto de evaluación empleado por el autor.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo de clase 27B.
- Capacidad de código y matemáticas: no se documenta explícitamente en la información disponible, pero es esperable en la familia Qwen 3.5; no confirmado.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo "uncensored": el ajuste de abliteration reduce la tasa de rechazos a 6/100 según la model card.
- Ejecución en dispositivos de bajo consumo: el formato nativo de 1 bit permite inferencia interactiva en portátiles y teléfonos (44 tok/s en M5 Pro, 11 tok/s en iPhone 17 Pro Max según la model card).

## Casos de uso

- Investigación sobre abliteration y seguridad: este repositorio sirve como caso de estudio reproducible para medir el efecto de Heretic v1.4.0 sobre un modelo de 27B, con métricas de divergencia KL (0.0033) y tasa de rechazos (6/100 frente a 81/100) que permiten comparar el coste de calidad de la intervención.
- Evaluación de cuantización extrema a 1 bit: comparar el rendimiento de la versión FP16 desempaquetada (~54,7 GB) con la nativa de 1 bit (3,9 GB) permite cuantificar la pérdida de calidad introducida por la cuantización en tareas concretas.
- Despliegue en frameworks sin soporte de 1 bit: usuarios que necesiten cargar el modelo con herramientas estándar de HuggingFace (transformers, vLLM o TGI) pueden usar esta versión FP16 mientras los kernels de 1 bit no llegan a los repositorios upstream de MLX y llama.cpp.
- Generación de texto sin filtros de contenido en entornos controlados: para aplicaciones de escritura creativa o investigación lingüística donde se requiera baja tasa de rechazo, el ajuste de abliteration reduce los bloqueos del modelo base.
- Inferencia en portátiles y móviles (usando el modelo base de 1 bit, no esta versión): la model card reporta 44 tok/s en un M5 Pro y 11 tok/s en un iPhone 17 Pro Max, lo que habilita asistentes locales sin GPU dedicada.
- Prototipado de pipelines de agentes con modelos de ~27B: el tamaño de 27B con licencia Apache 2.0 permite experimentar con tool calling y razonamiento multi-paso en hardware de gama alta, aunque las capacidades de agente no están confirmadas en la documentación disponible.

## Benchmarks y rendimiento

La model card solo publica métricas del proceso de abliteration, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original (prism-ml/Bonsai-27B-unpacked) |
|---|---|---|
| Divergencia KL | 0.0033 | 0 (por definición) |
| Rechazos | 6/100 | 81/100 |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM para esta versión FP16: ~54,7 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU de 48 GB para inferencia completa en FP16.
- VRAM para el modelo base de 1 bit: 3,9 GB según la model card, lo que cabe en cualquier GPU de consumo (RTX 3060 12GB, RTX 4090, etc.) y en Apple Silicon.
- Variante ternaria de 2 bits: ~7,2 GB, adecuada para portátiles y GPU de gama media (RTX 4070 12GB, RTX 4090).
- GPU recomendadas: para la versión FP16, A100/H100 80GB; para el modelo base de 1 bit, cualquier GPU con más de 4 GB de VRAM o Apple Silicon con Metal.
- Opciones de despliegue: transformers y frameworks HuggingFace estándar para esta versión FP16; llama.cpp (fork de PrismML, con soporte CUDA, Metal y CPU) para el GGUF Q1_0_g128; MLX y mlx-swift para el formato 1-bit en Apple Silicon.
- Latencia y throughput: 44 tok/s en un M5 Pro y 11 tok/s en un iPhone 17 Pro Max para el modelo base de 1 bit (según la model card); no hay datos para la versión FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-27B-unpacked-abliterated-uncensored (este) | ~27,4B | no disponible | safetensors FP16 (~54,7 GB) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| prism-ml/Bonsai-27B-unpacked | ~27,4B | no disponible | safetensors FP16 | Apache 2.0 (según la model card del derivado) | Hugging Face |
| prism-ml/Bonsai-27B-mlx-1bit | ~27,4B | no disponible | MLX 1-bit (3,9 GB) | Apache 2.0 | Hugging Face |
| prism-ml/Bonsai-27B-gguf (Q1_0_g128) | ~27,4B | no disponible | GGUF 1-bit | Apache 2.0 | Hugging Face |
| prism-ml/Ternary-Bonsai-27B-mlx-2bit | ~27,4B | no disponible | MLX ternario 2-bit (~7,2 GB) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia Bonsai, ya que la información disponible no incluye modelos de otros desarrolladores con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- La abliteration modifica los pesos para reducir rechazos, lo que puede degradar la calidad en tareas sensibles y aumentar la probabilidad de generar contenido inapropiado; la divergencia KL de 0.0033 es pequeña pero no nula.
- Esta versión FP16 no ofrece ninguna de las ventajas del formato 1 bit: ocupa ~54,7 GB frente a 3,9 GB y no se ejecuta en portátiles ni teléfonos. La model card recomienda explícitamente usar los modelos nativos de 1 bit.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-15), por lo que no hay evidencia de uso en producción ni validación comunitaria.
- No se dispone de información sobre idiomas soportados, longitud de contexto, capacidades de tool calling ni benchmarks de capacidad; cualquier decisión de producción basada en esos aspectos requiere evaluación propia.
- Aunque la licencia es Apache 2.0, el modelo base pertenece a la familia Qwen 3.5 y conviene verificar las condiciones de la licencia original del modelo subyacente antes de un uso comercial.
- El riesgo de alucinación no está cuantificado en la información disponible.
- Los kernels de 1 bit solo existen en forks de MLX, mlx-swift y llama.cpp; el soporte upstream puede cambiar y afectar a la reproducibilidad.

## Enlaces

- Repositorio de esta versión: https://huggingface.co/kc8yho/Bonsai-27B-unpacked-abliterated-uncensored
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-unpacked
- Versión 1-bit MLX: https://huggingface.co/prism-ml/Bonsai-27B-mlx-1bit
- Versión 1-bit GGUF: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Versión ternaria 2-bit: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-mlx-2bit
- Heretic (herramienta de abliteration): https://heretic-project.org
- Fork de MLX de PrismML: https://github.com/PrismML-Eng/mlx
- Fork de mlx-swift de PrismML: https://github.com/PrismML-Eng/mlx-swift
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
