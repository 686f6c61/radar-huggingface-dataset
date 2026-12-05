# ahrazzle/silimistral-24b-v2

## Resumen

SiliMistral Devstral-24B v2 es un empaquetado cuantizado del modelo denso `mistralai/Devstral-Small-2-24B-Instruct-2512` (commit fijado `d9ff3a2e073c5593f4d4fef4513eb067e862839f`), publicado por el usuario ahrazzle. No se trata de un modelo entrenado desde cero, sino de una redistribucion de los pesos originales de Mistral AI recomprimidos en un unico archivo binario propietario de formato `.slqw v5` de 6,9560 GiB, disenado para operar en un envelope de 8 GiB de VRAM y 31 GiB de RAM de sistema. El objetivo declarado es permitir la ejecucion de un transformer denso de 24B parametros en hardware consumer de gama media mediante tecnicas de cuantizacion de bloque muy agresivas.

La arquitectura subyacente es un transformer denso de 40 capas con atencion GQA y MLP SwiGLU, con hidden size de 5120 y vocabulario de 131072 tokens. La cuantizacion emplea codecs de bloque especificos: `E8_H64` a 4,125 bpw para proyecciones de atencion y LM head, `D4_SHIFT256_H64` a 2,125 bpw para las proyecciones MLP, `MXFP8_G32` para los embeddings y `FP32_RAW` para las normas. Se han eliminado 222 tensores de vision y proyector multimodal, por lo que el checkpoint es exclusivamente de texto.

