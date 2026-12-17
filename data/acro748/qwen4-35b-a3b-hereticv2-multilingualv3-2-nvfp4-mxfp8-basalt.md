# Acro748/Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt es un empaquetado cuantizado en formato `.basalt` del modelo Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Acro748. El paquete deriva de un checkpoint fusionado en BF16 que combina el merge HereticV2 (Heretic v1 mas un LoRA Dense v2 de rango 3 aplicado sobre las capas 8-33) con un LoRA multilingue V3.2 aplicado sobre `lm_head`. El resultado se convierte al runtime de inferencia basalt con cuantizacion NVFP4 en los expertos enrutados, Q8_0 en los bloques densos, int8 en `lm_head` y fp8 E4M3 en las hiper-conexiones.

El repositorio contiene dos variantes: una linea base con NVFP4 uniforme (41,63 GiB) y una variante recomendada que re-cuantiza a MXFP8 las capas de borde 0-3 y 36-39 (44,44 GiB). La seleccion de capas responde a que las capas 0-2 son de atencion lineal y la capa 3 es la primera de atencion completa indexada, de modo que el borde frontal protegido se extiende hasta ella. Ambas variantes incluyen una capa de borrador MTP (multi-token prediction) extraida de los tensores `mtp.*` del repositorio oficial, mas una seccion DFlash2 para decodificacion especulativa.

