# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B Multilingual-Fix es un modelo Mixture of Experts (MoE) de ~20.480 millones de parámetros empaquetados (alrededor de 35B según su denominación, presumiblemente parámetros totales equivalentes) derivado de la familia Qwen4-35B-A3B, construido por el usuario CreeJee a partir de un merge de tres fuentes: el modelo base `ukisai/Swift-Qwen4-35B-A3B`, el LoRA `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (corrección de fuga entre idiomas) y el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (corrección multilingüe), ambos fusionados en una sola pasada en FP32 desde BF16 puro.

El resultado se distribuye exclusivamente como GGUF con cuantizaciones dinámicas de Unsloth (Unsloth Dynamic v3.5), en un abanico que va de 4 a 8 bits (`UD-IQ4_XS`, `UD-Q4_K_M`, `UD-Q4_K_XL`, `UD-Q5_K_M`, `UD-Q5_K_XL`, `UD-Q6_K_XL`, `UD-Q8_K_XL`), pensado para ejecutarse en llama.cpp, LM Studio, Ollama y el runtime Strata. Conserva los expertos MoE destilados de UkisAI Swift, el bloque MTP `blk.40` para decodificación especulativa y añade drafters `DFlash2` opcionales.

Es relevante para quien necesite un modelo MoE multimodal (pipeline `image-text-to-text`) de ~35B totales con activación reducida A3B, licencia Apache 2.0 y soporte de decodificación especulativa, con correcciones específicas de coherencia multilingüe —en particular coreano y fuga entre idiomas— y un conjunto de cuantizaciones listas para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con bloque MTP `blk.40` y soporte de decodificación especulativa |
| Parametros totales | 35B nominales (metadatos del Hub: 20.480.458.752 parámetros empaquetados en pesos completos) |
| Parametros activos | A3B (3B) según la denominación del modelo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL, más IQ3_M e IQ4_XS de Xylolabs GSQ-RCO |
| Idiomas soportados | no disponible en la ficha (incluye correcciones específicas "Multilingual-Fix" y "langleak-fix", con mención explícita a coreano en las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, típicamente 00001-of-00002) |

## Arquitectura y entrenamiento

Es un modelo Mixture of Experts de la familia Qwen4-35B-A3B, con ~35B parámetros totales y ~3B activos. El modelo de partida (`ukisai/Swift-Qwen4-35B-A3B`) incorpora expertos MoE destilados orientados a eficiencia de tokens y un bloque MTP `blk.40` (actualización de diciembre) que habilita decodificación especulativa. Sobre esa base se fusionaron dos LoRA de corrección: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (scale=1.0, 190 módulos del tronco) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (rank=37, scale=0.80, sobre `lm_head`). La fusión se hizo en una pasada en FP32 desde BF16 puro directamente a `Q8_0` para determinados tensores del tronco y la salida, sin tocar los 256 expertos enrutados.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset original de Qwen4, ni confirma si hubo RLHF, DPO u otras fases de alineamiento. Sí documenta innovaciones de despliegue: decodificación especulativa MTP nativa (requiere `llama.cpp >= b13077` y `--spec-type draft-mtp`, ya que builds anteriores ignoran silenciosamente los tensores MTP), drafters `DFlash2` opcionales (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `Q4_K_M` de 240 MB), una tabla de embeddings N-gram por capa (`per_layer_token_embd`) que puede ubicarse en CPU con `-ot per_layer_token_embd=CPU`, y cuantizaciones Unsloth Dynamic v3.5.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno (arquitectura MoE con ~3B activos).
- Capacidad multimodal: el pipeline es `image-text-to-text` (etiqueta "vision"), por lo que acepta entrada de imagen y texto.
- Soporte de decodificación especulativa (MTP) y drafters `DFlash2` para aceleración de inferencia.
- Correcciones específicas de fuga entre idiomas (`langleak-fix`) y coherencia multilingüe (`Multilingual-Fix`), con coreano mencionado de forma explícita en las etiquetas.
- Compatible con los prompts de chat de Qwen mediante `--jinja` en llama.cpp.
- No se documenta en la información disponible soporte explícito de tool calling o function calling, ni de modo "thinking"; debe verificarse en la model card del modelo base.

## Casos de uso

