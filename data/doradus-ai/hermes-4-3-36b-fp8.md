# Doradus-AI/Hermes-4.3-36B-FP8

## Resumen

Hermes-4.3-36B-FP8 es la version cuantizada a FP8 del modelo NousResearch/Hermes-4.3-36B, publicada por Doradus-AI el 7 de diciembre de 2025. Se trata de un transformer denso de 36.151.104.512 parametros basado en la arquitectura Seed-OSS de ByteDance (hidden size 5120, 80 cabezas de atencion, 8 KV heads con GQA, 64 capas) que reduce el peso del repositorio de aproximadamente 68 GB en BF16 a unos 36 GB en FP8, lo que permite desplegarlo en una sola GPU de 48 GB o mas.

El modelo conserva las capacidades del original: razonamiento hibrido mediante bloques think, tool calling nativo en formato Hermes con etiquetas tool_call, ventana de contexto declarada de 524.288 tokens y un enfoque de instruction following medido con RefusalBench (74,6 % segun la model card). Su interes practico radica en que mantiene esas capacidades con una huella de memoria casi la mitad menor, soporte nativo en vLLM y SGLang y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

Esto conviene tenerlo en cuenta: pese a la ventana declarada de 524K tokens, las recetas de despliegue incluidas en la propia model card usan `--max-model-len 16384`, y el autor solo documenta configuraciones viables hasta 64K-128K segun GPU. El modelo esta orientado unicamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Seed-OSS (ByteDance) |
| Parametros totales | 36.151.104.512 (36B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens declarados; recetas practicas de 16K a 128K segun VRAM |
| Tipos de cuantizacion | FP8 E4M3 peso y activaciones (W8A8, esquema FP8_DYNAMIC); lm_head en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 37,8 GB de repo |

Otros datos de arquitectura: hidden size 5120, 80 cabezas de atencion, 8 KV heads (GQA), 64 capas, intermediate size 27264 (27648 en la tabla de la model card), vocabulario de 155.136 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer denso con attention GQA (80 query heads y 8 KV heads), 64 capas y un vocabulario de 155.136 tokens, heredado de la arquitectura Seed-OSS de ByteDance. No es un modelo MoE: los 36B parametros se activan en cada paso, lo que explica el consumo de memoria constante. La cuantizacion se realizo con llmcompressor 0.12.2 (Neural Magic) bajo el esquema FP8_DYNAMIC, con precision FP8 E4M3 en pesos y activaciones y la capa lm_head excluida de la cuantizacion para preservarla en BF16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo describe las capacidades resultantes. La innovacion destacable de esta ficha concreta es la propia cuantizacion: FP8 dinamico que reduce el tamano en un 47 % (de 68 GB a 36 GB) con, segun el autor, perdida minima de calidad y soporte nativo en hardware Ada Lovelace, Hopper y Blackwell.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones.
- Razonamiento hibrido: bloques delimitados por etiquetas think para deliberacion cuando el prompt lo requiere, segun la model card.
- Tool calling y function calling nativos en formato Hermes, con etiquetas tool_call y parsers especificos (`--tool-call-parser hermes`) en vLLM.
- Razonamiento matematico y generacion de codigo: la model card cita MATH-500 con 93,8 % y rendimiento competitivo en AIME.
- RefusalBench de 74,6 %, presentado como el mejor entre modelos no "abliterated".
- Soporte de contexto largo hasta 524.288 tokens declarados, sujeto a la VRAM disponible.
- Compatible con APIs OpenAI (endpoints_compatible) mediante vLLM y SGLang.
- No se mencionan capacidades de vision, audio ni multilingues; el idioma declarado es unicamente el ingles.

## Casos de uso

- Atencion al cliente automatizada: con tool calling nativo y un parser Hermes integrado en vLLM, el modelo puede encadenar llamadas a funciones como consulta de pedidos o estados de cuenta en conversaciones multi-turno, usando hasta 16K tokens de contexto sin salir de una GPU de 48 GB.
- Agentes de automatizacion de tareas: las etiquetas think permiten separar razonamiento y accion en flujos multi-paso; la combinacion de tool calling y ventana larga es adecuada para agentes que consultan varias APIs antes de responder.
- Generacion de codigo en produccion: el modelo puede servir como backend compatible con OpenAI detras de un pipeline de CI/CD para revision, generacion de parches o documentacion, aprovechando la cuantizacion FP8 para reducir costes de inferencia.
- Analisis de documentos largos: la ventana declarada de 524K tokens (con 64K-128K practicos en A100-80GB/H100) permite resumir o extraer datos de informes extensos sin fragmentacion agresiva.
- Tutor o asistente de matematicas: los resultados citados en MATH-500 (93,8 %) respaldan su uso en resolucion guiada de problemas con razonamiento visible mediante bloques think.
- Asistentes con politica de rechazo controlada: el 74,6 % en RefusalBench lo hace adecuado para despliegues donde importa que el modelo rechace peticiones problematicas de forma consistente.
- Despliegue en infraestructura propia sin GPU de 80 GB: al caber en una RTX 6000 Ada de 48 GB con unos 20 tok/s, es una opcion para equipos que quieren un modelo instruction-following de gama alta en un solo nodo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los citados en la model card:

| Benchmark | Resultado | Notas |
|---|---|---|
| MATH-500 | 93,8 % | Citado en la model card |
| RefusalBench | 74,6 % | Mejor entre modelos no abliterated, segun el autor |
| AIME | Rendimiento competitivo | Sin cifra concreta en la informacion disponible |

No se han publicado resultados detallados de MMLU, HumanEval o GSM8K en la informacion disponible, ni tablas comparativas de la version FP8 frente al modelo BF16 original.

## Requisitos de hardware

- VRAM estimada: pesos de unos 36 GB en FP8 mas KV cache en FP16. Segun la model card: 4K tokens ~37 GB, 8K ~38 GB, 16K ~39 GB, 32K ~41 GB, 64K ~45 GB.
- GPU recomendadas: RTX 6000 Ada (48 GB) como monogpu recomendada con ~16K de contexto y ~20 tok/s; A100-80GB como recomendacion de produccion con ~64K y ~40 tok/s; H100-80GB con ~128K y ~60 tok/s.
- Consumer GPU: una RTX 4090 de 24 GB no es suficiente (OOM). Una RTX 5090 de 32 GB solo admite ~2K tokens con `--enforce-eager` y ~5-10 tok/s. Dos RTX 4090 en TP=2 permiten ~16K tokens con ~40 tok/s.
- Nota: la inferencia FP8 requiere compute capability CUDA 8.9+ (Ada Lovelace) o 9.0+ (Hopper/Blackwell) para rendimiento optimo.
- Opciones de despliegue: vLLM (con `--tool-call-parser hermes --enable-auto-tool-choice`), SGLang, y Docker Compose/Docker Run documentados en el repo. No se mencionan llama.cpp ni Ollama.
- Throughput y latencia: los valores de tok/s anteriores son los estimados por el autor de la cuantizacion; no hay mediciones independientes en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Doradus-AI/Hermes-4.3-36B-FP8 | 36B denso | 524K declarados | Apache 2.0 | FP8 safetensors, ~36 GB | Esta ficha; MATH-500 93,8 %, RefusalBench 74,6 % |
| NousResearch/Hermes-4.3-36B | 36B denso | 524K declarados | No disponible en la informacion proporcionada | BF16, ~68 GB | Modelo base; requiere 80 GB o multi-GPU |
| Alternativas de 30-40B en FP8 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de informacion sobre otros modelos comparables (por ejemplo, versiones cuantizadas de familias similares) en la informacion proporcionada; la unica comparativa solida es frente al modelo base BF16, del que esta version reduce el tamano un 47 %.

## Limitaciones y advertencias

- Solo soporta ingles: no hay evidencia de capacidades multilingues en la informacion disponible.
- Riesgo de alucinacion propio de modelos de 36B sin datos de evaluacion especificos; no hay cifras de hallucination benchmarks en la informacion proporcionada.
- La ventana de 524.288 tokens es teorica: las recetas oficiales usan 16K y las configuraciones documentadas no pasan de 128K en H100-80GB; el KV cache a 524K exigiria decenas de GB adicionales no viables en una sola GPU.
- La cuantizacion FP8 puede degradar ligeramente la calidad frente al BF16 original; la model card afirma "perdida minima", pero no aporta benchmarks comparativos que lo cuantifiquen.
- Requiere GPU con compute capability 8.9+ para FP8 nativo; en GPUs anteriores el rendimiento puede degradarse o no ser compatible.
- El modelo esta etiquetado como `hybrid-reasoning`: el coste de generacion se incrementa cuando el modelo emite bloques think, lo que afecta a latencia y consumo de tokens.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no se detallan en esta ficha las condiciones del modelo base NousResearch/Hermes-4.3-36B; conviene verificar la licencia del original antes de produccion.
- El modelo es de diciembre de 2025 y la ficha es escasa (40 descargas, 5 likes); no hay evaluaciones independientes publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Doradus-AI/Hermes-4.3-36B-FP8
- Modelo base: https://huggingface.co/NousResearch/Hermes-4.3-36B
- Paper de referencia citado en los tags: https://arxiv.org/abs/2508.18255
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Docker Compose de ejemplo: https://huggingface.co/Doradus-AI/Hermes-4.3-36B-FP8/raw/main/docker/docker-compose.yml
