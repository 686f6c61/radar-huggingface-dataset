# 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF Qwen4-35B-A3B, concretamente la cuantizacion UD-Q4_K_XL publicada por Unsloth. No es un modelo nuevo ni un reentrenamiento: es un artefacto de inferencia empaquetado por 1bit-MONSTER a partir de la tarjeta original de loom-fun, con el checkpoint re-apuntado a la revision `252c8a4e` de Unsloth, que incorpora una cabeza MTP (multi-token prediction) reentrenada para decodificacion especulativa.

El modelo subyacente es un transformer de tipo mixture-of-experts con 35 000 millones de parametros totales y 3000 millones activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen-texto a texto. El paquete esta pensado para ejecutarse sobre hardware AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo", mediante el runtime `loom-serve` y el ecosistema HRX/ROCm.

Su relevancia es fundamentalmente practica: demuestra que un MoE de 35B cuantizado a Q4_K_XL puede servirse en un SoC con memoria unificada y superar a llama.cpp en el mismo hardware. Segun la tarjeta, Loom alcanza 79,2 tok/s de decodificacion frente a 41,1 de llama.cpp en prompts cortos, y 2826 tok/s de prefill en documentos de 1k frente a 837. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE) con cabeza MTP para decodificacion especulativa; multimodal (vision) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) |
| Longitud de contexto | 1 048 576 tokens (admitidos en la puerta de contexto: 1 048 487) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, unsloth dynamic quant) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de un mayor footprint de memoria. Incorpora una cabeza MTP (multi-token prediction) que actua como drafter para decodificacion especulativa; la revision `252c8a4e` de Unsloth reentreno esa cabeza, elevando la tasa de aceptacion de tokens propuestos del 69 % al 78 % (1927 propuestas medidas).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El paquete Loom en si no entrena nada: contiene programas, kernels y ficheros de tokenizer byte a byte identicos a la tarjeta original de loom-fun, con diferencias limitadas a `model.json` y `model.json.lock` (re-apuntado del checkpoint), la documentacion de la tarjeta, un fichero de licencia y `REHOST.md`. La innovacion tecnica destacable es el runtime Loom sobre ROCm, que combina decodificacion especulativa con kernels optimizados para Strix Halo.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional, desactivable mediante `chat_template_kwargs.enable_thinking`.
- Capacidades multimodales: pipeline `image-text-to-text`, con preset `vision-mtp` que combina vision y decodificacion especulativa.
- Decodificacion especulativa mediante cabeza MTP, con 78 % de tokens draft aceptados en la medicion de la tarjeta.
- Servicio compatible con la API OpenAI de chat completions (`/v1/chat/completions`).
- Soporte de contexto largo: admite practicamente la totalidad de una ventana de 1 048 576 tokens.
- Capacidades de agente: la puerta de evaluacion incluye filas `agent` y `agent_think_off`, lo que indica validacion de flujos multi-paso.
- Soporte multilingue: no disponible.

## Casos de uso

- Servicio local de chat multimodal en estaciones de trabajo AMD Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"` y se sirve con `loom-serve --preset=vision-mtp`, ofreciendo una API compatible con OpenAI sin depender de la nube.
- Procesamiento de documentos largos: con admision de contexto de hasta 1 048 487 tokens y un prefill de 2826 tok/s en documentos de 1k, resulta adecuado para resumir o consultar expedientes extensos en una sola pasada.
- Analisis de imagenes combinado con texto: el preset `vision-mtp` permite describir capturas, extraer datos de diagramas o responder preguntas sobre imagenes dentro de un mismo flujo conversacional.
- Asistente de codigo en local: un MoE de 3B activos mantiene latencia baja por token, lo que lo hace viable para autocompletado y generacion de codigo en un equipo de sobremesa con GPU integrada.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp en el mismo GGUF y el mismo hardware, con metricas de decode, prefill y aceptacion especulativa.
- Prototipado de agentes con contexto largo: las puertas `agent` y `agent_think_off` validan conversaciones multi-turno y razonamiento multi-paso, util para construir pipelines de agentes que necesitan retener historial extenso.
- Despliegue en produccion interna con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

Mediciones de la puerta del 2026-12-08 sobre el checkpoint `252c8a4e`, en un Ryzen AI Max+ 395, dos rondas intercaladas por brazo:

| Metrica | llama.cpp b1399 | Loom | Margen |
|---|---:|---:|---:|
| Decode tok/s, prompt corto | 41,1 | 79,2 | +93 % |
| Decode tok/s, contexto 2k | 38,6 | 83,0 | +115 % |
| Prefill tok/s, documento 1k | 837,2 | 2826,1 | +238 % |
| Prefill tok/s, documento 2k | 856,4 | 3147,1 | +267 % |
| Tokens draft aceptados | no disponible | 78 % (1927 propuestas) | no disponible |

