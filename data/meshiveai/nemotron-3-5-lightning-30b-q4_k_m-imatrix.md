# MESHIVEAI/Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix

## Resumen

Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de tipo mixto de expertos (MoE) desarrollado por NVIDIA, publicado originalmente en precisión BF16 bajo la licencia OpenMDW 1.1. La ficha que nos ocupa, MESHIVEAI/Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix, es una cuantización GGUF realizada por Meshive con una matriz de importancia (imatrix) calculada sobre Wikitext-2, pensada para ejecución local con llama.cpp y Ollama. El modelo base emplea una arquitectura híbrida denominada `nemotron_h_moe`, que combina capas Mamba-2, capas MoE y capas de atención en una proporción poco habitual: solo 6 de las 52 capas son de atención.

El interés de esta versión reside en su eficiencia: de los 31.600 millones de parámetros totales, solo unos 3.200 millones se activan por token gracias al enrutamiento top-6 sobre 128 expertos (más uno compartido). Esto permite que, pese a ocupar 23,68 GiB en disco, cada token generado lea únicamente unos 2,32 GiB de pesos. La ventana de contexto alcanza 1.048.576 tokens (1M), y el coste de caché KV es bajo porque solo las 6 capas de atención mantienen estado creciente; las 23 capas Mamba-2 conservan un estado fijo de aproximadamente 48 MiB.

