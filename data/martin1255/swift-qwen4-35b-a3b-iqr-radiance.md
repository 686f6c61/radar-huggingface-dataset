# Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance

## Resumen

Swift-Qwen4-35B-A3B-IQR-Radiance es un híbrido derivado de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario Martin1255 y combina el tronco de razonamiento Swift de UkisAI, la cuantización experimental IQR-V4 de StillDeadcode, la corrección multilingüe de LPFchan y un borrador de decodificación especulativa DFlash2-Agent. La variante principal (Titan-Z v3) añade además una ablación parcial (Heretic-44) y un LoRA FreeHand fusionado en pesos, con el objetivo de eliminar rechazos en modo razonamiento sin degradar la calidad en código.

El modelo no es un checkpoint estándar de `transformers`: se distribuye como contenedores nativos `.rad` para el motor Radiance sobre AMD ROCm/RDNA4 (gfx1200/gfx1201). Está pensado para ejecutarse en tarjetas de consumo de 16 GB (por ejemplo, Radeon RX 9060 XT) mediante un esquema de expertos por niveles (`expert_tiered`) con 32 GB de RAM del sistema y disco NVMe.

Su relevancia actual radica en que demuestra que un MoE de 35B puede servirse con contexto muy largo (hasta 393.216 tokens verificados) y decodificación especulativa adaptativa en 16 GB de VRAM AMD, un escenario históricamente mal cubierto fuera del ecosistema NVIDIA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, tronco derivado de Qwen4-35B-A3B con cuantización rotada IQR-V4 y cuantización trellis `u3`/`u4`/`u5` según variante |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Verificada hasta 393.216 tokens (prueba bench_niah con 3/3 agujas exactas a 380.141 tokens); contexto efectivo de entrenamiento no disponible |
| Tipos de cuantizacion | IQ3R (`u3` gate/up + `u4` down + 32 outliers BF16), IQ4R (expertos `u4` + 32 outliers BF16), tronco `u5` trellis + INT8, INT8 rotado completo (`i8*bf16`), INT8 rotado exacto para proyecciones Heretic-44, MXFP4 para el borrador DFlash2, KV cache en 4 bits rotado (`i4r`) |
| Idiomas soportados | en, ru, uk, bg, kk, el, zh y multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores nativos `.rad` para el motor Radiance (no compatible con `transformers`) |

Datos adicionales de los archivos publicados:

| Archivo | Tamano en disco | Peso de pesos (excl. 19,07 GiB de PLE en NVMe) | Precisión del tronco | Hardware objetivo |
|---|---|---|---|---|
| `qwen4-35b-a3b-iq3r-v4-titan-z-v3.rad` | 37,95 GiB | ~18,88 GiB | `u5` trellis + INT8 | 16 GB RDNA4 + 32 GB RAM + NVMe |
| `qwen4-35b-a3b-iq3r-v4-df2agent-rufix31-swift.rad` | 37,95 GiB | ~18,88 GiB | `u5` trellis + INT8 | 16 GB RDNA4 + 32 GB RAM + NVMe |
| `qwen4-35b-a3b-iq4r-v4-df2agent-rufix31-swift.rad` | 40,52 GiB | ~21,45 GiB | INT8 rotado completo | 24–32 GB RDNA4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos. Sobre esa base se han fusionado varias contribuciones: el tronco de razonamiento Swift de UkisAI; la cuantización IQR-V4 de StillDeadcode, que combina expertos cuantizados con una carcasa de 32 outliers en BF16; el LoRA Multilingual Fix de LPFchan (versión v3.2 en Titan-Z v3 y v3.1 en la base v4), con un delta aplicado sobre `lm_head` en 1.099 filas y un error de reconstrucción coseno de 0,99999959; y el borrador de decodificación especulativa Swift-Pi-DFlash2-Agent, con 76 de 77 tensores `dflash.*` en MXFP4 exacto en valor.

La variante Titan-Z v3 incorpora además la ablación OS-Software Heretic-44, que actúa sobre 44 proyecciones escritoras de residuo en las capas 18–39, cuantizadas a INT8 rotado exacto (`i8*bf16[1x128]/fwht128`), sin tocar ninguno de los 40 expertos enrutados (0/40). También integra FreeHand-LoRA 1.0 (`r=32, alpha=64`), con 170 de 210 tensores `.rad` fusionados en pesos, sin VRAM adicional ni sobrecarga en tiempo de ejecución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO en las etapas de ajuste. La decodificación especulativa adaptativa (DFlash2, con parámetro `draft-depth-stop: 0.8`) es la innovación principal en inferencia, junto con el esquema `expert_tiered` que permite streaming de la tabla PLE de 19,07 GiB desde NVMe.

