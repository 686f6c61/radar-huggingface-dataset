# mlis88/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es un paquete de inferencia preparado por el usuario mlis88 para el motor Strata, generado a partir de la cuantizacion GGUF `UD-Q4_K_M` de Unsloth del modelo Qwen4-35B-A3B en su variante "abliterated" publicada por huihui-ai. El modelo subyacente es un transformer de mezcla de expertos (MoE) de Alibaba/Qwen con 256 expertos y 8 activos por token, 41 bloques en el original (40 en este trunk, tras eliminar el bloque MTP) y una longitud de contexto nativa de 1.048.576 tokens.

La relevancia de este paquete es operativa: redistribuye los pesos en un formato especifico del motor Strata (pack nativo con `index.txt`, `dense.bin`, perfiles de expertos y tabla PLE separada), de modo que el modelo pueda ejecutarse con cache de expertos en GPU y el resto de expertos en RAM del host. Con 20.480.458.752 parametros reportados en los metadatos del Hub y un repositorio de 35,4 GB, el pack esta disenado para despliegues con VRAM moderada (24 GB) y RAM abundante, no para ejecucion directa en Transformers.

Al tratarse de una conversion no oficial de un modelo abliterated, conviene tratarlo como un artefacto experimental: el autor no esta afiliado a Qwen/Alibaba, Unsloth ni huihui-ai, y la licencia Apache-2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas recurrentes y de atencion completa; 256 expertos, 8 activos por token; 40 bloques en el trunk (41 en el original, con bloque MTP `blk.40` eliminado); 10 capas de atencion completa (3, 7, 11, ..., 39) y 30 capas recurrentes; tabla PLE (per-layer n-gram) externa |
| Parametros totales | 20.480.458.752 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | 8 expertos activos de 256 por token (numero exacto de parametros activos: no disponible) |
| Longitud de contexto | 1.048.576 tokens nativos; probado hasta 1.000.000 con `--max-context` |
| Tipos de cuantizacion | GGUF `UD-Q4_K_M` (trunk y tabla PLE en IQ4_NL); KV cache `q4_0` en la configuracion probada |
| Idiomas soportados | No disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B); conversion no oficial |
| Formato de pesos | GGUF (`trunk40-UD-Q4_K_M.gguf`, `ple-abliterated-iq4_nl.gguf`), pack nativo Strata (`dense.bin`, `index.txt`, `conversions.json`, `compat-bf16.json`, `native_experts.txt`), perfil de expertos `expert-profile-40x256.bin` y tokenizer exportado |

## Arquitectura y entrenamiento

El modelo original Qwen4-35B-A3B (`qwen4exp`) es un MoE con 256 expertos por capa y 8 expertos enrutados por token, organizado en 41 bloques: 40 bloques de transformer y un bloque MTP (multi-token prediction) `blk.40` que en este trunk se descarta. La pila alterna 10 capas de atencion completa (indices 3, 7, 11, ..., 39) con 30 capas recurrentes, una combinacion hibrida que reduce el coste de atencion a contextos largos. Incluye una tabla PLE (per-layer n-gram embedding) de forma `[128, 160003584]`, cuantizada en IQ4_NL y almacenada en un fichero GGUF independiente de 11,52 GB.