La cuantización no es un Q4_K_M estándar: por restricciones de alineación de llama.cpp (hidden size 2688 y anchura de experto 1856 no son múltiplos de 256), la mayor parte del archivo cae en Q5_0 y Q8_0, resultando en unos 6,2 bits por peso efectivos. Es relevante para desarrolladores que necesiten un modelo MoE de contexto muy largo en una GPU de 32 GB, con licencia permisiva para uso comercial y soporte de tool calling y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` híbrida: 52 capas (23 Mamba-2, 23 MoE, 6 atención) |
| Parametros totales | 31,6 B (32.913.266.240 según safetensors del modelo base) |
| Parametros activos | 3,2 B por token (MoE con 128 expertos, top-6, 1 compartido); capa MTP adicional de 1,3 B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M con imatrix; en la práctica Q5_0 ×116, Q8_0 ×26, Q4_K ×31, F16 ×1, F32 ×243 (≈6,2 bits/peso) |
| Idiomas soportados | Inglés, español, francés, alemán, italiano, japonés (según model card); los tags de Hugging Face indican en y ko |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (archivo único de 23,68 GiB / 25.430.739.744 bytes) |

## Arquitectura y entrenamiento

La arquitectura `nemotron_h_moe` es híbrida y poco convencional. De las 52 capas, 23 son Mamba-2 (modelos de espacio de estados con estado recurrente fijo), 23 son capas MoE con 128 expertos enrutados mediante top-6 más un experto compartido, y solo 6 son capas de atención clásica. El vocabulario es de 131.072 tokens. Esta distribución reduce drásticamente el coste de la caché KV en contextos largos: solo las capas de atención generan estado creciente (2 cabezas KV × 128 dimensiones, 6 KiB por token en F16), mientras que las capas Mamba-2 mantienen un estado de aproximadamente 48 MiB independiente de la longitud del contexto. El modelo incorpora además una capa MTP (multi-token prediction) de 1,3 B, habitualmente asociada a decodificación especulativa.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card de la cuantización solo documenta el proceso de cuantización: conversión a F16 GGUF con `convert_hf_to_gguf.py`, cuantización con `llama-quantize` en modo Q4_K_M e imatrix calculada sobre 604 fragmentos de Wikitext-2 (train) sobre los pesos F16, ejecutada en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. La imatrix queda embebida en los metadatos del GGUF (`quantize.imatrix.*`). Los pesos del router MoE no se cuantizan.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida en el GGUF.
- Razonamiento con delimitadores de tipo thinking (etiquetas think) y modo de razonamiento, según la model card.
- Tool calling / function calling, preservado mediante la plantilla de chat nativa; se desaconseja forzar plantillas legacy.
- Capacidades multilingües declaradas en inglés, español, francés, alemán, italiano y japonés.
- Procesamiento de contextos muy largos (hasta 1M tokens) con coste de memoria contenido.
- Predicción multi-token (capa MTP) orientada a decodificación especulativa.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, manteniendo un consumo de KV bajo gracias a las capas Mamba-2.
- Asistentes de código en local: la activación de solo 3,2 B parámetros por token permite generar código con latencia razonable en una GPU de 32 GB, integrándose en editores o pipelines de CI/CD mediante el servidor OpenAI-compatible de llama.cpp.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y tool calling para consultar sistemas internos (pedidos, tickets), desplegable on-premise por la licencia OpenMDW 1.1.
- Agentes autónomos con razonamiento multi-paso: el modo de razonamiento y el soporte de function calling permiten encadenar llamadas a herramientas en flujos de automatización.
- Procesamiento multilingüe de documentación: resumen y traducción entre inglés, español, francés, alemán, italiano y japonés en un único modelo.
- Inferencia en clústeres modestos: al caber en una RTX 5090 de 32 GB o en una RTX PRO 6000 Blackwell, resulta adecuado para equipos que no disponen de A100/H100 y necesitan un MoE de calidad con contexto largo.
- Generación aumentada por recuperación (RAG) sobre corpus masivos: la ventana de 1M tokens permite inyectar muchos fragmentos recuperados sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente describe el procedimiento para medir la degradación frente a BF16 mediante perplejidad y divergencia KL (`llama-perplexity --kl-divergence-base`), pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- Pesos: 23,68 GiB; una GPU de 24 GB no es suficiente.
- VRAM estimada según contexto (según la model card): 32k ≈ 23,9 GiB; 128k ≈ 24,5 GiB; 256k ≈ 25,2 GiB; 1M ≈ 29,7 GiB (≈26,9 GiB con caché KV en q8_0).
- Añadir 1–2 GiB para contexto CUDA y buffers de cómputo, según el tamaño de batch.
- GPU recomendadas: RTX 5090 (32 GB) o RTX PRO 6000 Blackwell (96 GB) para contexto completo; para 1M tokens usar `--cache-type-k q8_0 --cache-type-v q8_0` con flash attention.
- No cabe en GPUs de consumo de 24 GB o menos (RTX 4090, 3090).
- Despliegue: llama.cpp (`llama-cli`, `llama-server` con API OpenAI-compatible) y Ollama; se requiere una build con soporte nativo del kernel MoE de Nemotron.
- Throughput: no disponible. Como referencia estructural, cada token generado lee unos 2,32 GiB de pesos (los 6 expertos enrutados más las capas compartidas), aproximadamente una décima parte del archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B (esta cuantización) | 31,6 B | 3,2 B | 1M | OpenMDW 1.1 | GGUF Q4_K_M/imatrix |
| Nemotron-3.5-Lightning-30B-A3B BF16 (base) | 31,6 B | 3,2 B | 1M | OpenMDW 1.1 | safetensors BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; los datos de rendimiento de alternativas no están disponibles.

## Limitaciones y advertencias

- La cuantización no es un Q4_K_M real: el 68 % del archivo por tamaño es Q5_0 y el 31 % Q8_0, con menos del 1 % en Q4_K. El tamaño efectivo (≈6,2 bits/peso) es mayor de lo que sugiere el nombre.
- Los pesos del router MoE no están cuantizados, lo que incrementa ligeramente el tamaño frente a una cuantización convencional.
- Existe degradación de calidad respecto a BF16; la model card propone medirla con perplejidad y divergencia KL, pero no aporta cifras.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad.
- Idiomas: la model card declara seis idiomas, pero los tags de Hugging Face indican solo inglés y coreano; conviene validar el rendimiento en español antes de producción.
- Licencia OpenMDW 1.1: es necesario revisar el archivo `LICENSE` incluido para los términos completos y el aviso de copyright de NVIDIA; no se garantiza uso comercial sin leerlo.
- Requiere builds recientes de llama.cpp con kernel MoE nativo de Nemotron; versiones antiguas pueden fallar o degradar el rendimiento.
- Forzar plantillas de chat legacy puede romper el tool calling y los delimitadores de razonamiento.
- El contexto de 1M tokens exige configuración específica de caché KV (q8_0) y flash attention; sin ella no cabe en 32 GB.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/MESHIVEAI/Nemotron-3.5-Lightning-30B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- GPU Pods de Meshive: https://meshive.ai/pods
- Repositorio de llama.cpp (referenciado en la model card): no disponible como enlace explícito
- Paper, blog o demo oficial: no disponible en la información proporcionada