- Asistente multilingüe con imágenes: el modelo acepta imagen y texto (`image-text-to-text`) y combina eso con las correcciones Multilingual-Fix, siendo adecuado para aplicaciones en las que un modelo pequeño activo (3B) debe responder en varios idiomas sin contaminación entre lenguas.
- Chat local en GPU de consumo: con `UD-Q4_K_M` (~22 GiB) o `UD-IQ4_XS` (~19,5 GiB) el modelo cabe en GPUs de 24 GB con offload parcial, útil para prototipado y demos offline mediante llama.cpp u Ollama.
- Comprensión de documentos con imagen y texto: al ser multimodal y MoE, puede emplearse para extraer información de capturas, gráficos o formularios combinados con texto, optimizando VRAM al activar solo ~3B parámetros.
- Aceleración de inferencia con decodificación especulativa: usando el bloque MTP `blk.40` y `--spec-type draft-mtp` se puede reducir la latencia de generación en escenarios interactivos; los drafters `DFlash2` añaden una opción de baja memoria (240–431 MB).
- Pipeline sobre llama.cpp/Strata: la presencia de cuantizaciones dinámicas por nivel de bits (IQ4_XS a Q8_K_XL) permite escalar entre una estación de trabajo modestade 16–24 GB y servidores con A100/H100 sin cambiar de modelo.
- Corrección de saneamiento de idioma: al incorporar `langleak-fix` y `Multilingual-Fix`, es un candidato natural como sustituto de Qwen4-35B-A3B en producción donde ya existieran problemas de respuestas en el idioma incorrecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, por shard):
  - `UD-IQ4_XS`: ~19,49 GiB.
  - `UD-Q4_K_M`: ~22,04 GiB.
  - `UD-Q4_K_XL`, `UD-Q5_K_M` (~27,02 + 15,36 GB), `UD-Q5_K_XL`, `UD-Q6_K_XL`: progresivamente mayores; la model card solo muestra tamaños explícitos para IQ4_XS, Q4_K_M y Q5_K_M.
  - `UD-Q8_K_XL`: el más grande, con 214 tensores BF16 sin pérdida, no apto para GPU de consumo.
- GPU recomendadas: A100/H100 (80 GB) para cuantizaciones de 6–8 bits; RTX 4090/A6000 (24–48 GB) para Q4_K_M con offload; GPUs con 16–24 GB pueden usar IQ4_XS con `-ot per_layer_token_embd=CPU`.
- Cabe en GPU de consumo: sí, con cuantizaciones 4 bits en GPUs de 24 GB (RTX 3090/4090) manteniendo la tabla PLE en CPU; con 16 GB requiere offload parcial.
- Opciones de despliegue: `llama.cpp >= b13077` con `--spec-type draft-mtp`, LM Studio, Ollama, Strata (`v0.2.47+` con carga directa de GGUF), y una variante separada para AMD ROCm (`Swift-Qwen4-35B-A3B-Unified-Radiance`) y para Apple Silicon (`Unified-oMLX`).
- Latencia y throughput estimados: no disponibles; la model card recomienda `--temp 0.7 --top-p 0.95 --top-k 20 --repeat-penalty 1.05` con `--jinja` y `--flash-attn on`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF` (este) | 35B totales / ~3B activos (20,48B pesos empaquetados) | no disponible | Apache 2.0 | GGUF en Hugging Face | Merge con correcciones langleak y multilingüe; MTP y drafters DFlash2 |
| `ukisai/Swift-Qwen4-35B-A3B` (modelo base) | 35B / A3B | no disponible | no disponible | BF16 y GGUF en HF | Sin los LoRA de corrección |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B / A3B | no disponible | no disponible | GGUF en HF | Cuantizaciones Unsloth Dynamic base, sin merge de correcciones |
| `CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance` (ROCm) | 35B / A3B | no disponible | no disponible | GGUF/track ROCm | Misma familia, orientada a AMD ROCm |

Los datos de contexto, rendimiento y licencias de los modelos comparados no están disponibles en la información proporcionada; no se pueden extraer conclusiones cuantitativas.

## Limitaciones y advertencias

- Uso de herramientas: la ficha no documenta soporte explícito de tool calling/function calling; no asumirlo sin verificarlo en la card de Qwen4-35B-A3B.
- Riesgo de alucinación: es un modelo de 35B/A3B con pesos cuantizados (hasta IQ4_XS); cuantizaciones agresivas pueden degradar la precisión en tareas de razonamiento, aunque no hay datos publicados que lo cuantifiquen.
- Contexto: la longitud de contexto no está disponible, por lo que no se debe planificar con un valor asumido.
- Idioma: aunque se anuncia corrección multilingüe y "langleak-fix", no hay lista formal de idiomas; el coreano se menciona en etiquetas. Conviene validar el comportamiento en castellano directamente.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribución normales; sin embargo, los modelos base y LoRA de origen pueden tener términos propios no detallados aquí.
- Compatibilidad estricta: builds de `llama.cpp` entre b12971 y b13076 ignoran silenciosamente los tensores MTP `blk.40`, desactivando la decodificación especulativa sin aviso; actualizar a b13077 o superior.
- Memoria: la tabla `per_layer_token_embd` consume VRAM si no se ubica en CPU; se recomienda `-ot per_layer_token_embd=CPU` en GPUs de consumo.
- Fragmentación del repo: 247 GB totales en el repositorio; descargar solo el shard y la cuantización necesarios.
- Reputación del repositorio: 3 "likes" y creador individual; versiones y parches de terceros pueden cambiar. La información de benchmarks es nula, así que las afirmaciones de calidad no son verificables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base (UKISAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Variante Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Repositorio GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Repositorio Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Repositorio Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repositorio Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Cuantizaciones Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
