# hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt es una cuantizacion GGUF en formato Basalt del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. La ficha corresponde a un empaquetado comunitario del autor hotdogs, construido a partir de la release tailandesa IQ2_S de centillex, que a su vez deriva de la familia de cuantizaciones GSQ-RCO de ISTA-DASLab.

El paquete combina la cuantizacion IQ2_S en los expertos enrutados con una tabla PLE en IQ4_NL, decodificacion especulativa DFlash2 (un block drafter de RadixArk) y la capa MTP embebida, conservando el tower de vision y el tokenizer. El objetivo es ofrecer la variante mas pequena de la familia GSQ-RCO (26,451 GiB en un unico archivo) manteniendo una recuperacion del 95,3 % frente a la referencia BF16 en la evaluacion upstream de cinco benchmarks.

Es relevante porque permite ejecutar un modelo MoE de 35B en hardware con alrededor de 28 GB de almacenamiento y VRAM reducida gracias a los 3B parametros activos, con soporte de vision, decodificacion especulativa y un parche de script-guard para tailandes. No obstante, es una build experimental con perdida adicional por la tabla PLE IQ4_NL y sin evaluacion de velocidad o aceptacion en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion QSA, capa MTP y tower de vision |
| Parametros totales | 35B (segun nomenclatura 35B-A3B) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (expertos enrutados), IQ4_NL (tabla PLE), Q8_0 (attn_k/attn_v), Q5_K (output.weight), BF16 (tensores origen) |
| Idiomas soportados | Tailandes (variante TH); resto no disponible |
| Licencia | Apache-2.0 (DFlash2 tambien Apache-2.0) |
| Formato de pesos | Basalt (contenedor GGUF cuantizado con secciones DFlash2 y MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B parametros totales y 3B activos, segun la convencion del identificador. La build concreta conserva 18 secciones, los tensores IQ2_S originales en los expertos enrutados, los tensores BF16 de atencion QSA (`attn_k.weight` y `attn_v.weight`) convertidos una vez a Q8_0, y `output.weight` en Q5_K con el parche Wisp de script-guard para tailandes heredado de la fuente de centillex. La tabla `per_layer_token_embd.weight` (PLE) se sustituye por una tabla IQ4_NL en lugar de Q8_0, lo que el autor describe explicitamente como una perdida adicional experimental.

Sobre esa base se anade una seccion DFlash2 de RadixArk como block drafter para decodificacion especulativa, junto con la capa MTP embebida, el proyector de vision, el tokenizer y la plantilla de chat. DFlash2 solo afecta al borrador y se verifica contra el modelo objetivo, por lo que no modifica los pesos del target. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Capacidades de codigo y tareas agenticas, aunque el autor advierte que son las que mas degradacion sufren en IQ2_S.
- Soporte de vision e imagen/video mediante el vision projector conservado y la opcion `--vision dynamic` en Basalt.
- Decodificacion especulativa con DFlash2 por defecto, con retroceso a MTP (`--drafter mtp`) o desactivacion (`--spec 0`).
- Soporte especifico de tailandes con el parche Wisp de script-guard en la capa de salida.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Multi-step reasoning y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional en tailandes: el modelo incluye un parche Wisp de script-guard para tailandes en la capa de salida, lo que lo hace adecuado para generacion en ese idioma, aunque el autor advierte que no se ha reentrenado ni reevaluado en tailandes para la combinacion IQ2_S + IQ4_NL.
- Inferencia en hardware con VRAM limitada: al ser un MoE con 3B parametros activos y un archivo de 26,451 GiB, permite desplegar un modelo de 35B en equipos donde una version densa equivalente no cabria.
- Procesamiento de imagenes y video: el vision projector se conserva y Basalt expone `--vision dynamic`, habilitando tareas de descripcion de imagenes o analisis visual en el mismo contenedor.
- Generacion de codigo en entornos con restricciones de memoria: adecuado para autocompletado o generacion asistida en estaciones de trabajo con GPU de consumo, asumiendo la degradacion documentada en tareas de codigo y agenticas en IQ2_S.
- Despliegue con decodificacion especulativa: DFlash2 y MTP permiten reducir la latencia de generacion sin cambiar los pesos objetivo, util en servicios interactivos de chat.
- Experimentacion en investigacion sobre cuantizacion: la ficha documenta de forma explicita las conversiones (BF16 a Q8_0 en QSA, PLE IQ4_NL, Q5_K en output) y los hashes SHA-256, lo que facilita reproducir y comparar variantes de cuantizacion.
- Evaluacion de trade-offs de calidad: con la tabla upstream de recuperacion (IQ3_XXS al 100,2 % e IQ2_S al 95,3 %), el paquete sirve como referencia para medir el coste de bajar a IQ2_S en pipelines propios.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la evaluacion upstream de cinco benchmarks contra referencia BF16, reportados en la model card para la familia GSQ-RCO:

| Build | Task average | Recovery |
|---|---:|---:|
| IQ3_XXS | 76,08 | 100,2 % |
| IQ2_S | 72,31 | 95,3 % |
| IQ2_XXS | no publicado | — |

No se han publicado resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) ni mediciones de velocidad o tasa de aceptacion de DFlash2 en GPU en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 26,451 GiB (28.401.538.138 bytes) para el archivo Basalt; el repositorio ocupa 28,4 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del archivo, se requiere al menos el espacio de los pesos cuantizados mas la cache KV, que con `--kv int8` se reduce respecto a FP16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el archivo de 26,45 GiB supera la VRAM de la mayoria de GPU de consumo actuales (24 GB en RTX 4090), por lo que previsiblemente requiere descarga parcial a RAM o GPU de 32 GB o superior.
- Opciones de despliegue: Basalt (`bin/basalt serve ... --kv int8`), con `--drafter mtp` para MTP, `--spec 0` para desactivar especulacion y `--vision dynamic` para vision. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI para este contenedor.
- Latencia y throughput: no disponible; el autor indica que no se ejecuto benchmark de velocidad ni de aceptacion en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt (este) | 35B totales / 3B activos | no disponible | Task average 72,31 (95,3 % recuperacion vs BF16) | Apache-2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B-GSQ-RCO-TH-GGUF (centillex) | 35B totales / 3B activos | no disponible | IQ2_S upstream: 72,31 | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B totales / 3B activos | no disponible | IQ3_XXS: 76,08; IQ2_S: 72,31 | no disponible en la informacion | Hugging Face, GGUF |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- La tabla PLE en IQ4_NL es una perdida adicional experimental respecto a Q8_0; el autor la describe como lossy y experimental.
- IQ2_S es la build oficial mas pequena de GSQ-RCO y la degradacion mas fuerte se espera en tareas agenticas y de codigo.
- El parche Wisp para tailandes se conserva en IQ2_S, pero el archivo no se ha ajustado ni reevaluado para tailandes en la combinacion IQ2_S + IQ4_NL.
- DFlash2 no introduce cambios en la calidad del target, pero no se han ejecutado benchmarks de velocidad ni de tasa de aceptacion en GPU.
- No hay informacion sobre sesgos, riesgo de alucinacion ni longitud de contexto del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero DFlash2 tiene su propia licencia Apache-2.0 documentada en LICENSE-DFlash2; conviene revisar ambas antes de produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-21), lo que indica una publicacion muy reciente y sin validacion comunitaria.
- Es una build base TH, no la variante abliterated s1.5; si se necesita ese comportamiento hay que buscar el paquete correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-TH-IQ2-Basalt
- Modelo base: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Familia de cuantizacion upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversor Basalt: https://github.com/jesdga95/basalt
