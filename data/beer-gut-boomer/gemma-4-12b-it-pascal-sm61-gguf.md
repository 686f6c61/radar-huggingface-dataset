# Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-12B-it-Pascal-sm61-GGUF es una recuantizacion en formato GGUF de `google/gemma-4-12B-it`, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El objetivo no es entrenar un modelo nuevo, sino generar pesos cuantizados compatibles con las limitaciones de la arquitectura NVIDIA Pascal (`sm_61`, GP104/GP102) y de CPUs antiguas con AVX1, evitando formatos que esas GPU no pueden ejecutar eficientemente (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

El autor lo distribuye en dos niveles de optimizacion: un nivel basico (`Tier-1`, recuantizacion directa) y un nivel superior (`Tier-3`) en el que aplica una matriz de importancia (imatrix) acumulada en FP64, un ajuste DoRA con 250 pasos (r=16, alpha=32) fusionado en FP64 y, por ultimo, una recuantizacion de una sola pasada a formatos K-quant de paridad par. El modelo base tiene 11.907.350.576 parametros (~12B) y una ventana de contexto declarada de entre 8.192 y 12.288 tokens, con un modo de razonamiento configurable.

Es relevante porque cubre un nicho practico: hardware Pascal de 8-16 GB (GTX 1070/1080, P4, P5000) que queda fuera de las recomendaciones habituales de cuantizacion moderna, y lo hace con auditoria automatica de tensores prohibidos y sumas SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192-12.288 tokens (presupuesto de razonamiento configurable segun la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (solo K-quants de paridad par; prohibidos BF16, F16, IQ*, Q3_K, Q5_K, MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF v3 (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, del que esta publicacion no modifica los pesos: el autor declara explicitamente `do_lora = False` para el repositorio base y "zero gradient training" sobre los pesos upstream. Las dos variantes se diferencian en el pipeline de recuantizacion:

- **Tier-1 (Pascal Requant Only)**: recuantizacion directa a formatos lineales puros `sm_61` (`Q4_K`, `Q4_1`, `Q6_K`, `Q8_0`, mas `F32` para normas/routers/SSM), sin imatrix ni adaptadores. Archivos: Q4_K_M 6,50 GiB, Q6_K 9,11 GiB, Q8_0 11,80 GiB.
- **Tier-3 (FP64 I-Matrix + DoRA -> Pascal Requant)**: imatrix calibrada con acumulacion FP64, ajuste DoRA de 250 pasos (r=16, alpha=32) fusionado en FP64 mediante CUDA, y recuantizacion final de una sola pasada. Archivos: Q4_K_M 9,86 GiB, Q6_K 12,09 GiB, Q8_0 14,55 GiB.

La imatrix se construyo sobre un corpus de calibracion de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`) con la siguiente composicion declarada: 40% Python/C++17/CUDA `sm_61`, 25% tool calling/JSON, 20% matematicas y razonamiento, 15% prosa. El resultado se verifica con `pascal_gguf_audit.py`, que exige 0 tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, acompanado de `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento configurable mediante modo "think" (la model card lo describe con etiquetas propias de pensamiento; en la fuente aparece como `<thought>` y se menciona "etiquetas think").
- Soporte de tool calling y function calling, reforzado por el 25% de datos JSON/`<tool_call>` en la imatrix.
- Generacion de codigo, con enfasis especial en Python, C++17 y CUDA `sm_61`.
- Matematicas y razonamiento de varios pasos (20% del corpus de calibracion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints (`endpoints_compatible`) y con `llama.cpp`.

## Casos de uso

- Despliegue en estaciones de trabajo antiguas con Pascal: equipos con GTX 1070/1080, Quadro P4 o P5000 y 8-16 GB de VRAM pueden ejecutar Q4_K_M (6,50 GiB en Tier-1) sin recompilar ni adquirir GPU nuevas.
- Asistentes de codigo en CUDA para targets legacy `sm_61`: la imatrix incluye un 40% de CUDA `sm_61`, C++17 y Python, por lo que los pesos de alta energia en esas capas se preservan mejor tras el redondeo Q4_K/Q6_K.
- Automatizacion con tool calling en entornos con stack CUDA 12.6-12.9 y driver 580 LTS: el formato GGUF v3 estandar permite integrarlo en servidores llama.cpp existentes.
- Razonamiento con presupuesto de contexto controlado: la model card indica un presupuesto de 8.192-12.288 tokens con modo de pensamiento configurable, adecuado para tareas de analisis multi-paso sobre documentos medianos.
- Entornos de investigacion sin Tensor Cores: al evitar BF16 y F16, el modelo evita rutas de ejecucion no soportadas o lentas en GP104/GP108/GP102.
- Archivado reproducible de cuantizaciones auditadas: los SHA256SUMS y la auditoria de tensores prohibidos permiten verificar integridad y formato antes de distribuir pesos a un cluster heterogeneo.
- Procesamiento por lotes en CPU con AVX1: el autor orienta esta publicacion a hosts antiguos con AVX1, donde los formatos K-quant pares de `llama.cpp` funcionan sin depender de kernels AVX2/AVX-512.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas frente a otras cuantizaciones o al modelo base en FP. Los unicos datos cuantitativos publicados son los tamanos de archivo y los parametros del pipeline de optimizacion (250 pasos DoRA, r=16, alpha=32, ~630K tokens de calibracion).

## Requisitos de hardware

- VRAM estimada para inferencia: 6,50 GiB (Q4_K_M Tier-1), 9,11 GiB (Q6_K Tier-1), 11,80 GiB (Q8_0 Tier-1), 9,86 GiB (Q4_K_M Tier-3), 12,09 GiB (Q6_K Tier-3), 14,55 GiB (Q8_0 Tier-3). A estas cifras hay que sumar el espacio de contexto KV.
- GPU recomendadas segun el autor: tier GP104 de gama media, 8-16 GB, que incluye GTX 1070, GTX 1080, Quadro P4 y Quadro P5000. El banner de la model card menciona tambien GT 1030, GTX 1050 Ti y Quadro P2000/P2200 como parte del ambito `sm_61`.
- Cabe en GPU de consumo: si, las GTX 1070/1080 de 8 GB admiten la variante Q4_K_M de Tier-1 (6,50 GiB) con margen limitado para contexto; Q6_K y Q8_0 de Tier-1 y las variantes Tier-3 requieren 10 GB o mas.
- Stack requerido: driver NVIDIA 580 LTS (o `nvdriver` P2P) y CUDA 12.6-12.9 (siempre inferior a 13.0), GGUF v3 estandar.
- Opciones de despliegue: `llama.cpp` (libreria declarada `gguf`), con soporte de endpoints compatibles; el autor cita `llama-imatrix` en el pipeline de calibracion. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Pascal-sm61-GGUF (esta ficha) | ~11,9B | 8.192-12.288 | Q4_K_M, Q6_K, Q8_0 puros `sm_61` | apache-2.0 | Optimizado para Pascal sm_61 y AVX1 |
| `google/gemma-4-12B-it` (modelo base) | ~11,9B | no disponible en la informacion | Pesos nativos (no disponible en detalle) | no disponible en la informacion | Referencia upstream |
| Otras cuantizaciones GGUF comunitarias de Gemma-4-12B-it | ~11,9B | no disponible | Incluyen BF16/F16/IQ*/Q3_K/Q5_K/MXFP4 | no disponible | Orientadas a Ampere/Hopper y AVX2+ |

La informacion disponible no permite una comparativa numerica de rendimiento entre estas variantes; solo consta la diferencia de formatos permitidos y el publico objetivo declarado por el autor.

## Limitaciones y advertencias

- La model card no documenta los sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente al modelo base; no se aportan evaluaciones de fidelidad tras la cuantizacion.
- Idiomas soportados: no disponibles. No se puede asumir un multilingue amplio sin verificar.
- Restricciones de licencia: apache-2.0 declarada en el repositorio, pero la model card no reproduce las condiciones de uso del modelo base `google/gemma-4-12B-it`; conviene revisar la licencia upstream antes de uso comercial en produccion.
- El nombre de archivo de Tier-1 (`gemma4_12b-pascal-Q4_K_M.gguf`, 6,50 GiB) es notablemente menor que el de Tier-3 (9,86 GiB) pese a declarar la misma cuantizacion Q4_K_M; el autor no detalla por que existe esa diferencia de tamano, lo que exige verificar el archivo antes de usarlo en produccion.
- El repositorio ocupa 68,6 GB en total por contener las seis variantes; no es necesario descargarlo completo.
- Los requisitos de driver (580 LTS) y CUDA (12.6-12.9, inferior a 13.0) son restrictivos; no hay informacion sobre compatibilidad con versiones anteriores o posteriores.
- La publicacion tiene 7.786 descargas y solo 2 likes, un volumen de validacion comunitario bajo.
- No se proporcionan resultados de benchmarks ni comparativas de perplexidad frente a cuantizaciones convencionales de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de arquitectura `sm_61` (Space): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub visual y localizador de GPU: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion GP104 Mid-Range (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Coleccion completa `sm_61` Suite: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Enlaces de donacion del autor (Stripe): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
