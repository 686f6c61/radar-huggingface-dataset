# changliu8541/Qwen4-35B-A3B-MLX-4bit-PR50

## Resumen

Qwen4-35B-A3B-MLX-4bit-PR50 es una variante derivada del modelo MoE Qwen4-35B-A3B, publicada por el usuario changliu8541. Se trata de una compresión agresiva del modelo base mlx-community/Qwen4-35B-A3B-4bit que combina poda de expertos (EASY-EP) con cuantización mixta de 2 y 4 bits, orientada a programación y razonamiento lógico-matemático.

El modelo conserva 128 de los 256 expertos enrutados por capa (el 50 %), mantiene el enrutamiento top-8, el experto compartido, la atención, los embeddings y la torre de visión, y cuantiza el grueso de los pesos a 2 bits (grupo 64). Según la model card, ocupa 13,9 GB en disco y alcanza unos 71 tok/s en un Apple M3 Max, con un pico de memoria de 14,2 GB en conversaciones cortas.

Es relevante porque demuestra una receta one-shot y sin fine-tuning posterior para reducir drásticamente el coste de un MoE de gran tamaño, manteniendo buena parte del rendimiento en matemáticas y código a costa de degradar el conocimiento general y la lógica. La ficha se refiere al repositorio PR50 (4 bits, según el identificador); la model card describe la variante P50 en 2 bits, por lo que los datos de cuantización deben interpretarse con esa salvedad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con torre de visión y tablas n-gram PLE) |
| Parametros totales | No disponible de forma verificada; el recuento del repo (35.9 GB) no es fiable. La model card desglosa ~16,1 B en expertos enrutados, 20,5 B en tablas n-gram PLE y ~1,3 B en atención/embeddings/lm_head |
| Parametros activos | No disponible (enrutamiento top-8 sobre 128 expertos tras poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 2 bits GPTQ (grupo 64) en expertos enrutados; 2 bits round-to-nearest (grupo 64) en tablas n-gram; 4 bits (grupo 64) en atención, experto compartido, embeddings, lm_head y hyper-connections; bf16 en router MoE, torre de visión y normas. Media ~2,8 bits por peso (variante P50) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json en formato de precisión mixta de mlx-lm |

## Arquitectura y entrenamiento

El modelo parte de mlx-community/Qwen4-35B-A3B-4bit, un transformer MoE con enrutamiento top-8, experto compartido, torre de visión y tablas n-gram PLE (16 × 10 M × 128). Sobre esa base se aplica una poda de expertos con EASY-EP (Dong et al., NeurIPS 2025), que puntúa cada experto con la fórmula `I_j = Σ_t g_{j,t} · ‖e_{j,t}‖₂ · s_t`, donde `s_t` pondera cada token según cuánto altera la capa MoE su estado oculto. Se conservan los 128 expertos mejor puntuados por capa (de 0 a 255 en la numeración original), documentados en `pruning.json`. La calibración usó 1,49 M de tokens repartidos en código (evol-codealpaca-v1), razonamiento de código y matemáticas (Mixture-of-Thoughts), trayectorias agénticas (SWE-smith), lógica (Knights & Knaves) y chat general (UltraChat).

La cuantización se realizó sin pesos bf16 de referencia: los expertos se cuantizaron a 2 bits con GPTQ (Frantar et al., ICLR 2023) usando una Hessiana propia por experto construida con los tokens que el router envía a cada uno, procesando capas en bloques de 10 y con búsqueda de clips ponderada por la Hessiana; el proxy de error de salida cayó entre 3 y 10 veces frente a round-to-nearest. Las tablas n-gram se cuantizaron a 2 bits con round-to-nearest, sin diferencia medible en un subconjunto de HumanEval+. Todo el proceso es one-shot y sin fine-tuning de recuperación posterior.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo thinking opcional (no evaluado en la model card).
- Generación y razonamiento de código (pipeline image-text-to-text, etiquetas code y reasoning).
- Razonamiento matemático y resolución de acertijos lógicos, aunque la lógica queda muy degradada tras la poda.
- Entrada de imagen y texto (torre de visión conservada en bf16), aunque no se ha evaluado el rendimiento multimodal.
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Tool calling y uso agéntico: no evaluado; el modelo base lo soporta, pero la model card advierte de que no se ha medido.
- Contexto largo: no evaluado.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo cabe en 14,2 GB de pico y corre a ~71 tok/s en M3 Max, lo que permite autocompletado y generación de funciones en un portátil sin GPU dedicada.
- Generación de código en pipelines de desarrollo: con HumanEval+ de 78,0, es adecuado para borradores, tests y refactorizaciones asistidas donde el coste de un error es bajo y se revisa antes de integrar.
- Resolución de problemas matemáticos de nivel escolar: GSM8K de 91,0 lo hace útil para tutores o generadores de ejercicios con verificación posterior.
- Prototipado de asistentes multimodales: la torre de visión se mantiene en bf16, así que puede procesar imágenes y texto, aunque sin métricas publicadas de calidad.
- Experimentación en investigación sobre compresión de MoE: sirve como referencia reproducible de la receta EASY-EP + GPTQ 2 bits, con `pruning.json` y `quantization.json` para auditar el proceso.
- Despliegue en entornos con memoria limitada: al ocupar 13,9 GB en disco, encaja en máquinas de 16 GB de RAM unificada para tareas de código y matemáticas.
- Evaluación de trade-offs de poda: útil para comparar curvas de degradación entre dominios (código, matemáticas, lógica, conocimiento general) antes de decidir una poda mayor o menor.

## Benchmarks y rendimiento

Decodificación greedy con thinking desactivado, MLX en M3 Max:

| Modelo | HumanEval+ (164) | GSM8K (200) | Knights & Knaves (150, held-out) | MMLU non-STEM (240) |
|---|---|---|---|---|
| Qwen4-35B-A3B original (256 expertos) | 88,4 | 98,5 | 84,0 | 80,0 |
| Este modelo (P50) | 78,0 | 91,0 | 56,7 | 53,3 |

El error estándar es de ~2,5 puntos en HumanEval+ y ~3,5-4 puntos en Knights & Knaves. No se evaluaron el modo thinking, la entrada de imagen, el contexto largo ni el uso agéntico. Los acertijos de Knights & Knaves provienen del mismo generador que los datos de calibración de lógica, aunque los enunciados son distintos.

## Requisitos de hardware

- VRAM/RAM estimada: 14,2 GB de pico en conversaciones cortas (model card, variante P50); 13,9 GB en disco.
- GPU recomendadas: Apple Silicon (M3 Max medido a ~71 tok/s); no hay datos para NVIDIA.
- Cabe en GPU de consumo: sí, en equipos con al menos 16 GB de memoria unificada en Apple Silicon; no hay datos para RTX 4090 u otras.
- Opciones de despliegue: mlx-lm (requiere el PR ml-explore/mlx-lm#2141 para soporte de Qwen4); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~71 tok/s en decodificación sobre M3 Max; no se publican tiempos de prefill ni latencia de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B original (256 expertos) | 35B (A3B) | No disponible | HumanEval+ 88,4; GSM8K 98,5; MMLU non-STEM 80,0 | Apache 2.0 | Base de este modelo |
| mlx-community/Qwen4-35B-A3B-4bit | 35B (A3B) | No disponible | No disponible | Apache 2.0 | Modelo base de la cuantización |
| Este modelo (PR50/P50) | 35B (A3B, 128 expertos) | No disponible | HumanEval+ 78,0; GSM8K 91,0; MMLU non-STEM 53,3 | Apache 2.0 | Hugging Face, 134 descargas |

No hay datos publicados de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo especialista con compresión con pérdida: el conocimiento general cae de 80,0 a 53,3 en MMLU non-STEM y la lógica de 84,0 a 56,7.
- El código pierde unos 10 puntos en HumanEval+ (88,4 → 78,0); las matemáticas se mantienen mejor (98,5 → 91,0).
- No hubo fine-tuning de recuperación tras la poda ni la cuantización.
- Riesgo de alucinación elevado en conocimiento general y lógica; no usar como fuente de hechos.
- No evaluados: modo thinking, entrada de imagen, contexto largo y uso agéntico; el soporte de tool calling no está verificado.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe.
- Licencia Apache 2.0, permisiva para uso comercial, pero hereda todas las limitaciones del modelo base Qwen4-35B-A3B.
- Requiere una versión concreta de mlx-lm (PR #2141) para cargar Qwen4; sin ella el modelo no funciona.
- Discrepancia entre el identificador del repo (PR50, 4 bits) y la model card (P50, 2 bits): los datos de cuantización y rendimiento deben confirmarse contra el config.json del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-MLX-4bit-PR50
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- EASY-EP (Dong et al., NeurIPS 2025): https://arxiv.org/abs/2504.06792
- GPTQ (Frantar et al., ICLR 2023): https://arxiv.org/abs/2210.17323
- REAP the Experts (Lasby et al., ICLR 2026): https://arxiv.org/abs/2510.13999
- PR de mlx-lm para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
