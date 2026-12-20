# loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf` de `ggml-org`. El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de codigo y tareas agenticas. El paquete ha sido producido con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el proceso, y esta pensado para ejecutarse sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom`.

Su relevancia radica en que demuestra una via alternativa de inferencia para hardware AMD de consumo y semi-profesional (Strix Halo, 85 W) compitiendo directamente con llama.cpp ROCm: en decodificacion de contexto corto alcanza 74,5 tok/s frente a un +14 % sobre el mejor backend de llama.cpp, aunque pierde rendimiento en contextos largos (25,8 tok/s a 32k, un -24 %). Es un artefacto claramente experimental: la propia model card lo etiqueta como "draft runtime" y no incluye evidencia de los tests de correccion (`kernel_tests`, `golden`, `compare`, `kl`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (aproximadamente, segun la denominacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); el GGUF base soporta hasta 65.536 segun los argumentos de llama.cpp documentados |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer con arquitectura Mixture-of-Experts de 30B parametros totales y ~3B activos, disenado por el equipo Qwen para generacion de codigo y flujos agenticos. La informacion disponible en este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` compila el GGUF sin modificar a un conjunto de programas `.loom` ejecutables por `hrx-loom` sobre ROCm. El preset usa un pool de memoria fijo (`--pool_backing=fixed`), espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y expone una API compatible con OpenAI (`/v1/chat/completions`). No se utiliza decodificacion especulativa (el drafter `dflash` no esta activado en este paquete).

## Capacidades

- Generacion de codigo y asistencia de programacion (proposito principal del modelo base Qwen3-Coder).
- Razonamiento multi-paso y uso en flujos agenticos, segun el diseno del modelo base.
- Servidor HTTP con API estilo OpenAI (`/v1/chat/completions`), verificado en la model card.
- Contexto de 40.960 tokens por peticion en el preset Loom.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Modo thinking / razonamiento explicito: no aplicable en este empaquetado.
- Entrada de imagen o audio: no aplicable.
- Muestreo (sampling): no determinado.

## Casos de uso

- Asistente de codigo en local sobre AMD Strix Halo: el preset ofrece 74,5 tok/s en decodificacion de contexto corto, suficiente para autocompletado y chat interactivo sin depender de la nube.
- Procesamiento de documentos largos de hasta 40k tokens: el prefill alcanza 1.693,8 tok/s con documentos de 2k y 666,5 tok/s con 32k, adecuado para resumir o analizar ficheros extensos en una sola peticion.
- Integracion en pipelines existentes via API OpenAI-compatible: cualquier cliente que hable `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm b1412, util para decidir que motor desplegar en runners Strix Halo.
- Entornos de desarrollo con restricciones de conectividad: al ejecutarse integramente en local con licencia MIT, es apto para trabajar con codigo propietario sin enviar datos fuera.
- Prototipado de agentes de codigo de un solo hilo: la limitacion a 1 peticion concurrente lo hace adecuado para demos y pruebas de concepto, no para servir a varios usuarios a la vez.
- Banco de pruebas para validar el runtime `hrx-loom` en su version draft antes de adoptarlo en produccion.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 74,5 | +14 % |
| Decodificacion tok/s, contexto 2k | 66,6 | +9 % |
| Decodificacion tok/s, contexto 32k | 25,8 | -24 % |
| Prefill tok/s, documento 1k | 1.680,2 | -7 % |
| Prefill tok/s, documento 2k | 1.693,8 | +0 % |
| Prefill tok/s, documento 8k | 1.523,2 | +2 % |
| Prefill tok/s, documento 16k | 1.050,5 | -9 % |
| Prefill tok/s, documento 32k | 666,5 | -19 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 30B ocupa del orden de 18-19 GB en pesos, mas la cache KV para hasta 40.960 tokens, por lo que se recomienda un dispositivo con 32 GB o mas de memoria unificada o dedicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners DevLab Dispatch a 85 W.
- No hay soporte documentado para GPUs NVIDIA ni para GPUs de consumo tipo RTX 4090 en este paquete concreto.
- Despliegue: `hrx-loom` 0.3.0 (`loom-fetch` + `loom-serve`) o Lemonade (`lemonade pull`). La model card advierte que la version publicada de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: ver tabla de benchmarks (74,5 tok/s en decodificacion corta, 1.693,8 tok/s de prefill a 2k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (GGUF original de ggml-org) | 30B totales / ~3B activos | hasta 65.536 tokens | MIT | GGUF en Hugging Face, ejecutable con llama.cpp |
| Este paquete Loom (Q4_K_M) | 30B totales / ~3B activos | 40.960 tokens por peticion | MIT | `.loom` + `model.json`, solo runtime `hrx-loom` draft |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 30B totales / ~3B activos | 65.536 tokens (`-c 65536`) | MIT | Binario estable, multiplataforma |

La diferencia entre las tres opciones es de empaquetado y runtime, no de modelo: Loom gana en decodificacion de contexto corto (+14 %) y pierde en contexto largo (-24 % a 32k) y en prefill de documentos muy largos (-19 % a 32k). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: la model card indica explicitamente que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto.
- Ausencia de evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion multiusuario.
- Rendimiento degradado en contextos largos: -24 % en decodificacion a 32k y -19 % en prefill a 32k frente a llama.cpp.
- Tool calling y muestreo sin determinar; no se debe asumir su funcionamiento en integraciones que dependan de function calling.
- Solo validado en AMD Strix Halo; no hay datos de comportamiento en otras GPUs.
- Riesgo de alucinacion y sesgos del modelo base: no evaluados en este repositorio; la licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero el modelo base no incluye documentacion de sesgos en esta ficha.
- Repositorio de 0,0 GB en el momento de la consulta: el contenido real de los programas `.loom` no aparece reflejado en el tamano reportado, lo que conviene verificar antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50558925423
