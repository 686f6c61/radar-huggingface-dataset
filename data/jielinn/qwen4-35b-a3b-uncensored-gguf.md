# Jielinn/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión modificada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Jielinn y cuantizada por AtomicChat. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de imagen-texto a texto, al que se le ha aplicado una técnica de "abliteration" (eliminación de rechazos) para reducir las respuestas de negativa ante peticiones consideradas dañinas. El resultado se distribuye en formato GGUF para su uso con llama.cpp y otras herramientas compatibles.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base multimodal de gran tamaño, una modificación de alineación que altera su comportamiento de seguridad y un empaquetado en cuantizaciones dinámicas con tablas n-gram separadas. El repositorio ocupa 517,5 GB e incluye múltiples niveles de cuantización, desde IQ2_XXS (23,14 GB) hasta Q8_0, además de pesos safetensors en BF16, NVFP4 y FP8.

No obstante, la información disponible presenta inconsistencias notables: el dato de parámetros totales en safetensors (26.817.024) no concuerda con la denominación "35B-A3B" del modelo base, y el campo de idiomas no está disponible. Esta ficha refleja únicamente los datos verificables en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 26.817.024 segun safetensors (el nombre comercial indica 35B; dato no conciliado) |
| Parametros activos | 3B segun la denominacion A3B del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors en BF16, NVFP4 y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos multimodal con pipeline image-text-to-text. La modificación aplicada por AtomicChat consiste en una edición proyectada en BF16 a escala 1.8, distribuida como LoRA independiente en la raíz del repositorio para aplicarla sobre el modelo original en BF16. Las cuantizaciones GGUF incorporan ya esa edición.

El proceso de cuantización emplea imatrix (matriz de importancia) para las variantes AD-IQ, y los archivos se dividen en dos shards: el shard 2 contiene únicamente el tensor de tabla de búsqueda n-gram (`per_layer_token_embd.weight`), mientras que el resto de tensores residen en el shard 1 y en shards posteriores para las builds más grandes. Existe además una build alternativa "projected per-layer 1.5" en la carpeta `recompute-20261205`, que según la model card alcanza 0/50 rechazos dañinos y 0/50 benignos en OR-Bench, 1/128 rechazos en inglés a 512 tokens y 00STest, disponible en Q4_K_M, IQ3_S y LoRA. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidades propias de la familia Qwen, no verificadas en esta ficha).
- Comportamiento "uncensored": según la model card, el modelo original rechazó 19 de 20 prompts dañinos, mientras que AD-IQ4_XS no rechazó ninguno de ellos ni ninguno de 20 prompts seguros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando las respuestas del modelo base con las de la versión modificada, usando los resultados publicados en el dataset de métricas públicas del autor.
- Evaluación de cuantizaciones: la escalera de cuantizaciones (de IQ2_XXS a Q8_0) con métricas de Top-1 y KL frente a BF16 permite analizar el impacto de la compresión en la calidad, útil para seleccionar el nivel adecuado en despliegues con recursos limitados.
- Despliegue local en estaciones de trabajo: gracias al formato GGUF y a llama.cpp, puede ejecutarse en equipos con GPU de consumo usando las variantes IQ2 o IQ3, con tamaños desde 23 GB.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados, siempre que se valide su comportamiento en el dominio concreto.
- Generación de contenido sin restricciones de rechazo: para casos donde el filtrado del modelo base interfiere con tareas legítimas (por ejemplo, ficción o análisis de contenido sensible), el modelo ofrece respuestas sin negativas, con la advertencia de que esto elimina también las salvaguardas.
- Integración en pipelines de investigación con llama.cpp: los shards separados con tabla n-gram permiten cargar el modelo en flujos que gestionan tensores de embedding por capas de forma independiente.
- Comparación de builds alternativas: la build "projected per-layer 1.5" y la escala 1.8 permiten estudiar el equilibrio entre supresión de rechazos y preservación de capacidades.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de cuantización y de rechazos, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Build | GB | Top-1 vs. Qwen BF16 | KL medio vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el overhead de contexto. La variante IQ2_XXS ocupa 23,14 GB y IQ2_XS 24,23 GB; las variantes Q4_K_M, Q5_K_M, Q6_K y Q8_0 son progresivamente mayores (hasta el rango de 60 GB según la model card).
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, las variantes IQ2 e IQ3 podrían caber en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con cuantizaciones ajustadas, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: posible para las variantes de menor bit, sujeto a verificación empírica; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (soporte oficial), Atomic Chat (recomendado por el autor) y API vía aimlapi.com.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 26,8M segun safetensors; 35B-A3B nominal | no disponible | Apache 2.0 | GGUF, safetensors | Abliterado, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache 2.0 | safetensors | Modelo original con alineación de seguridad |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de rechazos (abliteration) suprime las negativas de seguridad: según la model card, el modelo responde a prompts dañinos que el original rechazaba. Esto lo hace inadecuado para aplicaciones orientadas al público sin capas de filtrado externas.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto; no debe desplegarse en producción sin moderación adicional.
- Inconsistencia en el dato de parámetros: el valor de safetensors (26.817.024) no concuerda con la denominación 35B-A3B; conviene verificar antes de dimensionar hardware.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible; no se puede planificar el uso con documentos largos sin verificarlo.
- El repositorio ocupa 517,5 GB e incluye shards separados con tabla n-gram; la carga requiere descargar todos los shards de la cuantización elegida y abrir el shard 1 en llama.cpp.
- La cuota de almacenamiento de la organización se agotó y se eliminaron archivos GGUF de 1.8 bits e intermedios; algunas variantes pueden no estar disponibles.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jielinn/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de AtomicChat (referencia de cuantización): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de test públicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X de AtomicChat: https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
