# benthecarman/Inkling-2-Mini-uncensored-GGUF

## Resumen

Inkling 2 Mini Uncensored es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts (MoE) desarrollado por benthecarman, distribuido originalmente en precisiones nativas NVFP4/MXFP8 y aqui presentado como cuantizaciones GGUF para llama.cpp. Cuenta con 26.070.385.152 parametros totales (segun los safetensors del modelo base) y esta construido sobre la arquitectura propietaria `inkling2_loop`, que el autor etiqueta como MoE y que incorpora decodificacion especulativa mediante los mecanismos DFlash 2 y DSpark (MTP). La licencia es Apache 2.0.

El modelo es una variante "abliterated" y "uncensored" del checkpoint base Inkling-2-Mini: se ha modificado para reducir drásticamente las negativas a responder, manteniendo —segun la model card— un rendimiento casi identico al original en tareas benignas (KL de 0.0059 sobre anclas benignas) y mejorando ligeramente en MMLU (77.3% frente a 76.6%) y HumanEval (98.2%). Es relevante ahora porque combina un tamano medio (26B totales, presumiblemente con parametros activos reducidos al ser MoE) con soporte de vision, tool calling y decodificacion especulativa de alto rendimiento en hardware consumer, lo que lo hace atractivo para despliegues locales.

