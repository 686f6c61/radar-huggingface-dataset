# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una cuantización y fusión comunitaria (no oficial) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario CreeJee en Hugging Face y combina en una sola pasada tres derivados: la versión base Swift-Qwen4-35B-A3B de ukisai, la variante Heretic v3 de OS-Software (con rechazos "ortogonalizados", es decir, con las negativas de seguridad reducidas) y dos LoRA de corrección (langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan).

El resultado se empaqueta en formato MLX para Apple Silicon, con expertos MoE cuantizados a 5 bits (grupo de 64, afín), PLE a 5 bits sin pérdida, visión en BF16 y cabecera/MTP en 8 bits. El checkpoint completo ocupa unos 39,1 GiB en disco y unos 24,7 GiB en memoria residente si se activa la descarga de PLE a SSD, lo que lo sitúa en el rango útil de Macs de 48 a 64 GB. Es relevante porque permite ejecutar localmente un MoE multimodal de 35B con decodificación especulativa (DFlash2 y MTP) en hardware de consumo de Apple, aunque con las salvedades importantes de ser un derivado "abliterated" y de que el recuento de parámetros no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con visión y MTP; cuantización MLX |
| Parametros totales | 35B nominales (35B-A3B); recuento no verificado por Hugging Face |
| Parametros activos | 3B nominales (A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit expertos MoE (group_size=64, affine), 5-bit PLE (gs=32), 8-bit tronco/cabecera/MTP (gs=64 QSA/GDN/lm_head, gs=128 shared_expert), visión BF16 |
| Idiomas soportados | no disponible (etiqueta "korean" y "multilingual-fix" en tags, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~39,1 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, con soporte multimodal (pipeline image-text-to-text) y mecanismo MTP (multi-token prediction) para decodificación especulativa. La ficha no documenta los datos de entrenamiento originales de Qwen4-35B-A3B ni si hubo RLHF o DPO; esa información corresponde al modelo base de Qwen y no se incluye aquí.

Lo que sí documenta la model card es el proceso de fusión: los 44 tensores de proyección BF16 de Heretic v3 (capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) se fusionan con Baguvics v1.0 en FP32, y después se aplica Multilingual-Fix v3.2 (rank=37, scale=0.80, sobre lm_head) en una sola pasada desde BF16 puro, sin doble cuantización. La cuantización posterior a 8 bits (gs=64) afecta a 132 arrays de tensores, con un coseno mínimo de peso de 0,999932 y medio de 0,999956. Los expertos MoE se cuantizan directamente de BF16 a 5 bits con coseno aproximado de 0,9989 a 0,9990. El sistema de decodificación especulativa recomendado es RadixArk/Qwen4-35B-A3B-Dflash2, junto con la cabecera MTP 1207 en 8 bits.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo "thinking" (la model card distingue ajustes de muestreo para modo thinking/agente y modo no-thinking).
- Capacidades de visión: el pipeline es image-text-to-text y la torre de visión se mantiene en BF16.
- Soporte multilingüe, con corrección específica aplicada mediante Multilingual-Fix v3.2 y etiqueta de coreano.
- Modo agente y razonamiento multi-paso (la model card menciona "Thinking / Agent Mode").
- Decodificación especulativa mediante MTP y DFlash2 para acelerar la generación.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo "uncensored": los rechazos de seguridad integrados están sustancialmente reducidos o eliminados (Heretic v3).

## Casos de uso

- Experimentación local en Apple Silicon: ejecutar un MoE multimodal de 35B en Macs de 48 a 64 GB con `splash serve` y descarga de PLE a SSD, reduciendo la memoria residente a unos 24,7 GiB.
- Evaluación de alineación y seguridad: el modelo sirve como objeto de estudio para medir el efecto de la "ortogonalización de rechazos" (Heretic v3) sobre las respuestas del modelo base.
- Escritura creativa sin restricciones de contenido: el derivado "abliterated" está orientado a este uso, aunque requiere supervisión por la ausencia de rechazos.
- Investigación multilingüe: la fusión Multilingual-Fix v3.2 permite evaluar mejoras de calidad en idiomas distintos del inglés, incluido el coreano.
- Prototipado de agentes con decodificación especulativa: combinar MTP y DFlash2 para reducir latencia en tareas de razonamiento multi-paso.
- Pruebas de pipelines de visión-lenguaje: al mantener la torre de visión en BF16, se puede usar para tareas image-text-to-text en local.
- Benchmarking de cuantización: comparar la variante oQ5e-mtp (5 bits) con las variantes oQ3e, oQ4e, oQ6e y oQ8e publicadas por el mismo autor para medir la degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad de la cuantización (coseno de peso mínimo 0,999932 y medio 0,999956 tras la fusión a 8 bits; coseno aproximado de 0,9989 a 0,9990 en los expertos MoE a 5 bits), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria unificada: checkpoint completo de unos 39,1 GiB en disco; unos 24,7 GiB residentes con descarga de PLE a SSD (`qwen4_ple_ssd_offload: true`).
- Hardware objetivo: Apple Silicon con memoria unificada de 48 a 64 GB (rango recomendado por el autor).
- En Macs de 16 a 32 GB se indica activar la descarga de PLE a SSD; el resto de variantes de la matriz del autor cubren rangos de 8 a 64 GB según cuantización.
- GPU NVIDIA: no disponible; el formato MLX está orientado a Apple Silicon. Para CUDA existen variantes GGUF del mismo autor (GSQ-RCO y Unsloth UD) con requisitos de 8 a 48 GB de VRAM según cuantización.
- Despliegue: oMLX / Splash (`splash serve ... --kv-format int8`), con `trust_remote_code: true` y decodificación especulativa DFlash2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ5e-mtp) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Heretic v3 + Multilingual-Fix, 5-bit expertos, visión BF16 |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | BF16 | Modelo base sin las modificaciones de este derivado |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | no disponible | BF16 | Solo la componente Heretic v3, sin Multilingual-Fix |
| mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp | 35B / 3B | no disponible | no disponible | MLX | Esqueleto de cuantización del que parte este modelo, sin fusiones |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": los rechazos de seguridad integrados están sustancialmente reducidos o eliminados; el autor lo restringe a investigación, evaluación de alineación, escritura creativa y experimentación local controlada.
- Riesgo elevado de generar contenido dañino o inapropiado sin filtros; no se recomienda en producción orientada a usuarios finales sin moderación externa.
- El recuento de parámetros no está verificado por Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Longitud de contexto e idiomas oficialmente soportados no disponibles.
- Derivado comunitario no oficial: no procede de Qwen ni de ukisai directamente, sino de una fusión de terceros; la calidad puede diferir del modelo base.
- Licencia Apache 2.0 heredada, pero la responsabilidad sobre las salidas recae íntegramente en el usuario según el autor.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA hay que usar las variantes GGUF del mismo autor.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Componente Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto de cuantización: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Verificación estática: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp/blob/main/verification/mlx_heretic_oQ5e_mtp_static_verify.json
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Modelo de decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
