# mikan-919/Qwen4-35B-A3B-MES-KV

## Resumen

Qwen4-35B-A3B-MES-KV es un derivado del modelo base Qwen/Qwen4-35B-A3B (Apache-2.0) publicado por el usuario mikan-919. Su proposito es convertir las 10 capas de Qwen Sparse Attention (QSA) del modelo original en un mecanismo de atencion de memoria constante denominado MES-KV, eliminando el crecimiento lineal del KV cache con la longitud de la secuencia. El resto de la arquitectura (30 capas Gated DeltaNet, los bloques MoE de 256 expertos y la tabla PLE de 20,48B de parametros) permanece congelada.

El resultado es un modelo MoE de 35B de parametros totales con 3B activos que, segun la model card, mantiene un estado total O(1) de 396,6 MiB (configuracion de 4096 slots) o 180,6 MiB (1024 slots) independientemente de la longitud del contexto, frente a los 20,00 GiB de KV cache BF16 a 1M de tokens del modelo original. Esto permite contextos de 1M+ tokens en una unica GPU de 16 GB (RTX 5060 Ti) mediante el runtime qwenling.

La relevancia actual reside en la combinacion de tres factores: arquitectura hibrida MoE con atencion lineal (Gated DeltaNet) mas MES-KV, decodificacion especulativa DFly2 con MTP de 7 tokens y una licencia permisiva Apache-2.0. No obstante, el repositorio tiene un tamano de 0,0 GB y solo contiene el sidecar `mes_kv.safetensors` de 10,80 MiB, por lo que requiere el modelo base para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet + 10 capas MES-KV (sustituyen QSA) + MoE con 256 expertos por bloque (10.240 expertos enrutados) + tabla PLE N-gram de 20,48B |
| Parametros totales | 35B (denominacion A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1M+ tokens con memoria O(1); identidad bit-exacta garantizada para T < 2304 |
| Tipos de cuantizacion | BF16, FP8 (modelo base); cuantizacion Compact `.strata` via qwenling |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sidecar `mes_kv.safetensors`, 10,80 MiB, 140 tensores BF16 sin rotar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE hibrida con 30 capas Gated DeltaNet (recurrentes, con estado fijo de 63,1 MiB incluyendo estado convolucional e historial PLE) y 10 capas QSA. La modificacion sustituye estas 10 capas QSA (indices 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39) por MES-KV, un mecanismo de particion disjunta con un anillo local circular BF16 de 2560 slots (`W_loc = 2048` + 256 de staging) y un banco de saliencia de landmarks invariante en el tiempo con `NKV = 2` nativo de GQA, acumuladores maestros FP32 y espejos de lectura BF16. La compuerta Union-LSE de softmax unica (`w_bank = sigma(lse_bank - lse_loc + g_glb)`) evita doble conteo y puntos ciegos, preservando la compuerta sigmoide post-atencion nativa de 256 dimensiones.

El entrenamiento se realizo mediante destilacion en cascada con Hyper-Connection de 4 ramas, sin datos sinteticos de LLM cerrados, sobre corpus multidisciplinares con licencias abiertas (ODC-BY, Apache-2.0, CC-BY-SA-3.0, MIT) de web y QA en japones, codigo de sistemas y matematicas. Se emplearon `RC-Muon` (Newton-Schulz-5) y `AdamW` como optimizadores. El mecanismo de saliencia de landmarks puntua los tokens expulsados mediante `Value RMS x Key Novelty x Local Query-Alignment`, con proteccion de tramos contiguos de 12 tokens para identificadores y numeros multi-token, evitando la amnesia FIFO en contextos ultra-largos.

## Capacidades

- Generacion de texto conversacional en ingles, japones y chino.
- Razonamiento de multiples pasos y tareas de instrucciones (IFEval reportado al 76,0%).
- Matematicas (GSM8K reportado al 95,0% en tareas cortas).
- Uso de herramientas y esquemas estructurados (Tool+Schema reportado al 90,0%).
- Recuperacion en contexto largo tipo passkey (100,0% en 2K/4K/8K con 4096 slots) y MRCR (99,44% en `4k_8k` por debajo de la capacidad total del banco, 6144 tokens).
- Memoria O(1) en inferencia hasta 16M de tokens segun la model card.
- Decodificacion especulativa DFly2 con MTP de 7 tokens mediante qwenling.
- Modo de contexto corto con paridad bit-exacta respecto al modelo original para T < 2304.
- No se documentan capacidades de vision, audio ni tool calling nativo distinto del soporte de esquemas.

## Casos de uso

- Analisis de documentos extensos (contratos, expedientes, codigo legacy) de cientos de miles de tokens: la memoria O(1) de MES-KV evita el OOM que sufre el modelo base a partir de 64K en una GPU de 16 GB, permitiendo procesar documentos completos sin trocear.
- Atencion al cliente multi-turno con historial muy largo: el estado fijo de 396,6 MiB permite mantener conversaciones de dias sin crecimiento de VRAM, con soporte en ingles, japones y chino.
- Generacion de codigo asistida en repositorios grandes: la ventana de 1M+ tokens permite incluir multiples ficheros y dependencias en el prompt, y el soporte de Tool+Schema (90,0%) facilita integrarlo en pipelines de CI/CD con llamadas a herramientas.
- Razonamiento matematico y resolucion de problemas: el 95,0% en GSM8K en tareas cortas lo hace adecuado para tutoria o generacion de soluciones paso a paso en produccion.
- Recuperacion de informacion en corpus masivos (RAG de ultima etapa): el 99,44% en MRCR `4k_8k` y el 100,0% en passkey hasta 8K lo hacen viable para reordenar y extraer respuestas sobre contextos recuperados muy largos.
- Despliegue en hardware de consumo: con 11,85-12,07 GB de VRAM asignada en una RTX 5060 Ti 16 GB y 200,1 tok/s en decodificacion corta, es apto para prototipado local y entornos de desarrollo sin GPU de datacenter.
- Analisis de logs o trazas de sistemas: la proteccion de tramos contiguos de 12 tokens para identificadores y numeros reduce la perdida de IDs y valores numericos al comprimir el contexto.

## Benchmarks y rendimiento

Los datos publicados comparan Teacher (QSA BF16, limite 64K) y Student (MES-KV O(1), limite 1M) en la misma RTX 5060 Ti 16 GB con cuantizacion `Compact` `.strata` y decodificacion especulativa DFly2:

| Eje de evaluacion | Teacher (QSA BF16, 64K) | Student (MES-KV O(1), 1M) |
|---|---|---|
| VRAM asignada del motor (con DFly2) | 12,96 GB | 11,85-12,07 GB |
| Memoria GPU viva (2K a 128K) | 13.939-13.952 MiB (>64K OOM) | 12.473-12.885 MiB |
| Perplejidad held-out (2K) | 17,2889 | 17,2889 (delta 0,0000) |
| Perplejidad held-out (8K / 16K) | 6,3243 / 11,2240 | 6,3149 / 11,1566 |
| Perplejidad held-out (post-2304) | 10,4164 | 10,3433 |
| GSM8K / IFEval / Tool+Schema (<2304 tok) | 95,0% / 76,0% / 90,0% | 95,0% / 76,0% / 90,0% |
| Passkey multi-profundidad (2K/4K/8K) | 9/9 (100,0%) | 9/9 (100,0%) |
| DFly2 decode (corto / 12K) | 188,1 tok/s (tau 2,46) / 103,5 tok/s (tau 1,67) | 200,1 tok/s (tau 2,59) / 113,1 tok/s (tau 2,13) |

Adicionalmente, en OpenAI MRCR 2-Needle (`4k_8k`) por debajo de la capacidad total del banco (6144 tokens), el modelo obtiene 99,44% con 0,0% de intercambio ordinal y reconstruye un poema de 400 tokens con una puntuacion de 98,3 (dato parcial en la model card). No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,85-12,07 GB asignada en configuracion `Compact` `.strata` con DFly2 sobre el modelo base en BF16/FP8; el sidecar MES-KV anade solo 10,80 MiB.
- GPU recomendadas: RTX 5060 Ti 16 GB (validada por el autor, `sm_120`); cualquier GPU con 16 GB o mas deberia poder ejecutar la configuracion `Compact`. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en RTX 5060 Ti 16 GB; la configuracion `Ultra` de qwenling sugiere menor huella, aunque no se detallan sus cifras.
- Opciones de despliegue: `qwenling` (runtime propio con `.strata` Compact/Balanced/Ultra y DFly2), o Hugging Face `Qwen/Qwen4-35B-A3B` en BF16/FP8 con el `mes_kv_patcher.py` incluido. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 200,1 tok/s en decodificacion corta (tau 2,59) y 113,1 tok/s a 12K de contexto (tau 2,13) en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 64K practico en 16 GB (OOM por encima) | O(T), 20,00 GiB a 1M en BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MES-KV | 35B totales / 3B activos | 1M+ (hasta 16M segun model card) | O(1), 180,6-396,6 MiB | Apache-2.0 | Hugging Face (sidecar 10,80 MiB) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos MoE de ~35B (por ejemplo, familias Mixtral o Qwen3-MoE) no esta respaldada por datos de la informacion proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB y solo contiene el sidecar `mes_kv.safetensors`; es imprescindible descargar `Qwen/Qwen4-35B-A3B` para obtener los pesos completos.
- La identidad bit-exacta con el modelo original solo esta garantizada para T < 2304; por encima de ese umbral la salida depende del banco MES-KV y de la destilacion.
- La evaluacion publicada se limita a una RTX 5060 Ti 16 GB y a tareas cortas (GSM8K, IFEval, Tool+Schema, passkey, MRCR); no hay datos de MMLU, HumanEval ni benchmarks multilingues amplios.
- Solo se declaran tres idiomas (en, ja, zh); el rendimiento en castellano no esta documentado.
- El runtime `qwenling` y el parche `mes_kv_patcher.py` son codigo del autor; la compatibilidad con ecosistemas estandar (vLLM, TGI, llama.cpp) no esta verificada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el sidecar deben cumplir sus respectivas condiciones; el sidecar se distribuye bajo la misma licencia del repositorio.
- La cuantizacion `Compact` `.strata` es especifica de qwenling y no es un formato estandar de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/Qwen4-35B-A3B-MES-KV
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime qwenling: https://github.com/mikan-919/qwenling
- Technical Report (Zenodo): https://doi.org/10.5281/zenodo.25472883
- MES-KV Paper (Zenodo): https://doi.org/10.5281/zenodo.25060605