## Capacidades

- Generación de texto, razonamiento y modo de pensamiento estricto (`xHigh` recomendado).
- Capacidades de visión: entrada de imagen y texto (`image-text-to-text`).
- Generación y razonamiento sobre código, con soporte para tareas de agente de múltiples pasos.
- Soporte multilingüe en inglés, ruso, ucraniano, búlgaro, kazajo, griego y chino, con filtro anti-CJK opcional activado por defecto (`config/no-cjk.generation.json`).
- Decodificación especulativa adaptativa mediante el borrador DFlash2, integrada en el motor Radiance.
- Modo sin censura en razonamiento: la ablación Heretic-44 reporta 0 rechazos en modo pensamiento.
- Contexto largo verificado hasta 393.216 tokens con caché KV en 4 bits rotado.
- Filtro de generación anti-CJK configurable para evitar fugas de caracteres chinos en respuestas no chinas.

## Casos de uso

- Atención al cliente multilingüe en Europa del Este: el modelo cubre inglés, ruso, ucraniano, búlgaro, griego y kazajo en un único checkpoint, con ventana de contexto verificada de hasta 393.216 tokens, lo que permite arrastrar el historial completo de una conversación larga sin resumen previo.
- Agentes de programación autónomos: soporta tareas de codificación de múltiples pasos; el autor reporta 7/7 tareas resueltas en la suite Pi Agent, con reducción del 47,8% en errores de herramienta frente a la versión anterior.
- Análisis de documentos extensos con imágenes: al ser `image-text-to-text`, puede procesar informes con figuras y texto en una misma pasada, aprovechando el contexto de 380.000 tokens verificados para contratos o expedientes completos.
- Despliegue local en estaciones de trabajo AMD: los contenedores `.rad` y el motor Radiance permiten ejecutar el modelo en tarjetas RDNA4 de 16 GB (RX 9060 XT) con streaming de PLE desde NVMe, un escenario útil en laboratorios y equipos de desarrollo sin GPUs NVIDIA.
- Servicio de razonamiento interactivo de baja latencia: la decodificación especulativa DFlash2 alcanza entre 131,8 y 195,3 tok/s en contexto de 2K y un TTFT de 0,384 s, adecuado para asistentes síncronos.
- Investigación sobre cuantización extrema de MoE: el paquete publica tres niveles (IQ3R, IQ4R y tronco INT8) con comparativas de precisión y velocidad, útil para estudiar el compromiso entre tamaño, precisión y throughput en MoE de 35B.
- Generación de contenido sin filtros de rechazo en idiomas no ingleses: la combinación Heretic-44 más Multilingual Fix v3.2 reduce rechazos y fugas de CJK, útil en pipelines editoriales que requieren respuestas directas en ruso o ucraniano.

## Benchmarks y rendimiento

Rendimiento de inferencia del autor (Radiance 2.11.0, RX 9060 XT 16 GB, modo `xHigh`):

| Contexto | Prefill mediano | TTFT | Decode (DFlash2 adaptativo) | Notas |
|---|---:|---:|---:|---|
| 2K (2.062 tok) | 5.397 tok/s | 0,384 s | 131,8–195,3 tok/s | `draft-depth-stop: 0.8` |
| 32K (32.776 tok) | 5.669 tok/s | 5,787 s | 70,5–121,0 tok/s | +36% prefill frente a Radiance 2.9.0 |
| 196K (196.618 tok) | 5.368 tok/s | 36,628 s | 42,3 tok/s | Estable en 16 GB de VRAM |

Prueba de contexto largo (`bench_niah`, 380K): 3/3 agujas exactas a 380.141 tokens, prefill 4.603,7 tok/s, decode 71,8 tok/s, TTFT en segunda vuelta cacheada de 0,422 s con 393.216 tokens de contexto y KV cache en 4 bits rotado.

Suite de API de 465 ejecuciones (RX 9060 XT 16 GB):

| Métrica | 5-Donor IQ3R | 5-Donor IQ4R |
|---|---:|---:|
| Aciertos (de 93) | 83/93 | 83/93 |
| Modo estricto (de 31) | 27/31 | 25/31 |
| Decode | 198,9 tok/s | 168,9 tok/s |
| TTFT | 70 ms | 130 ms |

