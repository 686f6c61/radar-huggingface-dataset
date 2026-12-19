# manitcor/Qwen4-35B-A3B-OBLITERATED-MTP-experimental

## Resumen

`manitcor/Qwen4-35B-A3B-OBLITERATED-MTP-experimental` es un paquete experimental de prueba publicado por el usuario manitcor que combina dos componentes GGUF cargados conjuntamente en `llama.cpp`: por un lado, los shards Q4_K_M del derivado OBLITERATED de Qwen4-35B-A3B (repositorio `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF`) y, por otro, la cabeza de Multi-Token Prediction (MTP) en BF16 sin modificar del modelo base (`ggml-org/Qwen4-35B-A3B-GGUF`). El proposito es habilitar decodificacion especulativa sobre el derivado cuantizado en hardware externo.

El modelo base es Qwen/Qwen4-35B-A3B, un modelo MoE de aproximadamente 55.518.065.792 parametros totales segun los metadatos del Hub, con licencia Apache-2.0. Este paquete concreto no incluye pesos SafeTensors ni el proyector de vision (`mmproj`), por lo que su uso queda restringido a inferencia de texto en `llama.cpp` con decodificacion especulativa opcional.

Es relevante para desarrolladores que quieran evaluar el impacto real de MTP sobre un modelo derivado cuantizado en GPU de consumo, ya que el autor publica mediciones de aceptacion de borradores y paridad greedy, y advierte explicitamente de que no es una release certificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nombre del modelo base Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | ~3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (target, split en 3 shards) y BF16 (cabeza MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards Q4_K_M + sidecar MTP BF16); sin SafeTensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento. Se trata de un paquete de artefactos derivados, no de un modelo entrenado desde cero: el target Q4_K_M proviene del repositorio `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF` (revision `3a17b19e4d9a68de131b33bb14e1fda44ec41a34`), y la cabeza MTP es la stock BF16 de `ggml-org/Qwen4-35B-A3B-GGUF` (revision `06c1bf24df22f0045948928730f4ac8169a81f30`), convertida desde `Qwen/Qwen4-35B-A3B@849378c8db0d4537b7c6731738147378729d8920`. No se mencionan datos de entrenamiento, tokens, RLHF ni DPO.

