# executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata

## Resumen
Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata es un modelo derivado de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, adaptado al japones mediante un LoRA propio entrenado por executionakata. Sobre el paquete oficial `strata-engine/Qwen4-35B-A3B-Strata` (packs `Ultra`, `Balanced-v3` y `Compact-v3`) se aplica un LoRA japones 100 % Apache-2.0 con escala 0,65 (`Self Clean v2`) y un `lm_head.weight` condicionado que anula 53.510 filas, todo probablemente orientado a reducir la fuga de chino (`no-zh-leak`).

Se distribuye en formato nativo `.strata`, un contenedor por secciones que permite preservar byte a byte las secciones no modificadas (S0, S2, S3, S4 y S5) y aplicar los cambios solo en la seccion S1, con seis configuraciones (tres packs x dos perfiles: `Coding` y `Novel`). Es relevante porque demuestra un flujo de cuantizacion QAT con `S8_K` y una tecnica de fusion sobre transformada FWHT-128 que mantiene la compatibilidad con el paquete original, y porque el pack `Balanced-v3` reporta una perplejidad (7,296 en el conjunto global) inferior a la del GGUF `UD-Q8_K_XL` del mismo modelo (37,75 GiB) segun las mediciones del autor.

El repositorio pesa 136,4 GB y aloja modelos de 15,26 GB (`Compact-v3`), 24,87 GB (`Balanced-v3`) y 28,08 GB (`Ultra`), pensados para GPU de 12, 24 y 32 GB respectivamente. Es un modelo de investigacion y ajuste de formato mas que un modelo listo para produccion: requiere companions obligatorios y una unica GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); contenedor nativo `.strata` con secciones S0-S5 y cuantizacion `S8_K` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.strata` nativo: `Ultra` 6,21 bpw, `Balanced-v3` (v3 QAT), `Compact-v3` (v3 QAT); reescalado estocastico `S8_K`; PLE companion en `Q8_0` / `Q4_0` |
| Idiomas soportados | japones (`ja`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (nativo Strata); companions en `.gguf` (tokenizer y tabla PLE / ngram) |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un MoE con 35.000 millones de parametros de los que se activan unos 3.000 millones por token. Sobre el paquete Strata oficial (entrenado con QAT, etiqueta `v3_antiloop_langdrift_wsp_qat`), el autor aplica un LoRA japones 100 % Apache-2.0 denominado `Self Clean v2` con escala 0,65 y un `v0.6.0` condicionado en `lm_head.weight` que pone a cero 51.510 filas para limitar la generacion en chino. Los pesos se fusionan sobre la transformada inversa FWHT-128 y se recodifican de forma deterministica con cuantizacion estocastica `S8_K` (escala efectiva mediana de 0,6489 y 0,6500 segun el autor), sin sobrescribir los pesos QAT originales.

La modificacion se limita a la seccion S1 del contenedor; las secciones S0, S2, S3, S4 (expertos enrutados) y S5 se mantienen identicas byte a byte al original y se verifican con SHA-256, lo que garantiza compatibilidad completa de contenedor con el paquete oficial. El repositorio incluye seis variantes (packs `Ultra`, `Balanced-v3` y `Compact-v3` para los perfiles `Coding` y `Novel`). No hay informacion disponible sobre el numero de tokens, composicion del dataset de entrenamiento, ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto en japones e ingles, con enfasis declarado en generacion de codigo (`Coding`) y escritura creativa (`Novel`).
- Mitigacion de fuga al chino (`no-zh-leak`) mediante el `lm_head.weight` condicionado del pack `v0.6.0`.
- Modo de razonamiento propio del modelo base Qwen4 (etiquetas think): el autor recomienda los parametros oficiales `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0` y `repeat_penalty=1.0`, y advierte de que hay que activar `top_k=20` o `min_p >= 0.01` para el funcionamiento correcto.
- Contexto largo: el autor reporta pruebas con prefijos de 6,2K tokens en el perfil `Novel`, sin detallar la ventana maxima.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Redaccion de ficcion y novelas en japones: el perfil `Novel` del pack `Balanced-v3` ofrece la mejor perplejidad medida en el subconjunto `ja_novel` segun el autor (28,815 en `Balanced-v3`, frente a 36,502 del stock), lo que lo hace adecuado para continuaciones de texto largo con estilo coherente.
- Asistencia a la programacion en japones: el perfil `Coding` logra un PPL de 1,845 en el subconjunto de codigo, lo que refleja una buena modelizacion de la sintaxis; se puede usar como autocompletado o explicacion de codigo con comentarios y consultas en japones.
- Agentes y pipelines de desarrollo en entornos japoneses: al estar basado en Qwen4-35B-A3B, hereda la estructura del modelo base, aunque el soporte de tool calling no esta verificado en esta ficha y deberia validarse antes de integrarlo en CI/CD.
- Despliegue en equipos de 12-16 GB: el pack `Compact-v3` (15,26 GB) permite ejecutar el modelo en GPU consumer como la RTX 4070 Ti SUPER de 16 GB, con una puesta en marcha medida de 15-16 s.
- Investigacion sobre cuantizacion y formatos de contenedor: la fusion sobre FWHT-128 con recodificacion `S8_K` y la verificacion por secciones ofrece un caso reproducible para estudiar el impacto de la cuantizacion QAT en la perplejidad.
- Evaluacion comparativa de LoRA y poda de vocabulario: el `lm_head.weight` con 51.510 filas anuladas sirve como referencia para medir la reduccion de fuga entre idiomas.
- Traduccion y generacion bilingue japones-ingles: el modelo declara soporte para ambos idiomas y puede emplearse en tareas de reescritura o localizacion con control de la deriva de idioma que justifica el nombre `antiloop_langdrift`.

## Benchmarks y rendimiento
Datos medidos por el autor con `Balanced-v3`, Strata `0.1.94` y PLE `Q8_0`, sobre 5.994 posiciones:

| Modelo | `all` PPL | `ja_novel` | `code` | `english` | `agent` |
|---|---:|---:|---:|---:|---:|
| `Balanced-v3.strata` Stock (referencia) | 8,227 | 36,502 | 1,947 | 5,291 | 32,543 |
| `Balanced-v3 + u65` (este modelo) | 7,296 | 28,815 | 1,845 | no disponible | no disponible |

Segun la model card, la variante `Balanced-v3 + u65` supera en `quant_quality.py` al `UD-Q8_K_XL + u65` (37,75 GiB) en las cinco regiones evaluadas, aunque la fila completa de esa comparativa no aparece en la informacion disponible. Tambien se informa de una tasa de generacion de 104,5 tok/s en el perfil `Novel` y de 66,1 tok/s con un prefijo de 6,2K tokens sobre una RTX 4070 Ti SUPER de 16 GB.

## Requisitos de hardware
- VRAM estimada: 12 GB para `Compact-v3` (15,26 GB en disco), 24 GB para `Balanced-v3` (24,87 GB) y 32 GB para `Ultra` (28,08 GB).
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB (verificada por el autor con `Compact-v3`), GPUs de 24 GB como la RTX 4090 para `Balanced-v3` y de 32 GB para `Ultra`. No hay datos de A100 ni H100 en la informacion disponible.
- Ejecucion en GPU consumer: si, con `Compact-v3` en tarjetas de 12-16 GB.
- Despliegue: via Strata `0.1.94` y la ruta oficial `qwen4_strata_to_gguf.py` + `qwen4_strata_pack_fix.py --q4s`, con una sola GPU (`CUDA_VISIBLE_DEVICES=0`). No se documenta compatibilidad con vLLM, llama.cpp estandar, Ollama ni TGI para este contenedor `.strata`.
- Latencia y throughput: arranque de 15-16 s, 104,5 tok/s en generacion `Novel` y 66,1 tok/s con prefijo de 6,2K tokens, medidos en una RTX 4070 Ti SUPER de 16 GB.
- Requisitos adicionales: tokenizer del repositorio oficial `strata-engine/Qwen4-35B-A3B-Strata` y tabla PLE (se recomienda `Qwen4-35B-A3B-ngram-BF16.gguf` de ISTA-DASLab para evitar bucles de razonamiento, o `PLE-Q8_0.gguf` / `PLE-Q4.gguf`).
- Limitacion multi-GPU: el volcado de expertos a una segunda GPU (`--expert-cache-device1 auto`) no esta soportado en Strata `0.1.94` y detiene la ejecucion; hay que usar una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | modelo base oficial de Qwen |
| Qwen4-35B-A3B-Strata (oficial) | 35B / 3B activos | no disponible | stock `all` PPL 8,227 con PLE `Q8_0` | Apache-2.0 | packs `Ultra`, `Balanced-v3`, `Compact-v3` |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata (este modelo) | 35B / 3B activos | no disponible | `Balanced-v3 + u65`: `all` PPL 7,296, `ja_novel` 28,815, `code` 1,845 | Apache-2.0 | 6 packs `.strata` en Hugging Face |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF (mismo autor) | 35B / 3B activos | no disponible | no disponible | Apache-2.0 | 9 cuantizaciones GGUF |

No hay datos publicos de MMLU, HumanEval ni GSM8K en la informacion proporcionada para ninguno de estos modelos; las comparativas se apoyan solo en la perplejidad medida por el autor.

## Limitaciones y advertencias
- Sesgos conocidos: no hay informacion disponible sobre sesgos de genero, etnograficos o idiomaticos; el ajuste se centra en japones e ingles y podria degradar otros idiomas.
- Riesgo de alucinacion: inherente a un modelo de 3B parametros activos; no se han publicado evaluaciones especificas de factualidad.
- Limitaciones de idioma: solo japones e ingles; la anulacion de 51.510 filas de `lm_head.weight` puede afectar a tokens de otros idiomas.
- Contexto: la ventana maxima no esta documentada; los datos de rendimiento solo cubren prefijos de hasta 6,2K tokens.
- Restricciones de licencia: el modelo declara Apache-2.0, pero las condiciones del modelo base Qwen4 y del paquete Strata deben verificarse antes de uso comercial.
- Advertencia de ejecucion: requiere companions externos (tokenizer y PLE); sin la tabla PLE recomendada aparecen bucles de razonamiento.
- Configuracion del muestreo: es obligatorio habilitar `top_k=20` (o `min_p >= 0.01`); con otros valores el comportamiento no esta garantizado.
- Limitacion multi-GPU: el volcado de expertos a una segunda GPU no funciona en Strata `0.1.94`.
- Repositorio de 136,4 GB: la descarga de un unico pack exige usar filtros (`--include`) o descargar directamente los archivos enlazados.
- Datos de calidad: las cifras de perplejidad y velocidad son mediciones del autor sobre 5.994 posiciones, sin una evaluacion independiente que las respalde.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Version sin censura `SC117` `.strata`: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Version GGUF estandar (9 cuantizaciones): https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Version `SC117` GGUF (5 cuantizaciones): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Version `CHiPS-Abliterated` GGUF (5 cuantizaciones): https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Version GSQ-RCO (8 cuantizaciones): https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Version `SC117` GSQ-RCO (3 cuantizaciones): https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Kit japones (cabezas, sondas `.npz` y scripts): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Repositorio de codigo y CLI: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Tableta ngram recomendada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