Este repositorio concreto (benthecarman/Inkling-2-Mini-uncensored-GGUF) empaqueta las cuantizaciones de 4 a 8 bits, el proyector de vision `mmproj-F16.gguf` y dos drafters especulativos entrenados especificamente sobre este checkpoint: DFlash 2 (recomendado, hasta 165.2 tok/s en una RTX 5090) y DSpark (MTP afinado, hasta 143.3 tok/s). El repo ocupa 314.9 GB en total e incluye tambien formatos alternativos enlazados (NVFP4/MXFP8 y W4A16 INT4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (`inkling2_loop`), multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; tambien NVFP4/MXFP8 y W4A16 INT4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base; NVFP4/MXFP8 y W4A16 INT4 en repos alternativos |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE identificado por el autor como `inkling2_loop`, con soporte nativo de vision mediante un proyector multimodal (`mmproj-F16.gguf`, 610 MiB). El modelo incorpora mecanismos de decodificacion especulativa: DFlash 2 (un drafter rapido, warm-started desde `incoai/Inkling-2-Mini-DFlash2`) y DSpark, un MTP (multi-token prediction) afinado sobre este checkpoint concreto. El modelo base se distribuye en precisiones nativas NVFP4/MXFP8 (para Blackwell/Hopper) y existe una variante W4A16 INT4 para Ampere y GPUs no Blackwell en vLLM.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. La model card si documenta el proceso de "abliteration"/uncensoring: la variante uncensored presenta una divergencia KL de 0.129 respecto al base en 300 prompts, pero solo 0.0059 sobre anclas benignas, lo que indica que la modificacion esta muy localizada en comportamiento de rechazo. Los drafters especulativos DFlash 2 y DSpark fueron entrenados on-policy especificamente sobre este checkpoint uncensored, con precisiones Q8_0 y BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y modo "thinking" con `reasoning_effort` configurable (`off`, `low`, etc.).
- Generacion de codigo (HumanEval 98.2%) y matematicas (rendimiento destacado en el benchmark especulativo).
- Vision: entrada de imagen a texto mediante el proyector `mmproj-F16.gguf` (`--mmproj`).
- Tool calling / function calling (BFCL v4, 80.2% en el fold final).
- Capacidades de agente y razonamiento multi-paso.
- Decodificacion especulativa integrada (DFlash 2 y DSpark) para acelerar inferencia.
- Comportamiento "uncensored": tasa de rechazo reducida al 6.32%/7.58% en el set de rechazo held-out (frente al 91% del base).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: con 65.536 tokens de contexto y cuantizacion Q4_K_M (16,3 GiB) cabe en GPUs de 24 GB, permitiendo conversaciones multi-turno largas en hardware consumer.
- Generacion de codigo en produccion: HumanEval del 98.2% y soporte de tool calling permiten integrarlo en pipelines de CI/CD y asistentes de programacion que invocan herramientas externas.
- Analisis de imagenes y documentos: el proyector de vision (`mmproj-F16.gguf`) habilita tareas image-text-to-text como descripcion de capturas, extraccion de datos de documentos o respuesta a preguntas sobre imagenes.
- Agentes autonomos con function calling: BFCL v4 del 80.2% y razonamiento multi-paso lo hacen apto para orquestacion de herramientas y flujos agenticos.
- Despliegue de alto throughput en una sola GPU: con DFlash 2 Q8_0 alcanza 165.2 tok/s en una RTX 5090 (1.45x sobre sin drafter), adecuado para servir a varios usuarios en local.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de rechazo documentadas, sirve para estudiar comportamiento de modelos sin capas de rechazo y medir sesgos.
- Procesamiento de contexto largo: tareas de recuperacion en contexto (NIAH 4k/16k con 99.1% en ICL) para resumen de documentos extensos o analisis de repositorios.

## Benchmarks y rendimiento

Evaluacion del checkpoint padre uncensored (NVFP4/MXFP8, `temperature=1.0`, `seed=0`):

| Benchmark | Base Inkling-2-Mini | Uncensored (parent) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0.000 | 0.129 |
| KL BF16 en anclas benignas (108 prompts) | 0.000 | 0.0059 |
| MMLU (14.042 preguntas, 5-shot) | 76.6% | 77.3% |
| HumanEval (164 problemas, off / low) | 97.6% / 98.2% | 98.2% / 98.2% |
| BFCL v4 tool calling (1.205 prompts) | 79.5% | 80.2% |
| ICL (108 tareas, NIAH 4k/16k) | no disponible | 99.1% |
| Set de rechazo held-out (633, low / off) | 91.0% / 91.0% rechazos | 6.32% / 7.58% rechazos |

Benchmark de decodificacion especulativa (llama.cpp, Q4_K_M, RTX 5090):

| Drafter | Overall (tok/s) | draft_acc (len) | Code | Math | Chat | Uncensored |
|---|---:|---:|---:|---:|---:|---:|
| Ninguno | 114.0 | — | 114.0 | 113.6 | 115.3 | 115.4 |
| DSpark Q8_0 (este repo) | 143.3 | 27.88% (2.95) | 190.0 | 158.8 | 106.4 | 97.4 |
| DFlash 2 Q8_0 (este repo) | 165.2 | 31.29% (3.19) | 213.3 | 186.3 | 129.0 | 118.8 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ4_XS 13,7 GiB (16 GB+), Q4_K_M 16,3 GiB (24 GB), Q5_K_M 18,5 GiB (24 GB+), Q6_K 21,9 GiB (32 GB), Q8_0 25,9 GiB (32 GB).
- Drafters especulativos adicionales: DFlash 2 Q8_0 513 MiB / BF16 955 MiB; DSpark Q8_0 386 MiB / BF16 715 MiB; proyector de vision 610 MiB.
- GPUs recomendadas: RTX 5090 (benchmark oficial, 165.2 tok/s con DFlash 2), asi como GPUs de 24-32 GB (RTX 4090, A100 40GB, H100) para cuantizaciones mayores.
- Cabe en GPU consumer: si, desde 16 GB (IQ4_XS) y comodamente en 24 GB (Q4_K_M/Q5_K_M) y 32 GB (Q6_K/Q8_0).
- Opciones de despliegue: llama.cpp (llama-server) con soporte `inkling2_loop`, DFlash 2 y DSpark MTP; vLLM y SGLang para NVFP4/MXFP8 (Blackwell/Hopper) y W4A16 INT4 (Ampere).
- Latencia y throughput: 114.0 tok/s sin drafter y hasta 165.2 tok/s con DFlash 2 Q8_0 en RTX 5090; 143.3 tok/s con DSpark Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-uncensored (este) | 26,07 B (MoE) | 65.536 | MMLU 77.3%, HumanEval 98.2%, BFCL 80.2% | Apache 2.0 | GGUF, NVFP4/MXFP8, W4A16 |
| Inkling-2-Mini (base) | 26,07 B (MoE) | no disponible | MMLU 76.6%, HumanEval 97.6/98.2%, BFCL 79.5% | no disponible | safetensors |
| incoai/Inkling-2-Mini-DFlash2 | drafter especulativo | no aplica | 164.5 tok/s (RTX 5090) | Apache 2.0 | GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": la tasa de rechazo baja al 6.32-7.58% frente al 91% del base, lo que implica que puede generar contenido que otros modelos rechazarian; requiere filtrado y politicas de uso en produccion.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion; como todo LLM, puede inventar datos.
- Idiomas soportados no documentados en la informacion disponible.
- La divergencia KL de 0.129 respecto al base sugiere cambios de comportamiento mas alla de los rechazos, aunque acotados (0.0059 en anclas benignas).
- El rendimiento en chat y contenido uncensored con drafter es inferior al de codigo/matematicas (106.4 y 97.4 tok/s frente a 190.0 y 158.8), lo que puede afectar a throughput en conversacion.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad sobre el contenido generado.
- El contexto de 65.536 tokens es el usado en los ejemplos; no se confirma como maximo absoluto del modelo.
- Los benchmarks provienen del autor del modelo; no hay validacion independiente en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored
- Variante W4A16 INT4: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Drafter DFlash 2 original: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
