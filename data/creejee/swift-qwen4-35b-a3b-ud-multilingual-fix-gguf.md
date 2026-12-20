# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es un paquete de cuantizaciones GGUF en formato Unsloth Dynamic (UD) construido por el usuario CreeJee a partir de `ukisai/Swift-Qwen4-35B-A3B-GGUF`, un modelo MoE de Qwen4 con 35B de parametros totales y aproximadamente 3B activos por token (denominacion A3B). Sobre esa base se han fusionado dos LoRA correctivas: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (correccion de fuga entre idiomas, 190 modulos del trunk, escala 1.0) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (rank 37, escala 0.80, aplicada a `lm_head`).

El modelo resuelve dos problemas concretos de los MoE multilingues de Qwen4: la contaminacion linguistica en la generacion (el llamado language leak) y el deterioro de idiomas distintos del ingles. La fusion se realiza en una sola pasada en FP32 desde BF16 puro y se cuantiza directamente a Q8_0 en el trunk y la cabeza de salida, con un informe de fidelidad publicado (coseno medio de pesos de 0.999977 en los 130 tensores del trunk).

Es relevante ahora porque ofrece, en un unico repositorio, una matriz completa de cuantizaciones con decodificacion especulativa MTP incluida (`blk.40` y drafters DFlash2), pensada para ejecucion local en llama.cpp, LM Studio y Ollama, con soporte de vision mediante `mmproj-BF16.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, variante `qwen4exp`) con atencion/GDN y modulo MTP en `blk.40` |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; vision en BF16 |
| Idiomas soportados | No disponible (incluye correccion multilingue y soporte de coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante mas `mmproj-BF16.gguf` y drafters MTP) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con expertos destilados por UkisAI (Swift), orientado a eficiencia de tokens, y con un modulo de prediccion multi-token (MTP) en el bloque 40 que permite decodificacion especulativa. El paquete GGUF conserva ese MTP y anade, bajo el directorio `MTP/`, dos drafters DFlash2: `dflash-Qwen4-35B-A3B-Q8_0.gguf` (431 MB) y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` (240 MB).

