# Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance

## Resumen

Swift-Qwen4-35B-A3B-IQR-Radiance es una familia de dos checkpoints híbridos derivados de Qwen4-35B-A3B, un modelo MoE multimodal de 35 mil millones de parámetros totales y 3 mil millones activos desarrollado por Qwen. La variante publicada por Martin1255 no es un checkpoint de `transformers`, sino dos contenedores nativos `.rad` destinados al motor de inferencia Radiance sobre AMD ROCm y arquitecturas RDNA4 (gfx1200 y gfx1201), probados con Radiance 2.9.0 y una serie de parches upstream.

El modelo combina cinco componentes donantes de repositorios Apache-2.0: la arquitectura base de Qwen4-35B-A3B, la capa de expertos y outliers IQR-V4 de StillDeadcode, el tronco de razonamiento Swift de UkisAI, el LoRA Multilingual Fix v3.1 de LPFchan fusionado en `lm_head` y un drafter DFlash2 afinado para agentes procedente de quant-mind y RadixArk. El resultado es un modelo de razonamiento y visión con decodificación especulativa integrada, pensado para ejecutarse en GPUs de consumo AMD de 16 GB mediante streaming de la tabla PLE desde NVMe.

La relevancia de esta publicación es doble: por un lado, demuestra que es viable ejecutar un MoE multimodal de 35B con contexto de 393.216 tokens en una RX 9060 XT de 16 GB; por otro, documenta con detalle las decisiones de cuantización y los compromisos entre precisión y velocidad en hardware AMD, un ecosistema tradicionalmente menos cubierto que el de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y completa (30 capas lineales + 10 de atención completa), MoE con 256 expertos y top-8, torre de visión BF16 |
| Parámetros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parámetros activos | 3B (aproximado, según nomenclatura del modelo base) |
| Longitud de contexto | 393.216 tokens (`max-model-len` en la configuración de referencia) |
| Tipos de cuantización | `u3`/`u4` en expertos enrutados (IQ3R), `u4` en todos los expertos (IQ4R), INT8 rotado en tronco, MXFP4 en tensores del drafter, BF16 en 32 expertos super-outlier y torre de visión |
| Idiomas soportados | en, ru, uk, bg, kk, el, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.rad` para el motor Radiance (no compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer híbrido que alterna 30 capas de atención lineal con 10 capas de atención completa, sobre un backbone MoE de 256 expertos con enrutamiento top-8. Incorpora una torre de visión en BF16 y una tabla PLE/Engram de 19,07 GiB que se transmite desde NVMe durante la inferencia, lo que permite mantener el modelo residente en GPUs de 16 GB. Los mixers HyperConnection se conservan en BF16 puro.

El proceso de construcción no es un entrenamiento desde cero, sino una fusión de cinco donantes. El tronco de razonamiento Swift se transplanta byte a byte en los 270 tensores `attn_*` y `ssm_*` (100 proyecciones modificadas, 897 MiB en IQ3R y 1.239,1 MiB en INT8 rotado en IQ4R). El LoRA Multilingual Fix v3.1 (`r=37`, `alpha=37`) se fusiona en el `lm_head` BF16 y se cuantiza a INT8 con grupo 128, escala BF16 y clamp simétrico, eliminando la fuga de caracteres CJK en respuestas en ruso. El drafter DFlash2 aporta 76 de 77 tensores `dflash.*` en MXFP4 exacto, mientras que `dflash.draft_head.weight` (132,6 MiB en `u2`) se hereda del contenedor base. La decodificación especulativa se configura con 3 tokens especulativos y ventana de borrador fija.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (`reasoning_effort: xhigh` en la configuración de referencia).
- Razonamiento matemático de nivel olimpiada, evaluado en el conjunto de pruebas del autor.
- Generación y ejecución de código: las respuestas se validan como módulos Python ejecutables en sandbox contra tests ocultos.
- Capacidades de visión mediante torre BF16 y pipeline `image-text-to-text`.
- Soporte multilingüe explícito para inglés, ruso, ucraniano, búlgaro, kazajo, griego y chino, con corrección específica de la fuga CJK en ruso.
- Decodificación especulativa integrada mediante drafter DFlash2 afinado para agentes.
- Contexto largo de hasta 393.216 tokens con caché KV cuantizada en `i4r`.
- Capacidad de agente y multi-step reasoning por el drafter Agent y el tronco Swift.

## Casos de uso

- Razonamiento matemático asistido: el modelo resuelve problemas de nivel olimpiada con modo de razonamiento extendido, adecuado para herramientas educativas o generación de problemas resueltos con verificación.
- Generación de código en producción: las respuestas se ejecutan contra tests ocultos en sandbox, lo que permite integrarlo en pipelines de CI/CD como generador de parches o tests con validación automática.
- Análisis de documentos largos con imágenes: la combinación de contexto de 393.216 tokens y torre de visión permite procesar informes extensos con figuras y tablas en una sola pasada.
- Atención al cliente multilingüe en Europa del Este: el fix de `lm_head` elimina la fuga CJK en ruso y el modelo cubre ucraniano, búlgaro, kazajo y griego, útil para despliegues regionales.
- Agentes autónomos con tool calling: el drafter DFlash2-Agent y la decodificación especulativa reducen la latencia por paso, lo que hace viables bucles de agente multi-paso en hardware de consumo.
- Despliegue en estaciones de trabajo AMD: al caber en una RX 9060 XT de 16 GB con streaming PLE, permite inferencia local de un MoE de 35B en equipos sin GPUs de datacenter.
- Procesamiento por lotes de código y matemáticas: el throughput de 199,2 tok/s en IQ3R permite servir cargas de evaluación o generación masiva en una sola GPU de consumo.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una suite propia de 31 tareas y 279 ejecuciones sobre una AMD RX 9060 XT de 16 GB con 31 GiB de RAM. No son benchmarks estándar como MMLU o HumanEval, por lo que no se comparan directamente con otros modelos.

| Métrica | Stock IQ4R | 5-Donor IQ4R | 5-Donor IQ3R |
|---|---|---|---|
| Precisión en suite (aciertos) | no disponible en el extracto | 83/93 | 83/93 |
| Velocidad de decodificación | no disponible | 167,7 tok/s | 199,2 tok/s |
| TTFT | no disponible | 124 ms | 75 ms |
| KL respecto al donor base | 0,0216 | no re-medido | 0,0342 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ3R requiere unos 18,88 GiB de pesos excluyendo la tabla PLE de 19,07 GiB, que se transmite desde NVMe; IQ4R requiere unos 21,45 GiB.
- GPU objetivo: AMD RDNA4, concretamente gfx1200 y gfx1201. IQ3R está pensado para 16 GB (por ejemplo, RX 9060 XT) con 32 GB de RAM y `expert_tiered`. IQ4R apunta a 24-32 GB (por ejemplo, Radeon AI PRO R9700 de 32 GB), con residencia completa en VRAM estimada y unos 10 GiB de margen, aunque el autor indica que no se ha medido en hardware de 32 GB.
- No cabe en GPUs de consumo NVIDIA con el motor Radiance; el formato `.rad` es específico de ROCm/RDNA4.
- Despliegue: exclusivamente mediante el motor Radiance 2.9.0 con los parches #1125, #1189 y #1193. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 199,2 tok/s de decodificación y 75 ms de TTFT en IQ3R; 167,7 tok/s y 124 ms en IQ4R, sobre RX 9060 XT de 16 GB.
- Variables de entorno relevantes: `RADIANCE_HC_QUANT_E4M3=1`, `kv-cache-dtype: i4r`, `ngram-placement: disk`, `num-speculative-tokens: 3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQR-Radiance (IQ3R/IQ4R) | 35B totales, 3B activos | 393.216 | `.rad` | Apache 2.0 | AMD RDNA4 16-32 GB |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B totales, 3B activos | no disponible | `.rad` | Apache 2.0 | AMD RDNA4 |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | no disponible |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | `transformers` | Apache 2.0 | NVIDIA/AMD genérica |

