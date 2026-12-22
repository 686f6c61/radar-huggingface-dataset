# jasyuiop/Qwen4-35B-A3B-Unbound-v2.0-Radiance-IQ4R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Unbound v2.0 Radiance IQ4R-V4 + DFlash2 es una cuantizacion en formato `.rad` (Radiance) del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep, un fine-tune sin censura del Qwen4-35B-A3B de Alibaba Qwen. La build ha sido realizada por el usuario jasyuiop aplicando la receta IQ4R-V4 + DFlash2 de StillDeadcode, con 84 reglas de cuantizacion que combinan int8 GPTQ en las lineales del tronco, GPTQ de 4 bits con trellis en los expertos enrutados (salvo 32 expertos atipicos mantenidos en BF16) y BF16 para los mixers de hiperconexion, las proyecciones PLE y la torre de vision.

El modelo es un MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, lo que lo hace especialmente interesante para despliegues con VRAM limitada: el archivo principal ocupa 40,52 GiB (43.512.446.976 bytes) y la variante con tabla PLE en BF16 ocupa 59,60 GiB. Incluye un drafter DFlash2 para decodificacion especulativa y soporte de vision completo en BF16. Su relevancia radica en ofrecer una alternativa sin censura, cuantizada agresivamente y con decodificacion especulativa integrada, lista para servirse con Radiance 2.11.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con proyecciones PLE, hiperconexiones y torre de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-V4 + DFlash2 (int8 GPTQ en tronco y lm_head, 4-bit trellis GPTQ en expertos enrutados, BF16 en mixers, PLE, vision y 32 expertos atipicos, E4M3 o BF16 en tabla n-gram PLE, MXFP4 + head de 2 bits en drafter) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos, derivado de Qwen4-35B-A3B de Alibaba Qwen. Incluye proyecciones PLE (per-layer embeddings), mixers de hiperconexion y una torre de vision completa en BF16. La cuantizacion IQ4R-V4 aplica 84 reglas: lineales del tronco (atencion y proyecciones delta-net) en int8 GPTQ con rotacion Hadamard; expertos enrutados en GPTQ de 4 bits con trellis, excepto 32 expertos atipicos que se mantienen en BF16; `lm_head` en int8; tabla n-gram PLE en E4M3 (o BF16 en la variante `-bf16ple`); y drafter DFlash2 con lineales MXFP4 y cabeza de borrador de 2 bits.

