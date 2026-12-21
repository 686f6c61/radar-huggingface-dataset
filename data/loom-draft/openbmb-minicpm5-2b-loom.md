# loom-draft/openbmb-MiniCPM5-2B-loom

## Resumen

`loom-draft/openbmb-MiniCPM5-2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `openbmb/MiniCPM5-2B-GGUF`, concretamente la variante `MiniCPM5-2B-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad generado con la herramienta `loom-port` (commit `85a695125d`) que permite ejecutar el modelo base sobre el runtime Loom de AMD (ROCm/hrx-system, commit `cffb8e5e85`) en hardware Strix Halo.

El modelo subyacente es MiniCPM5-2B de OpenBMB, un transformer de 2.000 millones de parametros en cuantizacion Q4_K_M, empaquetado para servir una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. Su relevancia es de infraestructura mas que de modelado: demuestra la ejecucion de un GGUF popular en el stack Loom sobre GPUs integradas AMD Strix Halo, con mediciones comparativas frente a llama.cpp ROCm.

El repositorio es un borrador (etiqueta "draft runtime"): el runtime publicado hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas sin recompilar `loom-serve` desde el mismo commit de loom-port. El repo ocupa 0,0 GB, tiene 48 descargas y 0 likes, y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B de OpenBMB; detalles internos no disponibles) |
| Parametros totales | 2.000 millones (segun el nombre del modelo base; no verificado en la informacion) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF), empaquetado como preset Loom |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: hereda el checkpoint `MiniCPM5-2B-Q4_K_M.gguf` de `openbmb/MiniCPM5-2B-GGUF` sin modificar. La capa anadida es el port a Loom, generado automaticamente por `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system, que produce kernels y programas `.loom` para el runtime de AMD. La arquitectura interna del transformer (atencion, capas, datos de entrenamiento, tokens vistos, uso de RLHF/DPO) no se detalla en la informacion proporcionada.

La innovacion tecnica relevante es el propio runtime: Loom sirve el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`), espera activa de completions en GPU (`completion_spin_ns=4294967295`) y una API compatible con OpenAI. La model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica (`n/a`).

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion, con soporte de documentos largos (se han medido prefills de hasta 32k tokens).
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card (no confirmado).
- Razonamiento / modo thinking: estado "not determined" (no confirmado).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined" (no confirmado).
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).

## Casos de uso

- Inferencia local en GPUs integradas AMD Strix Halo: el paquete permite servir MiniCPM5-2B en equipos con Strix Halo a traves de `loom-serve` o Lemonade, sin depender de GPUs discretas, con un throughput de decodificacion de 80,9-98,4 tok/s en contextos cortos y medios.
- Asistente conversacional de contexto largo: con 40.960 tokens de ventana se pueden procesar documentos extensos (hasta 32k tokens medidos en prefill) en una unica peticion, adecuado para resumen y Q&A sobre textos largos.
- Evaluacion y benchmarking de runtimes alternativos: el paquete incluye metodologia y datos comparativos frente a llama.cpp ROCm (`llamacpp-rocm/b1412`), util para equipos que comparan motores de inferencia en el mismo hardware.
- Prototipado de aplicaciones con API compatible con OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en clientes existentes sin cambios de codigo, con una sola peticion concurrente.
- Pruebas de portabilidad de GGUF a Loom: desarrolladores que quieran validar el flujo `loom-port` -> `loom-fetch` -> `loom-serve` sobre un checkpoint conocido de 2B.
- Generacion de texto en entornos con limite de 85 W: las mediciones se hicieron a ese limite de potencia en runners AMD DevLab Dispatch, relevante para despliegues de bajo consumo.
- Validacion de correctitud del runtime: la model card define gates (`kernel_tests`, `golden`, `compare`, `kl`) para verificar que Loom reproduce la salida de llama.cpp; util como caso de prueba de regresion.

## Benchmarks y rendimiento

Mediciones del propio autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom (espera activa, preset del paquete) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores: mediana de 6 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 80,9 | -29 % | no calculado |
| Decode, contexto 2k | 98,4 | -9 % | no calculado |
| Decode, contexto 32k | 41,7 | -35 % | no calculado |
| Prefill, documento 1k | 1508,9 | -58 % | no calculado |
| Prefill, documento 2k | 948,4 | -72 % | no calculado |
| Prefill, documento 8k | 282,4 | -90 % | no calculado |
| Prefill, documento 16k | 139,3 | -94 % | no calculado |
| Prefill, documento 32k | 64,1 | -96 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Notas de metodologia: margen = (Loom / max(ROCm, Vulkan) - 1) x 100 %; un margen dentro de +-3 % se considera empate; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se cronometro en cliente y llama.cpp en su servidor; sin barrido de tuning en ninguno de los dos motores; medicion del 2026-12-20 en runner X2-LA03-S02-D04, Linux, hrx-loom `loom-serve` de loom-port `85a695125d`. Los datos brutos y los techos de roofline estan en `info.json` del repo.

Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la informacion disponible. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (GPU integrada), con runtime ROCm/hrx-system. Las mediciones se realizaron en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 2B, lo que en la practica ronda los 1,5-2 GB de pesos, pero la informacion proporcionada no da una cifra de VRAM.
- GPU recomendadas: Strix Halo (unico hardware medido). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en GPUs integradas AMD Strix Halo; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`) y Lemonade (`lemonade pull loom-draft/openbmb-MiniCPM5-2B-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 80,9 tok/s en decode con prompt corto, 98,4 tok/s con contexto de 2k, 41,7 tok/s con contexto de 32k; prefill de 1508,9 tok/s en 1k y 64,1 tok/s en 32k (Strix Halo, 85 W).
- Nota de runtime: los programas son de un runtime en borrador; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin recompilar `loom-serve` desde loom-port `85a695125d`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/openbmb-MiniCPM5-2B-loom | 2B (Q4_K_M) | 40.960 tokens | 80,9-98,4 tok/s decode en Strix Halo (Loom) | MIT | Paquete Loom en Hugging Face, runtime en borrador |
| openbmb/MiniCPM5-2B-GGUF (modelo base) | 2B (Q4_K_M) | no disponible en la informacion | Inferencia via llama.cpp ROCm (referencia usada en el benchmark) | MIT (segun el paquete derivado) | GGUF en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` ejecutando el mismo GGUF | 2B (Q4_K_M) | 65.536 tokens configurados (`-c 65536`) | Mejor que Loom en todas las filas medidas (-9 % a -96 % de margen) | MIT (del modelo) | Runtime generico, ampliamente disponible |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde loom-port `85a695125d`.
- Solo 1 peticion concurrente y maximo de 4.096 tokens de salida por peticion.
- Rendimiento inferior a llama.cpp ROCm en todas las metricas medidas: margen de -9 % en decode a 2k hasta -96 % en prefill de 32k.
- Gates de correctitud sin evidencia (`kernel_tests`, `golden`, `compare`, `kl`): no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Tool calling, razonamiento y sampling figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles.
- Sin decodificacion especulativa (no hay MTP head en el GGUF ni drafter publicado).
- Licencia MIT declarada en el paquete, pero el modelo base y sus terminos deben verificarse en `openbmb/MiniCPM5-2B-GGUF`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Hardware medido limitado a Strix Halo; el comportamiento en otras GPUs AMD o NVIDIA no esta documentado.
- Repositorio con 48 descargas y 0 likes: ecosistema de usuarios muy reducido y poca validacion externa.

## Enlaces

- Paquete Loom: https://huggingface.co/loom-draft/openbmb-MiniCPM5-2B-loom
- Modelo base GGUF: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50620068267
