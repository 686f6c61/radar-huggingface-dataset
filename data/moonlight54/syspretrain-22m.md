# moonlight54/SysPreTrain-22M

## Resumen

SysPreTrain-22M es un modelo de lenguaje de tipo LlamaForCausalLM entrenado íntegramente desde cero por el autor moonlight54, sin preentrenamiento general en web. Su dominio de especialización son los sistemas de ML y la síntesis de kernels en C++17, y se ha entrenado exclusivamente sobre trazas verificadas del conjunto de datos OpenMLSys Suite, compuesto por seis subconjuntos propios (OpenKV, OpenCUDA, OpenMoE, OpenDistTrain, OpenPostTrain y OpenServe).

El modelo es deliberadamente minúsculo: 22,42 millones de parámetros no de embedding y 25,57 millones totales, con una arquitectura Llama estándar de 12 capas, dimensión 384, 6 cabezas de consulta y 2 de clave/valor (GQA), RoPE, RMSNorm, SwiGLU y embeddings BPE de dominio de 8K con pesos atados. Su entrenamiento se realizó en una GPU NVIDIA RTX PRO 6000 Blackwell (MIG 2g.48gb) en Hugging Face ZeroGPU, con 467 pasos y 11,48 millones de tokens procesados en 48,1 segundos.

Su relevancia es metodológica más que de rendimiento bruto: demuestra que un modelo de 22M puede aprender tareas estructuradas de dominio (generación de kernels C++17, enrutamiento MoE, gestión de KV-cache) cuando se entrena con datos verificables y un pipeline de RLVR (Reinforcement Learning with Verifiable Rewards), obteniendo un 60% de Pass@1 en ejecución real de kernels con `g++ -O3`. No es un modelo de propósito general ni compite con LLMs convencionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 25.568.640 (25,57M) |
| Parametros activos | no disponible (no es MoE en inferencia; el tag "moe" se refiere al dominio de entrenamiento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de tipo Llama con 12 capas, dimensión de modelo 384, dimensión intermedia 1280, 6 cabezas de consulta y 2 de clave/valor (GQA), RoPE, RMSNorm, activación SwiGLU y embeddings BPE de dominio de 8K con pesos atados a la cabeza de salida. El modelo se entrenó 100% desde cero, sin preentrenamiento general en web, exclusivamente sobre los seis subconjuntos del OpenMLSys Suite: OpenKV-PostTrain-500K, OpenCUDA-RLVR-250K, OpenMoE-Routing-200K, OpenDistTrain-200K, OpenPostTrain-RLVR-200K y OpenServe-SpecDec-200K.

El entrenamiento constó de 467 pasos y 11,48 millones de tokens procesados en 48,1 segundos (238.816 tok/s) sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition MIG 2g.48gb en Hugging Face ZeroGPU, con una pérdida que descendió de 9,062 a 0,2734. El pipeline incluye una fase de RLVR (aprendizaje por refuerzo con recompensas verificables) orientada a objetivos JSON y C++17 verificables, lo que explica que el modelo genere código que puede compilarse y ejecutarse. La inspiración metodológica declarada es SWE-PreTrain.

## Capacidades

- Generación de kernels C++17 verificables: el modelo produce funciones concretas (por ejemplo, reducciones warp en CUDA/C++17) que se compilan con `g++ -O3` y se ejecutan.
- Generación de código estructurado en formato JSON verificable, orientado a tareas de sistemas.
- Razonamiento de dominio sobre sistemas de ML: gestión de KV-cache, enrutamiento MoE, entrenamiento distribuido, servicio de inferencia y decodificación especulativa (según los seis subconjuntos de entrenamiento).
- Formato de conversación con etiquetas de chat tipo `<|im_start|>` / `<|im_end|>` (formato ChatML).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de kernels CUDA/C++17 para prototipado rápido: el modelo puede producir funciones como `kv_warp_reduce_sum_32` que se compilan y ejecutan, útil para generar borradores de kernels que un ingeniero revisa y optimiza después.
- Enseñanza de sistemas de ML: sirve como modelo didáctico para estudiar cómo un transformer pequeño aprende tareas de dominio estructurado con RLVR, con un coste de entrenamiento de 48 segundos en una GPU MIG.
- Generación de configuraciones JSON verificables: dado que se entrenó sobre objetivos JSON verificables, puede usarse para producir fragmentos de configuración de sistemas (por ejemplo, parámetros de enrutamiento MoE) que se validan automáticamente.
- Investigación en preentrenamiento de dominio: referencia reproducible para experimentos de "from scratch" con datos verificables frente a preentrenamiento web masivo.
- Generación de trazas de KV-cache y servicio de inferencia: puede producir ejemplos sintéticos de gestión de caché y decodificación especulativa para pruebas de pipelines.
- Pruebas de infraestructura de inferencia: su tamaño (25,57M parámetros, ~0,1 GB) permite desplegarlo en entornos con recursos mínimos para validar pipelines de TGI, transformers o endpoints compatibles antes de escalar a modelos mayores.
- Evaluación de verificadores RLVR: sirve como banco de pruebas para validar la calidad de funciones `verifier.py` sobre salidas de código.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación en vivo sobre prompts retenidos):

