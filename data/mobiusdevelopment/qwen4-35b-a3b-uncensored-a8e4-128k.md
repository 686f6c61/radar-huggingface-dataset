# MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K

## Resumen

Qwen4-35B-A3B-Uncensored-A8E4-128K es una cuantización GGUF de precisión mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con capacidades multimodales (texto e imagen). Lo publica MobiusDevelopment partiendo de la edición abliterada de Kujira, que a su vez deriva de los ficheros GGUF de unsloth sobre los pesos originales de Qwen. El objetivo declarado es doble: eliminar los rechazos del modelo original mediante la técnica CHiPS y comprimir el modelo para que quepa íntegramente en una única GPU de 24 GB manteniendo una ventana de contexto de 128K tokens.

La innovación principal es la estrategia de cuantización "A8E4": las capas de atención, las capas de atención lineal (SSM), las hyper-connections, los expertos compartidos y los embeddings se mantienen en Q8_0, mientras que solo los expertos enrutados (256 expertos, 8 activos por token) se cuantizan a Q4_K. El fichero pesa 40,5 GiB, pero 20,3 GiB corresponden a la tabla de embeddings n-gram por capa, que es una tabla de búsqueda residente en RAM del sistema y no consume VRAM.

Es relevante para desarrolladores que necesitan un modelo MoE multimodal grande con contexto largo en hardware de consumo, y que además quieren un comportamiento sin rechazos para tareas de red teaming, investigación de seguridad o generación creativa sin restricciones. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (SSM), hyper-connections, capa MTP (nextn) y tabla de embeddings n-gram por capa |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | 3 B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | A8E4: Q8_0 en atención, SSM, hyper-connections, expertos compartidos y embeddings; Q4_K en expertos enrutados. Proyector de visión en Q8_0 |
| Idiomas soportados | No disponible (la model card no los detalla; el modelo base Qwen4 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (40,5 GiB el modelo + 586 MB el proyector de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 56,4 B de parámetros totales y 3 B activos, que combina capas de atención clásica con capas de atención lineal (SSM), hyper-connections y una tabla de embeddings n-gram por capa (per_layer_token_embd) que actúa como tabla de búsqueda. Incluye además una capa MTP (nextn) para decodificación especulativa y un proyector de visión para entrada image-text-to-text. Los detalles de entrenamiento del base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La edición CHiPS (Causal Head-isolated Projection Steering) de Kujira reduce los rechazos sin entrenamiento: elimina una dirección del output de atención de siete capas y una cabeza en una octava. El resto de tensores, incluido el router, todos los expertos, la capa MTP y la tabla de embeddings, son idénticos byte a byte a los de unsloth. Esta build A8E4 se recuantiza desde el Q8_0 de CHiPS con llama-quantize (llama.cpp b12992) usando `--tensor-type ffn_{gate,up,down}_exps=Q4_K` y sin imatrix. Según Kujira, el abliterado multiplica por cinco la longitud de las respuestas y eleva la perplejidad un 4,4 % de media (9,5 % en japonés).

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 128K tokens.
- Modo thinking (etiquetas think) heredado del modelo base.
- Tool calling / function calling, con soporte de plantilla Jinja en llama-server.
- Razonamiento agéntico multi-paso y decodificación especulativa mediante la capa MTP (no probada en esta build).
- Visión: entrada image-text-to-text mediante el proyector mmproj Q8_0.
- Capacidades multilingües heredadas del base Qwen4 (idiomas concretos no detallados).
- Comportamiento sin rechazos (uncensored) en solicitudes que el original declina.
- Generación de código y matemáticas (sin benchmarks publicados para esta build).

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo responde a solicitudes que el original rechaza, lo que permite probar filtros, clasificadores y políticas de moderación con entradas adversarias reales sin que el modelo se auto-censure.
- Investigación sobre alineación y abliteración: comparar el comportamiento del base frente a la edición CHiPS en las mismas peticiones para medir el efecto de la eliminación de direcciones en capas concretas.
- Asistente multimodal en una sola GPU de 24 GB: procesar capturas de pantalla, diagramas o documentos escaneados junto con texto largo gracias al proyector de visión y a los 128K de contexto.
- Análisis de repositorios y codebases extensas: con 128K tokens y recuperación verificada a 125K, se puede cargar un módulo completo de C++ o Python y pedir refactorizaciones o auditorías sin trocear el contexto.
- Generación creativa sin restricciones: ficción, guiones o narrativa con violencia o lenguaje explícito, donde los filtros del modelo original degradan la salida.
- Formación en ciberseguridad: simulación de correos de phishing para programas de concienciación o escenarios de respuesta a incidentes, con la advertencia de que el contenido generado debe revisarse.
- Despliegue local con Ollama o llama.cpp: prototipado rápido en estaciones de trabajo con RTX 3090/4090, sin depender de APIs externas ni de cuotas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMLU-Pro) para esta build. La model card indica explícitamente que no se han medido. Sí se aportan métricas de fidelidad de cuantización y de velocidad:

| Metrica | A8E4 | Q4_K_M |
|---|---|---|
| Divergencia KL media (vs CHiPS Q8_0) | 0,025 | 0,180 |
| Divergencia KL percentil 99 | 0,54 | 3,56 |
| Cambio de perplejidad | +1,3 % | +9,4 % |
| Mismo token top-1 | 97,4 % | 93,4 % |

| Metrica de velocidad (RTX 3090 Ti 24 GB, Ollama 0.40.21, FA on, KV q8_0, 128K) | Valor |
|---|---|
| Generación en prompts cortos | ~116 tok/s |
| Generación a 125K tokens de contexto | 61 tok/s |
| Procesamiento de prompt (media sobre 125K) | ~3.500 tok/s |
| VRAM en uso con visión | 23,8 GB (20,4 GB del modelo) |
| Recall a contexto completo | Correcto en 124.974 tokens |

## Requisitos de hardware

- VRAM: 24 GB para 128K de contexto con todas las capas en GPU; 20,4 GB corresponden al modelo y el resto a caché KV y buffers.
- RAM del sistema: ~21 GB libres para la tabla de embeddings n-gram por capa, que reside fuera de la VRAM.
- Almacenamiento: SSD obligatorio; desde disco duro la generación cae a 20-65 tok/s porque la tabla se lee del fichero unas pocas filas por token.
- GPU recomendadas: RTX 3090, RTX 3090 Ti, RTX 4090, RTX 5090 (24 GB o más). En A100/H100 cabe con holgura pero no es el objetivo de la build.
- Cabe en GPU de consumo de 24 GB; no cabe en tarjetas de 16 GB o menos sin offload parcial.
- Despliegue: llama.cpp b12992 o superior, Ollama 0.40.21 o superior (arquitectura qwen4exp). Compatible con endpoints.
- Ajustes: batch size 512 (no 2048, que llena el buffer de cómputo en 24 GB y hunde la generación); flash attention on; caché KV q8_0; `-ngl 99`.
- Muestreo recomendado: temperatura 0,6, top_p 0,95, top_k 20, min_p 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-A8E4-128K | 56,4 B totales / 3 B activos | 128K | A8E4 (Q8_0 + Q4_K) | Apache 2.0 | Sin rechazos, visión, 24 GB |
| Qwen4-35B-A3B (original) | 56,4 B totales / 3 B activos | 128K | Q8_0 y otras | Apache 2.0 | Con rechazos, referencia de calidad |
| Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF | 56,4 B totales / 3 B activos | 128K | Q8_0 y otras | Apache 2.0 | Sin rechazos, sin comprimir a A8E4 |
| MobiusDevelopment/Qwen4-35B-A3B-A8E4-128K | 56,4 B totales / 3 B activos | 128K | A8E4 | Apache 2.0 | Misma build sin abliterar |

## Limitaciones y advertencias

- El abliterado elimina rechazos pero no corrige sesgos: el modelo puede producir contenido dañino, ilegal o sesgado. La responsabilidad de uso recae en el usuario.
- La perplejidad sube un 4,4 % de media respecto al original (9,5 % en japonés) y las respuestas son aproximadamente cinco veces más largas, lo que encarece la inferencia.
- Riesgo de alucinación inherente al modelo base; no hay benchmarks de fiabilidad para esta build.
- La receta de CHiPS es un preview no publicado; no hay garantías de estabilidad entre versiones.
- La cuantización A8E4 introduce un +1,3 % de perplejidad frente al Q8_0 de CHiPS, aceptable pero no nulo.
- El rendimiento depende críticamente del SSD y de no desbordar la VRAM: si se derrama a memoria compartida, la generación cae por debajo de 50 tok/s.
- Batch size 2048 rompe el rendimiento en 24 GB; hay que usar 512.
- La decodificación especulativa con la capa MTP no se ha probado.
- CHiPS no modifica la parte de visión; el comportamiento multimodal es el del base.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales; revisar antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K
- Ollama (uncensored): https://ollama.com/MobiusDevelopment/Qwen4-35B-A3B-Uncensored-A8E4-128K
- Ollama (no uncensored): https://ollama.com/MobiusDevelopment/Qwen4-35B-A3B-A8E4-128K
- Modelo base CHiPS: https://huggingface.co/Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Proyector de visión: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
