# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador. El autor, CreeJee, publica un merge de varias derivaciones: la variante Swift de ukisai, la versión "Heretic" sin censura de OS-Software, el ajuste GSQ-RCO de ISTA-DASLab, y LoRAs de corrección multilingüe y de fuga de idioma (Baguvics y LPFchan).

El paquete ofrece nueve niveles de cuantización pre-mergeados, desde GSQ-RCO IQ2_S (23,91 GiB) hasta UD-Q8_K_XL (56,90 GiB), además de un proyector de visión `mmproj-BF16.gguf` y un LoRA independiente de 190,4 MiB. La relevancia inmediata está en que permite ejecutar en local un MoE multimodal con visión mediante llama.cpp, LM Studio u Ollama, con opciones de decodificación especulativa (drafters DFlash2) y licencia Apache 2.0.

Es importante señalar que el modelo base ha sido "abliterado" (refusal-orthogonalized): se han modificado 44 tensores de proyección en las capas 18 a 39 para reducir o eliminar los rechazos de seguridad integrados. Esto lo hace apto para investigación y evaluación de alineamiento, pero no para despliegues de producción sin controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal con proyector de visión; soporta MTP (multi-token prediction) |
| Parametros totales | 35B (según identificador del modelo) |
| Parametros activos | 3B (según identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: GSQ-RCO IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; Unsloth Dynamic UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1, Q8_0 |
| Idiomas soportados | no disponible (incluye corrección multilingüe y tag "korean") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de dos partes + mmproj BF16 + LoRA GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, con capacidad multimodal (pipeline `image-text-to-text`) y soporte de multi-token prediction (MTP), lo que permite decodificación especulativa mediante drafters DFlash2 incluidos en el repositorio (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` de 240 MB).

El merge combina varias fuentes: la base Swift-Qwen4-35B-A3B de ukisai, la variante Heretic v3 de OS-Software (44 tensores de proyección ortogonalizados en capas 18 a 39, sin tocar los 40 expertos enrutados), el fix de fuga de idioma de Baguvics (scale=1.0) y el fix multilingüe v3.2 de LPFchan (rank=37, scale=0.80 en `lm_head`). El merge se realizó en una sola pasada FP32 desde BF16 puro. Los tiers GSQ-RCO parten de ISTA-DASLab y los Unsloth Dynamic de ukisai; el repositorio declara verificación de SHA-256 de 44/44 tensores Q8_0/BF16 y validación de split de 912 tensores, con coseno T1 >= 0,997054 en los nueve tiers.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B activos.
- Capacidad multimodal de imagen a texto mediante el proyector `mmproj-BF16.gguf` (0,84 GiB).
- Decodificación especulativa con drafters DFlash2 (Q8_0 y Q4_K_M) y soporte MTP.
- Ajuste multilingüe (Multilingual-Fix v3.2) y corrección de fuga de idioma (langleak-fix).
- Variante "uncensored/abliterated": rechazos de seguridad reducidos o eliminados.
- Compatible con llama.cpp, LM Studio y Ollama.
- Aplicación opcional de LoRA Heretic independiente (190,4 MiB) mediante `--lora` sobre tiers "Clean".
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Investigación de alineamiento y evaluación de rechazos: el merge Heretic permite estudiar cómo cambia el comportamiento del modelo al ortogonalizar tensores de proyección en capas 18 a 39, comparando tiers con y sin el LoRA independiente.
- Escritura creativa local sin filtros: los tiers UD-Q4_K_XL (33,87 GiB) o UD-Q5_K_XL (40,23 GiB) permiten ejecutar el modelo en estaciones de trabajo con 24-32 GB de VRAM para generación de ficción y guiones sin rechazos integrados.
- Análisis de imágenes en local: con `mmproj-BF16.gguf` y un tier bajo como GSQ-RCO-IQ3_XXS (25,81 GiB), se puede hacer image-text-to-text en GPUs de 16 GB, útil para descripción de capturas o extracción de texto de imágenes.
- Evaluación de cuantizaciones: el repositorio incluye nueve tiers con SHA-256 y verificación de coseno, lo que sirve para comparar degradación de calidad entre 2,75 bpw (IQ2_S) y 8 bits (UD-Q8_K_XL) en un mismo modelo.
- Pruebas de decodificación especulativa: los drafters DFlash2 incluidos permiten medir aceleración con MTP en llama.cpp frente a decodificación estándar.
- Corrección multilingüe en entornos con recursos limitados: los tiers GSQ-RCO IQ3_S (26,75 GiB) incorporan el fix de fuga de idioma y el ajuste multilingüe, adecuados para despliegues en coreano u otros idiomas con presupuesto de VRAM ajustado.
- Integración en pipelines de desarrollo con LM Studio u Ollama: los GGUF pre-mergeados permiten cargar el modelo directamente sin pasos de merge manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una imagen de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`), pero no se proporcionan cifras numéricas en el texto de la model card.

## Requisitos de hardware

- VRAM estimada según tier (tamaño total del bundle en disco):
  - GSQ-RCO-IQ2_S: 23,91 GiB (shard 1: 13,19 GiB + PLE IQ4_NL: 10,73 GiB).
  - GSQ-RCO-Q2_K_XL: 24,85 GiB.
  - GSQ-RCO-IQ3_XXS: 25,81 GiB (punto dulce para GPU de 16 GB según el autor).
  - GSQ-RCO-IQ3_S: 26,75 GiB.
  - UD-IQ4_XS: 30,21 GiB.
  - UD-Q4_K_XL: 33,87 GiB (recomendado para 24 GB+ de VRAM).
  - UD-Q5_K_XL: 40,23 GiB (recomendado para 32 GB de VRAM).
  - UD-Q6_K_XL: 48,63 GiB.
  - UD-Q8_K_XL: 56,90 GiB.
- Proyector de visión: 0,84 GiB adicionales si se usa multimodalidad.
- LoRA independiente: 190,4 MiB adicionales si se aplica con `--lora`.
- GPU recomendadas: el autor cita 16 GB (IQ3_XXS), 24 GB+ (UD-Q4_K_XL) y 32 GB (UD-Q5_K_XL); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con los tiers GSQ-RCO; los tiers Unsloth Dynamic de 4 bits requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (tags del repositorio); vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible; se incluyen drafters DFlash2 para decodificación especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en HF (9 tiers) |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | HF (base sin Heretic) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos | no disponible | no disponible | HF (variante Heretic) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF GSQ-RCO |

Las cuatro variantes comparten la misma arquitectura MoE de 35B/3B; las diferencias están en el merge (Heretic, fixes multilingües y de fuga de idioma) y en el conjunto de cuantizaciones disponibles. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo abliterado: los rechazos de seguridad integrados están sustancialmente reducidos o eliminados; el autor lo restringe a investigación, evaluación de alineamiento, escritura creativa y experimentación local controlada.
- El usuario asume plena responsabilidad sobre las salidas; no es adecuado para producción sin filtros externos.
- El merge combina múltiples LoRAs y fixes (Heretic v3, langleak-fix, Multilingual-Fix v3.2); no hay evaluación publicada del efecto combinado sobre calidad general.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificar en el modelo base.
- Idiomas soportados no disponibles; el repositorio menciona corrección multilingüe y el tag "korean", pero no una lista completa.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterada del modelo puede incumplir políticas de uso aceptable de plataformas o clientes.
- El recuento de parámetros no está verificado y el repositorio ocupa 283,7 GB, por lo que el almacenamiento y la descarga selectiva de tiers son relevantes.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base GGUF ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GSQ-RCO ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- GSQ-RCO ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
