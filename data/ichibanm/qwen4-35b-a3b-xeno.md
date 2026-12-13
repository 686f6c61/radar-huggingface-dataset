# ichibanm/Qwen4-35B-A3B-XENO

## Resumen

Qwen4-35B-A3B-XENO es una distribución de pesos del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen) publicada por el usuario ichibanm (Romain Abdel-Aal) en diciembre de 2026. No se trata de un modelo nuevo ni de un fine-tune: es el checkpoint original de Qwen4-35B-A3B empaquetado tensor a tensor con el codec de compresión sin pérdidas XENO, que reduce el tamaño en disco de 113,65 GB a 75,38 GB (66,32 %) manteniendo el payload BF16 bit a bit idéntico, verificado con `sha256` y `memcmp == 0` por tensor.

La relevancia de esta publicación es logística más que algorítmica: demuestra que es posible almacenar y cargar un modelo MoE de gran tamaño sin recurrir a cuantización con pérdida, mediante shards `.xnt` que se decodifican directamente en memoria con `mmap` y SIMD, sin escribir `.safetensors` descomprimidos en disco. El repositorio incluye los 33 shards, el tokenizer, la configuración y el cargador de streaming `qwen4_xnt.py`.

El modelo base es un transformer MoE (tag `qwen4_moe`) con capacidades image-text-to-text, según los tags del repositorio. La información proporcionada no detalla el número exacto de parámetros totales ni activos, la longitud de contexto ni la composición del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`); detalles no disponibles |
| Parametros totales | no disponible (la denominacion "35B-A3B" sugiere 35B totales, sin confirmar en la informacion) |
| Parametros activos | no disponible (la denominacion "A3B" sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin pérdidas (codec XENO); no es cuantización, el payload es bit-idéntico al original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors.xnt` (contenedor XNT1 por shard); `.safetensors` reconstruible bajo demanda |
| Shards | 33/33 publicados |
| Tamano en disco | 75,38 GB comprimido (desde 113,65 GB, 66,32 %) |
| Tamano del repo | 77,9 GB |
| Libreria | transformers |
| Pipeline | text-generation; image-text-to-text segun tags |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), según el tag `qwen4_moe` del repositorio, y admite entradas de imagen y texto según el tag `image-text-to-text`. La información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación del modelo base.

La contribución técnica de esta publicación es el codec XENO `v0.9.1` (repositorio `bahira/xeno-2765`), un motor en C99 con kernels AVX2/AVX-512 y fallback escalar para Arm64. El cargador `load_xnt_into_model()` decodifica los shards en su lugar directamente en tensores `torch.bfloat16` destino, sin copia intermedia en NumPy ni copias triples de tamaño completo. El motor upstream incluye además `XenoV3Linear` en modo `0x07` (72,47–72,54 % de RAM viva), almacenamiento `tANS-11` con conciencia de ceros (66,40 %), decodificación especulativa por búsqueda de prompt (1,85× en CPU) y `XPv4` para recuperación de 1M a 4,19M. La suite reporta 23/23 tests CTest y 10/10 jobs de CI.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text: el tag del repositorio indica soporte de entrada multimodal, aunque la información no detalla la arquitectura de visión.
- Carga en streaming sin pérdidas: los pesos se decodifican bit a bit idénticos al original, por lo que el comportamiento del modelo es exactamente el del checkpoint base.
- Verificación de integridad: `load_xnt_into_model(..., verify=True)` revalida el `sha256` de cualquier shard al cargarlo.
- Cómputo opcional desde RAM comprimida en CPU mediante el motor `xeno-2765`, sin materializar las matrices completas.
- Compatibilidad con motores GPU estándar (vLLM, SGLang, Ollama) mediante carga en streaming o reconstrucción de shards `.safetensors`.
- Tool calling, agentes, modo thinking, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en entornos con almacenamiento limitado: el checkpoint ocupa 75,38 GB en lugar de 113,65 GB, lo que reduce el coste de almacenamiento y de transferencia en clústeres con muchos nodos que replican el modelo.
- Carga en GPU sin escritura en disco: `load_xnt_into_model()` decodifica directamente en VRAM/RAM, útil en contenedores efímeros o nodos sin espacio para los `.safetensors` descomprimidos.
- Distribución de modelos en redes lentas: la reducción del 33,68 % en bytes descargados acelera la propagación del checkpoint a equipos de investigación.
- Verificación de integridad en producción: la comprobación `sha256` por tensor en cada carga permite detectar corrupción de pesos en pipelines críticos.
- Inferencia en CPU con memoria restringida: el motor upstream permite computar desde pesos BF16 comprimidos, reduciendo la RAM viva a aproximadamente el 72 % y el almacenamiento al 66,40 %.
- Reproducibilidad de investigación: el repositorio documenta exactamente qué medir y reportar (§5 de la model card), lo que facilita replicar los resultados en hardware propio.
- Evaluación del modelo base en pipelines de transformers: al ser bit-idéntico, sirve como sustituto directo del checkpoint original en pruebas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son del cargador y del codec:

