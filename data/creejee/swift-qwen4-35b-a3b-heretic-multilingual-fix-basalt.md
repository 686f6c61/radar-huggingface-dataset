# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt es un modelo multimodal de tipo mixture-of-experts (MoE) con aproximadamente 35 000 millones de parámetros totales y 3 000 millones activos, derivado de la familia Qwen4-35B-A3B y publicado por el usuario CreeJee en Hugging Face. Se distribuye como un merge en una sola pasada (FP32 desde BF16) de cuatro linajes: la base Swift-Qwen4-35B-A3B, la variante uncensored/abliterated "Heretic", y dos LoRA de corrección (langleak-fix y Multilingual-Fix v3.2), empaquetados en el formato Basalt con cuantizaciones orientadas a NVIDIA Blackwell (`sm_120`).

El modelo resuelve un problema muy concreto: ofrecer una variante de Qwen4 con las rechazos de seguridad reducidos o eliminados, con fugas de idioma corregidas y con cuantizaciones nativas de 4 y 8 bits (NVFP4, NVFP4-Q8PLE, MXFP8, GSQ-RCO) listas para GPU Blackwell, además de decodificación especulativa (DFlash2 y MTP con 1207 tensores) y visión (`mmproj`) integradas. Es relevante ahora porque el repositorio acumula más de 209 000 descargas pese a su carácter experimental y a su licencia Apache 2.0, lo que lo convierte en una de las variantes no oficiales más difundidas de Qwen4-35B-A3B.

El repositorio ocupa 204,5 GB e incluye cinco "packs" Basalt de entre 29,09 GiB y 57,65 GiB, pensados para inferencia local controlada en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), derivada de Qwen4-35B-A3B; etiquetas del repo: moe, mtp, vision, dflash2 |
| Parametros totales | ~35B (denominacion del modelo; recuento sin verificar segun Hugging Face) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8 (8 bits nativo Blackwell); expertos en PLE IQ4_NL o Q8_0 |
| Idiomas soportados | no disponibles (etiquetas: multilingual-fix, korean, langleak-fix) |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (.basalt), con secciones GGUF internas; tambien hay hubs GGUF, Strata y oMLX del mismo autor |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con unos 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token. Sobre esa base se aplica una ortogonalización de rechazo ("Heretic v3") que modifica 44 tensores de proyección en las capas 18 a 39 sin tocar ninguno de los 40 expertos enrutados. A este linaje se le fusionan, en una sola pasada en FP32 desde BF16 puro, el LoRA langleak-fix de Baguvics (escala 1,0) y el LoRA Multilingual-Fix v3.2 de LPFchan (rank 37, escala 0,80 sobre `lm_head`).

El empaquetado Basalt incorpora además decodificación especulativa mediante DFlash2 y MTP (con 1207 tensores asociados), proyección de visión (`mmproj`) y cuantizaciones específicas para Blackwell: NVFP4 calibradas con GPTQ, variantes NVFP4-Q8PLE y MXFP8 nativo de 8 bits. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La verificación publicada indica un mínimo de similitud coseno (T1 `pre_cos_min`) de 0,993792 en NVFP4 e IQ3 y entre 0,997054 y 0,999457 en MXFP8.

## Capacidades

- Generación de texto y razonamiento multiescala (modo de pensamiento según la familia Qwen4; no se detalla el formato de etiquetas think).
- Capacidad multimodal image-text-to-text mediante `mmproj` (visión integrada).
- Generación de código, matemáticas y tareas de razonamiento multi-paso, herencia de Qwen4.
- Decodificación especulativa con DFlash2 y MTP, orientada a aumento de throughput.
- Corrección de fugas de idioma (langleak-fix) y de mezcla multilingüe (Multilingual-Fix v3.2 con `lm_head`).
- Recursos de rechazo de seguridad sustancialmente reducidos o eliminados (variante Heretic), pensado para investigación de alineamiento y escritura creativa sin restricciones.
- Soporte de tool calling, function calling y agentes: no se declara de forma explícita en la tarjeta; no disponible como dato verificado.

## Casos de uso

