# corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw

## Resumen

Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante abliterated (sin mecanismos de rechazo), publicado por el usuario corysus. El modelo original lo desarrolla el equipo Qwen y es un mixture-of-experts (MoE) de 35 mil millones de parametros totales con unos 3 mil millones activos por token, contexto nativo de 1 millon de tokens y capacidad de vision. La variante abliterated procede de orcarouter y elimina las respuestas de rechazo del modelo base.

Este empaquetado concreto no es un modelo nuevo sino una conversion de pesos optimizada para Apple Silicon mediante el motor sushi, con cuantizacion STQ (Sushi Ternary Quantization) en los expertos enrutados y cuantizacion afin de 8 bits en el tronco. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la generacion en hardware Apple. El pack completo ocupa unos 78 GB en disco, de los cuales aproximadamente 41 GB corresponden a una tabla N-gram PLE en BF16 que se mapea desde SSD.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B con contexto largo en Macs con memoria unificada, a costa de una receta de conversion muy especifica y de un ecosistema de inferencia poco comun (sushi en lugar de llama.cpp o vLLM). El numero de descargas (44) y likes (1) indica una adopcion muy temprana y limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), hibrido de atencion lineal y atencion dispersa segun fuentes de busqueda |
| Parametros totales | 40.395.090.579 (segun safetensors); ~35B nominales, ~3B activos |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens nativo (segun model card) |
| Tipos de cuantizacion | STQ SPEC1 K=8.0 con ventana 15 en expertos enrutados; 8-bit afin en tronco, lm_head y embed_tokens; MTP head en STQ SPEC1 K=8.0; tabla N-gram PLE en BF16; vision tower, routers y norms en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack para motor sushi) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, construido sobre una arquitectura que combina atencion lineal con atencion dispersa segun las fuentes de busqueda disponibles. Incluye una torre de vision y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante abliterated de orcarouter aplica una edicion de rechazo sobre los pesos, eliminando la direccion de activacion asociada a respuestas de rechazo. El empaquetado de corysus re-convierte los pesos BF16 del modelo base actualizado el 2026-12-09, cuya cabeza MTP sigue la actualizacion oficial de Qwen del 2026-12-07 (pesos `1207`, commit `c93e56b8`), aplicando la misma edicion de rechazo a esa cabeza. La receta de conversion es `sushi convert exl3`: expertos en STQ `spec1-w15` con K=8, tronco en GPTQ y calibracion LDLQ sobre 65536 tokens. Los pesos principales no cambiaron respecto a la revision anterior.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento implicito segun la suite de pruebas del autor.
- Generacion de codigo, evaluada en el benchmark A/B del autor con prompt de codigo.
- Vision: el modelo base incluye torre de vision, preservada en BF16 en este pack.
- Contexto largo nativo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante cabeza MTP, con tasas de aceptacion de borradores del 71-94% por peticion segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Variante abliterated: respuestas sin mecanismos de rechazo, orientada a contenido sin censura.

## Casos de uso

- Procesamiento de documentos largos en Mac: con 1M tokens de contexto nativo, el modelo puede ingerir contratos, informes o bases de codigo completas en una sola peticion, aprovechando la memoria unificada de los chips Apple.
- Generacion de codigo local en estaciones de trabajo Apple Silicon: el pack esta optimizado para sushi con decodificacion especulativa, con throughput medido de 94,2 tok/s en prompts de codigo sobre un M2 Ultra de 64 GB.
- Razonamiento asistido en local: el autor reporta 105,5 tok/s en prompts de razonamiento con la cabeza MTP actualizada, lo que lo hace viable para tareas interactivas de analisis.
- Investigacion sobre alineacion y abliteration: al ser una variante sin rechazo, sirve para estudiar el comportamiento del modelo base frente a la version editada en tareas de seguridad y evaluacion de sesgos.
- Analisis de imagenes con descripcion textual: la torre de vision preservada en BF16 permite tareas de imagen a texto, aunque el pipeline no esta declarado en Hugging Face.
- Despliegue de un MoE grande en hardware de consumo Apple: con unos 37 GB de pesos sin la tabla N-gram y 78 GB de pack completo, cabe en Macs con 64 GB o mas de memoria unificada, algo inviable con un MoE denso de tamano equivalente en GPU de consumo.
- Experimentacion con cuantizacion extrema: la receta STQ con K=8 y calibracion LDLQ sirve como referencia para quienes investigan tecnicas de cuantizacion ternaria y su impacto en calidad.

