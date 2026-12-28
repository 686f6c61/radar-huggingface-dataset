# certleech/Qwen4-35B-A3B-CertLeech-GGUF

## Resumen

Qwen4-35B-A3B-CertLeech-GGUF es una cuantización vectorial de 24 dimensiones basada en la retícula de Leech (Λ24), publicada por el usuario certleech sobre el modelo base Qwen/Qwen4-35B-A3B. Su rasgo diferencial es que cuantiza las 40 capas MoE (10.240 expertos, unos 32,2B parámetros de expertos) a 2,258 bits por peso (bpw) sin utilizar ningún conjunto de calibración (data-free, sin imatrix). El resultado es un archivo GGUF de 23,71 GB que reduce el búfer de pesos en GPU a 10,84 GiB frente a los 64,36 GiB del BF16 original.

El modelo está pensado para ejecutar un MoE de clase 35B activos A3B en una única GPU de 15-16 GiB (verificado en una Tesla T4 con sm_75), lo que lo hace relevante para desarrollo y experimentación en hardware de consumo o GPUs de gama de entrada. No obstante, requiere un runtime específico, llama-certleech v1.0, un fork de llama.cpp b13702 con tipos GGML nativos 141/142, y no funciona con llama.cpp estándar.

La ficha se basa únicamente en la información del repositorio y la model card: los datos no disponibles se indican explícitamente y no se ha inventado ninguna cifra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (mezcla de expertos, 40 capas MoE); arquitectura interna del base no detallada |
| Parametros totales | 55.518.065.792 (55,5B) según metadatos del Hub |
| Parametros activos | aproximadamente 3B (según denominación A3B); ~32,2B en expertos MoE |
| Longitud de contexto | pruebas CLI en T4 de 2K a 128K; servicio llama-server verificado hasta cerca de 8K |
| Tipos de cuantizacion | GGUF con cuantización vectorial Λ24 a 2,258 bpw en expertos; pesos densos en Q8_0; PLE en host en Q4_0 |
| Idiomas soportados | inglés (en) y multilingüe (sin lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Qwen4-35B-A3B-CertLeech-2.26bpw.gguf, 23.705.349.376 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE de 55,5B parámetros totales con alrededor de 3B activos. Esta versión no es un reentrenamiento: es una cuantización post-entrenamiento (base_model_relation: quantized) que aplica cuantización vectorial sobre una retícula de Leech de 24 dimensiones (Λ24) a los pesos de los expertos mediante un método declarado 100% data-free, es decir, sin dataset de calibración ni imatrix. Todas las capas MoE se comprimen a 2,258 bpw (9,10 GB para los expertos), mientras que los pesos densos se mantienen en Q8_0 y los parámetros PLE se almacenan en host en Q4_0.

No se detallan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se incluyen en la ficha. La innovación técnica destacable es el propio método CertLeech, junto con la publicación de un informe técnico en alphaXiv y un runtime propio (llama-certleech) con tipos GGML nativos para esta cuantización.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, endpoints_compatible).
- Generación de código: evaluado específicamente en MBPP+ y HumanEval+.
- Razonamiento matemático: evaluado en MATH-500.
- Soporte de agentes y razonamiento multi-paso derivado del modelo base (no detallado en la información disponible).
- Capacidades multilingües (etiqueta "multilingual" sin lista de idiomas ni nivel de calidad).
- Ejecución en modo eager y en servidor llama-server con interfaz web y API compatible con OpenAI.
- No se mencionan capacidades de visión, audio ni modo "thinking" con etiquetas think.

## Casos de uso

- Desarrollo local de un MoE de 35B activos en una única GPU de 15-16 GiB: el modelo permite experimentar con un MoE de gran tamaño sin recurrir a multi-GPU ni a BF16, usando el runtime llama-certleech.
- Asistencia de código en entornos con VRAM limitada: con resultados cercanos a BF16 en MBPP+ (197/261 estricto) y HumanEval+ (56/64), es adecuado para autocompletado y generación de funciones en estaciones de trabajo con T4 o GPU de 16 GiB.
- Servidor de inferencia compatible con OpenAI: llama-server + ./run_16gb_server.sh expone interfaz web y API, útil para prototipos de backend conversacional hasta cerca de 8K de contexto.
- Evaluación de métodos de cuantización: al ser data-free y publicar el runtime y el informe técnico, sirve como referencia para comparar cuantización Λ24 frente a imatrix.
- Razonamiento matemático en entornos de investigación: MATH-500 con 46/64 en modo estricto (52 crudo) sirve para prototipos de resolución de problemas con presupuesto computacional reducido.
- Inferencia con contextos largos en pruebas eager: verificado en CLI de 2K a 128K en Tesla T4, útil para tareas de resumen o análisis sobre documentos extensos en fase de evaluación.

## Benchmarks y rendimiento

Los datos proceden de la model card y usan el mismo motor (llama.cpp b13702) con temperatura 0.

