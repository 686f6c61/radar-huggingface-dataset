# EngineeringWithJay/NemoChonk-Nano-95B-A7B-RCO-alloc-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-RCO-alloc-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta publicadas por el usuario EngineeringWithJay sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview). El modelo original es un Mixture-of-Experts con 95.192.439.439 parámetros totales y aproximadamente 6.700 millones activos por token, lo que permite ejecutar un modelo de escala 95B con el coste computacional de uno de ~7B.

El valor de esta release no está en los pesos refinados, sino en la asignación de tipos por tensor (RCO-alloc): cada uno de los 1048 tensores recibe un tipo de cuantización copiado del mapa de asignaciones publicado por ISTA-DASLab para sus builds GSQ-RCO, aplicado aquí con `llama-quantize --tensor-type-file` y una matriz de importancia propia generada sobre wikitext-2. Se ofrecen dos builds: IQ2_S (34,05 GB, ~2,75 bpw) e IQ3_XXS (37,01 GB, ~3,00 bpw), con el mismo tamaño en bytes que las releases de ISTA.

Es relevante porque demuestra un flujo reproducible e independiente para obtener GGUF Mixtral-style de 95B en un formato que cabe en GPU de 48-80 GB, y porque el autor documenta de forma explícita las limitaciones: al no disponer de los pesos GSQ de ISTA, la calidad esperada queda por debajo de las releases GSQ-RCO originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, formato Mistral (`--mistral-format`) |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | ~6.700 millones (6,7B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S e IQ3_XXS como builds publicadas; asignacion por tensor mixta entre IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de cada build | IQ2_S: 34.051.726.144 bytes; IQ3_XXS: 37.009.251.136 bytes |
| Tamano del repositorio | 71,1 GB |
| Requantizacion | Si, los tensores de expertos enrutados venian en MXFP4 y se re-cuantizan con `--allow-requantize` |
| Imatrix | Propia, `llama-imatrix` sobre wikitext-2 raw, 64 chunks, n_ctx 512, batch 2048, n_seq 4, 8 hilos (568.097.280 bytes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts con 95B parámetros totales y ~6,7B activos por token. Los tensores densos del checkpoint original están en BF16 y los tensores de expertos enrutados en MXFP4; el autor convierte el checkpoint nativo de Mistral a GGUF con el conversor de llama.cpp usando `--mistral-format` (con un parche aplicado a `tekken.json`) y después re-cuantiza los expertos con `--allow-requantize`. El resultado intermedio (donor GGUF) ocupa 58.024.733.824 bytes y mantiene los 1048 tensores.

La cuantizacion final no es uniforme: cada tensor recibe su tipo a partir del fichero `tensor-allocation/*.rco-allocation.txt` publicado por ISTA-DASLab en `ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF` (commit `e91443894077fb5c48c426c242fe05e277bf9137`), convertido a reglas regex ancladas (`^<nombre>$=<TIPO>`) para evitar coincidencias cruzadas. En el build IQ3_XXS, las 40 proyecciones `attn_output` quedan como IQ4_XS (21), Q8_0 (8), IQ3_S (5), Q4_K (5) e IQ3_XXS (1); en el build IQ2_S, como IQ4_XS (14), IQ3_S (12), Q8_0 (8), IQ3_XXS (3), IQ2_S (2) y Q4_K (1). El autor verificó las 1048 entradas con `tools/check_types.py` sin discrepancias. No se empleó ningun GGUF de terceros como base; el cuantizador es llama.cpp en el merge commit `80ca635e13fe0baadbb82861e5937b0400ce7ba2` (version `1.2.0-dev`, build 13444), construido con `GGML_CUDA=ON`.

## Capacidades

- Generacion de texto conversacional en formato GGUF con tokenizer tipo Tekken.
- Razonamiento y generacion de codigo heredados del modelo base Mistral 5 Nano Preview, aunque con la perdida de calidad propia de una cuantizacion de 2,75-3,00 bpw.
- Ejecucion en llama.cpp y herramientas compatibles con GGUF (Ollama, endpoints compatibles).
- No incluye proyector de vision (`mmproj`) ni ficheros de borrador MTP para decodificacion especulativa; deben tomarse del repositorio de ISTA si se necesitan.
- Soporte de tool calling y agentes: no documentado en la informacion disponible para esta release.
- Capacidades multilingues: no disponible (campo de idiomas vacio en la metadata del Hub).

## Casos de uso

- Inferencia local de un MoE de 95B en hardware de gran formato: con ~34-37 GB de pesos, el modelo cabe en una GPU de 48 GB (RTX A6000, L40S) o en una A100/H100 con folgada holgura, permitiendo servir el 95B en una sola tarjeta a cambio de calidad reducida frente al modelo sin cuantizar.
- Servicios de generacion de texto en llama.cpp: usar los GGUF con `llama-server` para exponer una API compatible con OpenAI en despliegues donde no hay acceso a vLLM o a pesos safetensors.
- Experimentacion reproducible de cuantizacion: las releases sirven como punto de partida para validar el flujo `llama-imatrix` + `llama-quantize --tensor-type-file` sobre un modelo Mistral MoE de 95B, sin depender de los ficheros GSQ de ISTA.
- Evaluacion de calidad de cuantizacion: el autor reporta perplejidad sobre wikitext-2 test (PPL 8,2531 para IQ2_S e 6,8361 para IQ3_XXS frente a 5,4025 del donor), util para comparar el impacto de la cuantizacion por tensor antes de adoptar una de las builds.
- Prototipado de aplicaciones conversacionales de baja latencia en entornos con presupuesto de memoria: al activar solo ~6,7B parámetros por token, el throughput de generación supera al de un modelo denso de tamaño comparable total.
- Integraciones con endpoints compatibles (Ollama, Open WebUI y otros) para pruebas internas de producto sin un clúster dedicado.

## Benchmarks y rendimiento

El único dato publicado en la model card es perplejidad sobre wikitext-2 test, medida con `llama-perplexity -m <file> -f wiki.test.raw -c 512 --chunks 5 -ngl 99 -t 8` en una NVIDIA A100-SXM4-80GB. El propio autor advierte que son 5 chunks con barras de error amplias y que deben interpretarse como comprobacion de cordura, no como benchmark.

| Modelo | PPL | +/- |
|---|---|---|
| Donor GGUF (checkpoint Mistral nativo BF16 denso + MXFP4 expertos) | 5,4025 | 0,35922 |
| Esta repo, RCO-alloc IQ2_S | 8,2531 | 0,58437 |
| Esta repo, RCO-alloc IQ3_XXS | 6,8361 | 0,47143 |
| Pre-fix IQ3_XXS (reglas sin anclar, no publicado) | 6,8682 | 0,47425 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para IQ2_S: ~34,05 GB solo de pesos; con contexto y overhead de llama.cpp, entre 36 y 38 GB de VRAM.
- VRAM estimada para IQ3_XXS: ~37,01 GB solo de pesos; con contexto y overhead, entre 39 y 42 GB de VRAM.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada por el autor para la medicion de perplejidad), H100, L40S, A6000 o RTX 6000 Ada.
- RTX 4090 (24 GB): no cabe una sola tarjeta; requiere descarga de expertos a RAM/CPU o un hack de capas en offload, con penalizacion de latencia.
- Consumidor: no viable en GPUs de 24 GB o menos sin offload masivo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-quantize`), Ollama y endpoints compatibles. El repositorio tiene la etiqueta `endpoints_compatible`.
- No se incluye `mmproj` ni borrador MTP; para vision o decodificacion especulativa hay que recurrir al repositorio de ISTA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta repo: NemoChonk-Nano-95B-A7B-RCO-alloc-GGUF | 95B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF (IQ2_S, IQ3_XXS) | Requantizacion de pesos Mistral nativos con asignacion RCO copiada de ISTA y imatrix propia. PPL wikitext-2 8,2531 (IQ2_S) / 6,8361 (IQ3_XXS). |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B / ~6,7B | no disponible | no disponible | GGUF (GSQ-RCO) | Pesos GSQ-refinados, mismos tamanos de fichero; calidad esperada superior a esta repo segun el propio autor. Incluye mmproj y MTP. |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Safetensors (checkpoint nativo) | Modelo base original, pesos completos BF16 dense + MXFP4 routed experts; requiere ~58 GB para el donor GGUF equivalente. |

No se han identificado otros modelos comparables de tamano y arquitectura similares en la informacion disponible.

## Limitaciones y advertencias

- Advertencia de calidad (nota de alcance del autor): esta release aplica solo la asignacion de tipos RCO, no pesos refinados GSQ. ISTA selecciono la asignacion sobre pesos GSQ y con su propia calibracion; aplicarla a pesos Mistral nativos con una imatrix distinta y sobre un dataset (wikitext-2) es una aproximacion. Los resultados de perplejidad son claramente peores que los del donor (5,4025 frente a 8,2531 en IQ2_S y 6,8361 en IQ3_XXS).
- No es equivalente a las releases GSQ-RCO de ISTA: son cuantizaciones llama.cpp reprocesables de forma independiente.
- Datos de perplejidad medidos solo con 5 chunks a contexto 512: las barras de error (+/-0,47 a +/-0,58) son amplias y no sustituyen a una evaluacion completa.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other" en el Hub): las condiciones de uso comercial son las de la licencia de Mistral; hay que revisar `LICENSE.md` antes de produccion.
- No tiene datos de idiomas, ni de pipeline, ni de contexto: la informacion disponible es insuficiente para garantizar comportamiento multilingue o de contexto largo.
- No se incluyen ficheros `mmproj` (vision) ni MTP (decodificacion especulativa); hay que tomarlos de ISTA si se requieren.
- Alivio de riesgo de alucinacion: como cualquier cuantizacion de 95B a 2,75-3,00 bits por peso, con mayor perplejidad aumenta la tasa de salidas incorrectas; conviene validar con pruebas humanas antes de uso en produccion.
- Modelo con 0 descargas y 0 likes en el Hub, creado el 2026-12-27: no hay comunidad ni validacion independiente del autor.
- Se menciona una correccion importante del proceso: la primera pasada de IQ3_XXS con reglas sin anclar asigno IQ4_XS a las 40 proyecciones `attn_output` por colision de `output.weight`; el fichero publicado es la re-ejecucion con reglas ancladas, verificada con `tools/check_types.py` (0 discrepancias).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EngineeringWithJay/NemoChonk-Nano-95B-A7B-RCO-alloc-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GSQ-RCO de ISTA: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Licencia (`LICENSE.md` en el repo del modelo): https://huggingface.co/EngineeringWithJay/NemoChonk-Nano-95B-A7B-RCO-alloc-GGUF/blob/main/LICENSE.md
- Dataset de imatrix (wikitext-2 raw, ggml-org/ci): https://github.com/ggml-org/ci (referencia `wikitext-2-raw-v1`)
- Cuantizador llama.cpp (commit `80ca635e13fe0baadbb82861e5937b0400ce7ba2`): https://github.com/ggml-org/llama.cpp
