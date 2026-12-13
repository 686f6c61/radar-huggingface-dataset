# moonlight54/SysPreTrain-10M

## Resumen

SysPreTrain-10M es un modelo de lenguaje de tipo causal entrenado desde cero por el usuario moonlight54, orientado exclusivamente a dominios de sistemas de aprendizaje automatico (ML Systems): inferencia con KV-cache, kernels CUDA, enrutamiento en arquitecturas MoE, entrenamiento distribuido, post-entrenamiento con RLVR y decodificacion especulativa en serving. No ha recibido preentrenamiento general de web; su corpus son seis datasets verificables de la suite OpenMLSys. Con 10,33 millones de parametros no-embedding y 13,47 millones totales, es un modelo de escala muy reducida pensado como banco de pruebas reproducible.

El modelo sigue una arquitectura LlamaForCausalLM estandar con 6 capas, dimension 384, atencion GQA (6 cabezas de consulta, 2 de clave/valor), RoPE, RMSNorm y SwiGLU, con embeddings BPE de dominio atados de 8K. Se entreno en 872 pasos sobre 21,43 millones de tokens en 48,1 segundos en una MIG 2g.48gb de NVIDIA RTX PRO 6000 Blackwell, alcanzando una perdida final de 0,1680.

Su relevancia actual es metodologica: el autor lo presenta como demostracion empirica del compromiso optimo de Chinchilla en regimen isocrono, comparandolo con su hermano SysPreTrain-22M bajo un presupuesto fijo de 48 segundos. El modelo de 10M supera al de 22M en relacion tokens/parametro, perdida final, BPB y pass@1 en kernels C++17 compilados con g++ -O3, lo que lo convierte en un caso de estudio util para investigadores interesados en scaling laws y en preentrenamiento de dominio estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA, RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 13.472.640 |
| Parametros activos | no disponible (no es MoE pese a la etiqueta del Hub) |
| Longitud de contexto | no disponible (entrenado con secuencias cortas; embeddings de 8K) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 26,95 MB, 56 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 6 capas con dimension oculta 384, dimension intermedia 1152, 6 cabezas de consulta y 2 de clave/valor (GQA), normalizacion RMSNorm pre-norm, activacion SwiGLU y embeddings BPE de dominio de 8K vocabulario atados a la capa de salida. No emplea mezcla de expertos ni atencion lineal; la etiqueta "moe" del Hub hace referencia al dominio de entrenamiento (enrutamiento MoE), no a la arquitectura del modelo.

El entrenamiento se realizo integramente desde cero, sin preentrenamiento general de web, sobre seis datasets de la suite OpenMLSys: OpenKV-PostTrain-500K, OpenCUDA-RLVR-250K, OpenMoE-Routing-200K, OpenDistTrain-200K, OpenPostTrain-RLVR-200K y OpenServe-SpecDec-200K. La ejecucion duro 48,1 segundos en 872 pasos, procesando 21,43 millones de tokens a 445.988 tokens por segundo en una MIG 2g.48gb de NVIDIA RTX PRO 6000 Blackwell, con descenso de perdida de 9,0625 a 0,1680. El autor menciona entrenamiento con RLVR (refuerzo con recompensas verificables) sobre objetivos JSON y C++17, aunque la model card no detalla el algoritmo exacto ni el uso de DPO o RLHF convencional.

## Capacidades

- Generacion de texto tecnico especializado en sistemas ML: descripciones de KV-cache, planificacion de entrenamiento distribuido, enrutamiento MoE y decodificacion especulativa.
- Sintesis de kernels CUDA y C++17 con compilacion verificable mediante g++ -O3 (pass@1 del 66,7% en la evaluacion en vivo del autor).
- Generacion de JSON verificable para objetivos de RLVR (BPB de 0,0379 en el conjunto SysRLVR).
- Razonamiento de un solo paso sobre problemas de sistemas; no se documenta razonamiento multi-paso ni modo thinking extendido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (language: en).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de kernels C++17 para operaciones de reduccion en warp (por ejemplo, sumas de 32 lanes): el modelo fue entrenado especificamente sobre este tipo de objetivos y su salida se puede compilar y verificar automaticamente con g++ -O3, lo que permite integrarlo en un bucle de sintesis-verificacion.
- Prototipado de microkernels CUDA en docencia: al ser un modelo de 13,47M de parametros, se puede ejecutar en cualquier GPU consumer o incluso en CPU, sirviendo como ejemplo didactico de generacion de codigo de sistemas.
- Generacion de configuraciones JSON verificables para pipelines de entrenamiento distribuido: el modelo produce salidas estructuradas evaluables por un verificador, util para probar frameworks de post-entrenamiento con recompensas verificables.
- Estudio de scaling laws en regimen isocrono: investigadores pueden reproducir la comparacion 10M frente a 22M bajo presupuesto fijo de 48 segundos para validar el compromiso de Chinchilla en dominios estrechos.
- Banco de pruebas de infraestructura de serving: por su tamano minimo, sirve para validar pipelines de text-generation-inference, endpoints compatibles y decodificacion especulativa sin coste de GPU relevante.
- Generacion de trazas sinteticas de enrutamiento MoE para aumentar datasets de investigacion: el modelo puede producir ejemplos plausibles de decisiones de enrutamiento que luego se filtran con verificadores.
- Educacion en arquitecturas transformer: con 6 capas y 384 dimensiones, es inspeccionable por completo y adecuado para cursos sobre GQA, RoPE y SwiGLU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparacion isocrona a 48 segundos):