La comparativa se limita a los donantes directos, ya que no se dispone de datos de benchmarks estándar que permitan contrastar rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo no es un checkpoint de `transformers`: solo funciona con el motor Radiance sobre ROCm y RDNA4, lo que excluye su uso en stacks convencionales.
- El formato `.rad` y los parches requeridos limitan la portabilidad; versiones distintas de Radiance pueden romper la compatibilidad.
- El autor no ha re-medido la divergencia KL de los híbridos respecto al donor base; los valores 0,0342 y 0,0216 corresponden solo al modelo base.
- La residencia completa en 32 GB para IQ4R es una estimación no verificada en hardware real.
- El rendimiento medido procede de una suite propia de 31 tareas, no de benchmarks estándar, por lo que no es directamente comparable con otras publicaciones.
- Riesgo de alucinación inherente a los modelos de razonamiento con modo extendido; no se documentan evaluaciones de factualidad.
- El fix multilingüe se centra en la fuga CJK en ruso; no hay datos sobre calidad en el resto de idiomas declarados.
- El contexto de 393.216 tokens depende de caché KV cuantizada en `i4r`, lo que puede degradar la precisión en recuperación de información lejana.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar las licencias de los cinco donantes y del motor Radiance.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante IQR-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Donante Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Donante Radiance Swift (IQ3R): https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Donante Radiance IQ8R DFlash2: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2-Agent: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
- Drafter DFlash2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Parche #1125: https://codeberg.org/StillDeadcode/radiance/issues/1125
- Parche #1189: https://codeberg.org/StillDeadcode/radiance/pulls/1189
- Parche #1193: https://codeberg.org/StillDeadcode/radiance/pulls/1193
