# davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix

## Resumen

Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix es una cuantizacion mixta de precision del modelo base ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario davetha. El paquete combina tres componentes: la cuantizacion Radiance MX3.2 (mezcla de 3 y 4 bits en proyecciones seleccionadas), un cabezal de decodificacion especulativa DFlash2 que sustituye al cabezal MTP original, y la fusion previa a la cuantizacion del LoRA Multilingual-Fix de LPFchan (rank 29, aplicado solo sobre `lm_head` con fuerza 1.0).

El objetivo declarado es caber en un presupuesto de 20 GiB de VRAM con contexto de 128K y 4 secuencias concurrentes, orientado a GPUs Radeon AI PRO R9700 (arquitectura RDNA4) mediante el runtime Radiance 2.6.0. El autor reporta 277.0 tok/s de decodificacion media en BetterBench quick en un solo flujo, frente a 289.0 tok/s de la misma build sin el parche multilingue.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental con 0 descargas y 2 likes en el momento de la consulta, sin especificaciones completas de arquitectura ni benchmarks publicados. La model card incluye ademas una nota honesta del autor indicando que no pudo demostrar mejora medible del parche multilingue sobre el build base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) con cabezal DFlash2 de decodificacion especulativa; proyecciones attention y delta-net modificadas respecto al stock |
| Parametros totales | 35B (segun nomenclatura del modelo base; no se detalla desglose) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 128K (configurado en el YAML de servicio a 20 GiB de VRAM) |
| Tipos de cuantizacion | Radiance MX3.2: down projections a 4 bits en capas 4-19 y 24-31, 3 bits en el resto; todos los gate_up a 3 bits |
| Idiomas soportados | No disponible de forma explicita; el parche Multilingual-Fix apunta a coreano, japones, hindi, tailandes, vietnamita y persa |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` propietario de Radiance, acompanado de recetas `.recipe` y configuracion `.radiance.yaml` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos, denominado Swift-Qwen4-35B-A3B. Segun la model card, al comparar Swift con el Qwen4-35B-A3B stock tensor a tensor, 161 de 1466 tensores difieren: 130 proyecciones de atencion y delta-net (con aproximadamente 0.1% de cambio relativo cada una) y 31 en el cabezal MTP. Los expertos enrutados, expertos compartidos, routers, tabla de n-gramas, embeddings y `lm_head` son identicos bit a bit al stock, y el tokenizer y la plantilla de chat no cambian.

Sobre esa base, esta publicacion aplica dos modificaciones: primero fusiona el LoRA Multilingual-Fix de LPFchan (rank 29, solo `lm_head`, fuerza 1.0), entrenado sobre Qwen4-35B-A3B stock; despues cuantiza con el esquema Radiance MX3.2. Finalmente sustituye el cabezal MTP por un drafter DFlash2 entrenado sobre Qwen4-35B-A3B stock, por lo que los cambios MTP de Swift no estan presentes en este contenedor. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en varios idiomas, con un parche orientado a reducir mezcla de alfabetos en coreano, japones, hindi, tailandes, vietnamita y persa.
- Razonamiento y generacion de codigo (capacidad heredada del modelo base; no se detallan benchmarks).
- Tool calling: el autor indica que pasa una comprobacion de tool call en su bateria de verificacion.
- Decodificacion especulativa integrada mediante el drafter DFlash2, que acelera la inferencia en un solo flujo.
- Razonamiento multi-paso y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible de forma explicita; no se mencionan etiquetas think en la model card.

## Casos de uso

- Despliegue en GPU de consumo con presupuesto de 20 GiB: el YAML incluido configura un servidor con 128K de contexto y 4 secuencias concurrentes, adecuado para entornos de desarrollo con una unica Radeon AI PRO R9700 o GPU de VRAM equivalente.
- Inferencia interactiva de baja latencia en un solo flujo: el drafter DFlash2 permite alcanzar 277 tok/s de decodificacion media en BetterBench quick, lo que resulta util en asistentes de chat locales con respuesta percibida como instantanea.
- Generacion de codigo asistida en IDE local: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y el formato de cuantizacion reduce el coste de memoria para ejecutarlo junto al editor.
- Procesamiento de documentos largos: con 128K de contexto configurados, es viable resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio incluye las recetas `.recipe` (overrides, iq4r-v4 y df2) para reproducir el esquema de mezcla de 3 y 4 bits en proyecciones especificas.
- Pruebas de correccion multilingue: el autor valida con un needle a 73K tokens y una comprobacion en seis idiomas; el modelo sirve como banco de pruebas para estudiar mezcla de alfabetos en modelos MoE cuantizados.
- Integracion en pipelines de investigacion sobre decodificacion especulativa: al sustituir el cabezal MTP por DFlash2, permite comparar throughput entre drafters sobre la misma base cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento reportado por el autor es:

| Metrica | Valor | Contexto |
|---|---|---|
| BetterBench quick, single stream, mean decode | 277.0 tok/s | 40/40 tareas, con parche Multilingual-Fix |
| BetterBench quick, single stream, mean decode | 289.0 tok/s | Misma build sin el parche multilingue |
| Needle a 73K tokens | Pasa | Verificacion de correccion del autor |
| Comprobacion multilingue (6 idiomas) | Limpia en ambos builds | No se observo diferencia medible con el parche |

## Requisitos de hardware

- VRAM estimada: 20 GiB configurados en el YAML de servicio para 128K de contexto y 4 secuencias; el repositorio ocupa 39.6 GB en disco.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4), unica configuracion verificada por el autor con Radiance 2.6.0.
- Cabe en GPU de consumo: si, en GPUs AMD con al menos 20 GiB de VRAM y soporte ROCm/RDNA4. No se reporta compatibilidad con NVIDIA.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior (probado en 2.6.0) mediante contenedor Docker `stilldeadcode/radiance:2.6.0` con acceso a `/dev/kfd` y `/dev/dri`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 277.0 tok/s de decodificacion media en un solo flujo segun el autor; no se reporta latencia de prefill ni throughput agregado con 4 secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix | 35B totales / 3B activos | 128K | 277.0 tok/s decode (single stream) | Apache 2.0 | HF, 0 descargas |
| Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2 | 35B totales / 3B activos | 128K | 289.0 tok/s decode (single stream) | Apache 2.0 | HF |
| Qwen4-35B-A3B stock | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | HF |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | HF |

## Limitaciones y advertencias

- El propio autor reconoce que no pudo demostrar mejora medible del parche Multilingual-Fix sobre el build base en su comprobacion de seis idiomas; el parche solo debe aplicarse si se observa mezcla de alfabetos en el build sin parche.
- El modelo esta verificado unicamente en una Radeon AI PRO R9700 con Radiance 2.6.0; el comportamiento en otras GPUs o versiones del runtime no esta documentado.
- Dependencia de un runtime propietario (Radiance) y de un formato de pesos `.rad` no estandar; no es directamente convertible a GGUF ni ejecutable en llama.cpp o vLLM sin trabajo adicional.
- El drafter DFlash2 se entreno sobre Qwen4-35B-A3B stock, no sobre Swift; los cambios MTP de Swift no estan presentes en este contenedor, lo que puede afectar al rendimiento real frente a lo reportado.
- No hay datos publicados de benchmarks estandar ni de evaluacion de sesgos; el riesgo de alucinacion es el propio de un modelo de 35B cuantizado a 3/4 bits.
- La cuantizacion a 3 bits en todos los gate_up y en buena parte de las down projections introduce perdida de precision no cuantificada en la model card.
- El repositorio tiene 0 descargas y 2 likes, sin validacion independiente de terceros.
- Licencia Apache 2.0: uso comercial permitido, pero el modelo base y el LoRA fusionado pueden arrastrar condiciones propias que conviene revisar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2-MultilingualFix
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build sin parche multilingue: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-MX3.2-DFlash2
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Receta de mezcla stock MX3.2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX3.2-DFlash2#how-the-mix-was-chosen
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
