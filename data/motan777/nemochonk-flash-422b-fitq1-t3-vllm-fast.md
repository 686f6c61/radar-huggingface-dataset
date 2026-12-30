# motan777/NemoChonk-Flash-422B-FITQ1-t3-vllm-fast

## Resumen

NemoChonk Flash 422B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, según la nomenclatura del checkpoint de origen. El repositorio analizado, `motan777/NemoChonk-Flash-422B-FITQ1-t3-vllm-fast`, no contiene pesos: es una receta de optimizacion y despliegue para vLLM sobre el checkpoint cuantizado FITQ 1.0 `t3` (3,0 bits por peso) publicado por Modcall, con parche de fuente, extensión CUDA nativa, scripts de arranque y registros de benchmarks.

Su relevancia radica en que documenta cómo ejecutar un modelo de 422B en dos GPU de consumo profesional con arquitectura `sm_80` (2 x NVIDIA CMP 170HX de 80 GiB sin P2P utilizable), aplicando decodificacion especulativa con MTP `k=2`, prompt lookup, all-reduce por memoria de host compartida y rutas de GEMV MXFP8. Con esa configuracion se alcanzan 134,48 tok/s de media en decodificacion y unos 2.650 tok/s de prefill con contexto de 262.144 tokens, lo que lo convierte en una referencia practica para servir modelos de centenares de miles de millones de parametros en hardware por debajo del estándar de datacenter.

