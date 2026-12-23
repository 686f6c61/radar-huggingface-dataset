# ecogpt/humanizer-v195b-INT8

## Resumen

EcoHuman-1 (INT8) es un ajuste fino especializado en "humanizacion" de texto (reescritura para que suene a escritura humana natural) derivado de `mistralai/Mistral-Large-Instruct-2411`. Lo desarrolla Karsten Palmer junto con EcoGPT, una iniciativa de asistente conversacional de codigo abierto que financia plantacion de arboles. El modelo resuelve un problema concreto: reescribir borradores manteniendo voz, registro, estructura, cifras, nombres propios, citas y placeholders, sin inventar contenido, para reducir la deteccion de texto generado por IA.

Es relevante porque ofrece una familia completa de cuantizaciones (BF16, FP8, INT8 W8A16 Marlin, NVFP4, W4A16, AWQ, GGUF, MLX 3/4/6/8-bit) y versiones destiladas para consumo (27B, 14B, 9B), lo que permite desplegarlo desde un A100/H100 hasta un equipo Apple Silicon. Esta variante concreta es INT8 por canal simetrico (W8A16) con `compressed-tensors`, pensada para ejecutarse con vLLM Marlin en Ampere, Hopper y Blackwell con fidelidad casi identica a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dense, 122,6B activos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | INT8 W8A16 por canal simetrico (Marlin), `lm_head` en BF16; la familia incluye BF16, FP8, NVFP4, W4A16, AWQ, GGUF y MLX 3/4/6/8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | `other` / MRL-0.1 (Mistral AI Research License, solo investigacion y no comercial) |
| Formato de pesos | safetensors (`compressed-tensors`), ~116 GiB; tamano del repo 125,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 122,6B parametros obtenido mediante ajuste fino de `mistralai/Mistral-Large-Instruct-2411`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La especializacion es de tipo "one-shot writing humanizer": dado un borrador, produce una reescritura con voz humana preservando hechos, estructura y elementos verificables.