- Investigación sobre alineamiento y seguridad: la variante Heretic permite comparar respuestas con y sin rechazos ortogonalizados para estudiar el efecto de la ablación de seguridad sobre el comportamiento del modelo.
- Escritura creativa local sin restricciones: el modelo puede generar narrativa y diálogos sin los bloqueos estándar, ejecutado en GPU Blackwell de 16-32 GB con los packs IQ3_XXS o NVFP4.
- Evaluación de cuantizaciones: sus cinco packs Basalt (de 3,25 a 8 bits) sirven como banco de pruebas comparativo de calidad vs tamaño para NVFP4, MXFP8 y GSQ-RCO sobre hardware Blackwell (`sm_120`).
- Despliegue multimodal local: con `mmproj` integrado, puede usarse para descripción de imágenes o VQA en entornos de investigación con GPU de consumo (RTX 5070/5070 Ti/5080 para los packs IQ3).
- Prototipado de decodificación especulativa: la integración de DFlash2 y MTP (1207 tensores) permite medir ganancias de throughput en generación autoregresiva local.
- Experimentos multilingües: con Korean y multilingual-fix como etiquetas, es candidato para probar reducción de fugas de idioma en modelos no oficiales, aunque el listado oficial de idiomas no está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta incluye una imagen de barras de benchmarks (`Qwen4-35B-A3B-benchmarks_bars.png`) asociada al linaje de referencia Qwen4-35B-A3B, pero no se ofrecen cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada según pack Basalt (medidas del autor):
  - GSQ-RCO IQ3_XXS (29,09 GiB, expertos PLE IQ4_NL): 12-16 GB VRAM.
  - GSQ-RCO IQ3_S (30,02 GiB, expertos PLE IQ4_NL): 16-24 GB VRAM.
  - NVFP4 (32,05 GiB, expertos PLE IQ4_NL): 24-32 GB VRAM.
  - NVFP4-Q8PLE (41,57 GiB, expertos PLE Q8_0 de 20,27 GiB): 24-32 GB VRAM + 64 GB RAM.
  - MXFP8 (57,65 GiB, expertos PLE Q8_0 nativo Blackwell): 48 GB+ VRAM, multigpu u offload a host.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX 5070, 5070 Ti, 5080 para IQ3; RTX 5090 o B200/MI-level para NVFP4, NVFP4-Q8PLE y MXFP8). No se documentan requisitos para A100/H100; el formato Basalt con NVFP4/MXFP8 está orientado a Blackwell.
- Compatibilidad con tarjetas de consumo: sí, en la gama RTX 5070/5070 Ti/5080 (12-16 GB) con los packs IQ3, y en RTX 5090 (32 GB) con NVFP4/NVFP4-Q8PLE.
- Opciones de despliegue: librería Basalt; el autor publica también hubs GGUF (GSQ-RCO y Unsloth-UD), Strata y oMLX (Apple Silicon) y ROCm (AMD), además de GGUF compatibles con llama.cpp/Ollama fuera de este repositorio.
- Latencia y throughput estimados: no disponibles numéricamente; la tarjeta recomienda `--kv int8 --drafter mtp --spec 4 --checkpoint-pool-mib 512` para 12-16 GB y `--drafter dflash` para 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Cuantizaciones nativas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt | ~35B / ~3B | no disponible | GSQ-RCO IQ3, NVFP4, NVFP4-Q8PLE, MXFP8 | Apache 2.0 | Merge de 4 linajes (Heretic, langleak-fix, Multilingual-Fix) sobre Qwen4-35B-A3B |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B / ~3B | no disponible | BF16 / GGUF (según repositorio) | no disponible | Base del linaje Heretic sin las correcciones adicionales de idioma |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B / ~3B | no disponible | BF16 / GGUF | no disponible | Modelo base original del merge; sin ortogonalización de rechazo |
| ukisai/Swift-Qwen4-35B-A3B-Basalt | ~35B / ~3B | no disponible | Basalt (5 tiers) | no disponible | Variante Basalt sin las capas Heretic ni Multilingual-Fix |

## Limitaciones y advertencias

- Variante "abliterated/uncensored": las negativas de seguridad están sustancialmente reducidas o eliminadas; el autor la declara estrictamente para investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada. No apta para producción orientada al público sin salvaguardas adicionales.
- Riesgo elevado de alucinación y de contenido sensible: la ortogonalización de rechazo no elimina sesgos del modelo base, y la corrección de fuga de idioma (langleak-fix, Multilingual-Fix) puede introducir inconsistencias en otros idiomas distintas de las evaluadas.
- Listado oficial de idiomas no disponible; la etiqueta "korean" y "multilingual-fix" sugiere cobertura parcial pero sin detalle.
- Longitud de contexto no disponible; no se debe asumir un valor concreto para producción.
- Formula de cuantización experimental: Basalt NVFP4/MXFP8 depende de kernel Blackwell (`sm_120`); ejecutar en hardware distinto (A100, H100, RTX 40xx) puede no ser viable o requerir conversión a GGUF.
- El proceso de merge en una sola pasada y la ortogonalización de 44 tensores no garantizan reproducibilidad bit a bit frente a los modelos base.
- Aunque el hub declara Apache 2.0, la licencia de los modelos base (ukisai, OS-Software, Baguvics, LPFchan) puede imponer condiciones adicionales; verificar antes de uso comercial.
- Tamaño del repositorio muy alto (204,5 GB); la descarga y el almacenamiento requieren planificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Basalt
- Hubs relacionados del autor (Basalt, GGUF, Strata, oMLX, ROCm):
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
  - https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelos base:
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
  - https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
  - https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
  - https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
  - https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Donaciones del autor: https://buymeacoffee.com/creejee
