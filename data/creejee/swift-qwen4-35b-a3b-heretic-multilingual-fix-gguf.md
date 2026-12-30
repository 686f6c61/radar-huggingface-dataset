# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix GGUF es un repositorio de cuantizaciones GGUF publicado por CreeJee sobre la familia Swift-Qwen4-35B-A3B, una variante de tipo MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura del identificador). El paquete integra en un unico hub nueve niveles de cuantizacion prefusionados: cuatro variantes GSQ-RCO de baja precision (IQ2_S a IQ3_S) y cinco variantes Unsloth Dynamic (UD-IQ4_XS a UD-Q8_K_XL), junto con el proyector visual `mmproj-BF16.gguf` y una LoRA independiente de 190,4 MiB aplicable mediante `--lora`.

El modelo combina tres derivados: la ortogonalizacion de rechazos Heretic v3 (44 tensores de proyeccion en BF16 de las capas 18 a 39, sin tocar los 40 expertos enrutados), el parche langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan (rank 37, escala 0,80 sobre `lm_head`), fusionados en una sola pasada en FP32 desde BF16 puro. El resultado es un modelo multimodal (image-text-to-text) con vision, soporte de decodificacion especulativa mediante borradores DFlash2 bajo el directorio `MTP/` y capacidades multilingues reforzadas, orientado a inferencia local en llama.cpp, LM Studio y Ollama.