La innovacion tecnica destacable de esta checkpoint es la cuantizacion: INT8 simetrico por canal en pesos con activaciones en 16 bits (W8A16), implementado con `compressed-tensors` y ejecutado mediante kernels Marlin de vLLM. Esto reduce el peso de ~228,4 GiB (BF16) a ~116 GiB manteniendo, segun el autor, fidelidad casi sin perdida respecto a BF16. El autor certifica un prompt de sistema y unos parametros de decodificacion concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`) con delimitadores `[INST]` de Mistral.

## Capacidades

- Generacion de texto y reescritura estilistica orientada a voz humana (humanizacion de borradores).
- Preservacion de hechos, nombres propios, numeros, fechas, citas directas, URLs, placeholders y encabezados segun las instrucciones del prompt certificado.
- Mantenimiento de estructura de parrafos y listas numeradas o con vinetas.
- Instrucciones en formato Mistral `[INST] ... [/INST]`.
- Capacidad de seguir instrucciones de "no inventar detalles ni conocimiento externo".
- Soporte multilingue: no disponible; la model card declara solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Reescritura de articulos y entradas de blog: el modelo recibe un borrador y devuelve una version con voz mas natural manteniendo cifras, citas y estructura, lo que reduce el tono "generico de IA" en contenido editorial.
- Redaccion de informes tecnicos internos: se le pasa un memo o documento con secciones y datos verificables; el prompt certificado exige conservar encabezados, numeros y salvaguardas, util en entornos donde no se puede alterar la informacion factual.
- Preparacion de documentacion de producto y notas de version: reescribe textos tecnicos manteniendo placeholders, URLs y nombres de API sin inventar detalles.
- Comunicaciones corporativas y correos: suaviza borradores generados por otros modelos para que suenen a un autor humano concreto, respetando registro y punto de vista.
- Flujos de compliance y documentacion regulada: al exigir retencion verbatim de cifras, fechas y citas, encaja en pipelines donde la fidelidad factual es critica y la humanizacion es solo estilistica.
- Generacion de contenido en lote con vLLM: el despliegue con `--enable-prefix-caching` y cuantizacion INT8 permite servir peticiones concurrentes en un A100/H100 para lotes de reescritura.
- Investigacion sobre deteccion de texto IA: sirve como referencia para estudiar evasion de detectores (GPTZero, Pangram) en entornos academicos, siempre bajo la licencia MRL.

## Benchmarks y rendimiento

Datos publicados por el autor (single-pass, K=1). No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible; los benchmarks son especificos del dominio de humanizacion.

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

Notas adicionales del autor:

- En `student_docs_30`, BF16 certificado con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech.
- Smoke gate interno de 16 documentos con EcoSlop-9B (K=1): GZ5 7/16 (43,8%), PG41 9/16 (56,2%), Joint 7/16 (43,8%), Mech Fidelity 43,8%, ratio de longitud mediano 1,155x, retencion de numeros 0,885, loops/bad 0.
- No se publican cifras especificas de esta checkpoint INT8 en la tabla de benchmarks; el autor remite a los valores del master BF16 y quants primarios.

## Requisitos de hardware

- VRAM estimada para inferencia: ~116 GiB de pesos en INT8 W8A16, mas overhead de KV cache y activaciones. El repo ocupa 125,3 GB.
- GPU recomendadas: A100 80GB (requiere tensor parallelism >= 2), H100/H200 80GB o 141GB, B200/B300. El autor declara soporte Marlin en Ampere, Hopper y Blackwell.
- No cabe en GPU de consumo (RTX 4090 24GB, 3090 24GB); para esos entornos existen las versiones destiladas Mini 27B, Mini 14B y Mini 9B, ademas de GGUF y MLX.
- Despliegue: vLLM con Marlin (`vllm serve ecogpt/humanizer-v195b-INT8 --tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`). TGI, llama.cpp y Ollama no estan mencionados para esta checkpoint INT8; para llama.cpp/Ollama se ofrece la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark de dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 INT8 (este) | 122,6B dense, INT8 | no disponible (ejemplo a 4096) | 79,5-80,4% Live GZ5 (All-112, segun quants) | MRL-0.1 (no comercial) | Hugging Face, vLLM Marlin |
| EcoHuman-1 BF16 | 122,6B dense, BF16 | no disponible | 79,5% Live GZ5 (All-112) | MRL-0.1 | Hugging Face, ~228,4 GiB |
| EcoHuman-1 NVFP4 Hybrid | 122,6B dense, NVFP4+FP8 | no disponible | 80,4% Live GZ5 (All-112) | MRL-0.1 | Hugging Face, ~79,6 GiB |
| Mistral-Large-Instruct-2411 (base) | no disponible en la informacion | no disponible | no disponible | MRL-0.1 | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables de humanizacion de texto con datos de benchmark publicados.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso solo de investigacion y no comercial; el uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL seccion 2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y a `ecogpt/humanizer-v195b-INT8`.
- Solo ingles declarado; el rendimiento en otros idiomas no esta verificado.
- Riesgo de alucinacion: aunque el prompt certificado prohibe inventar detalles, el modelo base puede introducir cambios sutiles; conviene validar cifras, nombres y citas en produccion.
- La humanizacion tiene como objetivo reducir detectores de texto IA (GPTZero, Pangram); su uso debe respetar politicas de honestidad academica y editorial del entorno donde se aplique.
- La longitud de contexto real del modelo no se documenta en la model card; el ejemplo de despliegue limita a 4096 tokens.
- El recuento de parametros no ha sido verificado por el autor del recuento; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion INT8 puede degradar ligeramente el comportamiento en casos limite frente a BF16; el autor reporta fidelidad "casi sin perdida" pero no publica benchmarks especificos de esta checkpoint.
- Requiere hardware de datacenter (A100/H100/H200/B200); no es viable en GPU de consumo sin usar las variantes Mini o GGUF/MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Master BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Mistral AI (licencia comercial): https://mistral.ai/contact/