| Metrica | Valor |
|---|---|
| Compresion en disco | 113,65 GB → 75,38 GB (66,32 %) |
| Almacenamiento del codec | 66,40 % con `tANS-11` |
| RAM viva con `XenoV3Linear` modo `0x07` | 72,47–72,54 % |
| Compresion por shard (medicion) | 66,18 % sobre 227,5 MB de BF16 |
| Decodificacion especulativa en CPU | 1,85× |
| Verificacion de integridad | 0 discrepancias en cada ejecución |
| Tests del motor upstream | 23/23 CTest, 10/10 CI |

## Requisitos de hardware

- El checkpoint comprimido ocupa 75,38 GB en disco; los pesos BF16 descomprimidos en memoria requieren aproximadamente 113,65 GB de VRAM/RAM si se materializan completos.
- Para inferencia en GPU con todos los pesos en BF16 se necesitan aceleradores con al menos 140 GB de memoria (A100 80 GB en paralelo, H100 80 GB, H200 141 GB o configuraciones multi-GPU).
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16 completo; la información no proporciona variantes cuantizadas a 4 u 8 bits.
- El cargador soporta `device="cuda"` y decodificación SIMD por shard; en hosts Arm64 (DGX Spark, Grace) usa un fallback escalar más lento pero bit-exacto.
- Motores de despliegue: transformers con `qwen4_xnt.py`; vLLM, SGLang y Ollama requieren carga en streaming vía `load_xnt_into_model()` o reconstrucción previa de shards `.safetensors`.
- Latencia y throughput de inferencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO | no disponible (35B-A3B por denominacion) | no disponible | `.xnt` (BF16 sin pérdidas) | Apache 2.0 | Hugging Face, 600 descargas |
| Qwen4-35B-A3B (base) | no disponible (35B-A3B por denominacion) | no disponible | `.safetensors` BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables con datos verificables de parámetros, contexto o rendimiento, por lo que la comparativa se limita al modelo base y a esta distribución comprimida.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: cualquier limitación del Qwen4-35B-A3B original (sesgos, alucinación, cobertura idiomática) se hereda íntegramente, ya que los pesos son bit-idénticos.
- La información no documenta sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen4-35B-A3B en su propio repositorio.
- El formato `.xnt` no es nativo en vLLM, SGLang ni Ollama: requiere el cargador incluido o reconstruir los `.safetensors`, lo que añade un paso operativo y 113,65 GB de disco temporal.
- La decodificación en hosts Arm64 usa un fallback escalar más lento que los kernels AVX2 de x86_64, lo que puede afectar a los tiempos de carga.
- El repositorio tiene solo 2 likes y 600 descargas, por lo que la validación comunitaria es escasa; conviene verificar los `sha256` en la primera carga.
- El codec XENO es un proyecto independiente (`bahira/xeno-2765`) sin integración nativa en los motores de inferencia principales; su mantenimiento futuro no está garantizado por el equipo Qwen.
- Las mediciones de rendimiento del cargador se realizaron en un host de 2 vCPU sin OpenMP, por lo que no son representativas de servidores de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del codec XENO: https://github.com/bahira/xeno-2765
- Release v0.9.1: https://github.com/bahira/xeno-2765/releases/tag/v0.9.1
- Apoyo al autor (Ko-fi): https://ko-fi.com/bahira
