# Atlas3D/Qwen3.8-27B-atlas-11g-ingine

## Resumen

Atlas3D/Qwen3.8-27B-atlas-11g-ingine es una cuantizacion elástica del modelo Qwen/Qwen3.8-27B publicada por Atlas3D, orientada especificamente al motor de inferencia propietario `atlas-ingine`. El checkpoint combina dos formatos de cuantizacion —ATLAS3 (387 capas) y NVFP4 (15 capas)— para comprimir el modelo base a 12,2 GB de pesos en tres shards safetensors, lo que representa 17.529.593.344 parametros totales segun los metadatos del repositorio.

El modelo resuelve un problema muy concreto: ejecutar un transformer de gran tamano en GPUs con VRAM limitada (el autor reporta 12,00 GiB de pico en una Tesla V100-PCIE-32GB a contexto de 4K) sin recurrir a los formatos habituales de GGUF o FP8. La relevancia es acotada: no es un modelo nuevo, sino un artefacto de cuantizacion con dependencias estrictas del runtime `atlas-ingine`, y la propia model card admite que no hay benchmarks de tareas downstream, evaluaciones de contexto largo ni validacion en GPUs Ampere, Ada, Hopper o Blackwell.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face y en la model card del autor. Cualquier dato no presente en esas fuentes se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), cuantizacion mixta ATLAS3 + NVFP4 |
| Parametros totales | 17.529.593.344 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4K medido por el autor; `--max-ctx 8192` en el Quick Start, sin validar |
| Tipos de cuantizacion | ATLAS3 (387 capas) + NVFP4 (15 capas); 0 capas FP8 y 0 ATLAS2 segun `hf_quant_config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: 4.494.186.160 / 4.487.928.192 / 3.200.353.532 bytes) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La model card no documenta el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. Lo que si se detalla es la asignacion de capas cuantizadas: `hf_quant_config.json` define 387 capas ATLAS3 (los 64 bloques MLP y las capas de atencion 2 a 61) y 15 capas NVFP4 (`embed_tokens`, `lm_head` y las capas de atencion 0, 1, 62 y 63). El indice de safetensors no contiene tensores `visual` ni `mtp`.

La innovacion tecnica declarada es la "cuantizacion elastica" con un manifiesto (`atlas_elastic_manifest.json`) y verificacion por SHA-256 de los 17 archivos de release. El autor reconoce varias incompatibilidades de metadatos: `config.json` conserva campos heredados del checkpoint `nvidia/Qwen3.8-27B-NVFP4` (incluido `quant_method: "modelopt"`, 208 objetivos FP8 y 193 NVFP4, `language_model_only: false`, `vision_config` y `mtp_num_hidden_layers: 1`), lo que el propio autor marca como condicion de falsacion ya "falsified". Los loaders estandar de `transformers`, `vLLM` y `llama.cpp` no estan probados ni soportados.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y codigo: capacidades del modelo base, no verificadas de forma independiente en este checkpoint cuantizado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio en el repositorio).
- Capacidades especiales: el autor menciona referencias externas a `MiniMax-H3`, `YuE2-3B` y `Qwen3-TTS`, pero no establece que se hayan medido sobre los pesos cuantizados de `atlas-11g`.
- Vision y audio: los tensores `visual`/`vision` no existen en el indice de safetensors, por lo que el checkpoint es solo texto pese a los ficheros de preprocesado de vision presentes en el repositorio.

## Casos de uso

- Inferencia de texto en GPUs con VRAM ajustada: el checkpoint esta pensado para ejecutarse con `atlas-ingine` en GPUs de 12-16 GB (aunque el autor solo lo ha medido en una V100 de 32 GB), lo que permite desplegar un modelo de ~17,5 mil millones de parametros en hardware modesto.
- Experimentacion con cuantizacion elastica: util para investigadores que quieran estudiar la mezcla ATLAS3 + NVFP4 y comparar la paridad frente al checkpoint NVFP4 de NVIDIA.
- Generacion de texto conversacional en entornos controlados: el pipeline declarado es `text-generation`, adecuado para prototipos de chat siempre que se acepte la dependencia del runtime propietario.
- Validacion de integridad de artefactos: el repositorio incluye `SHA256SUMS` y un manifiesto verificable, util para pipelines que necesiten comprobar la autenticidad de los pesos antes de cargarlos.
- Reproduccion de mediciones del autor: el caso de uso mas solido es replicar las cifras de paridad (KLD media 0,1415, top-1 25/32) y throughput (8,71 tok/s prefill, 7,92 tok/s decode) en una V100 `sm_70`.
- Investigacion sobre degradacion por cuantizacion: permite medir la perdida de calidad frente a `Qwen/Qwen3.8-27B` en BF16/FP16, aunque el autor no publica esos resultados.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas downstream (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son mediciones de paridad y rendimiento del autor, no verificadas de forma independiente:

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| VRAM pico | 12,00 GiB | V100-PCIE-32GB (`sm_70`), contexto 4K |
| KLD media / p99 / max | 0,1415 / 0,8929 / 0,9670 | Frente a `Qwen3.8-27B-NVFP4` |
| Similitud coseno | 0,9553 | Frente a `Qwen3.8-27B-NVFP4` |
| Top-1 agreement | 25/32 (0,781) | 32 posiciones de un prompt de 139 tokens |
| Prefill | 8,71 tok/s | V100, 4K |
| Decode | 7,92 tok/s | V100, 4K |
| Carga del modelo | 4,67 s | V100 |
| HTTP smoke determinista | 7,7 tok/s | V100 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,00 GiB de pico segun el autor, medidos en una Tesla V100-PCIE-32GB a contexto de 4K. El autor no confirma que quepa en una GPU fisica de 12 GB (11,18 GiB decimales) ni de 16 GB.
- GPU recomendadas: unicamente validada en V100 (`sm_70`, ruta de computo FP16). Sin probar en Ampere (`sm_86`), Ada (`sm_89`), Hopper ni Blackwell (`sm_120a`).
- GPU de consumo: no confirmado. El autor no establece compatibilidad con RTX 4090, RTX 3090 u otras consumer.
- Despliegue: exclusivamente mediante el motor `atlas-ingine` (`ingine-serve` / `ingine-bench`). `vLLM`, `llama.cpp`, `Ollama` y `transformers` no estan probados ni soportados.
- Latencia y throughput: 8,71 tok/s prefill y 7,92 tok/s decode en V100 a 4K; 4,67 s de carga. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-11g-ingine | 17,53 B | 4K medido / 8K sin validar | ATLAS3 + NVFP4 | Apache 2.0 | Solo `atlas-ingine` |
| nvidia/Qwen3.8-27B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Referencia de paridad del autor |
| Qwen/Qwen3.8-27B | no disponible | no disponible | BF16/FP16 (base) | no disponible | Modelo base |
| Atlas3D/Qwen3.8-27B-Omni-Platos-Keys | no disponible | no disponible | no disponible | no disponible | Referencia externa del autor |

Los datos de los modelos comparables no estan publicados en la informacion disponible; la comparativa se limita a identificar las referencias que el propio autor cita.

## Limitaciones y advertencias

- La model card declara explicitamente `certifies_zero_unknowns: false` y no incluye artefactos de evaluacion en bruto (prompts, volcados de logits, scripts de benchmark ni logs HTTP).
- La paridad reportada se mide contra `nvidia/Qwen3.8-27B-NVFP4` (ya cuantizado), no contra el modelo base en BF16/FP16, y solo cubre 32 posiciones de un unico prompt de 139 tokens.
- No hay benchmarks downstream, perplejidad en held-out, evaluaciones de contexto largo, pruebas de estabilidad multi-turno ni evaluaciones de rechazo/seguridad.
- `config.json` conserva metadatos heredados incompatibles con el layout real (208 objetivos FP8, `vision_config`, `mtp_num_hidden_layers`), lo que el autor marca como condicion de falsacion ya falsificada.
- Los loaders estandar (`transformers`, `vLLM`, `llama.cpp`) no estan soportados; el modelo requiere el runtime `atlas-ingine`.
- El checkpoint es solo texto: no contiene tensores de vision ni MTP pese a los ficheros de preprocesado presentes.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no declarados; el campo de idiomas esta vacio en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor `atlas-ingine` y la falta de validacion en hardware comun limita su uso en produccion.
- Las cifras de VRAM, throughput y paridad son resumenes del autor, no verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint de referencia de paridad: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Referencia externa de claves Omni: https://huggingface.co/Atlas3D/Qwen3.8-27B-Omni-Platos-Keys
- Repositorio del motor: https://github.com/Atlas3DSS/atlas-ingine (referenciado en la model card como `Atlas3DSS/atlas-ingine@main`)
