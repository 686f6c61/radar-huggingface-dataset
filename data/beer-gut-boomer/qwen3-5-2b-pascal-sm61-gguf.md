# Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF

## Resumen

`Qwen3.5-2B-Pascal-sm61-GGUF` es una redistribucion cuantizada en formato GGUF del modelo base `Qwen/Qwen3.5-2B`, publicada por el usuario Beer-Gut-Boomer. Su proposito no es entrenar un modelo nuevo, sino ofrecer una conversion auditable y optimizada para GPU NVIDIA Pascal (arquitectura `sm_61`, como GT 1030, GTX 1050 Ti, GTX 1070/1080, Tesla P40 o Quadro P5000) y CPUs antiguas con AVX1, donde las cuantizaciones comunitarias habituales (orientadas a Tensor Cores Ampere/Hopper y AVX2/AVX-512) rinden mal o directamente no son compatibles.

El modelo conserva los pesos originales de Qwen3.5-2B sin fine-tuning ni LoRA (`do_lora = False`), con 1.942.653.248 parametros. La conversion aplica calibracion con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens orientado a codigo Python/C++17/CUDA, tool calling y matematicas, y restringe la salida a cuantizaciones K-quant lineales de ancho de bits par (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en `F32`, verificadas mediante un script de auditoria que garantiza la ausencia de tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4`.

Es relevante porque cubre un nicho de hardware infravalorado: equipos con Pascal y estaciones de trabajo antiguas que no pueden ejecutar cuantizaciones modernas con buen rendimiento. El repositorio ocupa 3,3 GB e incluye al menos dos ficheros GGUF (`q4k` de 1,15 GiB y `q8_0`), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV de 131K en el contexto de planificacion de VRAM multi-GPU, sin confirmar el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo K-quants lineales de ancho par; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3.5-2B`, un transformer denso de aproximadamente 1,94 mil millones de parametros. Esta publicacion no modifica los pesos: no se aplico LoRA, RL ni ningun tipo de actualizacion por gradiente, con el objetivo explicito de evitar olvido catastrofico y deriva de comportamiento respecto al checkpoint original.

El proceso de conversion consta de tres pasos: primero, conversion limpia de los checkpoints nativos (incluido `MXFP4` donde aparezca) a un perfil compatible con Pascal; segundo, calibracion con `llama-imatrix` sobre un corpus de unos 630.000 tokens con la siguiente composicion: 40% Python/C++17/CUDA para `sm_61`, 25% etiquetas de tool call y JSON, 20% matematicas y razonamiento, y 15% prosa; tercero, cuantizacion estricta a `Q4_K`, `Q6_K` y `Q8_0` con normas y routers en `F32`, seguida de una auditoria automatizada (`pascal_gguf_audit.py`) que verifica cero tensores prohibidos y publica sumas SHA256.

La justificacion tecnica del perfil es concreta: Pascal `sm_61` carece de Tensor Cores y tiene una tasa nativa de FP16 de 1:64, pero soporta INT8 `__dp4a` con buen rendimiento. El bloque `block_q4_K` (144 bytes, `qs[128]`) se alinea con lineas de cache GPU de 128 bytes y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de busqueda de 9 operaciones de `IQ4_XS` y el trafico extra de mascaras de `Q5_K`.

## Capacidades

- Generacion de texto conversacional en el formato esperado por el pipeline `text-generation`.
- Razonamiento y matematicas, reforzados en la calibracion `imatrix` con un 20% del corpus.
- Generacion de codigo en Python, C++17 y CUDA, con un 40% del corpus de calibracion dedicado a estos lenguajes.
- Tool calling y salida estructurada JSON, con un 25% del corpus dedicado a etiquetas de tool call y JSON.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Soporte de etiquetas think heredado del modelo base (mencionado en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia en GPU Pascal de gama baja: el fichero `q4k` (1,15 GiB) cabe en una GT 1030 de 2 GB o una GTX 1050 Ti de 4 GB, permitiendo ejecutar un modelo de 2B en equipos que no pueden cargar cuantizaciones modernas con buen rendimiento.
- Asistente de codigo local en estaciones de trabajo antiguas: la calibracion `imatrix` con 40% de Python/C++17/CUDA preserva los pesos sensibles a sintaxis, por lo que el modelo es adecuado para autocompletado y generacion de fragmentos en entornos sin GPU moderna.
- Automatizacion con tool calling en hardware legacy: el 25% del corpus de calibracion dedicado a etiquetas de tool call y JSON reduce el riesgo de salidas malformadas, util en pipelines de agentes que corren en servidores con Tesla P40 o Quadro P5000.
- Despliegue en CPU con AVX1: el perfil evita instrucciones AVX2/FMA/BMI2, por lo que puede ejecutarse en workstations Ivy Bridge mediante `llama.cpp` o `ik_llama.cpp` compilados para `sm_61`.
- Prototipado offline y educacion: al ser un GGUF auditable con sumas SHA256 y sin deriva respecto al base, sirve para ensenar cuantizacion K-quant y comparar `Q4_K` frente a `Q8_0` en el mismo hardware.
- Evaluacion de motores de inferencia alternativos: el repo documenta motores especificos (`ik_llama.cpp`, `Pascal-GP102-sFNX-Port`, `PolyStrata`), lo que lo convierte en un banco de pruebas para medir throughput y latencia en `sm_61`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas numericas frente al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: `q4k` ocupa 1,15 GiB en disco y cabe en 2 GB de VRAM; `q8_0` esta pensado para 4 GB de VRAM (GTX 1050 Ti).
- GPU recomendadas: GT 1030 (2 GB, `Q4_K`), GTX 1050 Ti (4 GB, `Q8_0`), Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- Cabe en GPU de consumo: si, en GT 1030 y GTX 1050 Ti con las cuantizaciones indicadas.
- Opciones de despliegue: `llama.cpp` y `ik_llama.cpp` compilados para `sm_61`, `Pascal-GP102-sFNX-Port`, y `PolyStrata` (`strata-poly`) cuando los pesos exceden la VRAM de una sola tarjeta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pascal-sm61-GGUF | 1,94 B | no disponible | GGUF (Q4_K, Q6_K, Q8_0) | Apache 2.0 | Optimizado para Pascal `sm_61` y AVX1 |
| Qwen/Qwen3.5-2B (base) | 1,94 B | no disponible | safetensors | Apache 2.0 | Checkpoint original sin cuantizar |
| Cuantizaciones GGUF comunitarias de Qwen3.5-2B | 1,94 B | no disponible | GGUF (perfil variable) | Apache 2.0 | Orientadas a Ampere/Hopper y AVX2/AVX-512 |

La diferencia clave frente a las cuantizaciones comunitarias es el perfil estricto de K-quants lineales de ancho par y la ausencia de tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` y `MXFP4`, lo que garantiza compatibilidad con `sm_61`. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- Al no haberse aplicado fine-tuning, el modelo hereda todos los sesgos y limitaciones del checkpoint `Qwen/Qwen3.5-2B` original, que no se detallan en la informacion disponible.
- Riesgo de alucinacion propio de un modelo de 2B parametros; la cuantizacion `Q4_K` puede incrementarlo ligeramente frente al checkpoint en precision completa.
- La calibracion `imatrix` esta sesgada hacia codigo y tool calling; el rendimiento en prosa general o dominios no cubiertos por el corpus puede degradarse respecto a una cuantizacion generica.
- El contexto maximo nativo no esta confirmado en la documentacion; la mencion a 131K aparece en el contexto de planificacion de VRAM multi-GPU y no debe asumirse como contexto soportado.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue uniforme.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3.5-2B` en su propia model card.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- Los motores recomendados (`PolyStrata`, `Pascal-GP102-sFNX-Port`, `ik_llama.cpp` personalizado) son proyectos externos del mismo autor, con mantenimiento y soporte no garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Factoria de entrenamiento y cuantizacion Pascal `sm_61`: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
