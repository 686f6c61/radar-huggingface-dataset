# dank02/DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI es una cuantización independiente en EXL3 (formato de exllamav3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario dank02. Se trata de un modelo MoE de 89.361.271.634 parámetros totales (según los metadatos del Hub) con una ventana de contexto nativa de 1.048.576 tokens, cuantizado a una media de 2,43 bits por peso en el decodificador para poder ejecutarse en dos DGX Spark (GB10, 121,7 GB de memoria unificada cada uno) manteniendo el contexto completo de 1M.

El paquete ocupa 178,9 GB en el repositorio, repartidos en 36 shards safetensors de 166,8 GiB. La cuantización emplea el codebook `mul1` de EXL3 con calibración EAQ (250 filas × 2048 columnas), cabezales a 6 bits, torre de visión sin cuantizar en bf16 y el componente MTP (DSpark) a 4 bits uniformes. La tabla Engram de 189 GB del modelo base no se incluye y debe descargarse por separado.

Su relevancia radica en que demuestra que un modelo MoE de casi 90.000 millones de parámetros con contexto de 1M puede servirse en hardware de escritorio de gama alta (dos DGX Spark) con decodificación especulativa activa, alcanzando 58,4 tok/s en un solo stream y 140,9 tok/s agregados con cuatro streams. Es un artefacto orientado a un stack de despliegue muy concreto (TensorFold TP=2 sobre exllamav3), no un modelo genérico listo para usar en cualquier runtime.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), etiqueta `deepseek_v41`; incluye torre de visión y componente MTP (DSpark) |
| Parámetros totales | 89.361.271.634 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | EXL3 (exllamav3), codebook `mul1`, 2,43 bits medios en decodificador; cabezales a 6 bits; MTP a 4 bits; visión en bf16 (16 bits); Engram en FP8 original sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (36 shards, 166,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con arquitectura `deepseek_v41`, que incluye atención MLA (multi-head latent attention), expertos compartidos y enrutados, una torre de visión y un componente MTP (Multi-Token Prediction) denominado DSpark que actúa como modelo borrador para decodificación especulativa. También incorpora tablas Engram (n-gram embeddings) de 189 GB en FP8 que el modelo base distribuye en los shards 47 y 48.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: los pesos y la arquitectura son de DeepSeek y el proceso de cuantización se realizó con `convert.py` de exllamav3 v1.7.2 sobre la versión FP8 del modelo base. Los parámetros del proceso fueron `-b 2.4 -hb 6 -mb 4 -hq 2 -vb 16 -ss 8192`, con codebook `mul1` y calibración EAQ de 250 filas × 2048 columnas. El bitrate medido en el paquete final es de 2,50 bpw en la mayoría de capas (2,00 en las capas intermedias de baja sensibilidad), 6,0 en expertos compartidos y atención/cabezales, y 4,0 en los expertos MTP. La conversión tardó 2 días, 6 horas y 50 minutos en una DGX Spark (GB10, sm_121, aarch64).

Un detalle técnico destacable: la opción `-hq 2` promovió los `shared_experts` de las tres capas MTP a 8 bpw mientras los expertos enrutados MTP quedaban a 4 bpw, una mezcla (`k2Range(8, 16)`) que el motor dsv41 de TensorFold no soporta (solo tiene instancias `{8,8}`, `{2,10}` y `{2,12}`). El autor resolvió esto recuantizando el componente MTP aislado a 4 bpw uniformes e insertando sus 4.836 tensores en los shards 35 y 36, manteniendo el conjunto de claves y el índice. Tras el parche, las comprobaciones de anchura (`mtp 0/1/2 gu: k2 8..8`) pasan y las drafts funcionan con una tasa de aceptación de 0,57.

## Capacidades

- Generación de texto y razonamiento en contexto largo, con ventana nativa de 1.048.576 tokens.
- Capacidad multimodal: el paquete incluye la torre de visión en bf16 sin cuantizar.
- Decodificación especulativa mediante el componente MTP (DSpark), con profundidad máxima de 5 y aceptación medida de 0,57.
- Memoria de n-gramas (Engram) disponible si se descargan los shards 47 y 48 del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): el benchmark se ejecutó con thinking desactivado, lo que indica que existe la opción, pero no hay documentación adicional.

## Casos de uso