Comparativa Titan-Z v3 frente a v2 (7 tareas de codificación ×2, `xHigh`): 7/7 tareas resueltas (12/14 ejecuciones frente a 14/14 en v2), −8,9% de tiempo total, −26,3% de tokens de entrada, −35,4% de tokens de salida, −43,6% de lectura de caché y −47,8% de errores de herramienta.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 16 GB y 24–32 GB según la variante. IQ3R cabe en 16 GB con `expert_tiered`; IQ4R requiere 24–32 GB para residencia completa (estimación esperada del autor, no evaluada en hardware de 32 GB).
- RAM del sistema: ~32 GB (32 GB de RAM + NVMe para la tabla PLE de 19,07 GiB en modo nivelado).
- Almacenamiento: ~42 GiB libres en disco para la descarga y ejecución.
- GPU objetivo: AMD RDNA4 (gfx1200/gfx1201). Se menciona la Radeon AI PRO R9700 de 32 GB como objetivo esperado para la variante IQ4R.
- No hay soporte para GPUs NVIDIA ni para `transformers`; el modelo depende del motor Radiance sobre ROCm.
- Plataforma: Linux con rocm y binario `radiance` 2.11.0+ (el tronco v4 también funciona en 2.9.0+).
- Opciones de despliegue: motor Radiance (Codeberg StillDeadcode/radiance), con descarga vía `hf` CLI y un script de configuración automática `beta/setup_radiance_qwen4.py` (validado con 47 pruebas offline).
- Latencia y throughput: prefill de 5.368–5.669 tok/s, TTFT tan bajo como 0,384 s en 2K y decode de 131,8–195,3 tok/s con decodificación especulativa; en 465 ejecuciones de API de 16 GB RX 9060 XT, entre 169 y 199 tok/s según cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQR-Radiance (Titan-Z v3) | 35B (3B activos) | Verificado hasta 393.216 | apache-2.0 | `.rad` sólo en Radiance/ROCm |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | 35B (3B activos) | No disponible en la información proporcionada | apache-2.0 (heredado) | Hugging Face, formato estándar |
| `StillDeadcode/qwen4-35b-a3b-iqr-v4` (base) | 35B (3B activos) | No disponible en la información proporcionada | apache-2.0 | Citado como base del híbrido |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (base) | LoRA sobre 35B | No disponible | apache-2.0 | Hugging Face |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (base) | 35B (3B activos) | No disponible | apache-2.0 | Citado como base de la componente Heretic-44 |

El híbrido se diferencia de sus modelos base por combinar las cinco contribuciones en un solo artefacto y por incluir la verificación de contexto largo (380K con `bench_niah`) y las métricas de throughput en 16 GB. Los datos de rendimiento de los modelos base individuales no se detallan en la información disponible.

## Limitaciones y advertencias

- No es un checkpoint de `transformers`: la carga requiere el motor Radiance 2.11.0+ sobre ROCm y Linux; no se puede usar con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia estricta de AMD ROCm/RDNA4 (gfx1200/gfx1201); en NVIDIA, Apple Silicon o CPU no se ha probado ni soportado.
- Requiere 32 GB de RAM del sistema y NVMe para el modo nivelado de expertos en tarjetas de 16 GB; la tabla PLE de 19,07 GiB se transfiere desde disco.
- El modo de pensamiento debe ser `xHigh`; configuraciones inferiores pueden degradar la calidad de razonamiento.
- El modelo está abliterado (Heretic-44): el autor reporta 0 rechazos en modo pensamiento, lo que implica que puede generar contenido sensible sin filtros; el despliegue en producción debe añadir controles externos de seguridad.
- El filtro anti-CJK está activo por defecto; si se desactiva, pueden aparecer caracteres chinos en respuestas no chinas.
- Riesgo de alucinación no cuantificado en los datos disponibles; el contexto largo verificado no elimina la posibilidad de errores factuales.
- El script `beta/setup_radiance_qwen4.py` se etiqueta como beta; el modo `--apply` modifica la instalación.
- La residencia completa en GPUs de 32 GB (Radeon AI PRO R9700) es una estimación del autor y no se ha medido.
- La licencia Apache 2.0 permite uso comercial, pero la base Qwen4-35B-A3B puede tener términos adicionales que deben revisarse antes de comercializar.

## Enlaces

- Hugging Face: https://huggingface.co/Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base IQR-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Base Radiance: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Base DFlash2 IQ8R: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base DFlash2 Agent: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
- Base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- LoRA FreeHand: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
