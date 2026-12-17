# CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt

## Resumen

`CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt` es un paquete en formato Basalt (version 2, extension `.basalt`) que empaqueta una cuantizacion IQ3_XXS del modelo Qwen4-35B-A3B de Qwen, junto con la tabla PLE (per-layer token embedding / n-gram) en BF16 y un drafter DFlash2 de RadixArk. El modelo subyacente es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B del identificador.

El paquete lo ha generado el usuario CyprienDubois mediante las herramientas `tools/convert` del motor Basalt-RTX40 v0.3.10, orientado a GPUs de la serie RTX 40 (sm_89). No es una publicacion oficial de Qwen, ISTA-DASLab ni RadixArk: es una conversion local para evaluar el formato Basalt y su motor de inferencia, sin entrenamiento ni fine-tuning adicional. Su relevancia es acotada: sirve como artefacto de prueba de un pipeline de conversion y decodificacion especulativa (DFlash2) sobre un modelo MoE cuantizado a 3 bits, no como distribucion recomendada para produccion.

El paquete ocupa 58.768.305.671 bytes (aproximadamente 58,8 GB) y contiene 13 secciones: 5 de tokenizer, `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `hc8`, `dflash2` y `meta`. Es text-only (se convirtio con `--no-vision`) y no incluye secciones de vision ni de MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo base Qwen4-35B-A3B); detalles de capas y atencion no disponibles |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (según identificador A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS para expertos; PLE en BF16; proyecciones del drafter DFlash2 en Q8_0; matrices QSA `attn_k`/`attn_v`/`output` (20 matrices) redondeadas a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`), derivado de GGUF IQ3_XXS y safetensors del drafter |
| Tamano del paquete | 58.768.305.671 bytes (13 secciones) |
| Modelo base | Qwen/Qwen4-35B-A3B; ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 |
| Motor objetivo | Basalt-RTX40 v0.3.10 (RTX 40, sm_89) |
| Repo | 58,8 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete no aporta detalles adicionales sobre numero de capas, dimension del modelo, mecanismo de atencion ni composicion del dataset de entrenamiento; esos datos corresponden al modelo original de Qwen y no estan disponibles en la informacion proporcionada.

La conversion realizada por el autor no implica entrenamiento ni ajuste: los pesos de los expertos se conservan tal cual estaban en el GGUF IQ3_XXS de ISTA-DASLab, sin recuantizacion. La tabla PLE (per-layer token embedding / n-gram) se mantiene en BF16 byte a byte dentro de la seccion `gguf` y debe servirse con `--ple-io direct`. Se elimina el bloque `blk.40.nextn.*` (MTP) del GGUF mediante `drop_nextn`, de modo que el unico drafter presente es la seccion `dflash2` adjuntada a posteriori. El drafter DFlash2 de RadixArk se incorpora con sus proyecciones (fc, atencion propia q/k/v/o y mlp gate/up/down) redondeadas a Q8_0 y el resto en BF16; se activa con `--drafter dflash2` (por ejemplo, `--spec 8`). La verificacion del paquete comprueba 1022 tensores con 0 diferencias frente al GGUF de origen.

## Capacidades

- Generacion de texto en modo text-only; el paquete no incluye secciones de vision (`--no-vision`, servir con `--vision off`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan en la informacion disponible.
- Decodificacion especulativa mediante el drafter DFlash2 adjunto (`--drafter dflash2`, `--spec 8`), orientada a reducir latencia en el motor Basalt-RTX40.
- Uso de la tabla PLE / n-gram en BF16 con `--ple-io direct` para el mecanismo de embedding por capa del modelo base.
- Soporte de tool calling, agentes, multi-step reasoning y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion del formato Basalt v2: el paquete permite validar el pipeline de conversion (`tools/convert/convert.py`), la verificacion de 1022 tensores y la reproducibilidad de las 12 secciones no-`meta` mediante `convert/section-shas.txt`.
- Pruebas de decodificacion especulativa en RTX 40: sirve para medir el efecto del drafter DFlash2 (`--spec 8`) sobre latencia y throughput en GPUs sm_89 frente a inferencia sin drafter.
- Benchmarking de cuantizacion IQ3_XXS en MoE: permite comparar la calidad de salida de los expertos IQ3_XXS con la tabla PLE en BF16 frente a otras cuantizaciones del mismo modelo base.
- Desarrollo de motores de inferencia alternativos: al ser un contenedor con secciones indexadas (`dense`, `experts`, `experts.layout`, `hc8`), es util para implementar o depurar cargadores de pesos en el runtime Basalt.
- Experimentos de memoria en consumer GPU: con 58,8 GB de paquete y expertos a 3 bits, sirve para estudiar estrategias de offload y gestion de memoria en GPUs de 24 GB (RTX 4090) o 48 GB (RTX 6000 Ada).
- Reproduccion de artefactos de investigacion: los hashes de seccion permiten verificar conversiones repetidas desde los pines exactos de ISTA-DASLab y RadixArk documentados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paquete pesa 58.768.305.671 bytes (unos 58,8 GB), por lo que la carga completa de todas las secciones en memoria requiere al menos esa capacidad, salvo que el motor Basalt-RTX40 aplique offload o carga selectiva (no documentado).
- GPU objetivo declarada: RTX 40 series (sm_89), segun el nombre del motor Basalt-RTX40 v0.3.10.
- Cabe en consumer GPU: no cabe completo en una RTX 4090 (24 GB) ni en una RTX 6000 Ada (48 GB) sin offload; el modelo base es MoE con 3B activos, lo que en teoria permitiria esquemas de carga parcial de expertos, pero no se documenta en la informacion disponible.
- Opciones de despliegue: motor Basalt-RTX40 v0.3.10 con `--ple-io direct`, `--vision off`, `--drafter dflash2` y `--spec 8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | Basalt v2 | Conversion local para Basalt-RTX40, text-only, con drafter DFlash2 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF (IQ3_XXS + PLE BF16) | Fuente del paquete; incluye bloques MTP `blk.40.nextn.*` |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (presumible) | Modelo base original de Qwen |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (drafter) | no disponible | Apache-2.0 | safetensors | Drafter de decodificacion especulativa adjuntado al paquete |

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen, ISTA-DASLab ni RadixArk; es una conversion local para evaluacion del formato Basalt y su motor.
- Paquete text-only: no incluye vision ni MTP (`blk.40` eliminado); hay que servir con `--vision off`.
- El hash SHA-256 del archivo completo no es reproducible entre reconversiones porque la seccion `meta` embebe un sufijo aleatorio (`qwen4exp-qsa-attn-q8_0-XXXXXXXX.bin`); solo los hashes de las 12 secciones no-`meta` son invariantes.
- El paquete requiere el motor Basalt-RTX40 v0.3.10 o compatible; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion IQ3_XXS de los expertos introduce perdida de precision frente al modelo base en BF16; no se han publicado evaluaciones de calidad en la informacion disponible.
- El drafter DFlash2 tiene sus proyecciones redondeadas a Q8_0, lo que anade otra fuente de aproximacion en la decodificacion especulativa.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 en el paquete y en los tres artefactos de origen; el uso comercial esta permitido por licencia, pero el artefacto no cuenta con soporte ni garantias del autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CyprienDubois/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-DFlash2-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