- Atención al cliente con historial extenso: la ventana de 1M tokens permite mantener conversaciones multi-turno con documentos o historiales completos sin truncar, algo útil en soporte técnico o legal donde el contexto acumulado es grande.
- Análisis de repositorios y código a gran escala: con 1M de contexto se puede cargar un repositorio mediano completo y hacer preguntas sobre él; la torre de visión añade capacidad de leer capturas o diagramas.
- Procesamiento de documentos largos con imágenes: informes, contratos o expedientes con figuras, combinando la ventana de 1M con la torre de visión sin cuantizar.
- Despliegue en infraestructura de escritorio de gama alta: el paquete está dimensionado para dos DGX Spark, lo que permite servir un MoE de 89.000 millones de parámetros sin depender de clústeres con A100/H100.
- Servicio multiusuario con batching: con cuatro streams se alcanzan 140,9 tok/s agregados, adecuado para un equipo pequeño que comparte un endpoint de inferencia.
- Evaluación de cuantizaciones y recetas de despliegue: el repositorio documenta el proceso completo (receta de conversión, parche MTP, benchmarks), lo que lo convierte en referencia para equipos que quieran replicar el pipeline con otros modelos.
- Generación especulativa en producción: el componente MTP ya está integrado y con aceptación medida, por lo que puede activarse para reducir latencia en cargas de decodificación interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no hay número de KL frente a la fuente FP8 y que debe considerarse no medido hasta que se publique uno.

Sí hay mediciones de rendimiento del propio despliegue (dos DGX Spark, TensorFold TP=2, contexto de 1M por stream, pool KV MLA FP8 compartido de 1,5M tokens, PARALLEL=4, thinking off, T=0, drafts activadas):

| Métrica | Medido (drafts activadas) | Referencia (drafts desactivadas) |
|---|---|---|
| Decode, 1 stream | 58,4 tok/s (TTFT 0,21 s) | 42,7 tok/s |
| Decode, 2 streams | 90,5 tok/s agregados (46,0 por stream) | 70,5 tok/s |
| Decode, 4 streams | 140,9 tok/s agregados (35,9 por stream) | 115,9 tok/s |
| Aceptación de drafts | 0,57 aceptadas / enviadas | no aplica |
| Errores en benchmark | 0 | no disponible |

| Métrica de prefill | Medido |
|---|---|
| Prefill 2K | 2.433 tok/s (TTFT 0,81 s) |
| Prefill 8K | 2.850 tok/s (TTFT 2,76 s) |
| Prefill 32K | 2.968 tok/s (TTFT 10,58 s) |

## Requisitos de hardware

- VRAM estimada: el paquete pesa 166,8 GiB en shards safetensors; el autor indica que no cabe en una sola DGX Spark y está diseñado para dos (121,7 GB de memoria unificada cada una).
- GPU recomendadas: dos DGX Spark (GB10, sm_121, aarch64) con TensorFold TP=2. No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual por el tamaño del paquete (166,8 GiB) y la necesidad de dos nodos.
- Opciones de despliegue: TensorFold (`dsv41-serve`, kernels CUDA, transporte RoCE) con la receta de dos DGX Spark del repositorio MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks; el formato es EXL3, propio de exllamav3, por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,21 s en decode con 1 stream; 58,4 tok/s en 1 stream, 90,5 tok/s agregados en 2 streams y 140,9 tok/s agregados en 4 streams. Prefill de 2.433 a 2.968 tok/s según longitud de entrada.
- Requisito adicional: descargar los shards 47 y 48 del modelo base (~189 GB) para las tablas Engram, que no están en este repositorio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de ~90.000 millones con contexto de 1M) ni sus resultados, por lo que no se puede construir una comparativa con cifras verificables.

## Limitaciones y advertencias

- No hay medición de calidad (KL frente a la fuente FP8): el autor lo declara explícitamente. La degradación introducida por la cuantización a 2,43 bpw es desconocida.
- Dependencia de un stack muy específico: requiere TensorFold y exllamav3, con parches del motor (0001-0110) y una receta de dos DGX Spark. No es portable a otros runtimes sin trabajo adicional.
- No cabe en una sola máquina: necesita dos DGX Spark con transporte RoCE; el despliegue en otras configuraciones no está documentado.
- Las tablas Engram (189 GB) no están incluidas y deben descargarse del modelo base; sin ellas el modelo pierde la componente de n-gram embeddings.
- El componente MTP fue recuantizado a mano (4 bpw uniformes) para sortear una incompatibilidad del motor; es una modificación del autor, no del modelo base.
- La torre de visión está en bf16 sin cuantizar, lo que consume memoria adicional frente al resto de componentes.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones de fiabilidad publicadas.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia MIT heredada del modelo base, sin restricciones comerciales conocidas, pero conviene verificar los términos del modelo base de DeepSeek antes de uso en producción.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dank02/DeepSeek-V4.1-Flash-1214-EXL3-2.4bpw-DankAI
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta de cuantización: https://github.com/dank0296/spark-quant-lab/tree/main/recipes/deepseek-v4.1-flash-1214-2.4bpw-2x-spark
- Receta de despliegue en dos DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Motor de cuantización exllamav3: https://github.com/turboderp-org/exllamav3
- Perfil del autor de TensorFold: https://github.com/ashhart
