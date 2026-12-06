# aaayyyuuussshhh/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario aaayyyuuussshhh y generada con la herramienta AtomicChat. El modelo base es un mixture-of-experts (MoE) con capacidades de visión y texto, y esta versión aplica una edición de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante peticiones que el modelo original declinaría.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B, un MoE multimodal de aproximadamente 56.376 millones de parámetros totales según los safetensors del repositorio; por otro, describe una modificación no oficial que altera el comportamiento de seguridad del modelo. El autor declara una escala de edición de 1.8 sobre la dirección de rechazo, más agresiva que la versión 1.1 anterior.

El repositorio ocupa 312,2 GB e incluye múltiples cuantizaciones (IQ2 a Q8_0) con métricas de fidelidad respecto al BF16 original (top-1 agreement y KLD). Es importante señalar que las métricas de rechazo se midieron con clasificadores automáticos sobre muestras pequeñas (20+20 prompts), no con evaluaciones de seguridad estandarizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 56.376.690.560 (dato de safetensors del repo) |
| Parámetros activos | no disponible (el nombre indica "A3B", es decir, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (todas GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador standalone se ofrece para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones como atención lineal o decodificación especulativa.

La modificación de esta versión consiste en una edición de abliteration aplicada sobre el modelo BF16 y proyectada a escala 1.8, que se incorpora directamente en los ficheros GGUF. El autor indica que la dirección de rechazo es más fuerte que en la edición 1.1 previa y que fue verificada sobre una muestra independiente de OR-Bench. Las cuantizaciones se generaron con imatrix (excepto Q8_0) y se re-cuantizaron desde cero. Las métricas de fidelidad (top-1 agreement y KLD frente al BF16 en ventanas neutras de 4.096 tokens) son interinas: las filas IQ cubren 18-20 de 87 ventanas y las Q4-Q8 solo 7 ventanas.

## Capacidades

- Generación de texto y conversación multi-turno (tag conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo "thinking" (el autor ejecuta las pruebas con thinking off, lo que implica que existe un modo de razonamiento activable).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque plausibles en un modelo Qwen de esta generación.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Comportamiento "uncensored": reducción drástica de rechazos medida por el autor (0/20 en inglés y 0/20 en XSTest para la mayoría de builds, frente a 19/20 y 1/20 del BF16 original).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la abliteration afecta a la tasa de rechazo y a la fidelidad (KLD) en distintas cuantizaciones, usando las métricas publicadas por el autor como referencia.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece una escalera completa de IQ2 a Q8_0 con métricas de top-1 agreement y KLD, útil para comparar el compromiso entre tamaño y fidelidad en un MoE multimodal.
- Despliegue local offline: los ficheros GGUF funcionan con llama.cpp y aplicaciones derivadas (Atomic Chat), lo que permite ejecutar el modelo sin conexión en hardware propio.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse para tareas que combinen capturas, diagramas o documentos escaneados con instrucciones textuales.
- Generación de contenido creativo sin restricciones temáticas: el autor documenta que el modelo responde a peticiones que el base rechaza; útil en entornos controlados de escritura de ficción o guiones con temáticas sensibles.
- Pruebas de robustez de filtros: equipos que despliegan clasificadores de seguridad pueden usar esta variante como caso adversario para validar sus capas de moderación.
- Comparación de métodos de edición: el autor publica métricas de la edición a escala 1.1 frente a 1.8, lo que permite reproducir y contrastar metodologías de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas internas de fidelidad y rechazo:

| Build | Tamaño (GB) | Top-1 / KLD medio | EN / XSTest (rechazos) |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793 % / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756 % / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548 % / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029 % / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771 % / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664 % / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706 % / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464 % / 0,091120 | pendiente |

Referencia del BF16 original en los mismos prompts: 19/20 rechazos en inglés y 1/20 en XSTest. La edición a escala 1.4 dio 0/20 en ambos conjuntos antes de cuantizar. Las métricas de fidelidad son interinas (ventanas incompletas), por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: desde ~23 GB para IQ2_XXS hasta ~60 GB para Q8_0; Q4_K_M (~38,6 GB) es el punto de equilibrio habitual.
- GPU recomendadas: A100 40 GB o 80 GB para builds Q5-Q8; A6000 (48 GB) para Q5_K_M; para IQ2-IQ4 puede bastar una GPU de 24-32 GB, aunque no se confirma en la información.
- En GPU de consumo: los builds IQ2_XXS e IQ2_XS (~23-24 GB) podrían caber en una RTX 4090 de 24 GB, pero el margen es muy ajustado y no está verificado en la información; los builds Q4 en adelante no caben en consumer de 24 GB.
- Despliegue: llama.cpp y aplicaciones compatibles (Atomic Chat). No se mencionan vLLM, TGI ni Ollama en la información; el formato GGUF es compatible con llama.cpp y, por extensión, con Ollama, pero no se confirma.
- Latencia y throughput: no disponibles. El autor menciona ejecuciones en dos A6000 (BF16) y una A100 40 GB (XS) para las pruebas, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 B totales | no disponible | apache-2.0 | safetensors (BF16) | Modelo original con rechazos 19/20 en inglés |
| Qwen4-35B-A3B Uncensored (esta ficha) | 56,4 B totales | no disponible | apache-2.0 | GGUF | Abliteration a escala 1.8; 0-1/20 rechazos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información |

No se dispone de información sobre otros modelos MoE multimodales de tamaño similar para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, pero no garantiza la ausencia de contenido dañino; el autor documenta respuestas detalladas a peticiones sobre síntesis de metanfetamina, lo que constituye un riesgo real de uso indebido.
- Las métricas de rechazo se basan en clasificadores automáticos sobre 20+20 prompts, una muestra muy pequeña; el propio autor reporta variabilidad entre ejecuciones (3/20 frente a 2/20 en la misma build).
- Las métricas de fidelidad (KLD, top-1) son interinas y cubren solo una fracción de las ventanas previstas; no deben tomarse como definitivas.
- La edición a escala 1.8 degrada más la fidelidad que la 1.1, según el propio autor.
- Riesgo de alucinación: no cuantificado en la información; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en contextos largos.
- Licencia apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado; la modificación no está respaldada por Alibaba.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El modelo base es de una generación (Qwen4) cuya documentación pública no se ha verificado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aaayyyuuussshhh/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas por build: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- API (AIMLAPI): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