La innovacion tecnica del paquete es la combinacion de un target cuantizado Q4_K_M con una cabeza MTP en BF16 para decodificacion especulativa en `llama.cpp`. El autor documenta que la aceptacion de borradores fue de 91/147 tokens (61,9%) en tres prompts de prueba, con un throughput observado de 24,8–31,7 tok/s con MTP frente a 12,7–17,6 tok/s sin MTP en una RTX 4090 con offload parcial (`-ngl 20` target, `--spec-draft-ngl 999` draft, `--fit off`, `-c 4096`). La paridad greedy exacta no se garantiza: 0/3 coincidencias exactas en el derivado y 1/3 en el control stock, atribuido a no asociatividad de punto flotante en matmuls CUDA/Q4_K_M al comparar verificacion por lotes frente a token unico.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en los metadatos del Hub).
- Decodificacion especulativa mediante cabeza MTP stock en BF16.
- Inferencia de texto en `llama.cpp` con offload parcial o total a GPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de vision: no disponibles en este paquete (no incluye `mmproj`).
- Tool calling, agentes, razonamiento multi-paso, matematicas y multilingue: no documentadas en la model card.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Evaluacion de decodificacion especulativa en GPU de consumo: cargar los tres shards Q4_K_M y el sidecar MTP en `llama.cpp` con `-ngl 20` y `--spec-draft-ngl 999` para medir aceptacion de borradores y throughput en una RTX 4090, tal como documenta el autor.
- Pruebas A/B de MTP on/off: usar los tres prompts de `FRIEND-TEST.md` con `temperature=0`, `seed=1` y `n_predict=48` para comparar coherencia y deriva greedy entre el derivado y el control stock.
- Reproducibilidad de builds de `llama.cpp`: fijar el commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06` y verificar SHA-256 de cada shard antes de ejecutar pruebas comparativas.
- Integracion en pipelines de evaluacion de cuantizaciones: comparar el derivado Q4_K_M frente al original `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF` para detectar si la cuantizacion o el empaquetado introducen regresiones de coherencia.
- Uso conversacional de texto sin decodificacion especulativa: cargar solo el shard 1 del split target (o el repositorio original) en entornos donde no se necesite MTP.
- Validacion de deriva numerica: ejecutar el mismo prompt con MTP off y distintos niveles de offload CUDA para caracterizar diferencias de token-ID atribuibles a no asociatividad de matmuls.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones locales de prueba:

| Metrica | Valor observado |
|---|---|
| Aceptacion de borradores MTP (derivado + stock BF16) | 91/147 tokens (61,9%) en 3 prompts |
| Throughput con MTP | 24,8–31,7 tok/s |
| Throughput sin MTP | 12,7–17,6 tok/s |
| Paridad greedy exacta (derivado, MTP off vs on) | 0/3 |
| Paridad greedy exacta (control stock, MTP off vs on) | 1/3 |
| Hardware de prueba | RTX 4090 24 GiB, `-ngl 20`, `-c 4096` |

Estas cifras son observaciones de una sola maquina, no un benchmark formal.

## Requisitos de hardware

- VRAM estimada: el target Q4_K_M ocupa 30,64 GiB (32.897.838.880 bytes) y el sidecar MTP BF16 3,51 GiB (3.763.560.128 bytes); el total del repo es 36,7 GB.
- GPU recomendadas: el autor valida en RTX 4090 24 GiB con offload parcial (`-ngl 20` para target y `--spec-draft-ngl 999` para draft). Para carga completa del target en VRAM se necesitarian GPUs con >=32 GiB (A100 40/80 GiB, H100, RTX 6000 Ada, etc.), no confirmado en la model card.
- Cabe en consumer GPU: si, en RTX 4090 24 GiB con offload parcial, segun la prueba del autor.
- Opciones de despliegue: `llama.cpp` en el commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 24,8–31,7 tok/s con MTP y 12,7–17,6 tok/s sin MTP en RTX 4090 con `-ngl 20`, `-c 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manitcor/Qwen4-35B-A3B-OBLITERATED-MTP-experimental` | 55.518.065.792 totales | no disponible | 24,8–31,7 tok/s con MTP en RTX 4090 (observacion local) | Apache-2.0 | GGUF en Hub, 0 descargas |
| `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF` | 55.518.065.792 totales (base) | no disponible | no disponible | Apache-2.0 | GGUF en Hub, sin MTP |
| `ggml-org/Qwen4-35B-A3B-GGUF` | 55.518.065.792 totales (base) | no disponible | no disponible | Apache-2.0 | GGUF en Hub, incluye MTP BF16 stock |
| `Qwen/Qwen4-35B-A3B` | 55.518.065.792 totales | no disponible | no disponible | Apache-2.0 | Pesos base en Hub |

## Limitaciones y advertencias

- Paquete experimental, no certificado: el propio autor lo etiqueta como "experimental testing bundle — not a certified release".
- Sin paridad greedy garantizada: 0/3 coincidencias exactas en el derivado y 1/3 en el control stock al comparar MTP off frente a MTP on.
- No incluye SafeTensors, `mmproj` ni cabezas MTP cuantizadas (Q8_0/Q4_0), por lo que no sirve para vision ni para despliegues fuera de GGUF.
- La cabeza MTP es la stock del modelo base, no una cabeza reentrenada para el derivado; la aceptacion de borradores puede no ser optima para el modelo cuantizado.
- El derivado OBLITERATED no documenta en esta ficha que modificaciones introduce respecto al base, ni sesgos conocidos, ni riesgo de alucinacion especifico.
- Idiomas soportados no disponibles; no se confirma cobertura multilingue.
- Requiere fijar un commit concreto de `llama.cpp` (`c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`); versiones distintas pueden alterar los resultados.
- Licencia Apache-2.0 permite uso comercial, pero la provenance depende de tres repositorios upstream que deben verificarse por SHA-256.
- 0 descargas y 0 likes en el Hub: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manitcor/Qwen4-35B-A3B-OBLITERATED-MTP-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado Q4_K_M upstream: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF/tree/3a17b19e4d9a68de131b33bb14e1fda44ec41a34
- Sidecar MTP BF16 upstream: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/blob/06c1bf24df22f0045948928730f4ac8169a81f30/mtp-Qwen4-35B-A3B-BF16.gguf
- Guia de reproduccion: `FRIEND-TEST.md` en el repositorio (SHA-256 `56fcbcb412fc02e363c3c98740259a72a0bdaf164a9210848a30d6ec8b2c80dc`)
- `llama.cpp` commit de referencia: `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06` (no se proporciona URL en la informacion disponible)