La fusion se hizo en una unica pasada en FP32 partiendo de BF16 puro: los 190 modulos modificados del trunk (130 tensores GGUF) y `output.weight` se descargaron de `ukisai/Swift-Qwen4-35B-A3B`, se aplicaron los deltas LoRA de Baguvics (escala 1.0) y LPFchan (rank 37, escala 0.80) y se transformaron al layout GGUF de `qwen4exp` (`PERM32` / `gdn_index`) antes de cuantizar a Q8_0. El informe de fidelidad publicado en `verification/fidelity_report.json` reporta un coseno de pesos medio de 0.999977 (minimo 0.999943) en los 130 tensores del trunk, una relacion de proyeccion direccional media de 1.000207 y un coseno de fila medio de 0.999490 en las 223.789 filas activas de `output.weight`. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en modo instructivo.
- Razonamiento y codigo, heredados del MoE Qwen4 con expertos destilados.
- Capacidades de vision: pipeline `image-text-to-text` con proyector `mmproj-BF16.gguf` de 0.84 GiB.
- Multilingue con correccion especifica de fuga entre idiomas (langleak-fix) y mejora multilingue en `lm_head` (Multilingual-Fix v3.2), con soporte declarado de coreano.
- Decodificacion especulativa mediante MTP (`blk.40`) y drafters DFlash2 incluidos.
- Compatibilidad con llama.cpp, LM Studio, Ollama y endpoints compatibles con la API de OpenAI.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional multilingue local: el modelo corrige la fuga entre idiomas y refuerza la cabeza de salida multilingue, por lo que es adecuado para atencion al usuario en castellano, coreano u otros idiomas sin mezcla de tokens de otro idioma.
- Generacion de codigo en estacion de trabajo: con `UD-Q4_K_XL` (33.87 GiB totales) o `UD-Q5_K_XL` (40.23 GiB) cabe en GPU de 24-32 GB y permite autocompletado y refactorizacion asistida sin salida a la nube.
- Analisis de imagenes y documentos: el proyector `mmproj-BF16.gguf` habilita tareas de image-text-to-text, como descripcion de capturas o extraccion de texto de imagenes, en el mismo runtime de llama.cpp.
- Servidor de inferencia con decodificacion especulativa: los drafters DFlash2 incluidos en `MTP/` reducen la latencia por token en despliegues con llama.cpp o vLLM, util en entornos de baja concurrencia y latencia interactiva.
- Despliegue en hardware limitado: las variantes `UD-IQ4_XS` (30.21 GiB) y `UD-Q4_K_M` (32.77 GiB), junto con la opcion de mantener el PLE `Q8_0` en RAM del host, permiten ejecutar el modelo en equipos con 32 GB de RAM y GPU de 16-24 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio publica hashes SHA-256 por tier y un informe de fidelidad, lo que permite medir el impacto de cada nivel de cuantizacion en tareas propias.
- Uso en pipelines de investigacion sobre MoE multilingues: al ser Apache-2.0 y estar en GGUF, se puede integrar en entornos academicos sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo publicado es el informe de fidelidad de la fusion (coseno de pesos de 0.999977 en el trunk y 0.999984 en `output.weight`), que mide la fidelidad de la cuantizacion, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada: de 30.21 GiB (`UD-IQ4_XS`) a 56.90 GiB (`UD-Q8_K_XL`) para el modelo completo, mas 0.84 GiB del proyector de vision. El PLE (shard 2) puede residir en RAM del host: 10.73 GiB con `IQ4_NL`, 14.31 GiB con `Q5_1` o 20.27 GiB con `Q8_0`.
- GPU de 16 GB (RTX 4060 Ti, 4080, 5070 Ti): el autor recomienda variantes IQ3 (`GSQ-RCO-IQ3_XXS` o `IQ3_S`, 15.1-16.0 GiB) con PLE en RAM.
- GPU de 20-24 GB (RTX 3090, 4090, 5090 laptop): `UD-IQ4_XS` (19.5 GiB) o `UD-Q4_K_XL` (23.1 GiB) del trunk, con PLE de 10.7 GiB en RAM.
- GPU de 32 GB (RTX 5090): `UD-Q5_K_XL` (25.9 GiB) con PLE `Q5_1` de 14.3 GiB, o `UD-Q4_K_XL` con PLE `Q8_0` de 20.3 GiB.
- GPU de 48 GB o sistemas con 64-128 GB de memoria unificada: `UD-Q6_K_XL` (28.4 GiB) o `UD-Q8_K_XL` (36.6 GiB) con PLE `Q8_0`.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y endpoints compatibles con la API de OpenAI; el repositorio incluye etiquetas para `strata` y `unsloth`.
- Latencia y throughput: no disponibles. Los drafters DFlash2 y el modulo MTP estan orientados a reducir la latencia mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF (este) | 35B totales / ~3B activos | No disponible | Apache-2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | Pesos y GGUF en Hugging Face |
| Qwen4-35B-A3B-langleak-fix-LoRA (Baguvics) | LoRA sobre 35B / ~3B activos | No disponible | No disponible | LoRA en Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA sobre 35B / ~3B activos | No disponible | No disponible | LoRA en Hugging Face |

La comparativa se limita a los modelos de los que se derivan las fusiones, ya que no se dispone de datos de rendimiento ni de contexto de alternativas externas de la misma categoria.

## Limitaciones y advertencias

- No hay benchmarks publicados que validen la mejora multilingue tras la fusion; la unica evidencia es el informe de fidelidad de pesos.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo.
- La lista de idiomas soportados no esta disponible; solo se menciona coreano y la correccion multilingue generica.
- La cuantizacion a Q8_0 del trunk y de `output.weight` introduce una perdida pequena pero medible frente al objetivo FP32 (coseno minimo de 0.999943 en el trunk).
- El modelo esta distribuido como GGUF con dos shards por variante; el shard 2 (PLE) debe emparejarse correctamente con el shard 1, y el autor advierte de que se puede intercambiar manualmente renombrando el archivo.
- El repositorio ocupa 244.5 GB, por lo que descargar la matriz completa no es viable en discos pequenos.
- No se documenta soporte de tool calling ni de agentes; su uso en pipelines de automatizacion con llamadas a herramientas no esta garantizado.
- Licencia Apache-2.0 en el repositorio, pero las licencias de los modelos base y de las LoRA fusionadas no estan detalladas en la informacion disponible; conviene verificarlas antes de uso comercial.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
