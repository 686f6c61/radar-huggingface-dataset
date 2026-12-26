# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber / Multilingual-Fix es un ajuste fino del modelo MoE Qwen4-35B-A3B, publicado por el usuario CreeJee en Hugging Face. El checkpoint combina varias ramas de entrenamiento del modelo base: la corrección multilingüe de LPFchan, el ajuste langleak-fix de Baguvics, la variante Cyber de rezraf y el modelo Swift-Qwen4-35B-A3B de ukisai. El resultado es una variante orientada a investigación en ciberseguridad y red-teaming, con comportamiento de rechazo reducido y mejoras en idiomas como el coreano.

La distribución que ocupa esta ficha es la variante unificada para Apple Silicon con formato oMLX (`oQh v2` Trellis), que agrupa en un único repositorio cinco niveles de cuantización (`oQ2h` hasta `oQ6h`). La conversión está pensada para el motor oMLX con soporte de decodificación especulativa MTP y una tabla PLE N-gram en BF16 de 41,0 GB que puede descargarse a SSD para evitar consumo de RAM. El repositorio completo ocupa 141,7 GB, pero cada nivel individual se descarga por separado (entre 55,5 GB y 71,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capa de predicción PLE y decodificación MTP |
| Parametros totales | 35B (aproximados, según nombre del modelo) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v2 Trellis en cinco niveles: oQ2h, oQ2.5h, oQ3h, oQ4h, oQ6h |
| Idiomas soportados | no disponible (la etiqueta `multilingual-fix` sugiere cobertura amplia, con énfasis en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX/MLX, con tabla PLE N-gram en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de 35B de parámetros totales y alrededor de 3B activos, de la familia Qwen4. Sobre él se aplican varias adaptaciones LoRA y ajustes finos independientes: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (corrección de fuga multilingüe), `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, `rezraf/Qwen4-35B-A3B-Cyber` y el modelo base `ukisai/Swift-Qwen4-35B-A3B`. La combinación se etiqueta como "Heretic Cyber" y añade la etiqueta `uncensored` y `red-teaming`.

La conversión a oMLX conserva una tabla PLE N-gram en BF16 de 41,0 GB compartida entre los cinco niveles de cuantización (deduplicada mediante Xet). Incluye soporte de MTP (multi-token prediction) para decodificación especulativa y de offload de la tabla N-gram a SSD (`qwen4_ple_ssd_offload: true`). La model card también declara capacidad de visión (`image-text-to-text` y etiqueta `vision`) y la librería de integración `oqh-trellis`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con arquitectura MoE de 35B totales / 3B activos.
- Capacidades de visión de entrada a texto (`image-text-to-text`, etiqueta `vision`).
- Soporte multilingüe con la etiqueta `multilingual-fix` e inclusión explícita de coreano (`korean`).
- Decodificación especulativa mediante MTP (`mtp_enabled: true`).
- Comportamiento orientado a `red-teaming` y `cybersecurity` con menor tasa de rechazo (`heretic`, `uncensored`).
- Integración prevista con el motor oMLX (`external_engine: None`) y descarga de tabla N-gram a SSD.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo admite razonamiento sobre código y configuraciones de seguridad, y su base `Qwen4-35B-A3B-Cyber` está adaptada a este dominio; debe ejecutarse con sandboxing.
- Red-teaming de sistemas propios: para generar prompts adversariales e iterar conversaciones de prueba frente a un LLM sujeto a auditoría.
- Ingeniería de CTF: análisis y resolución asistida de retos que requieren entender código, binarios o protocolos.
- Procesamiento multilingüe en entornos de investigación: la rama `Multilingual-Fix` corrige salidas degradadas en idiomas no ingleses, con foco declarado en coreano.
- Inferencia local en Apple Silicon: la unificación en oMLX y el offload de la tabla PLE a SSD permiten ejecutar el modelo en Macs con 24 GB de RAM o más, usando niveles bajos como `oQ2h`.
- Asistencia con entrada visual: el pipeline `image-text-to-text` permite usar el modelo en tareas de interpretación de imágenes junto a texto.
- Evaluaciones comparativas de comportamiento (jailbreak/refusal): la reducción de rechazos permite medir la robustez de filtros en otro modelo, no para uso directo en producción con usuarios no restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Diseñado para Apple Silicon mediante el motor oMLX (v0.8.6rc2 o superior, con v0.8.9+ recomendado).
- Necesario `trust_remote_code: true`, `mtp_enabled: true` y `qwen4_ple_ssd_offload: true` para descargar a SSD la tabla PLE N-gram de 41,0 GB.
- RAM mínima según tier:
  - `oQ2h-ngram-mtp`: ~14,6 GB residentes + tabla PLE en SSD; Mac de 24 GB+.
  - `oQ2.5h-ngram-mtp`: ~15,1 GB residentes; Mac de 24 GB+.
  - `oQ3h-ngram-mtp`: ~18,2 GB residentes; Mac de 32 GB+.
  - `oQ4h-ngram-mtp`: ~22,4 GB residentes; Mac de 36 GB+.
  - `oQ6h-ngram-mtp`: ~30,6 GB residentes; Mac de 48 GB+.
- Almacenamiento: entre 55,5 GB y 71,6 GB por nivel descargado (el repositorio completo, con los cinco niveles, ocupa 141,7 GB).
- No compatible con Splash ni con `mlx-lm` estándar; para Splash existen repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Para NVIDIA existen variantes GGUF (llama.cpp / LM Studio / Ollama), Basalt (Blackwell) y Strata en otros repositorios del mismo autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX | 35B MoE (A3B) | no disponible | Apache 2.0 | oMLX safetensors | Hugging Face (este repo) |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B MoE (A3B) | no disponible | Apache 2.0 | GGUF | Hugging Face |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX | 35B MoE (A3B) | no disponible | Apache 2.0 | oMLX safetensors | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B | no disponible | no disponible | safetensors | Hugging Face |

## Limitaciones y advertencias

- El checkpoint reduce explícitamente el comportamiento de rechazo: puede producir salidas inapropiadas fuera de entornos de investigación autorizados.
- No usar en producción orientada a usuarios finales sin filtros y moderación adicionales; el propio autor recomienda sandboxing en entornos de tool-calling.
- No compatible con Splash ni con `mlx-lm` estándar: requiere oMLX ≥ v0.8.6rc2 con `trust_remote_code` activado.
- La tabla PLE N-gram de 41,0 GB debe residir en SSD si se usa offload; sin ello el consumo de RAM se dispara por encima de las cifras residentes.
- Los repositorios previos publicados por separado (`oQ2h..oQ6h`) quedan consolidados en este: descargar únicamente la subcarpeta del tier deseado.
- No se detallan datos de contexto máximo, idiomas exactos, dataset de entrenamiento ni benchmarks: la evaluación es preliminar.
- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia pública de validación por la comunidad.
- Riesgo de alucinación no cuantificado; la licencia Apache 2.0 permite uso comercial, pero el contenido generado en dominio de ciberseguridad conlleva responsabilidad legal del operador.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-oMLX
- Variante GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Basalt (Blackwell): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Variantes MLX-Splash (oQ3e, oQ5e, oQ6e, oQ8e): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp , oQ5e-mtp, oQ6e-mtp, oQ8e-mtp
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Repositorios previos por tier (Jundot): https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-ngram-mtp , oQ2.5h-ngram-mtp, oQ3h-ngram-mtp, oQ4h-ngram-mtp, oQ6h-ngram-mtp