| Métrica | Resultado |
|---|---|
| BPB global en held-out | 0,1268 |
| BPB en SysRLVR (objetivos JSON y C++17 verificables) | 0,1591 |
| Pass@1 en ejecución real de kernels C++17 con `g++ -O3` | 60,0% (3/5) |
| Puntuación global del verificador RLVR | 0,3833 (10 prompts retenidos) |

Desglose por subconjunto retenido (puntuación del verificador en vivo):

| Subconjunto | Puntuación |
|---|---|
| OpenKV-PostTrain-500K | 0,0000 |
| OpenCUDA-RLVR-250K | 0,6666 |
| OpenMoE-Routing-200K | 0,5000 |
| OpenDistTrain-200K | 0,0000 |
| OpenPostTrain-RLVR-200K | 0,7500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (pesos de ~0,05 GB) y por debajo de 0,5 GB en cuantización de 8 bits; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU para inferencia por lotes pequeños; se entrenó en una NVIDIA RTX PRO 6000 Blackwell MIG 2g.48gb.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos integrados con poca memoria.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: durante el entrenamiento se alcanzaron 238.816 tok/s en la GPU MIG mencionada; no se han publicado cifras de throughput de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con modelos de la misma categoría (SLM de dominio entrenados desde cero sobre trazas de sistemas) en la información proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SysPreTrain-22M | 25,57M | no disponible | Apache 2.0 | Dominio ML Systems, RLVR, C++17 |
| Modelos SLM generalistas (p. ej. TinyLlama, Qwen2.5-0.5B) | 0,5B–1,1B | 2K–32K | Apache 2.0 / otras | Preentrenamiento web general |
| Modelos de código pequeños (p. ej. StarCoder2-3B) | 3B | 16K | distinta | Código general multi-lenguaje |

La comparación directa de rendimiento no está disponible porque el autor no publica métricas frente a estos modelos.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: entrenado exclusivamente sobre trazas de sistemas de ML, sin preentrenamiento web general, por lo que su conocimiento del mundo es prácticamente nulo.
- Riesgo alto de alucinación fuera de dominio: cualquier prompt ajeno a sistemas de ML o C++17 producirá salidas probablemente incorrectas o incoherentes.
- Puntuación del verificador de 0,0 en dos de los cinco subconjuntos retenidos (OpenKV y OpenDistTrain), lo que indica que no ha aprendido esas tareas.
- Pass@1 del 60% sobre solo 5 prompts: muestra demasiado pequeña para extraer conclusiones robustas de producción.
- Solo inglés; sin capacidades multilingües.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Sin soporte documentado de tool calling ni de agentes multi-paso.
- Uso comercial permitido por la licencia Apache 2.0, pero el rendimiento real no está validado para producción.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en llama.cpp/Ollama sin conversión manual.
- Sesgos: no documentados por el autor; al entrenarse sobre trazas técnicas, puede reproducir sesgos de estilo y formato de esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonlight54/SysPreTrain-22M
- Colección OpenMLSys: https://huggingface.co/collections/moonlight54/openkv-suite-llm-inference-kv-cache-and-rlvr
- Space interactivo OpenKV-Studio (ZeroGPU): https://huggingface.co/spaces/moonlight54/OpenKV-Studio
- Blog de inspiración SWE-PreTrain: https://wenhaochai.com/blogs/swe-pretrain.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset OpenKV-PostTrain-500K: https://huggingface.co/datasets/moonlight54/OpenKV-PostTrain-500K
- Dataset OpenCUDA-RLVR-250K: https://huggingface.co/datasets/moonlight54/OpenCUDA-RLVR-250K
- Dataset OpenMoE-Routing-200K: https://huggingface.co/datasets/moonlight54/OpenMoE-Routing-200K
- Dataset OpenDistTrain-200K: https://huggingface.co/datasets/moonlight54/OpenDistTrain-200K
- Dataset OpenPostTrain-RLVR-200K: https://huggingface.co/datasets/moonlight54/OpenPostTrain-RLVR-200K
- Dataset OpenServe-SpecDec-200K: https://huggingface.co/datasets/moonlight54/OpenServe-SpecDec-200K
