# evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario evsinlb. El modelo base es un transformer MoE con 40 capas, 256 expertos con enrutamiento top-8 más un experto compartido, atención híbrida (30 capas de atención lineal y 10 de atención completa), un embedding n-gram PLE, un cabezal MTP (multi-token prediction) de una capa y visión nativa, con una ventana de contexto nativa de 1.048.576 tokens.

La particularidad de esta build es que mantiene en float16 los tensores no cuantizados, en lugar de bf16, para aprovechar el soporte nativo de fp16 de los chips Apple M1 y M2, que carecen de bf16 nativo y penalizan la velocidad de prefill con pesos en bf16. Está pensada para equipos Apple Silicon de gama alta (64-128 GB de memoria unificada) y se distribuye como safetensors MLX de 58,62 GiB en 13 shards.

Es relevante ahora porque demuestra que es posible ejecutar un modelo MoE multimodal de más de 56.000 millones de parámetros totales en hardware de consumo profesional con velocidades de decodificación de 117-134 tok/s y prefill de 1.500-1.790 tok/s, preservando el cabezal MTP para decodificación especulativa y el codificador de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención completa), tipo `qwen4_moe` (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | 3 mil millones (A3B, top-8 de 256 expertos + experto compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 8 bits afín, group size 64 por defecto (128 en 261 tensores, 32 en 128 tensores), cuantización mejorada oQe con imatrix |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (13 shards, 58,62 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, tamaño oculto de 2.048 y 256 expertos con enrutamiento top-8 más un experto compartido. La atención es híbrida: 30 capas de atención lineal y 10 de atención completa (2 cabezales KV, dimensión de cabezal 256), lo que mantiene la caché KV en solo 20 KiB por token en fp16 (2,5 GiB a 131K tokens, 5 GiB a 262K). Incorpora además un embedding n-gram PLE (21,48 GiB en esta build), un cabezal MTP de una capa para decodificación especulativa Lightning MTP y un codificador de visión nativo (1,66 GiB).

Sobre el entrenamiento del modelo base no se dispone de detalles en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). La build de evsinlb se generó con oMLX 0.8.6rc1 y cuantización calibrada con imatrix sobre el corpus `oqe_code_multilingual` (512 tokens por muestra, extendido adaptativamente a 1.024 muestras, 785 entradas). La cobertura de expertos alcanzó 31.476 de 31.488 (99,96%); los 12 slots no cubiertos usan oQ estándar. Una pasada de refinamiento sobre 722 tensores redujo el error ponderado por Hessian un 7,5%. La build se reconstruyó el 2026-12-07 a partir del checkpoint actualizado de Qwen (commit e45bb95), que solo modificó los 31 tensores del cabezal MTP; los 1.207 tensores del modelo principal son idénticos bit a bit a la release anterior.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de visión incluido.
- Generación de código y matemáticas (evaluado en GSM8K y tareas de código en los benchmarks del autor).
- Tool calling y uso de agentes: el autor reporta una evaluación con `tool-eval-bench` (69 escenarios) con puntuación de 90 y deployability de 87.
- Decodificación especulativa mediante Lightning MTP, con tasas de aceptación de borradores del 76-79%.
- Capacidades multilingües: no disponible en detalle, aunque el corpus de calibración se denomina `oqe_code_multilingual`.
- Contexto largo nativo de hasta 1.048.576 tokens, con caché KV reducida gracias a la atención híbrida.
- Batching continuo soportado por el runtime oMLX (171,3 tok/s a 2x, 209,5 a 4x, 271,9 a 8x en pp1K/tg128).

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 117-134 tok/s de decodificación y soporte de tool calling, puede integrarse en un IDE o CLI para autocompletado, refactorización y generación de tests sin enviar código a la nube.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y el codificador de visión permiten procesar informes, contratos o papers con figuras en una sola pasada, manteniendo la caché KV en unos pocos GiB.
- Agentes autónomos multi-paso: la puntuación de 90 en `tool-eval-bench` y el modo thinking lo hacen adecuado para orquestación de herramientas en flujos de automatización local.
- Procesamiento por lotes en estación de trabajo: el batching continuo de oMLX (hasta 271,9 tok/s a 8x) permite servir varias peticiones concurrentes en un M2 Ultra de 128 GB para tareas de clasificación, resumen o extracción.
- Prototipado de aplicaciones multimodales: al incluir visión nativa y licencia Apache 2.0, sirve para validar productos image-text-to-text antes de migrar a infraestructura GPU.
- Investigación en eficiencia de inferencia: la combinación de MoE con 3B activos, atención híbrida y MTP lo convierte en banco de pruebas para estudiar decodificación especulativa y cuantización calibrada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, defensa).

## Benchmarks y rendimiento

Resultados medidos por el autor en un M2 Ultra de 128 GB con oMLX 0.8.6rc1, thinking activado, máximo 8.192 tokens, temperatura 1.0, muestra fija de 100 preguntas por test. Corresponden a la primera release (2026-12-04); no se repitieron para esta build, cuyos pesos principales tienen el mismo error de cuantización.

| Test | Puntuación |
|---|---:|
| MMLU | 89,0% (89,9% de las 99 respuestas que finalizaron) |
| ARC-Challenge | 95,0% |
| GSM8K | 95,0% |

El margen con 100 preguntas es de aproximadamente ±6 puntos en MMLU y ±4 en ARC y GSM8K, según el propio autor, que advierte que estos datos confirman la salud de la cuantización y no constituyen un ranking.

Rendimiento de inferencia (M2 Ultra 128 GB, MTP activado, PLE residente):

| Profundidad de prompt | Prefill tok/s | Pico de memoria |
|---|---:|---:|
| 1K | 1.478,7 | 59,9 GB |
| 4K | 1.763,0 | 60,3 GB |
| 8K | 1.792,8 | 60,6 GB |
| 16K | 1.771,4 | 61,0 GB |
| 32K | 1.733,8 | 61,5 GB |
| 64K | 1.656,4 | 62,5 GB |
| 131K | 1.602,9 | 64,5 GB |
| 200K | 1.544,8 | 66,9 GB |

| Prompt | Decode (temp 1.0/top_p 0.95/top_k 20) | Greedy | Aceptación MTP |
|---|---:|---:|---:|
| ~1K tokens | 133,5 tok/s | 124,2 tok/s | 76% / 71% |
| ~16K tokens | 119,0 tok/s | 116,9 tok/s | 79% / 78% |

## Requisitos de hardware

- VRAM/memoria unificada: 58,62 GiB de pesos en disco; pico medido de 59,9 GB a 1K de contexto y 66,9 GB a 200K. Recomendado un equipo con 96-128 GB de memoria unificada.
- GPU: exclusivamente Apple Silicon. La build está optimizada para M1 y M2 (fp16 nativo); en M3, M4 y M5 el autor recomienda usar una build en bf16.
- Cabe en GPU de consumo: sí, en Mac Studio o MacBook Pro con 64-128 GB de memoria unificada. Para equipos de 64 GB existe la variante hermana de 4 bits (`Qwen4-35B-A3B-oQ4e-fp16-mtp`, 33,6 GiB).
- Despliegue: runtime oMLX 0.8.6rc1 o superior, con `trust_remote_code=True` obligatorio (el tokenizador es código personalizado: `tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`, `qwen4_detector.py`). No es compatible con vLLM, llama.cpp ni TGI por el formato MLX.
- Latencia y throughput: prefill de 1.478-1.793 tok/s entre 1K y 200K de contexto; decodificación de 117-134 tok/s con MTP; batching continuo de 171,3 a 271,9 tok/s según concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (esta build) | 56,8B / 3B | 1.048.576 | 8 bits oQe, fp16 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 56,8B / 3B | 1.048.576 | 4 bits oQe, fp16 | Apache 2.0 | Apple Silicon (MLX), 64 GB |
| Qwen/Qwen4-35B-A3B (base) | 56,8B / 3B | 1.048.576 | bf16 sin cuantizar | Apache 2.0 | GPU y Apple Silicon |
| Otras builds MLX de Qwen4 publicadas | 56,8B / 3B | 1.048.576 | bf16 | Apache 2.0 | Apple Silicon (MLX) |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar del modelo base Qwen, hereda los sesgos de su dataset de entrenamiento, no documentados aquí.
- Riesgo de alucinación: inherente a los modelos generativos; el autor no reporta evaluaciones específicas de factualidad.
- Limitaciones de idioma: los idiomas soportados no están documentados; el corpus de calibración es multilingüe orientado a código, lo que puede sesgar la calidad hacia ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos derivados.
- Requiere `trust_remote_code=True`: el tokenizador y el procesador son código personalizado que se ejecuta en el entorno del usuario; auditar antes de desplegar en producción.
- Exclusivo de Apple Silicon: no funciona en GPU NVIDIA ni AMD; el formato MLX no es portable a vLLM, llama.cpp ni TGI.
- En M3/M4/M5 el rendimiento con fp16 puede ser inferior al de una build bf16; el autor lo desaconseja explícitamente para esas generaciones.
- Los benchmarks de precisión provienen de una muestra de 100 preguntas con margen de ±4 a ±6 puntos y no se repitieron para esta build; no deben usarse como ranking.
- El rendimiento de decodificación varía según la aceptación de borradores MTP (77-145 tok/s en el benchmark interno de 128 tokens), por lo que las cifras de throughput no son estables entre ejecuciones.
- La evaluación de tool calling (puntuación 90) proviene de una sola ejecución con semilla 42; el autor indica que la variación entre ejecuciones es de varios puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del checkpoint actualizado (MTP 1207): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Variante de 4 bits hermana: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Benchmark de tool calling: https://github.com/SeraphimSerapis/tool-eval-bench
