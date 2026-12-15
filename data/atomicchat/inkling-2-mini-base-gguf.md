# AtomicChat/Inkling-2-Mini-Base-GGUF

## Resumen

Inkling-2-Mini-Base-GGUF es la conversión a formato GGUF del checkpoint base preentrenado Inkling-2-Mini-Base, desarrollado por Thinking Machines Lab y empaquetado por AtomicChat para su uso con llama.cpp y motores compatibles. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal, con 26.070.385.152 parámetros totales según los metadatos del Hub, orientado a generación de texto y a investigación sobre modelos base, no a conversación directa.

La relevancia de esta publicación radica en que AtomicChat no se limita a aplicar presets estándar de cuantización: introduce un esquema propio denominado AD (Atomic Dynamic) que utiliza una matriz de importancia específica para el modelo base y asigna precisión por tensor. Según la model card, AD-Q4_K alcanza un 96,38 % de coincidencia en el token top-1 frente al checkpoint de referencia, 1,46 puntos por encima de Q4_K_M y con 869 MB menos de peso.

El repositorio ofrece un abanico amplio de cuantizaciones, desde Q8_0 (27,82 GB) hasta AD-IQ1_S (6,96 GB), además de un proyector de visión opcional en F16 de 639 MB. La licencia es Apache 2.0 y el modelo está pensado para completado de texto sin formato de chat, por lo que la propia model card remite a una edición chat separada para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal con proyector de visión opcional |
| Parametros totales | 26.070.385.152 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, AD-Q6_K, AD-Q5_K, AD-Q4_K, AD-IQ4_XS, AD-IQ3_S, AD-IQ3_XXS, AD-IQ2_S, AD-IQ2_XXS, AD-IQ2_M, AD-IQ2_XXS-Q2, AD-IQ1_M, AD-IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 en GGUF aparte |

## Arquitectura y entrenamiento

El modelo base subyacente es Inkling-2-Mini-Base, un checkpoint preentrenado de Thinking Machines Lab con arquitectura MoE y capacidades multimodales declaradas en las etiquetas del repositorio. La información disponible no detalla el número de expertos, el número de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO, ya que se trata de un checkpoint base sin ajuste de instrucciones.

La innovación técnica más destacable de esta publicación no está en el modelo en sí, sino en el proceso de cuantización. AtomicChat emplea una matriz de importancia específica para el modelo base (calibración imatrix) y un método de asignación dinámica de precisión por tensor (AD). Las métricas publicadas en la model card miden la fidelidad frente al checkpoint de referencia: coincidencia en el token top-1, divergencia KL media, KL en el percentil 99 y perplejidad. Los resultados muestran que AD-Q4_K (16,61 GB, 5,10 BPW) obtiene un 96,376 % de top-1 y una KL media de 0,007824, frente al 94,912 % y 0,014813 de Q4_K_M (17,48 GB, 5,36 BPW). En el extremo bajo, AD-IQ2_S (11,64 GB, 3,57 BPW) mantiene un 91,600 % de top-1 con KL media de 0,043854, mientras que por debajo de 3 BPW la degradación se acelera de forma marcada: AD-IQ2_M cae al 80,441 % y AD-IQ1_S al 70,651 %.

## Capacidades

- Generación de texto y completado de pasajes sin formato de chat (modelo base).
- Capacidad multimodal mediante un proyector de visión F16 opcional de 639 MB, que habilita entrada de imágenes.
- Arquitectura MoE, lo que permite un coste de cómputo por token inferior al de un modelo denso del mismo tamaño total.
- Compatible con llama.cpp y con endpoints compatibles según las etiquetas del repositorio.
- No incluye ajuste de instrucciones ni alineación conversacional: no está diseñado para seguir instrucciones ni para mantener diálogos multi-turno.
- Soporte de tool calling, function calling, agentes y modo de razonamiento: no disponible en esta edición base.
- Cobertura multilingüe: la model card menciona evaluación sobre texto multilingüe para la calibración, pero no se especifica la lista de idiomas soportados.

## Casos de uso

- Investigación sobre cuantización y fidelidad de modelos MoE: el repositorio publica métricas de top-1, KL y perplejidad para 15 cuantizaciones distintas, lo que lo convierte en un banco de pruebas útil para estudiar el compromiso entre tamaño en disco y degradación de la distribución de salida.
- Completado de texto sin formato de chat: la model card indica explícitamente que el uso previsto es continuar un pasaje con el formato de chat desactivado, aprovechando la naturaleza base del checkpoint.
- Evaluación comparativa de motores de inferencia: al estar en GGUF y ser compatible con llama.cpp, permite medir throughput y latencia de distintas cuantizaciones sobre el mismo modelo en hardware heterogéneo.
- Experimentos de visión en local: con el proyector F16 de 639 MB se pueden probar tareas de descripción o análisis de imágenes en equipos de consumo, aunque la información disponible no detalla el rendimiento en estas tareas.
- Destilación y fine-tuning posterior: al ser un checkpoint base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios específicos antes de cuantizar de nuevo.
- Despliegue en entornos con memoria limitada: las variantes AD-IQ3_S (13,42 GB) y AD-IQ4_XS (15,08 GB) ofrecen un equilibrio razonable entre fidelidad (94,332 % y 95,980 % de top-1 respectivamente) y huella en disco para máquinas con 16-24 GB de VRAM.
- Análisis de degradación por cuantización extrema: las variantes IQ2 e IQ1 documentan explícitamente su comportamiento (repetición de frases en completado greedy), lo que resulta útil para caracterizar los límites prácticos de la cuantización por debajo de 3 BPW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización frente al checkpoint de referencia:

| Cuantizacion | GB | BPW | Top-1 | KL media | KL P99 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 27,82 | 8,54 | 97,740 % | 0,003161 | 0,03354 | 4,4934 |
| AD-Q6_K | 23,87 | 7,32 | 97,619 % | 0,003515 | 0,03607 | 4,4948 |
| Q5_K_M | 19,91 | 6,11 | 96,419 % | 0,007363 | 0,06843 | 4,5053 |
| AD-Q5_K | 19,16 | 5,88 | 97,230 % | 0,004888 | 0,04768 | 4,4982 |
| Q4_K_M | 17,48 | 5,36 | 94,912 % | 0,014813 | 0,12841 | 4,5244 |
| AD-Q4_K | 16,61 | 5,10 | 96,376 % | 0,007824 | 0,07233 | 4,5059 |
| AD-IQ4_XS | 15,08 | 4,63 | 95,980 % | 0,009862 | 0,08832 | 4,5123 |
| AD-IQ3_S | 13,42 | 4,12 | 94,332 % | 0,019186 | 0,16865 | 4,5463 |
| AD-IQ3_XXS | 12,66 | 3,88 | 93,572 % | 0,025615 | 0,22555 | 4,5640 |
| AD-IQ2_S | 11,64 | 3,57 | 91,600 % | 0,043854 | 0,38383 | 4,6389 |
| AD-IQ2_XXS | 10,51 | 3,22 | 88,892 % | 0,078108 | 0,67375 | 4,7799 |
| AD-IQ2_M | 8,75 | 2,68 | 80,441 % | 0,255310 | 1,93532 | 5,6619 |
| AD-IQ2_XXS-Q2 | 7,98 | 2,45 | 75,602 % | 0,395758 | 2,87064 | 6,5188 |
| AD-IQ1_M | 7,35 | 2,25 | 72,176 % | 0,510413 | 3,52418 | 7,2975 |
| AD-IQ1_S | 6,96 | 2,14 | 70,651 % | 0,566268 | 3,76921 | 7,7222 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto y memoria de runtime. Con AD-Q4_K (16,61 GB) se necesitan del orden de 18-20 GB de VRAM para contexto moderado; con AD-IQ4_XS (15,08 GB), alrededor de 16-18 GB; con AD-IQ2_S (11,64 GB), alrededor de 13-14 GB.
- GPU recomendadas: para las cuantizaciones de mayor calidad (Q8_0, AD-Q6_K, Q5_K_M) se requiere hardware de 24 GB o superior, como RTX 4090, RTX 3090, A6000 o A100/H100. Para AD-Q4_K y AD-IQ4_XS, GPU de 24 GB como la RTX 4090 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con AD-Q4_K o AD-Q5_K; en GPUs de 16 GB como RTX 4080 o 4070 Ti Super con AD-IQ3_S (13,42 GB) o AD-IQ3_XXS (12,66 GB); en GPUs de 12 GB con AD-IQ2_S (11,64 GB) o inferiores, a costa de una degradación notable de la fidelidad.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints OpenAI, y aplicaciones de escritorio como Atomic Chat. No se menciona compatibilidad explícita con vLLM, TGI u Ollama en la información disponible, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput estimados: no disponible. Al ser un modelo MoE, el throughput depende del número de parámetros activos, dato que no se ha publicado en la información disponible.
- Nota sobre el proyector de visión: añade 639 MB en F16 y debe cargarse como fichero mmproj independiente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otros modelos de la misma categoría (mismo tamaño o misma tarea), y los únicos puntos de referencia son las propias cuantizaciones del mismo modelo entre sí. Por tanto, la comparativa con alternativas externas se marca como no disponible.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste de instrucciones: no sigue instrucciones, no mantiene diálogos multi-turno y no debe usarse directamente como asistente conversacional. La model card remite a una edición chat separada para ese propósito.
- Riesgo de alucinación: al ser un modelo base preentrenado, no ha pasado por fases de alineación que mitiguen la generación de contenido factualmente incorrecto.
- Las cuantizaciones por debajo de 3 BPW (AD-IQ2_M, AD-IQ2_XXS-Q2, AD-IQ1_M, AD-IQ1_S) presentan degradación severa: la coincidencia top-1 cae por debajo del 81 % y la perplejidad sube hasta 7,72. La model card advierte explícitamente de que AD-IQ1_M y AD-IQ1_S son experimentales y que ambos repitieron la misma frase durante el completado greedy.
- La lista de idiomas soportados no está publicada, por lo que no se puede garantizar un rendimiento multilingüe equilibrado.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- El número de parámetros activos no está publicado, lo que dificulta estimar el coste real de cómputo por token en producción.
- Aunque la licencia es Apache 2.0, que permite uso comercial, conviene verificar los términos del modelo base original de Thinking Machines Lab antes de desplegar en producción.
- El tamaño total del repositorio es de 219,8 GB, por lo que descargar el conjunto completo de cuantizaciones requiere un espacio en disco considerable; se recomienda descargar únicamente el fichero GGUF deseado.
- Las métricas de fidelidad publicadas se refieren a coincidencia de token y divergencia KL frente al checkpoint de referencia, no a calidad en tareas downstream; una mayor fidelidad no implica necesariamente mejor rendimiento en una aplicación concreta.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Checkpoint base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Edición chat en GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Servidor de Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- Proyector de visión F16: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF/resolve/main/mmproj-Inkling-2-Mini-Base-F16.gguf