La relevancia de este paquete es que permite ejecutar un MoE de 35B con tan solo unos 3,1 GiB de pesos calientes en VRAM, repartiendo expertos entre RAM y GPU en tarjetas de 16 GiB, con un pico de generacion medido de aproximadamente 14,8/16 GiB. El pipeline declarado es `image-text-to-text`, por lo que el paquete incluye proyector de vision (`vision/mmproj` y `vision/text_vocab`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal (0-2), atencion completa indexada (desde capa 3), hiper-conexiones y capa MTP de borrador |
| Parametros totales | 35B (32,21B en expertos enrutados: 40 capas x 256 expertos x (2x512x2048 + 2048x512)) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el protocolo de calidad usa `--kv nvfp4 256k`, lo que sugiere soporte de hasta 256k) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por grupo de 16) en expertos; MXFP8 (tipo 46, escala UE8M0 por grupo de 32) en capas 0-3 y 36-39 de la variante recomendada; Q8_0 en bloques densos; int8 en `lm_head`; E4M3 fp8 en hiper-conexiones |
| Idiomas soportados | no disponible (etiqueta `multilingual` y LoRA multilingue V3.2 aplicado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (runtime basalt), con secciones `dense`, `experts`, `gguf`, `vision/mmproj`, `head_i8`, `hc_fp8`, `dflash2`, `mtp/*` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B totales y 3B activos con 40 capas y 256 expertos por capa. Las tres primeras capas emplean atencion lineal y a partir de la capa 3 se usa atencion completa indexada; el modelo incorpora ademas hiper-conexiones (almacenadas como E4M3 fp8 con escalas por fila) y una cabeza de prediccion multi-token (MTP) que se usa como borrador en decodificacion especulativa. El paquete incluye una seccion DFlash2 (procedente de RadixArk/Qwen4-35B-A3B-Dflash2) como drafter adicional para decodificacion especulativa.

La linea de fusion parte de Heretic v1, sobre el que se aplica el LoRA Dense v2 (rango 3, capas 8-33, factor 1,5x) para producir HereticV2; despues se aplica el LoRA multilingue V3.2 (sobre `lm_head`, factor 1x). Todas las fusiones se realizaron en un unico checkpoint BF16 antes de la conversion. La conversion cuantiza los expertos enrutados a NVFP4 con escalas de matriz por minimos cuadrados, los bloques densos a Q8_0, `lm_head` a int8 y las hiper-conexiones a E4M3 fp8. La capa MTP se convierte con el mismo flujo que una compilacion completa (expertos `q2_0` mas vocabulario de borrador). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El presupuesto de bits por peso es de aproximadamente 4,5 bpw en los expertos con NVFP4 uniforme (40 capas), y de unos 5,25 bpw de media en la variante con bordes MXFP8 (8,25 bpw en las ocho capas de borde). La tabla n-gram (`per_layer_token_embd`, bloques Q8_0 de 32, 8 bpw) ocupa unos 21,76 GB, aproximadamente el 46% del paquete, y se almacena en la seccion `gguf` con streaming en inferencia (`ple-io direct`, cache de filas de 4 MiB), sin residir en VRAM.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B totales con 3B activos por token.
- Procesamiento de imagen y texto (`image-text-to-text`), con proyector de vision incluido en el paquete (`vision/mmproj` y `vision/text_vocab`).
- Capacidades multilingues reforzadas mediante el LoRA Multilingual V3.2 aplicado sobre `lm_head`.
- Decodificacion especulativa nativa: capa MTP de borrador mas seccion DFlash2 adjunta.
- Soporte de contexto largo: el protocolo de evaluacion usa `--kv nvfp4 256k`, compatible con ventanas de hasta 256k tokens (no confirmado como maximo oficial en la informacion disponible).
- No se documenta en la informacion proporcionada soporte explicito de tool calling, function calling ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Despliegue en tarjetas de 16 GiB: el reparto de expertos entre RAM y GPU con unos 3,1 GiB de pesos calientes residentes permite servir un MoE de 35B en GPUs consumer de 16 GiB, con pico de generacion medido de ~14,8/16 GiB.
- Inferencia multimodal en local: el proyector de vision incluido permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y respuesta a preguntas visuales sin depender de APIs externas.
- Generacion multilingue: el LoRA V3.2 sobre `lm_head` esta pensado para corregir el sesgo hacia el ingles y mejorar la calidad en idiomas distintos del ingles, util en traduccion y atencion al cliente multilingue.
- Decodificacion especulativa de baja latencia: la capa MTP y el drafter DFlash2 permiten acelerar la generacion en escenarios interactivos donde la latencia por token es critica.
- Evaluacion de cuantizacion y calidad: el paquete incluye la suite de calidad basalt (KLD, PPL ratio, same top-1) frente a la distribucion BF16 de referencia, lo que lo hace util como banco de pruebas para estudiar el impacto de NVFP4 y MXFP8 en modelos MoE.
- Contexto largo con cache KV cuantizada: el uso de `--kv nvfp4` con ventana de 256k permite tareas de resumen de documentos extensos, analisis de repositorios o conversaciones multi-turno largas con menor huella de memoria.
- Integracion en pipelines de investigacion: al ser un formato `.basalt` con secciones separadas (`dense`, `experts`, `gguf`, `mtp`, `dflash2`), facilita experimentos de re-cuantizacion selectiva por capas y comparativas de bits por peso.

## Benchmarks y rendimiento

La model card publica resultados de la suite de calidad basalt: 417 conversaciones, 205.459 filas, referencia Qwen4-35B-A3B BF16 (`ref_qwen4_35b.safetensors`, role=assistant, top=256), con `--kv nvfp4 256k`.

| Variante | KLD media | Mediana | p90 | p99 | Max | Same top-1 | PPL ratio |
|---|---|---|---|---|---|---|---|
| NVFP4 uniforme (linea base) | 0,129239 ± 0,006070 | 0,000903 | 0,333291 | 2,002383 | 15,550707 | 91,31 ± 0,32% | 1,108333 |
| MXFP8 bordes 0-3, 36-39 | 0,127063 ± 0,005975 | 0,000844 | 0,325234 | 1,980895 | 13,475089 | 91,34 ± 0,32% | 1,105827 |

La variante con bordes MXFP8 mejora mediana, p90, p95, p99 y peor caso frente a la linea base de NVFP4 uniforme; la unica regresion es p99,9 (5,162 frente a 5,021), atribuida a ruido de cola. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos calientes ~3,1 GiB residentes en GPU; pico de generacion medido ~14,8/16 GiB en una tarjeta de 16 GiB con expertos repartidos entre RAM y GPU.
- Tamano en disco: 41,63 GiB (variante NVFP4 uniforme) y 44,44 GiB (variante MXFP8 en bordes); el repositorio completo ocupa 92,4 GB.
- Tabla n-gram (`per_layer_token_embd`): ~21,76 GB en la seccion `gguf`, con streaming desde disco/RAM (`ple-io direct`, cache de filas de 4 MiB), nunca residente en VRAM.
- GPU recomendadas: el diseno apunta a tarjetas de 16 GiB (clase RTX 4080/4090/5080 o A4000) con suficiente RAM del sistema para alojar la copia de expertos. No se especifican requisitos para A100/H100 en la informacion disponible.
- Opciones de despliegue: runtime basalt (unico runtime documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP y DFlash2 esta disenada para reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Referencia de calidad; requiere ~60 GiB para los expertos en BF16 |
| Acro748/...HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt | 35B totales / 3B activos | ~256k via `--kv nvfp4` | `.basalt` (NVFP4 + MXFP8 bordes) | Apache-2.0 | 44,44 GiB en disco, ~14,8/16 GiB pico en GPU de 16 GiB |
| Acro748/...HereticV2-MultilingualV3.2-NVFP4-Basalt (linea base) | 35B totales / 3B activos | ~256k via `--kv nvfp4` | `.basalt` (NVFP4 uniforme) | Apache-2.0 | 41,63 GiB en disco, KLD media 0,129239 |
| synthetic0x/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Merge Heretic v1 sin LoRA Dense v2 ni multilingue |

No se dispone de comparativas frente a otros MoE de tamano similar (por ejemplo, familias Mixtral o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete depende del runtime basalt; no hay conversion documentada a GGUF estandar, vLLM ni llama.cpp, lo que limita la portabilidad.
- La cuantizacion NVFP4 introduce degradacion medible frente a BF16: KLD media ~0,127-0,129, PPL ratio ~1,106-1,108 y same top-1 ~91,3%.
- La tabla n-gram de ~21,76 GB debe transmitirse por streaming; sin almacenamiento rapido (NVMe) la latencia puede degradarse.
- El reparto de expertos entre RAM y GPU exige suficiente RAM del sistema; el pico de generacion de ~14,8 GiB en una tarjeta de 16 GiB deja poco margen para cache KV y otras aplicaciones.
- La calibracion con conjuntos centrados en ingles degrada la salida multilingue segun el autor; la seleccion de capas MXFP8 solo en bordes fue una decision para mitigarlo.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 se hereda del modelo base y de los repositorios de los LoRA fusionados; conviene verificar las condiciones de cada repositorio intermedio (synthetic0x, LPFchan, RadixArk).
- La variante MXFP8 presenta una regresion en p99,9 (5,162 frente a 5,021) respecto a la linea base, aunque el autor la atribuye a ruido de cola.
- No se especifican los idiomas soportados ni el contexto maximo oficial; el valor de 256k proviene del protocolo de evaluacion, no de una especificacion formal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Acro748/Qwen4-35B-A3B-HereticV2-MultilingualV3.2-NVFP4-MXFP8-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Merge Heretic v1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- LoRA Dense v2 (GGUF): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