| Modelo | Parametros no-emb / total | Pasos | Tokens vistos | D/N | Throughput | Perdida final | SysRLVR-BPB | pass@1 C++17 en vivo | Media RLVR en vivo |
|---|---|---|---|---|---|---|---|---|---|
| SysPreTrain-22M | 22,42M / 25,57M | 467 | 11,48M | 0,45x | 238.816 tok/s | 0,2734 | 0,1591 | 60,0% (3/5) | 0,3833 |
| SysPreTrain-10M | 10,33M / 13,47M | 872 | 21,43M | 1,59x | 445.988 tok/s | 0,1680 | 0,0379 | 66,7% (4/6) | 0,4167 |

Resultados por split held-out con el verificador en vivo:

| Split | Puntuacion |
|---|---|
| OpenKV-PostTrain-500K | 0,0000 |
| OpenCUDA-RLVR-250K | 0,5000 |
| OpenMoE-Routing-200K | 0,5000 |
| OpenDistTrain-200K | 0,5000 |
| OpenPostTrain-RLVR-200K | 0,5000 |
| OpenServe-SpecDec-200K | 0,5000 |

BPB global en held-out: 0,0827. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (26,95 MB de pesos mas cache de activaciones y KV), por lo que cabe en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; el entrenamiento original uso una MIG 2g.48gb de NVIDIA RTX PRO 6000 Blackwell.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el Hub lo marca como compatible con endpoints), llama.cpp y Ollama si se convierte a GGUF (no se publican pesos GGUF oficiales).
- Latencia y throughput: el autor reporta 445.988 tokens por segundo en entrenamiento; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SysPreTrain-10M | 13,47M totales | no disponible | Preentrenamiento de dominio ML Systems desde cero | Apache 2.0 | Hugging Face |
| SysPreTrain-22M | 25,57M totales | no disponible | Mismo enfoque, mayor escala | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Preentrenamiento general web | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | Preentrenamiento general web | Apache 2.0 | Hugging Face |

La comparacion con modelos de proposito general no es directa: SysPreTrain-10M esta especializado en un dominio estrecho y no compite en tareas generales. Frente a su hermano 22M, la comparacion isocrona favorece al 10M en todas las metricas reportadas.

## Limitaciones y advertencias

- Modelo de dominio estrecho: no ha recibido preentrenamiento general, por lo que su rendimiento en tareas fuera de ML Systems sera practicamente nulo.
- Vocabulario BPE de 8K especifico de dominio: fuera del corpus de sistemas producira tokenizaciones pobres y texto incoherente.
- Riesgo alto de alucinacion en cualquier consulta fuera de distribucion; las salidas de codigo deben compilarse y verificarse siempre.
- Puntuacion 0,0000 en el split OpenKV-PostTrain-500K, lo que sugiere un fallo sistematico en ese subdominio.
- Solo soporta ingles; no se documenta capacitacion multilingue.
- El identificador del Hub incluye la etiqueta "moe", pero la arquitectura es densa; conviene no confundir el dominio de entrenamiento con la arquitectura.
- Tamano de contexto no documentado; no debe asumirse una ventana larga.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion externa de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y el riesgo de salidas incorrectas hacen desaconsejable su uso en produccion sin verificacion automatica.
- No se han publicado evaluaciones independientes; todas las metricas provienen del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonlight54/SysPreTrain-10M
- Modelo hermano SysPreTrain-22M: https://huggingface.co/moonlight54/SysPreTrain-22M
- Coleccion OpenKV Suite: https://huggingface.co/collections/moonlight54/openkv-suite-llm-inference-kv-cache-and-rlvr
- Space interactivo OpenKV-Studio (ZeroGPU): https://huggingface.co/spaces/moonlight54/OpenKV-Studio
- Blog de referencia SWE-PreTrain: https://wenhaochai.com/blogs/swe-pretrain.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset OpenKV-PostTrain-500K: https://huggingface.co/datasets/moonlight54/OpenKV-PostTrain-500K
- Dataset OpenCUDA-RLVR-250K: https://huggingface.co/datasets/moonlight54/OpenCUDA-RLVR-250K
- Dataset OpenMoE-Routing-200K: https://huggingface.co/datasets/moonlight54/OpenMoE-Routing-200K
- Dataset OpenDistTrain-200K: https://huggingface.co/datasets/moonlight54/OpenDistTrain-200K
- Dataset OpenPostTrain-RLVR-200K: https://huggingface.co/datasets/moonlight54/OpenPostTrain-RLVR-200K
- Dataset OpenServe-SpecDec-200K: https://huggingface.co/datasets/moonlight54/OpenServe-SpecDec-200K