El calibrado utiliza los Hessians publicos del modelo stock `Qwen/Qwen4-35B-A3B` de `gostar77/qwen4-35b-a3b-hessians` (4,45M de tokens), ya que no existen Hessians especificos para Unbound. Como Unbound modifica el tronco, los expertos y `lm_head`, esta calibracion es aproximada, aunque los embeddings y las proyecciones PLE son identicos bit a bit al modelo stock, por lo que se espera que supere al redondeo directo en los expertos de 4 bits. No se aplico LoRA ni cambios adicionales a los pesos de Unbound. La decodificacion especulativa la verifica el modelo objetivo, por lo que un drafter entrenado sobre el modelo stock no altera la calidad de salida, solo puede reducir la tasa de aceptacion. No se incluye la cabeza MTP nativa.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos.
- Capacidades de vision gracias a la torre de vision completa en BF16.
- Fine-tune sin censura (Unbound) que sigue instrucciones que el Qwen4-35B-A3B stock rechaza.
- Decodificacion especulativa integrada mediante drafter DFlash2 (lineales MXFP4 + cabeza de 2 bits).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un fine-tune sin censura frente al modelo stock, comparando tasas de rechazo y calidad de respuesta en prompts sensibles.
- Generacion de texto creativo sin filtros: para escritura de ficcion, guiones o narrativa donde el modelo stock aplica rechazos, con temperatura 0.7, top-p 0.95 y top-k 20 recomendados por nokeep.
- Despliegue en hardware de gama alta con VRAM limitada: el archivo de 40,52 GiB cabe en una GPU de 48 GB (A6000, L40S) o en dos de 24 GB, y la cuantizacion de 4 bits en expertos reduce el coste de inferencia frente al BF16.
- Servicio de inferencia con Radiance 2.11.0: la configuracion YAML proporcionada (`tp: 1`, `kv-cache-dtype: i8`, `ngram-placement: disk`) permite servir el modelo con la tabla n-gram en disco, sin consumir VRAM.
- Evaluacion de recetas de cuantizacion: la build sirve como referencia para medir el impacto de IQ4R-V4 + DFlash2 frente a otras recetas (por ejemplo, IQ6R) usando los datos de KL y acuerdo top-1 publicados por gostar77.
- Analisis de vision con cuantizacion agresiva: la torre de vision en BF16 permite tareas de descripcion de imagenes y comprension visual manteniendo precision completa en el codificador.
- Decodificacion especulativa en produccion: el drafter DFlash2 integrado acelera la generacion cuando la tasa de aceptacion es alta, sin comprometer la calidad verificada por el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una referencia de calibracion medida por gostar77 sobre el modelo stock (`gostar77/qwen4-35b-a3b-iq6r-radiance`, build IQ6R): KL media de 0,1566 con tabla PLE en BF16 frente a 0,1593 con E4M3, y acuerdo top-1 del 91,15 % frente al 91,03 %. No son benchmarks de tareas, sino metricas de fidelidad de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal ocupa 40,52 GiB en disco; la variante `-bf16ple` ocupa 59,60 GiB. La tabla PLE no consume VRAM con `ngram-placement: disk` o `ram`, pero la variante BF16 necesita unos 19 GiB mas de disco y, para servirse desde cache de pagina, unos 19 GiB mas de RAM libre del host.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para el archivo principal en una sola GPU; dos GPU de 24 GB (RTX 4090, RTX 3090) para tensor parallelism.
- Cabe en consumer GPU: si, en configuraciones multi-GPU de 24 GB; en una sola RTX 4090 de 24 GB no cabe el archivo completo.
- Opciones de despliegue: Radiance 2.11.0 (probado por el autor), con `tp: 1`, `kv-cache-dtype: i8` y `ngram-placement: disk`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Hardware de construccion: el autor genero la build en una RX 9070 XT (gfx1201, 16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base sin cuantizar; mayor huella de VRAM |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (BF16) | Modelo original de Alibaba Qwen, con censura estandar |
| gostar77/qwen4-35b-a3b-iq6r-radiance | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance (`.rad`) | Build IQ6R sobre el modelo stock, mayor precision de cuantizacion |
| Esta build (IQ4R-V4 + DFlash2) | 35B totales / 3B activos | no disponible | Apache 2.0 | Radiance (`.rad`) | Fine-tune sin censura, 4 bits en expertos, drafter DFlash2 integrado |

## Limitaciones y advertencias

- Es un fine-tune sin censura: sigue instrucciones daninas que el Qwen4-35B-A3B stock rechaza. Si se expone a otros usuarios o se conectan herramientas, hay que anadir moderacion y comprobaciones de permisos propias.
- Calibracion aproximada: los Hessians son del modelo stock, no de Unbound, porque no existen Hessians especificos para este fine-tune.
- El drafter DFlash2 esta entrenado sobre el modelo stock; la verificacion la hace el modelo objetivo, de modo que la calidad no cambia, pero la tasa de aceptacion puede ser menor.
- La cabeza MTP nativa no esta incluida en la build.
- La variante `-bf16ple` necesita unos 19 GiB mas de disco y de RAM libre del host para servirse desde cache de pagina; con menos RAM, parte de la tabla se lee de disco durante la decodificacion.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinacion, longitud de contexto ni idiomas soportados en la informacion proporcionada.
- Licencia Apache 2.0 con el archivo `NOTICE` de la release de Unbound incluido segun la seccion 4(d) de Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasyuiop/Qwen4-35B-A3B-Unbound-v2.0-Radiance-IQ4R-V4-DFlash2
- Modelo base Unbound v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- nokeep: https://nokeep.ai
- Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta IQ4R-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Drafter DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de Hessians: https://huggingface.co/gostar77/qwen4-35b-a3b-hessians
- Build IQ6R de referencia: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