El proceso de preparacion, documentado por el autor, es puramente de reempaquetado: no hay re-entrenamiento ni re-cuantizacion. El script `tools/qwen4_split_gguf.py` reduce `qwen4exp.block_count` de 41 a 40, elimina `nextn_predict_layers`, recorta `attention.recurrent_layers` y `attention.compress_ratios` al trunk de 40 bloques y divide tensores fusionados (`attn_qkv_gate.weight`, `ssm_beta_alpha.weight`, `hc_attn_down_inject.weight`, `hc_ffn_down_inject.weight`) en tensores separados; el resto se copia byte a byte. El pack nativo se genera con `tools/iq_pack.py --compat-bf16` (901 tensores indexados). La variante abliterated proviene de huihui-ai, que elimina direcciones de rechazo en los pesos; no se dispone de detalles sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo chat, con plantilla `chat_template.jinja` incluida en el tokenizer exportado.
- Razonamiento y codigo: capacidades heredadas del modelo Qwen4-35B-A3B original, no verificadas en este pack.
- Contexto largo: ventana nativa de 1.048.576 tokens; la configuracion probada alcanza `--max-context 500000` y `1000000` con KV cache cuantizada a `q4_0`.
- Decodificacion especulativa: la configuracion probada usa `--spec 2`.
- Inferencia con expertos fuera de VRAM: cache de expertos calientes en GPU (~16,9 GiB) y expertos enrutados restantes en RAM del host.
- API compatible con OpenAI (`/v1/chat/completions`, `model` = `qwen4-abliterated`) servida por `strata serve`.
- Comportamiento "uncensored": la variante abliterated reduce los rechazos del modelo base.
- Vision: el proyector de vision del origen (902.822.144 bytes) no se incluye en este paquete.
- Tool calling, function calling y uso de agentes: no documentado en la informacion disponible; probablemente heredado del modelo base, sin confirmar.

## Casos de uso

- Servicio de chat de contexto largo en local: con 500.000 tokens de contexto y 110,1 tok/s de decodificacion medidos en una A10 de 24 GB y 62 GiB de RAM, el pack sirve para analizar documentos extensos (contratos, expedientes, bases de codigo) en una sola pasada sin troceado.
- Analisis de repositorios de codigo: el contexto de 1 M tokens permite cargar arboles de proyecto completos y plantear preguntas transversales sobre ellos mediante la API compatible con OpenAI.
- Resumen y extraccion sobre corpus juridicos o tecnicos: la combinacion de contexto nativo de 1 M tokens y cuantizacion Q4_K_M reduce el coste por token frente a alternativas en BF16, a cambio de mayor uso de RAM.
- Entorno de investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el efecto de la eliminacion de direcciones de rechazo en un MoE hibrido de gran contexto, con pesos y checksums verificables.
- Experimentacion con el motor Strata: los ficheros `expert-profile-40x256.bin`, `pack/conversions.json` y `compat-bf16.json` hacen del repositorio un caso de prueba reproducible para el enrutado de expertos y la gestion de cache GPU/RAM.
- Generacion creativa y asistencia editorial sin filtros de rechazo: la variante uncensored resulta adecuada para borradores de ficcion o guiones donde el modelo base tiende a declinar peticiones, siempre con revision humana.
- Prototipado de APIs internas: `strata serve` expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite sustituir un cliente remoto por este modelo sin reescribir el codigo de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos medidos son de inferencia, en Ubuntu 26.04, NVIDIA A10 (24 GB, driver 610.57.04, CUDA 13.3) y 62 GiB de RAM, con Strata 0.2.42 (engine 0.1.94-linux-x86_64-cuda-cuda13), `--prefill 4096`, `--vram-reserve-mib 512`, `--kv q4_0`, `--spec 2`, `--kv-resident 4096` y `--parallel 1`:

| `--max-context` | Tokens generados | Velocidad de decode | Tiempo de carga | VRAM usada | RAM del host |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.000.000 | 265 | 88,9 tok/s | 48 s | 21.991 MiB | 42,0 GB |
| 500.000 | 634 | 110,1 tok/s | 42 s | 21.983 MiB | 39,1 GB |
| 250.000 | 327 | 89,7 tok/s | 38 s | 21.981 MiB | 37,9 GB |

## Requisitos de hardware