## Benchmarks y rendimiento

El autor publica un A/B de throughput entre la revision anterior y la actualizacion de la cabeza MTP del 2026-12-07, medido en un M2 Ultra de 64 GB con sushi 1.9.2, `--kv-quant 8 --mtp --mtp-max-depth 4`, temperatura 0, prefill en frio y descartando una pasada de calentamiento:

| Prompt | Revision anterior | Actualizacion MTP 1207 |
|---|---|---|
| Codigo | 90,0 tok/s | 94,2 tok/s |
| Razonamiento | 92,3 tok/s | 105,5 tok/s |

Tasa de aceptacion de borradores por peticion: 71-94% con la cabeza actualizada (segun `spec-stats` del servidor).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: pesos sin la tabla N-gram ~37 GB; pack completo en disco ~78 GB (73 GiB). La tabla N-gram PLE (~41 GB, BF16) se mapea desde SSD, por lo que conviene almacenamiento NVMe rapido.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor valida en un M2 Ultra de 64 GB; se recomienda ese minimo o superior para evitar swapping.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para este pack, que depende del motor sushi y de la ruta de mapeo en SSD propia de Apple Silicon.
- Cabe en GPU de consumo: no disponible para este formato; el pack esta disenado para Mac.
- Despliegue: motor sushi 1.9.2 o superior, con el comando `sushi serve --model <pack-dir> --mtp --kv-quant 8 --mtp-head-kv-quant --qwen-gdn 16`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 94,2 tok/s en codigo y 105,5 tok/s en razonamiento sobre M2 Ultra de 64 GB, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw | 40,4B totales, ~3B activos | 1M | safetensors (sushi STQ 8 bpw) | Apache 2.0 | Pack para Apple Silicon con MTP |
| beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw | ~39B | no disponible | safetensors (sushi STQ 8 bpw) | no disponible | Misma receta sin abliteration |
| Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B clase | no disponible | safetensors (sushi STQ 3 bpw) | no disponible | Variante mas agresiva en cuantizacion |
| corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-2.25bpw | 35B clase | no disponible | safetensors (sushi STQ 2.25 bpw) | no disponible | Variante de muy baja precision del mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo, lo que puede producir contenido inapropiado, danino o no filtrado; no es adecuada para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en esta informacion.
- La cuantizacion STQ a 8 bpw en expertos introduce perdida de precision respecto al BF16 original; no se documenta la degradacion de calidad.
- El pack depende de un motor de inferencia especifico (sushi) y de una receta de conversion propia; no es portable a otros runtimes sin reconversion.
- La tabla N-gram PLE de ~41 GB requiere mapeo desde SSD, lo que puede degradar la latencia si el almacenamiento no es suficientemente rapido.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Soporte de tool calling y uso como agente no documentado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de la variante abliterated antes de uso comercial.
- Adopcion muy baja (44 descargas, 1 like) y publicacion reciente (diciembre de 2026); no hay validacion independiente de los datos de rendimiento del autor.

## Enlaces

- Hugging Face: https://huggingface.co/corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-8bpw
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Variante 2.25 bpw del mismo autor: https://abliteration.org/models/corysus/Qwen4-35B-A3B-abliterated-Sushi-STQ-2.25bpw
- Variante 3 bpw de Xylolabs: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 8 bpw de beamster: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw
- Repositorio de la variante abliterated: https://github.com/Oathbreaker-AI/qwen4-35b-a3b-abliterated
- Comparativa stock vs abliterated: https://joshuawarren.com/blog/qwen4-35b-stock-vs-abliterated/