La relevancia de esta publicacion es limitada y debe interpretarse con cautela: el autor reconoce explicitamente que la verificacion en runtime (ajuste real en VRAM de 8 GiB, throughput de decodificacion, comportamiento de la KV-cache y precision downstream) no se ha ejecutado y queda pendiente de una "Stage-3 runtime evaluation". Ademas, el modelo no registra descargas ni interacciones en el momento de redactar esta ficha, y requiere una libreria `custom-cuda` no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 40 capas, GQA, SwiGLU |
| Parametros totales | 24B (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16384 tokens (objetivo de runtime, no verificado) |
| Tipos de cuantizacion | `.slqw v5`: E8_H64 (4,125 bpw), D4_SHIFT256_H64 (2,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `.slqw v5` (6,9560 GiB, SHA-256 `375b70de...7688f`) |

## Arquitectura y entrenamiento

El modelo base Devstral-Small-2-24B-Instruct-2512 es un transformer denso de Mistral AI orientado a tareas de ingenieria de software y uso agentico. La geometria empaquetada en este checkpoint conserva 40 capas, hidden size 5120 y vocabulario de 131072 tokens, con atencion GQA y MLP SwiGLU. No se ha realizado entrenamiento adicional: la publicacion es un reempaquetado de pesos con cuantizacion por bloques de 64 elementos.

La innovacion tecnica reside en el esquema de compresion `.slqw v5`, que combina varios codecs segun la sensibilidad de cada tensor. Las proyecciones MLP usan `D4_SHIFT256_H64` (17 bytes por 64 pesos, 2,125 bpw), las de atencion y el LM head usan `E8_H64` (33 bytes por 64 pesos, 4,125 bpw), los embeddings `MXFP8_G32` y las capas de normalizacion se mantienen en `FP32_RAW` para preservar exactitud. El autor reporta verificacion de desquantizacion zero-shot en CPU contra los safetensors originales: SQNR minimo de 9,5871 dB en el codec mas agresivo (`D4_SHIFT256_H64`), SQNR medio solo-cuantizado de 19,7176 dB, y exactitud de `FP32_RAW` con SQNR minimo de 99,0 dB. No se han ejecutado evaluaciones de perplejidad, recuperacion LoRA K=1 ni pruebas en GPU Ampere de 8 GiB.

## Capacidades

- Generacion de texto en modalidad exclusivamente textual (los tensores de vision y proyector multimodal fueron eliminados).
- Razonamiento y generacion de codigo, heredados del modelo base Devstral, orientado a tareas de ingenieria de software.
- Soporte de instrucciones y conversacion multi-turno, segun el formato del modelo base.
- Uso agentico y tool calling: presumiblemente heredado de Devstral, aunque no verificado en este empaquetado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.
- Vision, audio o entrada multimodal: no soportado (tensores eliminados).

## Casos de uso

- Asistencia de codigo en local: el empaquetado apunta a 8 GiB de VRAM, lo que permitiria ejecutar un modelo de 24B en GPUs consumer para autocompletado y refactorizacion, siempre que se valide el runtime.
- Experimentacion con cuantizacion extrema: util para investigadores que quieran estudiar el impacto de codecs de 2,125 bpw en tareas de generacion de codigo frente al modelo original en safetensors.
- Prototipado de agentes de software en estaciones de trabajo con 8 GiB de VRAM y 31 GiB de RAM, sujeto a la validacion pendiente de throughput y KV-cache.
- Evaluacion comparativa de esquemas de compresion: el archivo incluye recibos de SQNR y checksums que permiten reproducir la verificacion de desquantizacion en CPU.
- Despliegue en entornos con restricciones de memoria donde no sea viable cargar el modelo completo en FP16/BF16 (aproximadamente 48 GB).
- Pruebas de concepto de inferencia con `custom-cuda`: requiere adaptar el stack al formato `.slqw v5`, no compatible con vLLM, llama.cpp u Ollama de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion (SQNR, RMSE, error absoluto maximo) sobre muestras de tensores, no resultados de tareas downstream.

| Codec | Tensor (muestra) | SQNR (dB) | RMSE | Error abs. max. |
|---|---|---|---|---|
| E8_H64 | `layers.0.self_attn.k_proj.weight` | 18,0088 | 0,000979 | 0,007568 |
| MXFP8_G32 | `embed_tokens.weight` | 31,5568 | 0,000064 | 0,002441 |
| FP32_RAW | `layers.0.input_layernorm.weight` | 99,0000 | 0,000000 | 0,000000 |
| D4_SHIFT256_H64 | `layers.0.mlp.down_proj.weight` | 9,5871 | 0,000903 | 0,004330 |

## Requisitos de hardware

- VRAM objetivo: 8 GiB (envelope declarado, no verificado en runtime).
- RAM de sistema: 31 GiB (envelope declarado).
- GPU recomendadas: el autor menciona "8 GiB Ampere" como objetivo de validacion (por ejemplo, RTX 3060 Ti, RTX 3070, A2000); no se confirma compatibilidad con otras arquitecturas.
- Cabe en GPU consumer: si se cumple el envelope, si; la validacion real esta pendiente.
- Opciones de despliegue: exclusivamente mediante la libreria `custom-cuda` del autor; no hay soporte nativo en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles; el autor indica que el throughput de decodificacion y el comportamiento de la KV-cache (modo `nvfp4`, contexto 16384) no se han medido.
- Perfil energetico: no registrado (telemetria NVML ausente); estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliMistral Devstral-24B v2 | 24B denso | 16384 (no verificado) | `.slqw v5` | Apache 2.0 | HF, 0 descargas |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B denso | No disponible | safetensors | Apache 2.0 | HF oficial |
| Mistral Small 3 (24B) | 24B denso | 32k-128k segun variante | safetensors, GGUF | Apache 2.0 | HF oficial |
| Qwen2.5-Coder-32B-Instruct | 32B denso | 32k-128k | safetensors, GGUF | Apache 2.0 | HF oficial |

La comparativa directa con el modelo base es la mas relevante: SiliMistral ofrece una reduccion de huella de aproximadamente 48 GB (BF16) a 6,96 GiB, a costa de precision (SQNR minimo 9,59 dB en MLP) y de un runtime no estandar. Frente a alternativas GGUF de la comunidad, la diferencia clave es la ausencia de soporte en herramientas ampliamente adoptadas.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: los 222 tensores de vision y proyector multimodal fueron eliminados; no acepta imagenes, video ni audio.
- Verificacion de runtime incompleta: ajuste real en 8 GiB de VRAM, throughput de decodificacion, comportamiento de KV-cache y precision downstream estan marcados como `NOT_RUN_IN_STAGE2`.
- Perplejidad y evaluacion causal LM no ejecutadas: no hay evidencia publicada de que el modelo mantenga calidad aceptable tras la cuantizacion a 2,125 bpw en MLP.
- SQNR bajo en MLP: 9,5871 dB minimo en `D4_SHIFT256_H64` esta proximo al suelo calibrado de 8,0 dB, lo que sugiere degradacion potencial en capas sensibles.
- Formato propietario: `.slqw v5` no es compatible con ecosistemas estandar (transformers, vLLM, llama.cpp, Ollama, TGI); requiere `custom-cuda`.
- Sin adopcion: 0 descargas y 0 likes en el momento de la ficha; ausencia de validacion independiente por la comunidad.
- Licencia Apache 2.0 heredada del modelo base, con texto completo en `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`; el uso comercial esta permitido, pero la redistribucion debe mantener los avisos.
- Riesgo de alucinacion y sesgos: no evaluados en este empaquetado; se heredan los del modelo base, sin datos especificos disponibles.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/silimistral-24b-v2
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Recibo de verificacion SQNR (referenciado en la model card): `stage2_sqnr_receipt.json`, SHA-256 `bf96aa4288b8935d374d87307a56d6a9feb95c02f225b657575f952849d4a208`
