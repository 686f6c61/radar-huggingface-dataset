# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una receta de cuantización y fusión de pesos publicada por CreeJee sobre la familia Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El repositorio no entrena un modelo nuevo: combina mediante merge en FP32 el tronco base `ukisai/Swift-Qwen4-35B-A3B` con dos LoRA de corrección (`Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) y lo empaqueta en formato MLX para Apple Silicon con cuantización híbrida `oQ3e-mtp` (expertos enrutados a 3 bits, tronco y `lm_head` a 8 bits).

El resultado ocupa unos 29,1 GiB en disco en 7 shards y, con la opción de offload de PLE a SSD (`qwen4_ple_ssd_offload: true`), se queda en unos 17,1 GiB residentes, lo que lo hace ejecutable en Macs de 16 a 24 GB de memoria unificada. Incluye soporte de visión (pipeline `image-text-to-text`), decodificación especulativa con DFlash2 y MTP, y correcciones orientadas a multilingüismo y a fugas de idioma.

Su relevancia es práctica: demuestra cómo llevar un MoE de 35B a hardware de consumo Apple sin reentrenar, mediante fusión controlada de LoRA y cuantización selectiva por tipo de peso. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención/GDN y PLE (N-gram), formato `qwen4_moe` |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado en la model card) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Híbrida `oQ3e-mtp`: expertos enrutados a 3 bits, tronco y `lm_head` a 8 bits (`group_size=64`), PLE a 4 bits (`group_size=32`); KV cache en int8 opcional |
| Idiomas soportados | no disponible (etiquetas indican `korean` y `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de tipo Qwen4 con 35B parámetros totales y 3B activos, con capas de atención/GDN y un componente PLE (N-gram) que la model card describe con 41,0 GB en BF16 en las variantes `oQh` y que aquí se cuantiza a 4 bits con `group_size=32`. La receta de CreeJee no entrena: hace un merge en FP32 de 190 pesos del tronco (atención/GDN) con el LoRA `langleak-fix` de Baguvics (`scale=1.0`) y del `lm_head` con el LoRA `Multilingual-Fix` de LPFchan (v3.2, `r=37`, `scale=0.80`), partiendo del BF16 de `ukisai/Swift-Qwen4-35B-A3B`, y cuantiza una sola vez a 8 bits.

La verificación estática reportada cubre 573 claves parcheadas en 191 módulos, con 2.114 claves no objetivo byte-idénticas y una similitud coseno mínima de 0,999943 en el tronco cuantizado y 0,999883 en MLX. El build incorpora decodificación especulativa mediante DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) y MTP con 1207 tokens, además de offload del PLE a SSD para reducir la memoria residente. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking y modo agente (parámetros de muestreo diferenciados en la model card).
- Capacidades de visión: el pipeline declarado es `image-text-to-text` y la etiqueta `vision` está presente.
- Soporte multilingüe con correcciones específicas de fuga de idioma (`langleak-fix`) y multilingüismo (`multilingual-fix`), con etiqueta `korean`.
- Decodificación especulativa con DFlash2 y MTP para acelerar la generación.
- Ejecución en Apple Silicon mediante MLX y el runtime Splash/oMLX, con KV cache en int8.
- Capacidad de offload del PLE a SSD para ajustarse a memoria unificada limitada.

## Casos de uso

- Asistente conversacional local en Mac: con ~17,1 GiB residentes y KV cache int8, el modelo puede mantener conversaciones multi-turno en equipos de 16 a 24 GB de memoria unificada sin depender de la nube.
- Procesamiento de documentos con imágenes: al declarar pipeline `image-text-to-text`, puede extraer y resumir información de capturas, diagramas o páginas escaneadas en flujos de trabajo locales.
- Generación de código asistida en el escritorio del desarrollador: el modo agente con temperatura 0,75 y `top_p=0,90` está pensado para tareas de varios pasos sobre repositorios locales.
- Atención al cliente en varios idiomas: las correcciones de fuga de idioma y multilingüismo reducen respuestas en el idioma equivocado, un fallo frecuente en modelos pequeños.
- Investigación de alineación y evaluación de cuantizaciones: el repositorio incluye verificación estática de fidelidad del merge, útil para comparar el impacto de la cuantización 3-bit en expertos frente al tronco 8-bit.
- Despliegue en entornos con memoria restringida: el offload del PLE a SSD permite servir el modelo en Macs de 16 GB donde una carga completa de 29 GiB no cabría.
- Aceleración de inferencia mediante decodificación especulativa: integrando DFlash2 y MTP se reduce la latencia en generación larga, adecuado para asistentes interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad del merge: similitud coseno mínima de 0,999943 en el tronco cuantizado y 0,999883 en MLX, sobre 573 claves parcheadas y 2.114 claves no objetivo byte-idénticas.

## Requisitos de hardware

- VRAM/memoria unificada: ~17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco en 7 shards.
- Hardware objetivo: Apple Silicon con 16 a 24 GB de memoria unificada (recomendado por el autor); la matriz de variantes cubre de 16 a 64 GB+ según cuantización.
- GPU consumer: no está pensado para GPU NVIDIA; existen variantes GGUF (`GSQ-RCO`, Unsloth UD) y Basalt (`sm_120` CUDA) en repositorios hermanos para 8 a 48 GB de VRAM.
- Despliegue: runtime Splash/oMLX (`splash serve ... --kv-format int8`), con `trust_remote_code: true`; variantes GGUF para llama.cpp y afines.
- Latencia y throughput: no disponibles; se recomienda DFlash2 y MTP para acelerar la decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors, 7 shards |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp | 35B / 3B | no disponible | Apache 2.0 | MLX safetensors, 5 bits |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B / 3B | no disponible | Apache 2.0 | GGUF (`IQ2_S` a `IQ3_S`) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | BF16 |

Las variantes comparten arquitectura y difieren en cuantización y motor de ejecución; no hay datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado en la model card; el tamaño de 35B/3B proviene de la nomenclatura y no debe usarse para inferir VRAM directamente.
- La cuantización a 3 bits de los expertos enrutados puede degradar calidad frente a las variantes de 5, 6 u 8 bits; no se publican evaluaciones que lo cuantifiquen.
- El modelo depende de `trust_remote_code: true`, lo que implica ejecutar código del repositorio.
- Requiere el runtime Splash/oMLX y Apple Silicon; no es portable a GPU NVIDIA sin usar las variantes GGUF o Basalt.
- No se documentan sesgos conocidos, longitud de contexto ni idiomas soportados de forma explícita.
- Riesgo de alucinación no evaluado; al ser un merge de LoRA sobre un modelo base, hereda las limitaciones del base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y LoRA fusionados.
- La model card menciona una pista "Heretic" (uncensored) en repositorios hermanos; esta ficha corresponde a la pista estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo DFlash2 para decodificación especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 5-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 8-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt (CUDA): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