- VRAM: la configuracion probada ocupa ~21,98 GB de VRAM en una A10 de 24 GB, incluyendo una cache de expertos calientes de ~16,9 GiB. La tabla PLE (11,52 GB en IQ4_NL) y el trunk Q4_K_M (23,07 GB) se combinan con gestion de expertos en RAM.
- RAM del host: entre 37,9 GB y 42,0 GB segun el contexto maximo configurado; se recomienda al menos 64 GiB para margen.
- GPU compatibles: probado en NVIDIA A10 24 GB con CUDA 13.3. Por capacidad de VRAM serian candidatas tarjetas de 24 GB o mas (RTX 3090/4090, L4, L40S, A100, H100); no hay mediciones publicadas en esas tarjetas.
- GPU de consumo: un modelo con ~22 GB de VRAM ocupada y ~40 GB de RAM de host queda fuera de equipos de consumo con 16 GB o menos de VRAM. En una RTX 4090 de 24 GB cabria replicando el esquema de cache de expertos, pero no esta verificado.
- Opciones de despliegue: motor Strata 0.2.42 con `strata serve` y API compatible con OpenAI; las fuentes GGUF originales (trunk de Unsloth y abliterated de huihui-ai) pueden usarse con runners GGUF, aunque no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este pack concreto.
- Rendimiento medido: 89,7-110,1 tok/s de decode en A10 con `--spec 2` y `--kv q4_0`; tiempo de carga de 38-48 s.
- Almacenamiento: repositorio de 35,4 GB; el fichero `trunk40-UD-Q4_K_M.gguf` ocupa 23.070.448.768 bytes, la tabla PLE 11.520.258.240 bytes y `pack/dense.bin` 809.652.736 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlis88/Qwen4-35B-A3B-abliterated-Strata | 20.480.458.752 (MoE 256 expertos, 8 activos) | 1.048.576 nativos; probado 1.000.000 | Sin benchmarks; 89,7-110,1 tok/s en A10 | Apache-2.0 | Hugging Face, formato Strata |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | Misma arquitectura y cuantizacion | 1.048.576 | Sin benchmarks en la informacion disponible | No disponible en la informacion | Hugging Face y Ollama (`huihui_ai/qwen4-abliterated:35b-a3b-ud-q4_k_m`) |
| unsloth/Qwen4-35B-A3B-GGUF | Misma arquitectura en UD-Q4_K_M | 1.048.576 | Sin benchmarks en la informacion disponible | No disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base `qwen4exp`, 41 bloques con MTP | 1.048.576 | Sin benchmarks en la informacion disponible | Apache-2.0 (heredada) | Hugging Face |

## Limitaciones y advertencias

- Alucinacion: es un modelo generativo sin datos de evaluacion publicados en este pack; la variante abliterated reduce los rechazos, no la propension a inventar.
- Sesgos: desconocidos por ausencia de evaluations; la abliteration puede alterar comportamientos de seguridad y estilo respecto al modelo base.
- Idiomas: no declarados en los metadatos del Hub; no se puede garantizar cobertura multilingue mas alla de la del Qwen4-35B-A3B original.
- Licencia: Apache-2.0 heredada del modelo base, pero el pack es una conversion no oficial sin afiliacion con Qwen/Alibaba, Unsloth ni huihui-ai; conviene revisar las condiciones de uso del modelo base antes de produccion.
- Formato propietario del motor: los ficheros no son cargables con Transformers; dependen de Strata 0.2.42 y de los componentes del motor 0.1.94.
- MTP descartado: el bloque `blk.40` se elimina, por lo que no se dispone de la cabeza de prediccion multi-token del modelo original.
- Vision no incluida: el proyector de vision (902 MB) queda fuera; el modelo es solo texto.
- Consumo de memoria: ~22 GB de VRAM y 38-42 GB de RAM de host; no apto para maquinas sin RAM abundante.
- Estado experimental: 0 descargas y 1 like en el Hub en el momento de la consulta; un unico entorno probado (A10, Ubuntu 26.04, CUDA 13.3).
- Etiquetas de razonamiento: no se documenta en la informacion disponible su manejo en el motor Strata; si el modelo base usa etiquetas think, la integracion con el servidor de Strata podria requerir ajustes en la plantilla.
- Integridad: los ficheros incluyen SHA-256 en `checksums.txt`; conviene verificarlos tras la descarga dado el tamano de los GGUF.
- Descarga manual: `pack/tokenizer/` tiene 5 ficheros y `config.example.json` debe editarse con rutas y `api_key` propios antes de `strata serve`.

## Enlaces

- [Hugging Face: mlis88/Qwen4-35B-A3B-abliterated-Strata](https://huggingface.co/mlis88/Qwen4-35B-A3B-abliterated-Strata)
- [Modelo base en el Hub: huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF)
- [Cuantizacion de origen: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Motor de inferencia Strata (GitHub)](https://github.com/Niko1221/Strata)
