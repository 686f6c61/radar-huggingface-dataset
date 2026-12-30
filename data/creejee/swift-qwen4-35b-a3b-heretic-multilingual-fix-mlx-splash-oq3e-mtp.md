# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp es una mezcla (merge) de modelos derivada de la familia Swift-Qwen4-35B-A3B, publicada por el usuario CreeJee en Hugging Face el 15 de diciembre de 2026. Combina cinco checkpoints base: `ukisai/Swift-Qwen4-35B-A3B`, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`. El objetivo es ofrecer un modelo MoE con capacidades multimodales (image-text-to-text), correcciones multilingues y de fuga de contexto, y una reduccion sustancial de los rechazos de seguridad integrados, todo empaquetado para Apple Silicon.

La relevancia inmediata del modelo radica en su formato: es un build MLX cuantizado en 3 bits para los expertos (`oQ3e-mtp`), pensado para ejecutarse en Macs con 16-24 GB de memoria unificada mediante la tecnica de offload a SSD de PLE (`qwen4_ple_ssd_offload: true`). El repositorio ocupa aproximadamente 31,3 GB en disco pero el autor indica una residencia en memoria de unos 17,1 GiB, lo que lo hace accesible en hardware de consumo de Apple.

Se trata, por tanto, de un derivado de investigacion y experimentacion local, no de un modelo oficial de Qwen. Su nombre incluye las etiquetas "heretic", "uncensored" y "abliterated", que indican que se han modificado las proyecciones responsables de los rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion y trunk/head/MTP en 8 bits; PLE en 4 bits (`group_size=32`); expertos en 3 bits |
| Parametros totales | 35B (segun la nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun la nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos MoE (`oQ3e`), 4 bits en PLE (`group_size=32`), 8 bits en trunk/head/MTP (`group_size=64`), KV cache en `int8` |
| Idiomas soportados | no disponible (el nombre indica correccion multilingue y el tag incluye coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~29,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla (merge) en una sola pasada en FP32/BF16 puro sobre la familia Swift-Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura. El esqueleto de cuantizacion proviene de `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`, con expertos en 3 bits, PLE (probablemente positional/parameter-level embeddings) en 4 bits y trunk, head y MTP en 8 bits.

La innovacion tecnica principal es la combinacion en una sola pasada de dos derivados: por un lado, la pieza "Heretic" de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 tensores de proyeccion en BF16 en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados), que ortogonaliza los rechazos de seguridad; por otro, las correcciones `Baguvics langleak-fix` (escala 1.0) y `LPFchan Multilingual-Fix v3.2` (rango 37, escala 0.80, `lm_head`), orientadas a mitigar fugas de contexto y mejorar el multilingue. El autor reporta 132 arrays de tensores parcheados con una similitud coseno minima post-cuantizacion de 0,999932 y una media de 0,999956 (T1 minima previa a escritura de 0,993984). El modelo incorpora soporte MTP (multi-token prediction) y decodificacion especulativa mediante `DFlash2` (`RadixArk/Qwen4-35B-A3B-Dflash2`).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo "thinking" con parametros de muestreo especificos (`temperature=0.75`, `top_p=0.90`, `top_k=20`).
- Capacidades multimodales de vision: el pipeline declarado es image-text-to-text y el tag `vision` esta presente.
- Soporte multilingue mejorado (correcciones `Multilingual-Fix`, tag de coreano).
- Reduccion sustancial de rechazos de seguridad ("uncensored"/"abliterated"), orientado a escritura creativa y experimentacion local.
- Soporte de modo agente con MTP y decodificacion especulativa (DFlash2) para acelerar inferencia.
- Correccion de fuga de contexto mediante `langleak-fix`.

## Casos de uso

- **Experimentacion local en Apple Silicon:** ejecutar un MoE de 35B (3B activos) en Macs de 16-24 GB mediante MLX/Splash con offload PLE a SSD, sin GPU dedicada.
- **Investigacion sobre alineacion y seguridad:** evaluar el efecto de la ortogonalizacion de rechazos ("Heretic v3") sobre el comportamiento del modelo, comparando con los checkpoints originales.
- **Escritura creativa sin filtros:** tareas de redaccion que requieren respuestas sin rechazos integrados, bajo responsabilidad del usuario.
- **Procesamiento de imagenes con texto (image-text-to-text):** tareas que combinan entrada visual y salida conversacional.
- **Aplicaciones multilingues:** tareas en las que la correccion multilingue y la mitigacion de fuga de contexto son relevantes (el tag incluye coreano).
- **Agentes locales con decodificacion especulativa:** combinar MTP + `DFlash2` para reducir latencia de generacion en pipelines de agente sobre Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada:** unos 17,1 GiB residentes con `qwen4_ple_ssd_offload: true`; ~29,1 GiB en disco (7 shards, ~31,3 GB de repositorio).
- **Hardware objetivo:** Macs Apple Silicon con 16-24 GB de memoria unificada (recomendado); el autor menciona 16-64 GB+ para la matriz completa de variantes.
- **GPU dedicadas:** no disponible (formato MLX especifico de Apple Silicon).
- **Opciones de despliegue:** `oMLX` / `Splash` (`splash serve ... --kv-format int8`), con `trust_remote_code: true` y decodificacion especulativa via `RadixArk/Qwen4-35B-A3B-Dflash2`; existen variantes GGUF (Unsloth UD, GSQ-RCO) en otros repositorios del mismo autor para entornos no-Mac.
- **Latencia y throughput:** no disponible; el autor recomienda MTP + DFlash2 y KV cache `int8` para acelerar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX (este) | 35B totales / 3B activos (nomenclatura) | no disponible | Apache 2.0 | MLX safetensors (3-bit expertos) |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp` (base) | 35B / 3B (nomenclatura) | no disponible | Apache 2.0 | MLX safetensors |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (base) | 35B / 3B (nomenclatura) | no disponible | no disponible | safetensors |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | 35B / 3B (nomenclatura) | no disponible | no disponible | safetensors |

Los checkpoints comparables son los propios modelos base usados en el merge; no hay modelos externos confirmados como equivalentes en la informacion disponible.

## Limitaciones y advertencias

- **Rechazos de seguridad reducidos o eliminados:** el propio autor advierte que el modelo es "Heretic v3", con rechazos ortogonalizados, y lo distribuye "AS IS" estrictamente para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada.
- **Responsabilidad del usuario:** el autor declara que el usuario asume toda la responsabilidad sobre las salidas.
- **Sesgos:** no disponible; al ser un derivado "uncensored" puede amplificar contenido sesgado o inapropiado.
- **Riesgo de alucinacion:** no evaluado en la informacion disponible; como todo modelo generativo, existe riesgo, y el corte de rechazos puede aumentar la produccion de contenido facticamente incorrecto sin advertencia.
- **Idiomas y contexto:** no se detalla la longitud de contexto ni la lista completa de idiomas; el tag `korean` sugiere foco en coreano ademas del multilingue.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero las modificaciones de seguridad y el origen de los LoRA/merge obligan a revisar las licencias de cada componente base.
- **Hardware:** formato MLX exclusivo de Apple Silicon; no ejecuta directamente en GPU NVIDIA sin convertir a GGUF.
- **Produccion:** no se han publicado benchmarks; el autor recomienda configuraciones especificas (parametros de muestreo, offload PLE, DFlash2) que deben validarse antes de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base `ukisai/Swift-Qwen4-35B-A3B`: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base `mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp`: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ3e-mtp
- Base `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo especulativo `RadixArk/Qwen4-35B-A3B-Dflash2`: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variantes del autor (`Unified-oMLX`, `GGUF`, `Strata`, `Basalt`): enlazadas en la model card en https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF, https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF y https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Fichero de verificacion estatica: `verification/mlx_heretic_oq3e_static_verify.json` (dentro del repositorio)