Sesion anterior del 2026-12-04, sobre el checkpoint previo y la cabeza MTP anterior (no aplicable a los bytes actuales):

| Metrica | llama.cpp | Loom | Roofline | Loom % del roofline |
|---|---:|---:|---:|---:|
| Decode tok/s, prompt corto | 51,4 | 103,1 | 149,8 | 69 % |
| Decode tok/s, contexto 32k | 42,4 | no disponible | 137,8 | no disponible |
| Prefill tok/s, documento 1k | 1010,4 | no disponible | 8458,5 | no disponible |
| Prefill tok/s, documento 2k | 1100,8 | 3326,6 | 8329,1 | 40 % |
| Prefill tok/s, documento 8k | 1125,8 | 3293,5 | 8103,8 | 41 % |
| Prefill tok/s, documento 32k | 960,2 | 3306,0 | 8060,5 | 41 % |
| 4 streams agregados (drafting off) | 101,3 | no disponible | 190,9 | no disponible |
| 4 streams agregados (drafting on) | no disponible | 193,8 | no disponible | no disponible |
| Tokens draft aceptados | no disponible | 69 % | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La puerta de comparacion contra llama.cpp con 24 prompts greedy reporta 6/24 coincidencias exactas, mediana de 40 tokens coincidentes y una divergencia maxima de 0,62.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada; el paquete esta empaquetado y medido para ese SoC.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): explicitamente no soportada ni medida; las variantes de kernel RDNA4 estan en progreso y sin validar (segun el propietario, 3 de diciembre de 2026).
- VRAM estimada: no disponible de forma desagregada; al tratarse de un GGUF Q4_K_XL de un MoE de 35B, el footprint ronda los 20 GB, lo que encaja en la memoria unificada de Strix Halo, pero la tarjeta no publica la cifra.
- Cabe en GPU de consumo: no disponible como dato confirmado; el hardware objetivo es un SoC con memoria unificada, no una GPU discreta de consumo.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el preset recomendado es `vision-mtp` y el dispositivo se especifica como `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de completaciones.
- Latencia y throughput: 79,2 tok/s de decode en prompt corto y 83,0 tok/s a 2k de contexto; prefill de 2826 a 3147 tok/s en documentos de 1k a 2k. En la sesion anterior, 4 streams agregados alcanzaron 193,8 tok/s con drafting activado.
- Nota de medicion: el equipo es compartido y las dos rondas dieron 89,4 y 68,9 tok/s, por lo que la tarjeta recomienda leer la ratio frente a llama.cpp y no el valor absoluto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete Loom) | 35B | 3B | 1 048 576 | GGUF Q4_K_XL + Loom | Apache 2.0 | Optimizado para Strix Halo; 79,2 tok/s decode |
| Qwen4-35B-A3B via llama.cpp b1399 | 35B | 3B | 1 048 576 | GGUF Q4_K_XL | Apache 2.0 | Mismo checkpoint; 41,1 tok/s decode, 837 tok/s prefill 1k |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | GGUF | Apache 2.0 | Checkpoint de origen, sin empaquetado Loom |

La comparativa relevante es entre runtimes sobre el mismo checkpoint, ya que la tarjeta no ofrece datos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete solo esta validado en AMD Ryzen AI Max+ 395 "Strix Halo"; no hay soporte ni medicion en Radeon AI PRO R9700 ni en otras GPU.
- Las cifras de rendimiento absolutas son poco fiables: el equipo de prueba es compartido y las dos rondas variaron entre 89,4 y 68,9 tok/s. Debe atenderse a la ratio frente a llama.cpp.
- La comparacion de tokens greedy contra llama.cpp solo coincide exactamente en 6 de 24 prompts, con divergencia maxima de 0,62; no es una replicacion bit a bit.
- Los porcentajes de roofline no se trasladan entre cabezas MTP: la tasa de aceptacion cambio del 69 % al 78 % y mueve el techo de decode.
- No hay informacion sobre sesgos, idiomas soportados ni calidad en tareas academicas; no se han publicado benchmarks tipo MMLU o HumanEval.
- Riesgo de alucinacion: inherente a los modelos generativos; la tarjeta no documenta evaluaciones de fidelidad.
- El repositorio tiene 0,0 GB de tamano declarado y 251 descargas, lo que sugiere que los pesos se referencian desde el checkpoint de Unsloth y no se alojan completos aqui; conviene verificar la integridad al desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint de Unsloth deben verificarse por separado.
- El flag `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; en entornos con CPU limitada puede degradar el rendimiento global.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tarjeta Loom original: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Issue de re-gate: https://github.com/1bit-MONSTER/engine/issues/4018
