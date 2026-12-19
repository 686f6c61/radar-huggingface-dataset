# ichibanm/Qwen4-35B-A3B-XENO

## Resumen

Qwen4-35B-A3B-XENO es una distribucion de pesos del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen) comprimidos sin perdida mediante el codec XENO, publicado por ichibanm (Romain Abdel-Aal). No es un modelo nuevo ni un ajuste fino: es el checkpoint original de 33 shards empaquetado tensor a tensor con un codec de compresion sin perdida, pasando de 113,65 GB a 75,38 GB (66,32 % del tamano original) con payload BF16 bit-identico verificado por SHA-256 y `memcmp == 0` en cada tensor.

La relevancia de esta publicacion es practica: permite cargar el modelo en memoria mediante `mmap` y descompresion SIMD shard a shard directamente en tensores de PyTorch/`transformers`, sin escribir en disco los `.safetensors` desempaquetados (0 bytes). Ademas, el motor opcional `xeno-2765` permite computar directamente sobre pesos BF16 comprimidos en CPU sin materializar las matrices completas.

Al tratarse de una reempaquetacion del modelo base, las capacidades, arquitectura y rendimiento de inferencia son las del Qwen4-35B-A3B original; el valor anadido esta en el almacenamiento y la carga en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin perdida (codec XENO, no es cuantizacion); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors.xnt` (contenedor XNT1, 33 shards) y `.safetensors` reconstruible bajo demanda |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, segun la nomenclatura del checkpoint. No se dispone en la informacion proporcionada de detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion es el codec XENO (version `v0.9.1`, XENO x SuperSpear): compresion sin perdida de pesos BF16 con verificacion SHA-256 por tensor en el empaquetado y opcional en la carga (`verify=True`). Incluye un loader de streaming con `mmap` y decodificacion SIMD in-place hacia tensores `torch.bfloat16` (sin copia intermedia en NumPy ni copias completas adicionales), un camino escalar portable para Arm64 (DGX Spark / Grace) y kernels AVX2/AVX-512 en x86_64. El motor opcional `xeno-2765` en C99/AVX2/AVX-512 reporta `XenoV3Linear` Modo 0x07 con 72,47-72,54 % de RAM viva, almacenamiento `tANS-11` zero-aware al 66,40 %, Prompt-Lookup Self-Speculative de 1,85x en CPU y recuperacion `XPv4` de 1M-4,19M.

## Capacidades

- Generacion de texto en BF16 con los pesos exactos del Qwen4-35B-A3B original (sin perdida de perplejidad).
- Capacidades multimodales segun el tag `image-text-to-text` del repositorio (heredadas del modelo base).
- Carga en streaming shard a shard con `mmap` y decodificacion SIMD directa a RAM/VRAM.
- Verificacion de integridad por tensor (SHA-256) durante la carga.
- Computo opcional sobre pesos comprimidos en CPU sin materializar matrices completas (motor `xeno-2765`).
- Reconstruccion opcional de shards `.safetensors` estandar para motores GPU de terceros.
- Tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Despliegue con almacenamiento reducido: el checkpoint ocupa 75,38 GB en lugar de 113,65 GB, lo que reduce el espacio en disco y el tiempo de descarga en entornos con almacenamiento limitado, manteniendo pesos identicos bit a bit.
- Carga rapida en memoria en clusters: el loader `load_xnt_into_model` decodifica directamente a VRAM con `mmap`, evitando el paso previo de desempaquetar 113,65 GB a `.safetensors` en disco.
- Verificacion de integridad en produccion: `verify=True` revalida el SHA-256 de cada shard al cargar, util en pipelines donde la corrupcion de pesos es un riesgo operativo.
- Inferencia en CPU con memoria restringida: el motor `xeno-2765` permite computar desde pesos BF16 comprimidos (72,47-72,54 % de RAM viva) sin materializar las matrices completas.
- Hosts Arm64 (DGX Spark / Grace): el camino escalar portable permite cargar y ejecutar el modelo con los mismos bytes, aunque mas lento que los kernels AVX2.
- Integracion con motores GPU estandar: para vLLM, SGLang u Ollama se puede hacer streaming load via `load_xnt_into_model()` o reconstruir los shards `.safetensors` en disco antes de arrancar el motor.
- Reproducibilidad de investigacion: la publicacion incluye el codigo de empaquetado y benchmark para que terceros reproduzcan la compresion y las mediciones en su propio hardware.

## Benchmarks y rendimiento

Datos de rendimiento del codec y del loader (no son benchmarks de calidad del modelo):

| Metrica | Valor |
|---|---|
| Tamano original | 113,65 GB |
| Tamano comprimido | 75,38 GB (66,32 %) |
| Perdida de perplejidad | 0 (payload BF16 bit-identico, SHA-256 y `memcmp == 0`) |
| Almacenamiento por shard (medido) | 227,5 MB de pesos BF16 por shard, almacenados al 66,18 % |
| RAM viva `XenoV3Linear` Modo 0x07 | 72,47-72,54 % |
| Almacenamiento `tANS-11` zero-aware | 66,40 % |
| Self-speculative Prompt-Lookup en CPU | 1,85x |
| Tests del motor `xeno-2765` | 23/23 CTest, 10/10 jobs de CI |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de velocidad del loader (s/shard y GB/s) aparecen truncados en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos (35B parametros a 2 bytes), mas KV cache y activaciones; no disponible un calculo exacto en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, encajan GPUs de 80 GB o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en BF16 sin cuantizacion adicional (no documentada en este repositorio).
- Despliegue: `transformers` con el loader `xnt.py` incluido; vLLM, SGLang y Ollama mediante streaming load o reconstruccion previa de `.safetensors`.
- CPU: motor `xeno-2765` en C99 con AVX2/AVX-512 (x86_64) y fallback escalar en Arm64; self-speculative de 1,85x en CPU.
- Latencia y throughput de inferencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO | 35B totales / 3B activos | no disponible | `.safetensors.xnt` (BF16 sin perdida) | Apache-2.0 | Reempaquetado del base; 75,38 GB |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | `.safetensors` (BF16) | Apache-2.0 | 113,65 GB; pesos identicos bit a bit |
| Alternativas de cuantizacion (p. ej. GGUF Q4) | 35B totales / 3B activos | no disponible | GGUF | segun cuantizacion | Menor tamano pero con perdida de precision; no comparable en fidelidad |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todas las limitaciones, sesgos y riesgos de alucinacion del Qwen4-35B-A3B original, que no se detallan en la informacion disponible.
- El formato `.xnt` requiere el codigo `xnt.py` y el codec XENO para cargar; los motores GPU estandar (vLLM, SGLang, Ollama) no lo integran de forma nativa y necesitan streaming load o reconstruccion a `.safetensors`.
- La carga con `trust_remote_code=True` implica ejecutar codigo del repositorio; conviene auditar `xnt.py` antes de usarlo en produccion.
- El camino Arm64 usa un fallback escalar mas lento que los kernels AVX2.
- El ahorro de espacio (66,32 %) es menor que el de una cuantizacion con perdida; si se prioriza reducir VRAM sobre la fidelidad, este formato no lo consigue.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y del codec.
- No hay datos publicados de benchmarks de calidad ni de idiomas soportados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo XENO: https://github.com/bahira/xeno
- Release v0.9.1: https://github.com/bahira/xeno/releases/tag/v0.9.1
- Apoyo al autor: https://ko-fi.com/bahira