La ficha describe tanto el modelo de origen (arquitectura, cuantizacion, licencia) como la receta de runtime, dado que el repositorio compartido es unicamente esa receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, MTP para decodificacion especulativa y capa de cuantizacion FITQ 1.0 (`ml5_fitq_v1`); implementacion sobre fork de vLLM |
| Parametros totales | 422.000 millones (segun nomenclatura del checkpoint `NemoChonk-Flash-422B`) |
| Parametros activos | 24.000 millones por token (segun sufijo `A24B` del checkpoint) |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144`) en la configuracion medida |
| Tipos de cuantizacion | FITQ 1.0 `t3` (3,0 bpw); KV cache en `fp8_ds_mla`; cabezal de draft LM en NVFP4; pesos base BF16 safetensors |
| Idiomas soportados | No disponible (la receta solo fija `--language-model-only`, modo texto) |
| Licencia | `other` (`see-readme-license-and-notices`); requiere leer el aviso del repositorio |
| Formato de pesos | Checkpoint en `ml5_fitq_v1`: `fitq_t3/manifest.json`, `layer_*.bin` y safetensors BF16; el repositorio de receta no incluye pesos |

## Arquitectura y entrenamiento

El modelo de origen es un transformer Mixture-of-Experts de 422B totales y 24B activos, con atencion de tipo MLA (Multi-head Latent Attention), decodificacion especulativa basada en Multi-Token Prediction (MTP) y un indice disperso por fila (`per_row` sparse-indexer top-k). La cuantizacion FITQ 1.0 `t3` opera a 3,0 bpw sobre los expertos enrutados y emplea una variante ReLU^2 con ancho variable en el MoE, que el parche `patch_fitq_csrc_relu2.py` adapta para compilar la extension `_fitq_C.so` en arquitectura SM 8.0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se aplico RLHF o DPO. El checkpoint consumido es una variante "abliterated" publicada por Modcall, lo que indica que se ha sometido a un proceso de eliminacion de direcciones de rechazo; el autor de la receta no documenta el procedimiento. Las innovaciones destacadas de la receta son de inferencia: all-reduce BF16 por memoria de host compartida para tarjetas sin P2P, rutas GEMV MXFP8 y ajuste de lotes pequenos, solapamiento de MoE enrutado en un flujo auxiliar, solapamiento de prefill DBO y all-reduce, head gather en host, MTP `k=2` con reduccion argmax local y prompt lookup para peticiones que repiten su propio texto.

## Capacidades

- Generacion de texto en modo solo lenguaje (`--language-model-only`); no se documentan capacidades multimodales activas en el proceso medido.
- Contexto de hasta 262.144 tokens, con KV en `fp8_ds_mla` y 16 GiB de offload nativo a CPU.
- Decodificacion especulativa con MTP `k=2` y prompt lookup, lo que eleva los tokens por paso a entre 1,72 y 2,34 segun el tipo de prompt.
- Buen comportamiento relativo en prompts estructurados: 162,16 tok/s en JSON frente a 119,79 tok/s en japones.
- Manejo de codigo: 133,22 tok/s con 1,94 tokens por paso en el benchmark de codigo.
- Escritura de codigo: soportada implicitamente por el perfil de rendimiento en prompts de codigo; no se documentan benchmarks de HumanEval ni similares.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la receta.
- Capacidades multilingues: la receta no fija idioma; el benchmark incluye prompt en japones con rendimiento inferior al ingles.

## Casos de uso

- Servicio de inferencia de alta capacidad en hardware restringido: con dos CMP 170HX de 80 GiB y tensor parallel 2 se sirve un modelo de 422B a 3,0 bpw, adecuado para laboratorios o entornos de investigacion que no tienen acceso a H100 o A100.
- Procesamiento de documentos largos y analisis de contexto extendido: los 262.144 tokens de ventana permiten pasar articulos, informes o historiales completos, con 2.647 a 2.655 tok/s de prefill medidos para entradas de 6.400 a 22.800 tokens.
- Generacion de JSON y salidas estructuradas: el benchmark registra 162,16 tok/s y 2,34 tokens por paso en prompts JSON, el mejor resultado de la bateria, lo que lo hace apto para extraccion de datos, anotacion y pipelines de normalizacion.
- Asistencia a programacion y generacion de codigo en entornos autocontenidos: 133,22 tok/s y 1,94 tokens por paso en prompts de codigo; utilizable en herramientas locales o internas sin salida a APIs externas.
- Despliegue reproducible mediante systemd: la receta incluye `nemochonk-flash.service` y `systemd-tune.conf`, lo que permite estandarizar un servicio permanente en un host concreto con sobreescrituras de contexto y KV.
- Evaluacion comparativa de cuantizaciones: el arnes `bench.py` con `bench.jsonl` y el directorio `quality/` con el harness de GSM8K permiten medir throughput y calidad de variantes FITQ sin desarrollo adicional.
- Experimentacion con decodificacion especulativa: la combinacion de MTP `k=2`, cabezal de draft cuantizado en NVFP4 y prompt lookup sirve como banco de pruebas para medir ganancias de aceleracion en hardware `sm_80`.

## Benchmarks y rendimiento

Benchmark del autor, etiqueta `current-20261227`, sobre 2 x NVIDIA CMP 170HX 80 GiB, TP=2, contexto 262.144, `--max-num-seqs 8`, `--max-num-batched-tokens 2048`. Cada valor de decodificacion es la mediana de tres semillas.

| Prompt | Decode tok/s | Decode steps/s | Tokens/step |
|---|---:|---:|---:|
| Japones | 119,79 | 69,68 | 1,72 |
| Ingles | 122,75 | 68,96 | 1,79 |
| Codigo | 133,22 | 68,89 | 1,94 |
| JSON | 162,16 | 69,17 | 2,34 |
| **Media** | **134,48** | N/A | N/A |

| Prefill tokens | Prefill tok/s |
|---:|---:|
| 6.418 | 2.647 |
| 22.815 | 2.655 |

Registro previo `abl-256k` (2026-12-24): media 133,65 tok/s y prefill 2.590 / 2.674 tok/s, consistente con la ejecucion nueva.

La media historica de `bench.jsonl` paso de 75,85 a 134,48 tok/s, aunque el autor advierte de que cambiaron modelo, MTP, runtime y otros ajustes entre registros, por lo que debe leerse como historial de optimizacion y no como ablation controlada. El commit `a53ac8f` (host head gather) reporta un 3 % mas de pasos de decodificacion por segundo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el repositorio incluye un harness de GSM8K y dos ficheros de resultados historicos, pero sin cifras en la documentacion proporcionada.

## Requisitos de hardware

- VRAM: el checkpoint a 3,0 bpw ocupa aproximadamente 158 GiB en pesos (422B x 3 bits / 8), por lo que no cabe en una sola GPU de 80 GiB; requiere al menos dos tarjetas o unir pesos en host.
- Hardware probado: 2 x NVIDIA CMP 170HX de 80 GiB, `sm_80`, GPU 0 y 3, sin P2P utilizable; tensor parallel = 2.
- Cabecera de KV: `fp8_ds_mla` con 3.150.000.000 bytes en GPU y 16 GiB de offload nativo a CPU.
- GPU de datacenter alternativas: no disponibles en la documentacion; la receta solo valida `sm_80` y compila la extension con `--arch 8.0`.
- GPU de consumo: no cabe en tarjetas de 24 GiB (RTX 4090) ni de 48 GiB sin una cuantizacion mas agresiva o reparto multi-nodo; no hay datos probados.
- Despliegue: vLLM sobre el fork `ninjas28/Mistral5-vLLM-CMP170HX` con el parche `vllm-fast-7d3fb96.patch`, la extension nativa `_fitq_C.so`, `serve.sh`, unidad systemd de referencia y `systemd-tune.conf`.
- Otras opciones (llama.cpp, Ollama, TGI): no disponibles; el layout `ml5_fitq_v1` con `layer_*.bin` no es compatible con formatos GGUF estandar.
- Latencia y throughput: 134,48 tok/s de decodificacion media end-to-end y 2.647-2.655 tok/s de prefill; ~69 pasos de decodificacion por segundo.
- Requisitos de construccion: entorno Python con PyTorch, setuptools, ninja y cadena de herramientas CUDA. No se incluye `_fitq_C.so` precompilada ni lockfile de Python.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de terceros). La tabla siguiente recoge unicamente lo que la receta documenta sobre si misma:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B (FITQ1 t3, receta) | 422B | 24B | 262.144 | `other` (ver aviso) | Receta publica; los pesos son otro repo |
| Checkpoint Modcall abliterated FITQ1 t3 | 422B | 24B | No disponible | No disponible | Disponible en Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una receta de runtime. Sin descargar el checkpoint de Modcall no hay modelo ejecutable.
- El parche fue verificado aplicandolo a un worktree limpio de `16916ca` y comparando el diff, pero durante el empaquetado no se realizo una compilacion nueva ni una prueba de runtime; la reconstruccion de fuente no garantiza un build funcional.
- Los ficheros systemd no son portables: `NF_HOST=100.76.109.103` es la direccion Tailscale del host mz32 y los conflictos de la unidad son especificos de esa maquina.
- `serve.sh` tiene rutas `ROOT`, `VENV`, checkpoint y extension `_fitq_C.so` fijas que deben editarse antes de usar en otro host.
- No se incluye `_fitq_C.so` precompilada ni lockfile de dependencias Python, lo que implica riesgo de deriva de versiones entre entornos.
- La cuantizacion a 3,0 bpw de un modelo de 422B degrada la calidad frente a BF16; no hay cifras de evaluacion de calidad publicadas en la documentacion disponible.
- El checkpoint de origen es una variante "abliterated", lo que puede aumentar la probabilidad de respuestas inapropiadas o sesgadas y reduce la alineacion de seguridad.
- El benchmark es una ejecucion puntual y no un estudio estadistico completo; el propio autor senala limites de medicion.
- El rendimiento en japones (119,79 tok/s, 1,72 tokens por paso) es notablemente inferior al de JSON (162,16 tok/s, 2,34 tokens por paso), lo que sugiere peor eficiencia de la decodificacion especulativa en ese idioma.
- Solo se ha medido el modo texto (`--language-model-only`); no hay datos de capacidades multimodales ni de idiomas distintos del ingles y el japones.
- La licencia es `other` con aviso en el README: es imprescindible leer el fichero de licencia antes de cualquier uso comercial.
- El historial de `bench.jsonl` mezcla cambios de modelo, MTP y runtime; no permite atribuir las mejoras a cada commit de forma aislada.
- Hardware limitado a `sm_80` en la extension compilada: usar `--arch 8.0` en arquitecturas posteriores no esta documentado ni validado.

## Enlaces

- Hugging Face (esta receta): https://huggingface.co/motan777/NemoChonk-Flash-422B-FITQ1-t3-vllm-fast
- Checkpoint de origen: https://huggingface.co/Modcall/NemoChonk-Flash-422B-A24B-Preview-abliterated-FITQ-t3
- Fork base de vLLM: https://github.com/ninjas28/Mistral5-vLLM-CMP170HX
- Commit base del parche: https://github.com/ninjas28/Mistral5-vLLM-CMP170HX/commit/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Receta FITQ original: https://github.com/ToyBox456/vllm-ml5-fitq
- Ficheros del repositorio: `vllm-fast-7d3fb96.patch`, `fitq_csrc/`, `scripts/patch_fitq_csrc_relu2.py`, `serve.sh`, `nemochonk-flash.service`, `systemd-tune.conf`, `bench.py`, `bench.jsonl`, `quality/`
