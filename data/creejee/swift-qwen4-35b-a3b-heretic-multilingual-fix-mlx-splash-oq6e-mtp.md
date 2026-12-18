# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp es una derivación de Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos) fusionada en un único paso mediante merge de pesos en FP32 a partir de BF16 puro. La publica el usuario CreeJee sobre el esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` y combina tres linajes: la variante "Heretic" de OS-Software (ortogonalización de rechazos, 44 tensores de proyección en capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), el parche `langleak-fix` de Baguvics (scale=1.0) y el `Multilingual-Fix v3.2` de LPFchan (rank=37, scale=0.80 sobre `lm_head`).

El resultado es un modelo multimodal image-text-to-text para Apple Silicon, distribuido en formato MLX con cuantización mixta de 6 bits en expertos MoE y PLE, 8 bits en tronco, cabeza y MTP, en 10 shards y unos 45,4 GiB en disco. Con la opción `qwen4_ple_ssd_offload: true` el consumo residente baja a unos 28,7 GiB, lo que lo hace viable en Mac de 48 a 64 GB de memoria unificada. Es relevante porque elimina o reduce sustancialmente los rechazos de seguridad integrados del modelo original, lo que lo orienta a investigación de alineación, escritura creativa y experimentación local controlada, no a despliegue comercial sin revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con MTP (multi-token prediction) y decodificación especulativa DFlash2 |
| Parametros totales | 35B (según nomenclatura del modelo; el recuento de parámetros de la ficha de Hugging Face está sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 6 bits en expertos MoE y PLE, 8 bits en tronco, cabeza y MTP (gs=64); familia con variantes oQ3e, oQ4e, oQ6e y oQ8e |
| Idiomas soportados | no disponible (el tag `korean` y el parche `multilingual-fix` sugieren soporte multilingüe mejorado, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~45,4 GiB en disco) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de tipo Qwen4 con 35B parámetros totales y 3B activos, adaptada a MLX para Apple Silicon. El pipeline es multimodal (image-text-to-text) y añade MTP para decodificación especulativa, con soporte de DFlash2 y de la carga de PLE en SSD (`qwen4_ple_ssd_offload`) para reducir la memoria residente. La cuantización es mixta: 6 bits en expertos y PLE, 8 bits en tronco, cabeza y MTP, con group size 64.

El entrenamiento no es desde cero: es un merge de tres derivados. La ortogonalización de rechazos "Heretic v3" actúa sobre 44 tensores de proyección BF16 en las capas 18 a 39, sin modificar ninguno de los 40 expertos enrutados. Sobre esa base se fusionan `Baguvics langleak-fix` (scale=1.0) y `LPFchan Multilingual-Fix v3.2` (rank=37, scale=0.80, sobre `lm_head`), todo en una pasada FP32 desde BF16 puro para evitar doble cuantización. La verificación estática reporta una similitud coseno mínima post-cuantización de 0,999932 y media de 0,999956, con un T1 mínimo previo a escritura de 0,993984. No se detallan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en modo thinking y modo no-thinking, con parámetros de muestreo recomendados distintos para cada uno.
- Capacidades de visión: pipeline image-text-to-text, con entrada de imagen y texto.
- Soporte multilingüe mejorado mediante el parche `multilingual-fix`, con especial atención al coreano según los tags.
- Decodificación especulativa con MTP y DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) para acelerar la inferencia.
- Modo agente y razonamiento multi-paso, según la configuración recomendada de thinking/agent mode.
- Reducción sustancial de rechazos de seguridad integrados (variante uncensored/abliterated), orientada a investigación de alineación.
- Carga de PLE en SSD para reducir memoria residente en equipos de 16 a 32 GB.

## Casos de uso

- Investigación de alineación y evaluación de rechazos: el modelo permite estudiar cómo se comporta una versión con la ortogonalización de rechazos aplicada frente al modelo base, comparando respuestas en un entorno local controlado.
- Escritura creativa sin filtros: útil para generar narrativa, diálogos o guiones donde los rechazos del modelo original interrumpen el flujo, con revisión humana obligatoria por el riesgo de contenido sensible.
- Experimentación local en Mac: con `qwen4_ple_ssd_offload` cabe en Mac de 48 a 64 GB y permite probar un MoE de 35B sin GPU dedicada, usando `splash serve` con `--kv-format int8`.
- Evaluación multimodal: al ser image-text-to-text, sirve para probar descripción de imágenes y preguntas sobre imágenes en un entorno de investigación.
- Pruebas de decodificación especulativa: con MTP y DFlash2 se puede medir el impacto en throughput de la decodificación especulativa sobre un MoE cuantizado en MLX.
- Análisis multilingüe: el parche `multilingual-fix` lo hace adecuado para probar calidad en coreano y otros idiomas frente al modelo base.
- Prototipado de agentes: el modo thinking/agent con los parámetros recomendados permite probar flujos multi-paso en local antes de llevarlos a producción con un modelo con salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~45,4 GiB en disco en 10 shards; ~28,7 GiB residentes con `qwen4_ple_ssd_offload: true`. Recomendado para Mac de 48 a 64 GB de memoria unificada; la model card menciona equipos de 16 a 32 GB con la carga de PLE en SSD.
- GPU recomendadas: Apple Silicon (MLX/Splash). No hay datos de GPU NVIDIA para esta variante concreta; la familia incluye variantes Basalt para CUDA `sm_120` y GGUF para otras plataformas.
- Cabe en consumer GPU: sí en Apple Silicon de gama alta (Mac de 48 a 64 GB); en GPU NVIDIA consumer no hay datos para esta variante.
- Despliegue: `splash serve` con `--kv-format int8`, `trust_remote_code: true`, decodificación especulativa con `RadixArk/Qwen4-35B-A3B-Dflash2`. La familia ofrece también GGUF (GSQ-RCO y Unsloth UD), Strata v3 y Basalt.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix (oQ6e-mtp) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors, 10 shards |
| Swift-Qwen4-35B-A3B-Multilingual-Fix (oQ6e-mtp) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors; misma familia sin ortogonalización de rechazos |
| Swift-Qwen4-35B-A3B-Uncensored-Heretic (OS-Software) | 35B totales / 3B activos | no disponible | no disponible | Base de la variante Heretic |
| Swift-Qwen4-35B-A3B (ukisai) | 35B totales / 3B activos | no disponible | no disponible | Modelo base del linaje |

## Limitaciones y advertencias

- Modelo uncensored/abliterated: los rechazos de seguridad integrados están sustancialmente reducidos o eliminados; no es apto para producción sin filtros adicionales y revisión humana.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados en la información disponible.
- Longitud de contexto e idiomas oficiales no disponibles; el soporte multilingüe se infiere de los tags y del parche aplicado.
- Licencia Apache 2.0, pero el autor la declara para investigación, evaluación de alineación, escritura creativa y experimentación local controlada, con responsabilidad total del usuario sobre las salidas.
- Dependencia de Apple Silicon y de `trust_remote_code: true` en oMLX/Splash; no es un formato portable a CUDA sin usar las variantes GGUF o Basalt de la familia.
- El recuento de parámetros de la ficha de Hugging Face está sin verificar; los 35B/3B provienen de la nomenclatura del modelo.
- La ortogonalización afecta a 44 tensores de proyección en capas 18 a 39 sin tocar expertos enrutados; puede degradar calidad en tareas que dependían de esos rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Verificación estática: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ6e-mtp/blob/main/verification/mlx_heretic_oQ6e_mtp_static_verify.json
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variantes de la familia: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- DFlash2 para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
