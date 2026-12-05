# Avifenesh/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario Avifenesh para su despliegue en GPUs Blackwell (RTX 50-series y superiores). El modelo original es un transformer de mezcla de expertos (MoE) con 56.800 millones de parámetros totales, de los que aproximadamente 3.000 millones se activan por token, y capacidades multimodales de imagen-texto. Esta variante reduce el peso en disco de 114 GB en BF16 a 43 GB mediante cuantización NVFP4 de los pesos de los expertos, manteniendo en BF16 todo lo que atraviesa cada token.

El interés de esta ficha radica en que es un ejemplo de cuantización selectiva orientada a producción: los expertos MoE (unos 60 GiB en BF16) se comprimen a 4 bits porque cada token solo activa 8 de los 256 expertos por capa, mientras que atención, capas de estado Gated DeltaNet, expertos compartidos, router y cabeza de salida permanecen en 16 bits porque sus errores se acumulan capa a capa. El resultado es un checkpoint que cabe en una GPU de 24 GB y que declara explícitamente W4A16 (pesos a 4 bits, activaciones a 16 bits).

La relevancia actual es doble: por un lado, demuestra que un MoE de casi 57.000 millones de parámetros puede servirse en hardware de consumo con pérdida medible y acotada (KL de 0,043 en prosa y 0,030 en código frente al modelo BF16); por otro, publica la receta completa de construcción, servicio y medición, lo que permite reproducir y auditar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de estado Gated DeltaNet (modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (8 de 256 expertos por capa, 40 capas) |
| Longitud de contexto | Clase 128k (según las mediciones del autor) |
| Tipos de cuantizacion | NVFP4 (expertos), BF16 (capas densas, atención, estado, router, cabeza), FP8 (tabla de embeddings n-gram), W4A16 declarado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout para SGLang y vLLM); existe variante GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, cada una con 256 redes de expertos de las que un token activa 8, más expertos compartidos y un router. Incorpora capas de estado Gated DeltaNet, lo que lo sitúa en la familia de arquitecturas híbridas entre atención y modelos de estado. El pipeline declarado es image-text-to-text, por lo que incluye un proyector de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación de esta variante es la estrategia de cuantización. Los expertos se almacenan en NVFP4, formato de coma flotante de 4 bits que las GPUs Blackwell multiplican de forma nativa, con bloques de 16 pesos y una escala por bloque. La elección de escalas combina búsqueda de escala por bloque, una matriz de importancia medida sobre 400 fragmentos de texto y código, y una escala potencia de dos por experto para alinear los rangos con el formato de escala de 8 bits. Los pesos de los expertos se cuantizaron una sola vez con el cuantizador NVFP4 de llama.cpp y se copiaron bit a bit en todos los layouts publicados. La tabla de embeddings n-gram de 20.500 millones de valores se guarda en FP8 (19,1 GiB) y se mantiene en memoria de sistema o disco, no en la GPU. El repositorio incluye además una cabeza de borrador MTP para decodificación especulativa en la variante GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de clase 128k.
- Razonamiento y matemáticas (heredado del modelo base, sin benchmarks publicados en esta ficha).
- Generación de código, con degradación medida frente al BF16 concentrada en C++ (KL 0,030 en SGLang BF16 dense).
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de visión incluido en la variante GGUF).
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Decodificación especulativa mediante cabeza MTP en la variante GGUF.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en una única GPU de 24 GB: el checkpoint de 43 GB en disco y los expertos en NVFP4 permiten servir el modelo en una RTX 5090 Laptop o similar, algo inviable con los 114 GB en BF16.
- Asistencia conversacional de contexto largo: la ventana de clase 128k permite mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Generación de código en pipelines de CI/CD: la variante Flare con capas densas en BF16 conserva KL de 0,042 en código y top-1 de 96,6%, adecuada para autocompletado y revisión de parches.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas y páginas escaneadas junto a texto.
- Servicio multi-sesión en vLLM o SGLang: con 4 sesiones concurrentes el autor mide entre 175 y 224 tok/s según variante, útil para atender varios usuarios por GPU.
- Experimentación e investigación en cuantización: la receta publicada (búsqueda de escala, matriz de importancia, escala potencia de dos) sirve como referencia reproducible para cuantizar otros MoE.
- Despliegue en llama.cpp para entornos sin GPU Blackwell: la variante GGUF con cabeza MTP permite inferencia en CPU o GPUs no Blackwell manteniendo los mismos expertos cuantizados.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad frente al modelo BF16 (KL y top-1) y velocidad medida en una RTX 5090 Laptop de 24 GB:

| Variante | KL prosa | KL código | Top-1 prosa | Top-1 código | Tok/s 1 sesión | Tok/s 4 sesiones |
|---|---|---|---|---|---|---|
| Flare, BF16 dense | 0,049 | 0,042 | 92,1% | 96,6% | 94 | 175 |
| Flare, MXFP8 dense | 0,059 | 0,082 | 91,2% | 95,8% | 120 | 203 |
| SGLang, BF16 dense (este repo) | 0,043 | 0,030 | 90,1% | 96,9% | en medición | en medición |
| SGLang, MXFP8 dense | 0,044-0,052 | 0,041-0,064 | 89,1% | 97,9% | 83 | 182 |
| llama.cpp, GGUF | 0,044-0,047 | 0,029-0,036 | 87% | 97,9% | 99-102 | 196-204 |
| Referencia: expertos 4 bits con activaciones 4 bits en Flare | 0,083 | 0,092 | 89,2% | 95,5% | 117 | 224 |

Las filas Flare son medias de seis arranques de servidor sobre 1.116 posiciones; las de SGLang y llama.cpp son un único arranque sobre un subconjunto de 288 posiciones, por lo que el autor advierte que deben leerse con cautela.

## Requisitos de hardware

- VRAM estimada: 24 GB para servir el modelo completo en una GPU Blackwell; los expertos NVFP4 ocupan 16,9 GiB y las capas densas BF16 unos 2,7 GiB, con la tabla de embeddings FP8 (19,1 GiB) en memoria de sistema o disco.
- GPUs recomendadas: RTX 5090 (incluida la versión Laptop), RTX 5080, y GPUs de datacenter Blackwell (B200, GB200) para mayor throughput. Las GPUs sin soporte nativo de NVFP4 requerirían conversión en tiempo de ejecución.
- Cabe en GPU de consumo: sí, en RTX 50-series con 24 GB o más.
- Opciones de despliegue: SGLang y vLLM (layout de este repositorio), Flare de NVIDIA (variantes específicas), llama.cpp (variante GGUF con cabeza MTP).
- Latencia y throughput: 83-120 tok/s en una sesión y 175-224 tok/s con 4 sesiones según variante y motor, medidos en RTX 5090 Laptop.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 56,8B totales, ~3B activos | clase 128k | apache-2.0 | Hugging Face | Referencia de fidelidad; 114 GB, no cabe en 24 GB |
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B totales, ~3B activos | clase 128k | apache-2.0 | Hugging Face | 43 GB, servible en 24 GB Blackwell, W4A16 |
| Qwen4-35B-A3B-NVFP4-MXFP8-SGLang | 56,8B totales, ~3B activos | clase 128k | apache-2.0 | Hugging Face | Capas densas a 8 bits, más rápido, mayor deriva en código |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF | 56,8B totales, ~3B activos | clase 128k | apache-2.0 | Hugging Face | Formato GGUF para llama.cpp, incluye proyector de visión |

No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado; la cuantización añade una deriva adicional medible (KL de 0,030-0,049 frente al BF16), que puede traducirse en mayor tasa de errores en generación libre.
- Limitaciones de contexto o idioma: la ventana es de clase 128k según el autor; no hay lista de idiomas soportados publicada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes de visión.
- Caveat de producción: las métricas de SGLang y llama.cpp proceden de un único arranque sobre 288 posiciones, no de la muestra completa de 1.116; el rendimiento real puede diferir.
- Dependencia de hardware: NVFP4 requiere GPUs Blackwell para multiplicación nativa; en otras GPUs el rendimiento y la fidelidad pueden degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- La variante MXFP8 es más rápida pero se aleja más del original en código (KL hasta 0,082 en Flare), por lo que no es recomendable para tareas sensibles a la corrección.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP8 para SGLang: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-SGLang
- Variante Flare BF16 dense: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-Flare
- Variante Flare MXFP8: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MXFP8-Flare
- Variante GGUF con MTP: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Receta de construcción y servicio: https://github.com/avifenesh/qwen4-flare-recipe