| Modelo | Método | Búfer pesos CUDA0 | Archivo | MBPP+ (261) estricto | C4_300 PPL | WT2_120 PPL | MATH-500 (64) | HumanEval+ (64) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CertLeech 2.26 bpw (este) | Data-Free Λ24 | 10,84 GiB | 23,71 GB | 197/261 (75,5%) | 12,29 | 6,93 | 46/64 (crudo 52) | 56/64 (crudo 57) |
| Unsloth UD-IQ1_M | imatrix dinámico | 9,35 GiB | 22,35 GB | 200/261 (76,6%) | 11,61 | 6,15 | 45/64 (crudo 49) | 55/64 (crudo 55) |
| AtomicChat AD-IQ1 | imatrix NoMTP | 13,32 GiB | 20,35 GB | 192/261 (73,6%) | 12,33 | 6,99 | 43/64 (crudo 52) | 56/64 (crudo 57) |
| BF16 original (referencia) | Precisión completa | 64,36 GiB | 112,81 GB | 190/261 (72,8%) | no disponible | no disponible | no disponible | no disponible |

Según el autor, las diferencias en MBPP+ no establecen superioridad ni equivalencia estadística frente a BF16 o competidores (intervalos de confianza pareados que cruzan cero). Unsloth lidera en perplejidad y tamaño de búfer; CertLeech usa 2,48 GiB menos de búfer que AtomicChat y no necesita calibración. Las pruebas de verificación de runtime (MBPP+ 261, CLI eager y servidor) aparecen como PASSED en la ficha del repositorio.

## Requisitos de hardware

- VRAM estimada de pesos en GPU: 10,84 GiB según el autor (frente a 64,36 GiB en BF16), más PLE en RAM de host y caché KV.
- Hardware verificado: Tesla T4 (sm_75) de 15-16 GiB en modo eager; funciona en una única GPU.
- Cabe en GPU de consumo y gama de entrada de 15-16 GiB; no se detallan otros modelos de GPU probados.
- El runtime llama-certleech v1.0 está disponible como bundle precompilado Linux sm_75 con CUDA 13.0 (67,05 MB) o compilación desde código fuente.
- No es compatible con llama.cpp estándar: requiere los tipos GGML nativos 141/142 del fork.
- No se dispone de datos de latencia ni throughput más allá de las verificaciones cualitativas de la CLI (2K-128K) y del servidor (cerca de 8K).

## Comparativa con modelos similares

| Criterio | CertLeech 2.26 (este) | Unsloth UD-IQ1_M | AtomicChat AD-IQ1 | BF16 original |
|---|---|---|---|---|
| Parámetros | 55,5B (A3B activos) | 55,5B (A3B) | 55,5B (A3B) | 55,5B (A3B) |
| Contexto | 2K-128K (pruebas eager) | no disponible | no disponible | no disponible |
| Búfer GPU | 10,84 GiB | 9,35 GiB | 13,32 GiB | 64,36 GiB |
| MBPP+ (261) | 197 (75,5%) | 200 (76,6%) | 192 (73,6%) | 190 (72,8%) |
| Calibración | Ninguna (data-free) | imatrix | imatrix | no aplica |
| Runtime | llama-certleech v1.0 | llama.cpp estándar | llama.cpp estándar | llama.cpp/FW estándar |
| Licencia | apache-2.0 | no disponible | no disponible | apache-2.0 (base) |

## Limitaciones y advertencias

- La cuantización es agresiva (2,258 bpw en expertos): la perplejidad de C4 (12,29) y WT2 (6,93) es peor que la de Unsloth (11,61 y 6,15).
- Los benchmarks no demuestran superioridad frente a BF16 ni frente a competidores; los intervalos de confianza pareados cruzan cero.
- Requiere el runtime propietario llama-certleech; sin él, el GGUF puede no cargar en llama.cpp, Ollama o vLLM.
- El búfer de 10,84 GiB excluye RAM de host para PLE y la caché KV, por lo que la memoria total real es mayor.
- Disponibilidad de idiomas: la etiqueta indica multilingüe pero no se detallan idiomas ni calidad; el español no está confirmado.
- No constan sesgos específicos evaluados ni tasas de alucinación; al ser un MoE cuantizado de forma agresiva, conviene validar en producción.
- Popularidad nula en el Hub (0 descargas, 1 like) y publicación reciente; madurez y mantenimiento del fork no están garantizados.
- Licencia Apache 2.0 en este artefacto; conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/certleech/Qwen4-35B-A3B-CertLeech-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe técnico en alphaXiv: https://www.alphaxiv.org/abs/2612.certleech-data-free-leech-lattice-quantization
- Runtime llama-certleech: https://github.com/bubble666-ai/llama-certleech/releases/tag/v1.0
- Repositorio GitHub: https://github.com/bubble666-ai/llama-certleech
- Cuaderno Colab: https://colab.research.google.com/github/bubble666-ai/llama-certleech/blob/main/notebooks/CertLeech_T4_Colab_Kaggle.ipynb
- Cuaderno Kaggle: https://www.kaggle.com/kernels/welcome?src=https://github.com/bubble666-ai/llama-certleech/blob/main/notebooks/CertLeech_T4_Colab_Kaggle.ipynb
- Paper citado por la etiqueta del Hub: https://arxiv.org/abs/2603.11021 (no verificado en la información disponible)