Su relevancia practica reside en la amplitud del rango de cuantizacion: desde paquetes de 23,91 GiB que caben en GPUs de 24 GB hasta 56,90 GiB para despliegues de mayor fidelidad, lo que permite adaptar el modelo a hardware muy distinto sin cambiar de arquitectura. El repositorio acumula 67.693 descargas y 9 likes, con licencia Apache 2.0 y un tamano total de 283,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con modulos de vision (`mmproj`) y decodificacion especulativa MTP/DFlash2 |
| Parametros totales | ~35B segun nomenclatura del identificador (recuento de parametros sin verificar) |
| Parametros activos | ~3B segun nomenclatura del identificador (recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO (`IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) y Unsloth Dynamic (`UD-IQ4_XS`, `UD-Q4_K_XL`, `UD-Q5_K_XL`, `UD-Q5_K_M`, `UD-Q6_K_XL`, `UD-Q8_K_XL`) |
| Idiomas soportados | no disponible (etiquetas: multilingual-fix, langleak-fix, korean) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido) |

Tabla de niveles de cuantizacion publicados:

| Nivel | Shard 1 | PLE (shard 2) | Total | Nota del autor |
|---|---:|---:|---:|---|
| GSQ-RCO-IQ2_S | 13,19 GiB | IQ4_NL (10,73 GiB) | 23,91 GiB | 2,75 bpw en expertos calibrados |
| GSQ-RCO-Q2_K_XL | 14,12 GiB | IQ4_NL (10,73 GiB) | 24,85 GiB | 3,00 bpw |
| GSQ-RCO-IQ3_XXS | 15,08 GiB | IQ4_NL (10,73 GiB) | 25,81 GiB | 3,25 bpw, objetivo GPU de 16 GB |
| GSQ-RCO-IQ3_S | 16,02 GiB | IQ4_NL (10,73 GiB) | 26,75 GiB | 3,50 bpw, mayor precision GSQ |
| UD-IQ4_XS | 19,49 GiB | IQ4_NL (10,73 GiB) | 30,21 GiB | 4 bits ligero |
| UD-Q4_K_XL | 23,14 GiB | IQ4_NL (10,73 GiB) | 33,87 GiB | 4 bits recomendado, 24 GB+ de VRAM |
| UD-Q5_K_XL | 25,93 GiB | Q5_1 (14,31 GiB) | 40,23 GiB | 32 GB de VRAM |
| UD-Q6_K_XL | 28,36 GiB | Q8_0 (20,27 GiB) | 48,63 GiB | expertos de 6 bits |
| UD-Q8_K_XL | 36,63 GiB | Q8_0 (20,27 GiB) | 56,90 GiB | 8 bits, `shexp` en BF16 |
| mmproj-BF16.gguf | 0,84 GiB | — | 0,84 GiB | Proyector visual multimodal |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer disperso (MoE) de la familia Qwen4, con una nomenclatura de 35B-A3B que indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activados por token. Sobre esta base, el repositorio no entrena un modelo nuevo, sino que fusiona derivados: la proyeccion ortogonal de rechazos Heretic v3 se aplica a 44 tensores de proyeccion en BF16 de las capas 18 a 39, dejando intactos los 40 expertos enrutados. A ello se suman el parche langleak-fix con escala 1,0 y Multilingual-Fix v3.2 con rank 37 y escala 0,80 sobre la matriz `lm_head`. La fusion se ejecuta en una unica pasada en FP32 partiendo de BF16 puro, segun la model card.

El repositorio incorpora dos elementos adicionales relevantes: un proyector visual `mmproj-BF16.gguf` de 0,84 GiB que habilita el pipeline image-text-to-text, y borradores de decodificacion especulativa DFlash2 bajo `MTP/` (archivos `dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` de 240 MB). Tambien se publica una LoRA independiente de 190,4 MiB ominada "standalone Heretic GGUF LoRA", que puede cargarse con `--lora` como alternativa a la fusion completa. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general en modelos Qwen4 de tipo MoE.
- Capacidades multimodales de imagen a texto mediante el proyector `mmproj-BF16.gguf` (pipeline `image-text-to-text`).
- Generacion de codigo y tareas tecnicas propias de Qwen4.
- Multilingue reforzado: la fusion incluye Multilingual-Fix v3.2 y el parche langleak-fix, con etiqueta explicita `korean`.
- Naturaleza "uncensored" / "abliterated": reduccion o eliminacion de rechazos integrados de seguridad.
- Decodificacion especulativa mediante borradores DFlash2 bajo `MTP/`.
- Fusion de conocimiento mediante merge de LoRA (Heretic + langleak-fix + Multilingual-Fix).
- Compatibilidad con llama.cpp, LM Studio y Ollama.
- Soporte de tool calling / agentes: no disponible en la documentacion.

## Casos de uso

- Investigacion de alineacion y seguridad: el repositorio se presenta como material de investigacion para estudiar la ortogonalizacion de rechazos (44 tensores de proyeccion en capas 18-39) y comparar comportamientos respecto al modelo base.
- Escritura creativa sin filtros: para autores que necesitan eliminacion de rechazos sistematicos, se utilizaria la variante `UD-Q4_K_XL` (33,87 GiB) en un equipo con 24 GB o mas de VRAM.
- Evaluacion local de modelos MoE en GPU de 16 GB: los niveles GSQ-RCO-IQ3_XXS (25,81 GiB) o GSQ-RCO-IQ2_S (23,91 GiB) son los candidatos para hardware de gama media-alta.
- Experimentos multilingues: la combinacion de Multilingual-Fix y langleak-fix permite probar cobertura en varios idiomas, incluyendo coreano, que es el unico idioma etiquetado explicitamente.
- Analisis de imagenes en local: con `mmproj-BF16.gguf` se puede ejecutar inferencia multimodal offline para tareas de descripcion de imagenes o extraccion de informacion visual.
- Aceleracion de inferencia con decodificacion especulativa: desplegando el modelo junto con los borradores DFlash2 (`dflash-Qwen4-35B-A3B-Q8_0.gguf` o Q4_K_M) en llama.cpp para reducir la latencia de generacion.
- Despliegue en Ollama o LM Studio: los GGUF pre-empaquetados permiten cargar el modelo en aplicaciones graficas sin recompilar, ideal para prototipado rapido.
- Evaluacion de cuantizacion comparativa: los nueve niveles publicados, con SHA-256 por shard, permiten medir el impacto de las distintas precisiones en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun nivel de cuantizacion: entre 23,91 GiB (`GSQ-RCO-IQ2_S`) y 56,90 GiB (`UD-Q8_K_XL`) de pesos, mas la VRAM necesaria para el contexto activo y el proyector visual de 0,84 GiB.
- Objetivo GPU de 16 GB: `GSQ-RCO-IQ3_XXS` (25,81 GiB), `GSQ-RCO-Q2_K_XL` (24,85 GiB) o `GSQ-RCO-IQ2_S` (23,91 GiB), segun indica el propio autor.
- Objetivo GPU de 24 GB o mas: `UD-Q4_K_XL` (33,87 GiB), que el autor considera el "best 4-bit daily driver".
- Objetivo GPU de 32 GB o mas: `UD-Q5_K_XL` (40,23 GiB).
- Niveles de alta fidelidad: `UD-Q6_K_XL` (48,63 GiB) y `UD-Q8_K_XL` (56,90 GiB), para servidores con multiples GPUs o A100/H100.
- Despliegue: llama.cpp, LM Studio y Ollama, segun las etiquetas del repositorio. Soporte para vLLM o TGI no disponible.
- Decodificacion especulativa: los borradores DFlash2 ocupan 431 MB (Q8_0) o 240 MB (Q4_K_M) adicionales.
- LoRA independiente: 190,4 MiB si se utiliza `--lora` en lugar de la fusion completa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | ~35B totales / ~3B activos (sin verificar) | no disponible | Apache 2.0 | GGUF (9 niveles + mmproj + LoRA) | Hugging Face, 67.693 descargas |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B / ~3B (sin verificar) | no disponible | no disponible | GGUF, safetensors segun el repo | Hugging Face (referencia de merge) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B / ~3B (sin verificar) | no disponible | no disponible | BF16 / GGUF segun el repo | Hugging Face (referencia de merge) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B / ~3B (sin verificar) | no disponible | no disponible | GGUF (GSQ-RCO) | Hugging Face (referencia de merge) |

La comparativa se limita a los repositorios base declarados por el autor, dado que no se dispone de datos de benchmarks ni de licencias completas de los mismos en la informacion proporcionada. No se dispone de alternativas fuera del ecosistema Swift-Qwen4-35B-A3B para comparar en esta ficha.

## Limitaciones y advertencias

- El modelo es explicitamente "uncensored" y "abliterated": presenta rechazos de seguridad sustancialmente reducidos o eliminados, por lo que puede producir contenido inapropiado o perjudicial. El autor declara que el material se publica "AS IS" para investigacion, evaluacion de alineacion, escritura creativa y experimentacion local controlada, y que el usuario asume toda la responsabilidad sobre las salidas.
- La ortogonalizacion Heretic puede degradar capacidades de instruccion y aumentar la probabilidad de respuestas fuera de lo esperado al eliminar el mecanismo de rechazo.
- Licencia Apache 2.0 en el repositorio, pero los modelos base declarados no documentan sus condiciones en esta ficha: conviene verificar las licencias de `ukisai/Swift-Qwen4-35B-A3B` y `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` antes de uso comercial.
- No se dispone de datos sobre sesgos conocidos, longitudes de contexto maximas, calidad multilingue evaluada ni tasa de alucinacion.
- El tamaño total del repositorio (283,7 GB) es considerable: descargar un solo nivel exige seleccionar shards concretos.
- Los parametros del identificador (~35B totales, ~3B activos) no han sido verificados: el propio aviso de la ficha indica que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el.
- El soporte de tool calling, agentes y function calling no se documenta en la informacion disponible.
- Las cuantizaciones GSQ-RCO de 2 bits (IQ2_S) pueden introducir perdida notable de precision en tareas de razonamiento o codigo.

## Enlaces

- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-GGUF
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
