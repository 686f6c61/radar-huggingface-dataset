# ModelBank/ModelBank-MB1-Ultra

## Resumen

ModelBank-MB1-Ultra es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) disperso desarrollado por ModelBank, afinado a partir de Qwen/Qwen4-35B-A3B. Combina 56.800 millones de parametros totales con unos 3.000 millones de parametros activos por token, lo que permite una inferencia rapida (160,3 tok/s en vLLM BF16 segun el autor) manteniendo una capacidad de representacion propia de un modelo mucho mayor.

El modelo esta orientado a tareas agenticas y multimodales (pipeline image-text-to-text) con un contexto nativo de hasta 1 millon de tokens y hasta 128.000 tokens de salida. Se distribuye en BF16 con licencia Apache 2.0 y esta pensado para integrarse en el stack local de ModelBank Engine v2.0, que anade cartuchos de conocimiento locales (formato .mbpack) y especialistas ONNX en CPU.

Su relevancia actual radica en que ofrece una alternativa abierta y totalmente offline a modelos propietarios de frontera, con un equilibrio poco comun entre coste de inferencia (solo 3B activos) y capacidades de razonamiento, codigo y vision, ademas de soporte multilingue en 13 idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia Qwen4, qwen4_moe) |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | ~3 B (35B-A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) nativo; salida maxima 128K |
| Tipos de cuantizacion | BF16 (nativo); FP8 blockwise [128,128]; GGUF imatrix (6 niveles); Strata v3 |
| Idiomas soportados | Multilingue: en, zh, ja, ko, de, fr, es, pt, ru, ar, hi, th, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF y Strata en repos derivados |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de la familia Qwen4 con 56,8 B de parametros totales y ~3 B activos por token. Incluye vision (pipeline image-text-to-text) y, segun la model card, componentes PLE y MTP, ademas de decodificacion especulativa. El contexto nativo alcanza 1 M de tokens.

El ajuste fino se realizo sobre Qwen/Qwen4-35B-A3B mediante "24K On-Policy Dr.GRPO" con una variante denominada Sparse-STE-32 (Top-3,5% / 0,035 con EMA), es decir, un esquema de aprendizaje por refuerzo con verificacion de recompensa (RLVR) que actualiza solo una fraccion dispersa de los parametros. El autor declara paridad exacta entre el merge LoRA y el BF16 (mean_kl_lora_vs_merged = 0.0). No se detalla la composicion exacta del dataset de entrenamiento ni el numero total de tokens vistos.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo "think" (etiquetas think) que el autor reporta como reducido en tokens en las pruebas en chino.
- Generacion y comprension de codigo (HumanEval+, LiveCodeBench v6 evaluados).
- Matematicas y ciencias (AIME 2025, GPQA-Diamond, MMLU-Pro evaluados).
- Vision: entrada de imagen y texto combinados (image-text-to-text).
- Soporte de tool calling / function calling y flujos agenticos.
- Capacidad multilingue en 13 idiomas (en, zh, ja, ko, de, fr, es, pt, ru, ar, hi, th, vi).
- Integracion con cartuchos .mbpack de recuperacion local (FTS5, rerank 1-bit MBBQ/SQ8) y especialistas ONNX en CPU (PackExpert-Global, WebGuard-Global).
- Modo de ejecucion 100% offline con verificacion en sandbox de Python y busqueda paralela K-way.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 1 M de tokens de contexto, lo que permite mantener historial largo de cliente y documentacion de producto sin truncar; los 3 B activos reducen coste por token.
- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores, con HumanEval+ declarado de 92,07%.
- Agentes autonomos con busqueda y verificacion: el stack ModelBank permite ejecucion paralela K-way con sandbox de Python, util para tareas de investigacion offline sin acceso a red.
- Analisis de documentos e imagenes: al ser image-text-to-text, se usa para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Asistente multilingue en 13 idiomas: adecuado para atencion en es, de, fr, ja, ko, ar, hi, etc. con un unico modelo.
- RAG offline con cartuchos .mbpack: montaje de conocimiento propietario en formato ligero (<10 MB por cartucho) sin vector database, util en entornos sin salida a internet.
- Tutorias y resolucion de problemas matematicos y cientificos: AIME 2025 y MMLU-Pro (83,40%) lo respaldan para asistencia educativa con justificacion paso a paso.

