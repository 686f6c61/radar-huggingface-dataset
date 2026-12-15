# Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF

## Resumen

Granite-4.1-3B-Pascal-sm61-GGUF es una redistribucion cuantizada en GGUF del modelo base `ibm-granite/granite-4.1-3b` de IBM, publicada por el usuario Beer-Gut-Boomer. El objetivo declarado del autor es ofrecer una version optimizada especificamente para GPUs NVIDIA Pascal (`sm_61`, familias GP108 a GP102, como GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080 o Tesla P40), que carecen de Tensor Cores y tienen una tasa nativa de FP16 muy limitada (`1:64`), pero si soportan INT8 via `__dp4a`.

El modelo parte de Granite 4.1 3B y le aplica un LoRA de ajuste supervisado orientado a codigo y tool calling (100 pasos sobre 3.783 ejemplos verificados), una calibracion `imatrix` con corpus de codigo y JSON, y una cuantizacion lineal estricta a `Q4_K`/`Q6_K`/`Q8_0` con normas en F32, auditada para evitar tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4`. El resultado es un paquete GGUF de 8,4 GB en el repositorio, pensado para ejecutarse en `llama.cpp`/`ik_llama.cpp` en hardware antiguo.

Es relevante porque atiende un nicho poco cubierto: despliegue local de LLMs en GPUs Pascal y hosts AVX1, donde las cuantizaciones comunitarias estandar (orientadas a Ampere/Hopper y `AVX2`/`AVX-512`) rinden peor o directamente no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 4.1 3B; detalles de capas no disponibles) |
| Parametros totales | 3B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona KV de 131K en tablas de despliegue, pero no confirma el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (lineales, con normas/routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Granite 4.1 3B (numero de capas, dimensiones, atencion, etc.). Lo que si describe es el proceso de adaptacion aplicado en esta redistribucion:

1. LoRA de ajuste supervisado orientado a codigo y tool calling: 100 pasos sobre 3.783 ejemplos de codigo y etiquetas de tool call verificados por ejecucion, con `r=16`, `lora_alpha=32`, `lr=2e-5` y schedule coseno, aplicado sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y fusionado en BF16.
2. Calibracion `llama-imatrix` con un corpus de aproximadamente 630K tokens (40% Python/C++17/CUDA `sm_61`, 25% tool calls/JSON, 20% matematicas/razonamiento, 15% prosa) para proteger los pesos sensibles al codigo frente a la perdida por cuantizacion a 4 bits.
3. Cuantizacion lineal estricta a `Q4_K`/`Q6_K`/`Q8_0` con normas y routers en F32, auditada con `pascal_gguf_audit.py` y `SHA256SUMS`.

La justificacion tecnica del autor es que `block_q4_K` (144 bytes, `qs[128]`) se alinea a lineas de cache GPU de 128 bytes y descomprime nibbles de 4 bits en 2 operaciones ALU antes de `__dp4a`, evitando tablas de lookup de `IQ4_XS` y trafico extra de mascaras de `Q5_K`, lo que resulta mas eficiente en Pascal sin Tensor Cores.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo reforzada mediante el LoRA de SFT sobre Python, C++17 y CUDA.
- Tool calling / function calling con formato JSON de etiquetas de tool call reforzado en el ajuste.
- Razonamiento y matematicas (el corpus de calibracion incluye un 20% de matematicas/razonamiento, aunque no hay benchmarks que lo cuantifiquen).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Modo de razonamiento con etiquetas think: la model card menciona RL con etiquetas think en el pipeline general, pero no confirma que este modelo concreto las use de forma destacada.
- Compatible con endpoints (`endpoints_compatible` en tags).

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: el modelo puede ejecutarse en GPUs Pascal de 4-6 GB (GTX 1050 Ti, Quadro P2000/P2200) con la cuantizacion Q4_K, permitiendo autocompletado y generacion de funciones Python o C++ en equipos sin Tensor Cores.
- Automatizacion de tool calling en pipelines locales: el ajuste refuerza el formato JSON de llamadas a herramientas, lo que facilita integrarlo como agente que invoca funciones o APIs en entornos con recursos limitados.
- Prototipado de agentes multi-paso en hardware de bajo coste: al caber en VRAM de 4-6 GB, se puede desplegar con `llama.cpp` o `ik_llama.cpp` para experimentar con flujos de razonamiento y llamadas encadenadas sin GPU moderna.
- Generacion de codigo CUDA `sm_61`: el corpus de calibracion incluye un 40% de Python/C++17/CUDA `sm_61`, lo que lo hace adecuado para asistir en la escritura de kernels para GPUs Pascal.
- Educacion y experimentacion con cuantizacion: al incluir auditoria de tensores y `SHA256SUMS`, sirve como referencia reproducible para estudiar el impacto de `imatrix` y K-quants en hardware antiguo.
- Despliegue en servidores con CPU AVX1: la model card menciona hosts Ivy Bridge (`AVX1+F16C`, sin `AVX2`/`FMA`/`BMI2`), por lo que el modelo puede correr en CPU en entornos legacy donde otras cuantizaciones fallan.
- Chat conversacional ligero en local: para tareas de resumen, redaccion y Q&A en un equipo personal con GPU Pascal, con la cuantizacion Q8_0 si hay 5 GB de VRAM disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona un conjunto de evaluacion (`coding_eval_v1`) usado para verificar que no hubiera solapamiento con el conjunto de entrenamiento, pero no reporta metricas numericas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada: el archivo `granite_4_1_3b-pascal_q4k.gguf` ocupa 1,85 GiB, por lo que la inferencia en Q4_K cabe en GPUs de 4 GB (GTX 1050 Ti). La model card sugiere Q8_0 para Quadro P2000/P2200 de 5 GB. El repositorio completo ocupa 8,4 GB (incluye varias cuantizaciones).
- GPU recomendadas: GTX 1050 Ti 4 GB (Q4_K/Q6_K), Quadro P2000/P2200 5 GB (Q8_0), GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000. La model card menciona tier 1/tier 2 de 4-6 GB Pascal.
- Cabe en GPU consumer: si, en GTX 1050 Ti y modelos Pascal similares con 4 GB o mas en cuantizacion Q4_K.
- Opciones de despliegue: `llama.cpp`, `ik_llama.cpp` (build `sm_61`), `Pascal-GP102-sFNX-Port`, y `PolyStrata` (`strata-poly`) para casos out-of-VRAM con `PeerExpertCache`.
- Latencia y throughput: no disponibles (no se reportan numeros concretos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.1-3B-Pascal-sm61-GGUF | 3B | no disponible | Apache-2.0 | GGUF (Q4_K/Q6_K/Q8_0) | Optimizado para Pascal `sm_61`; LoRA de codigo/tool calling; 25 descargas |
| ibm-granite/granite-4.1-3b (base) | 3B | no disponible | Apache-2.0 | safetensors | Modelo original de IBM; sin ajuste especifico para Pascal |
| Otras cuantizaciones GGUF comunitarias de Granite 4.1 3B | 3B | no disponible | Apache-2.0 | GGUF | Orientadas a Ampere/Hopper y `AVX2`/`AVX-512`; sin auditoria de tensores para Pascal |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 3B proviene del nombre del modelo base.
- No se especifican los idiomas soportados, lo que limita evaluar su comportamiento multilingue.
- No hay benchmarks publicados: el rendimiento real tras el LoRA y la cuantizacion no esta cuantificado.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de razonamiento complejo o contextos largos.
- La longitud de contexto nativa no se confirma; las referencias a 131K en la model card corresponden a configuraciones de despliegue, no necesariamente al contexto del modelo.
- El modelo esta orientado a un nicho muy concreto (Pascal `sm_61`); en GPUs modernas con Tensor Cores puede no aprovechar las optimizaciones disponibles en cuantizaciones estandar.
- La licencia Apache-2.0 permite uso comercial, pero el ajuste LoRA y la cuantizacion son obra del autor de la redistribucion; conviene revisar la documentacion del modelo base de IBM para condiciones adicionales.
- El repositorio tiene muy poca traccion (25 descargas, 0 likes), por lo que no hay validacion comunitaria del rendimiento declarado.
- Las afirmaciones sobre mejoras de precision por `imatrix` y auditoria de tensores provienen del propio autor y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio del pipeline (Pascal sm_61 LLM Training Factory): https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Port sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
