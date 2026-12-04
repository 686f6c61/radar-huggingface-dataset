# llaa33219/CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training

## Resumen

CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training es un modelo de generación de texto de escala experimental desarrollado por el usuario llaa33219, con exactamente 1.000 parámetros reales. Se trata de un modelo de lenguaje a nivel de byte (sin tokenizador, vocabulario de 256 bytes UTF-8) construido sobre una arquitectura KAN (Kolmogorov-Arnold Network) con base de Chebyshev y wavelets, denominada CWEM-KAN V7. El modelo se entrena desde cero (from scratch) sobre el subconjunto de chat del dataset FreedomIntelligence/alpaca-gpt4-korean y está orientado exclusivamente al idioma coreano.

La relevancia de esta ficha no reside en su capacidad práctica, sino en su valor como experimento de investigación: demuestra que es posible sustituir las capas de atención por mezcladores causales de convolución FIR y representar las funciones de activación mediante matrices de evaluación Chebyshev-wavelet, todo ello a nivel de byte puro. Forma parte de una serie de 30 modelos (5 tamaños por 3 recetas por 2 idiomas) que el autor publica con fines comparativos de perplejidad.

Con un contexto de 64 bytes y un tamaño de repositorio de 0,0 GB, el modelo no está pensado para uso en producción ni para tareas reales de generación, sino como banco de pruebas de arquitecturas alternativas al transformer convencional. Su perplejidad de validación a nivel de byte sobre el conjunto de chat coreano es de 16,857.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Kolmogorov-Arnold Network con base Chebyshev-wavelet), backbone sin atención con mezcladores causales depthwise FIR |
| Parametros totales | 1.000 (medidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 bytes crudos (sin tokenizador, sin BPE) |
| Dimension del modelo (d_model) | 2 |
| Dimension oculta (hidden_dim) | 2 |
| Grado polinomico (degree) | 3 |
| Niveles wavelet (levels) | 1 (N=2 soportes compactos) |
| Tamano de capas | (2, 2, 2) |
| Precisión de entrenamiento | fp32 (TF32 desactivado) |
| Formato de chat | plantilla plana `User: … / Assistant: …`, sin tokens especiales ChatML |
| Token EOS | byte 0 |

## Arquitectura y entrenamiento

El modelo es un LM a nivel de byte: el texto se procesa como UTF-8 crudo, sin ninguna etapa de tokenización. El backbone es CWEM-KAN V7, una red Kolmogorov-Arnold en la que cada arista evalúa una base compacta de Chebyshev-wavelet. El dominio de entrada se mapea a [-1, 1] y se divide en `N = 2^levels` soportes compactos; dentro del soporte *n*, la función base se construye con la recurrencia de Chebyshev `T_m` como `E_m(x) = s1 * T_m(z_n(x))` y vale cero fuera de él. Un grid warp aprendido por característica (nudos libres con softmax) desplaza las fronteras de los soportes, y la continuidad c0 las une. Todo opera en fp32.

Alrededor del backbone, el arnés LM (el mismo de TinyStories con `vocab_size=256`) incluye embeddings de token y posición, dos mezcladores causales depthwise FIR (convoluciones aprendidas que solo miran a la izquierda, sin atención), LayerNorm, el backbone V7 FFN dentro de conexiones residuales y una cabeza de salida atada (tied output head). El entrenamiento se realiza desde cero sobre el subconjunto de chat de FreedomIntelligence/alpaca-gpt4-korean; la model card no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. El autor indica que `build_size` rechaza la generación del modelo si el número de parámetros medidos no coincide con el objetivo, lo que garantiza la consistencia de la serie.

## Capacidades

- Generación de texto a nivel de byte en coreano, limitada a secuencias de 64 bytes de contexto.
- Modelado de lenguaje autoregresivo con plantilla de chat plana (`User: … / Assistant: …`).
- Representación directa de UTF-8 sin tokenizador, lo que en teoría evita artefactos de tokenización.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.
- No dispone de visión, audio ni modalidades adicionales.
- Multilingüismo: únicamente coreano declarado; el resto de idiomas no está soportado de forma fiable.
- Capacidad práctica de generación muy limitada por el tamaño (1.000 parámetros) y el contexto (64 bytes).

## Casos de uso

- Investigación sobre arquitecturas KAN: el modelo sirve como referencia mínima para estudiar cómo se comportan las matrices de evaluación Chebyshev-wavelet en una tarea de modelado de lenguaje, comparando su perplejidad con la de la variante de 9,98k y sucesivas.
- Estudio de modelos a nivel de byte: permite analizar el efecto de eliminar el tokenizador y operar directamente sobre UTF-8, útil para investigar robustez frente a errores ortográficos y caracteres fuera de vocabulario.
- Benchmark de mezcladores sin atención: al sustituir la atención por convoluciones FIR causales, sirve para medir hasta qué punto un contexto de 64 bytes puede capturarse sin mecanismos de atención.
- Reproducción de experimentos de escala: al formar parte de una serie de 30 modelos con recetas controladas (base, chat y from-scratch chat training), facilita curvas de escalado de perplejidad frente a número de parámetros.
- Docencia y divulgación: como ejemplo didáctico de un LM completo y entrenable en recursos mínimos, útil para explicar tokenización, embeddings, cabezas atadas y perplejidad.
- Pruebas de infraestructura de despliegue: su tamaño ínfimo permite validar pipelines de carga de safetensors y de inferencia antes de pasar a modelos mayores de la misma serie.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna tarea que requiera calidad lingüística real.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | FreedomIntelligence/alpaca-gpt4-korean | Perplejidad de validación a nivel de byte | 16,857 |

Comparación dentro de la serie del mismo autor (perplejidad de validación a nivel de byte, semilla 0):

| Modelo | Parametros | Perplejidad |
|---|---:|---:|
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training (este modelo) | 1.000 | 16,857 |
| CWEM-KAN-LM-1.00k-ko-base | 1.000 | 22,348 |
| CWEM-KAN-LM-1.00k-ko-chat | 1.000 | 18,129 |
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 5,489 |
| CWEM-KAN-LM-100k-ko-from-scratch-chat-training | 100.048 | 3,564 |
| CWEM-KAN-LM-1.11M-ko-from-scratch-chat-training | 1.112.096 | 2,977 (ext) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 para los pesos (1.000 parámetros); cualquier GPU, e incluso CPU, es suficiente.
- GPU recomendadas: ninguna en particular; funciona en cualquier hardware, incluidas GPU integradas.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: carga directa con safetensors y PyTorch; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, y su arquitectura no estándar probablemente requiera código propio del autor.
- Latencia y throughput: no disponibles; el cuello de botella será el código de inferencia personalizado, no el cómputo.
- El repositorio ocupa 0,0 GB, por lo que la descarga es inmediata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (byte, ko) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training | 1.000 | 64 | 16,857 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 128 | 5,489 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-from-scratch-chat-training | 100.048 | 256 | 3,564 | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de otras familias (por ejemplo, transformers pequeños a nivel de byte) en la información proporcionada.

## Limitaciones y advertencias

- Con 1.000 parámetros y un contexto de 64 bytes, la calidad de generación es meramente experimental; no produce texto coherente utilizable.
- Riesgo alto de alucinación y de salida degenerada, inherente a un modelo de este tamaño.
- Contexto extremadamente corto (64 bytes), insuficiente para conversaciones multi-turno reales.
- Solo soporta coreano; el comportamiento en otros idiomas no está garantizado.
- Sesgos desconocidos: la model card no documenta análisis de sesgos; el dataset alpaca-gpt4-korean puede introducir sesgos propios.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de calidad práctica hace inviable cualquier aplicación en producción.
- La arquitectura no estándar (KAN sin atención) implica que las herramientas habituales de inferencia (vLLM, llama.cpp, TGI) probablemente no la soporten sin adaptaciones.
- Los resultados de perplejidad son declarados por el autor y no han sido verificados de forma independiente.
- El único resultado de búsqueda web encontrado no guarda relación con el modelo y no aporta información adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-from-scratch-chat-training
- Repositorio del proyecto (referenciado en la model card): https://github.com/llaa33219/cwem-kan
- Dataset de entrenamiento: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Variante base del mismo tamaño: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-base
- Variante chat del mismo tamaño: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-ko-chat
- Variante en inglés equivalente: https://huggingface.co/llaa33219/CWEM-KAN-LM-1.00k-en-from-scratch-chat-training
- Escalón superior de la serie (9,98k): https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training
- Escalón superior de la serie (100k): https://huggingface.co/llaa33219/CWEM-KAN-LM-100k-ko-from-scratch-chat-training