## Benchmarks y rendimiento

Datos del autor en evaluacion estricta 100% offline de una sola pasada (3B activos), vLLM BF16 a 160,3 tok/s:

| Benchmark | Base BF16 | MB1-Ultra | Delta |
|---|---:|---:|---:|
| Eval-42 Macro (EN+ZH) | 72,90% | 75,00% | +2,10% |
| IFEval FULL (541) | 81,15% | 82,99% | +1,84% |
| MMLU-Pro (500Q) | 80,80% | 83,40% | +2,60% |
| AIME 2025 avg@4 | 90,83% | 90,83% | 0,00% |
| GPQA-Diamond (198) | 85,35% | 85,35% | 0,00% |
| HumanEval+ (164) | 92,68% | 92,07% | -0,61% |
| LiveCodeBench v6 | 53,14% | 52,57% | -0,57% |
| ARC-AGI Official Eval | 42,00% | 37,00% | -5,00% |

No se han publicado resultados de la evaluacion Track 2 (escalado de sistema K-way) completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~114 GB en BF16; ~60 GB en FP8 blockwise; 25,4-60 GB en GGUF segun nivel; 15,3-28,1 GB en Strata v3.
- GPU recomendadas: BF16 en GPU de 96 GB o Mac de 128 GB (160,3 tok/s); FP8 en GPU de 64-80 GB (A100 80 GB, H100, servidores de produccion).
- En GPU de consumo: si, en GPUs de 12-32 GB con Strata v3 o GGUF cuantizado (por ejemplo RTX 4090 24 GB); tambien en Apple M1-M5 y Ryzen AI Max+.
- Opciones de despliegue: vLLM (recomendado para BF16/FP8), llama.cpp para GGUF, ModelBank Engine v2.0 (CLI y API compatible con OpenAI).
- Rendimiento declarado: 160,3 tok/s en BF16 con vLLM; el autor indica 160,6 tok/s en la linea base. No se declara latencia p50 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| MB1-Ultra | 56,8 B / ~3 B activos | 1 M | MMLU-Pro 83,40%, HumanEval+ 92,07% | Apache-2.0 |
| Qwen4-35B-A3B (base) | 35 B / 3 B activos | no disponible | MMLU-Pro 80,80%, HumanEval+ 92,68% | segun Qwen |
| MB1-Ultra-FP8 | 56,8 B / ~3 B activos | 1 M | no disponible | Apache-2.0 |
| MB1-Ultra-GGUF | 56,8 B / ~3 B activos | 1 M | no disponible | Apache-2.0 |

Nota: no se dispone de datos verificados de otros modelos comparables fuera del ecosistema ModelBank en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de 3 B activos, especialmente en tareas de conocimiento abierto; el autor no reporta tasas de alucinacion.
- El modelo se entrena con RLVR y un modo "think" que puede alargar la salida; la model card reporta una reduccion de tokens en chino, pero no hay garantia en otros idiomas.
- La evaluacion proviene integramente del autor, sin replicacion independiente publicada en la informacion disponible.
- Idiomas declarados: 13; cualquier idioma fuera de esa lista puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda restricciones del modelo base Qwen4-35B-A3B que no se detallan en la informacion disponible.
- Requiere hardware especializado para BF16 (96 GB) o cuantizacion agresiva para GPUs de consumo, lo que puede afectar la calidad.
- Las capacidades completas descritas en la model card (cartuchos .mbpack, especialistas ONNX, busqueda offline) dependen del stack ModelBank Engine v2.0 y no son funciones del modelo por si solo.

## Enlaces

- Hugging Face: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio oficial: https://modelbank.ai
- Repositorio: https://github.com/modelbank-ai/modelbank
- Variante FP8: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-FP8
- Variante GGUF: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-GGUF
- Variante Strata: https://huggingface.co/ModelBank/ModelBank-MB1-Ultra-Strata
- PackExpert-Global: https://huggingface.co/ModelBank/ModelBank-PackExpert-Global
- WebGuard-Global: https://huggingface.co/ModelBank/ModelBank-WebGuard-Global
- Starter Packs (dataset): https://huggingface.co/datasets/ModelBank/ModelBank-Starter-Packs
