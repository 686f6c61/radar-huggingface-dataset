# Cheblan/Qwen3.8-Flash-Next-faf

## Resumen

Qwen3.8-Flash-Next-faf es una distribucion pre-cuantizada del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario Cheblan en formato binario `.faf` y disenada especificamente para el motor de inferencia faf sobre memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533). El modelo base es un MoE de 125B parametros totales con unos 6B activos, 48 capas hibridas (36 GDN y 12 QSA) y 512 expertos enrutados con top-10 mas un experto compartido.

La relevancia de esta release reside en que sustituye la cuantizacion Round-to-Nearest (RTN) sin calibrar por un GPTQ ActOrder de rango completo calibrado en FP64 sobre 61.440 tokens, con encogimiento Empirical Bayes aplicado a los 512 expertos. Segun la model card, esto reduce la divergencia KL frente al BF16 sin cuantizar un 29,6% (`0.030376 -> 0.021393`) manteniendo exactamente el mismo tamano de fichero (`70.337.409.024 B`, 65,51 GiB) y sin penalizacion de velocidad en decodificacion ni prefill.

El pipeline declarado es `image-text-to-text`, por lo que el modelo base es multimodal, y la licencia es `qwen-community-license-1.0`. El repo ocupa 193,4 GB y registra 195 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas (36 GDN + 12 QSA), 512 expertos enrutados top-10 + 1 experto compartido, capa MTP (`mtp.layers.0`) |
| Parametros totales | 125B |
| Parametros activos | ~6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ ActOrder calibrado en FP64 (`q4g128` en `exp_gu`, `exp_down`, `gdn_in`); RTN `q6g64` en `gdn_out`, `attn_qkv`, `attn_o`, `sh_gu`, `sh_down`, `ple_kv`; RTN `q8g64` en `hc_down`, `hc_up`, `lm_head`; `mtp_fc` en `q4g64`; embeddings en BF16 |
| Idiomas soportados | no disponible (el corpus de calibracion incluye trazas en ruso de matematicas y herramientas) |
| Licencia | qwen-community-license-1.0 (`license: other`) |
| Formato de pesos | `.faf` (formato binario propietario del motor faf), `safetensors` como tag del repo |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas GDN (Gated Delta Network) y QSA en una pila hibrida de 48 capas, con un bloque MoE de 512 expertos enrutados top-10 mas un experto compartido. Incluye una capa de Multi-Token Prediction (`mtp.layers.0`) que habilita decodificacion especulativa nativa, y el pipeline `image-text-to-text` indica que el modelo procesa imagen y texto. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

El trabajo de esta release es exclusivamente de cuantizacion. La calibracion usa un corpus disjunto de 61.440 tokens (`40 x 1536`, con `sha256_16 = ddc381dad2eaae6a`) repartido entre incidencias de ingenieria de software, codigo multilingue, documentacion de sistemas y trazas en ruso de matematicas y uso de herramientas, verificado sin solapamiento de 50 caracteres con los prompts de evaluacion. Las matrices Hessianas densas se acumulan y resuelven estrictamente en `float64` en CPU, porque los canales atipicos alcanzan un RMS de ~266 (`diag(X^T X) ~ 71.000`) y la acumulacion en FP32 degradaba el condicionamiento de Cholesky e invertia permutaciones ActOrder, con una penalizacion de `+0.0039` de KLD. Para `exp_gu` se comparte el Hessiano de entrada de la capa entre los 512 expertos (rango completo, `damp = 0.05`), ya que el numero de activaciones por experto (`hits_med = 640.2`) es inferior a la dimension de entrada de 2.560. Para `exp_down` se aplica encogimiento Empirical Bayes normalizado con `tau = 384` y `damp = 0.05` sobre los 512 expertos sin umbral de corte.

La reduccion de MSE ponderado por Hessiano medida en la telemetria de calibracion es de `0.5040x` respecto a RTN (`-49,6%`, hasta `0.3047x` en la capa 0) para `gdn_in`, y de `-48,7%` y `-41,5%` para `exp_gu` y `exp_down` respectivamente. Se probaron y descartaron AWQ/Imatrix (empeoraba el KLD entre un 7,1% y un 31,6% respecto a RTN), Coordinate Descent con refit BF16 y GPTAQ asimetrico (sobreajustaba la evaluacion held-out) y la calibracion de `mtp.layers.0` (innecesaria, ya que el MTP en RTN nativo sigue de cerca el techo BF16).

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto, segun `pipeline_tag: image-text-to-text`).
- Razonamiento y matematicas: el corpus de calibracion incluye trazas de matematicas y uso de herramientas.
- Generacion de codigo multilingue: el corpus de calibracion cubre codigo en varios lenguajes e incidencias de SWE-bench.
- Tool calling y trazas de uso de herramientas, inferido de la presencia de `ru_math_tools` en el corpus de calibracion.
- Decodificacion especulativa mediante Multi-Token Prediction (`mtp.layers.0`), con cache de calibracion propia (`mtp_calib_cache.json`).
- Etiquetas think: la model card menciona ablaciones de ThinkingCap, lo que sugiere soporte de modo de razonamiento extendido en el modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque el modelo base es de la familia Qwen3.8-Flash-Next.

## Casos de uso

- Despliegue local en estaciones Strix Halo: el formato `.faf` y los kernels `linear_q4.hip` / `linear_wmma.hip` estan optimizados para `gfx1151` con 128 GB de memoria unificada, lo que permite ejecutar un MoE de 125B en un equipo de escritorio sin GPU discreta.
- Asistente de programacion integrado en el IDE: el modelo base se calibro con incidencias de SWE-bench y codigo multilingue, y sus ~6B parametros activos mantienen un coste de decodificacion bajo por token.
- Servicio conversacional multimodal: el pipeline `image-text-to-text` permite atender consultas con imagenes adjuntas en un unico modelo, ahorrando el despliegue de un componente de vision separado.
- Razonamiento matematico con uso de herramientas: las trazas de calibracion incluyen matematicas y llamadas a herramientas, lo que respalda escenarios de resolucion de problemas con calculadora o interprete de codigo.
- Generacion acelerada en produccion: la capa MTP habilita decodificacion especulativa sin modelo borrador externo, util en servicios con requisitos de latencia estrictos.
- Evaluacion de tecnicas de cuantizacion: el repo incluye telemetria JSON en `calibration/` y scripts en `tools/`, lo que lo convierte en una referencia reproducible para comparar GPTQ ActOrder frente a RTN en arquitecturas MoE.
- Inferencia con contexto de prompts repetidos: el aislamiento de `.pcache` mediante `prebuilt_fingerprint = 1c74e30ce7e5a942` evita mezclar caches de calibracion con builds RTN heredados en despliegues con prefijos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos de evaluacion son de calibracion y divergencia:

| Metrica | Valor |
|---|---|
| KLD held-out frente a BF16 (RTN previo) | 0.030376 |
| KLD held-out frente a BF16 (GPTQ ActOrder calibrado) | 0.021393 (-29,6%) |
| Tamano de `weights.faf` | 70.337.409.024 B (65,51 GiB) |
| Reduccion de MSE en `gdn_in` | -49,6% (0.5040x de RTN) |
| Reduccion de MSE en `exp_gu` | -48,7% |
| Reduccion de MSE en `exp_down` | -41,5% |
| Impacto en throughput de prefill al usar Q5 | -5,9% (motivo de descarte) |

## Requisitos de hardware

- VRAM/memoria estimada: 65,51 GiB para los pesos cuantizados (`weights.faf`), mas overhead de cache KV, buffers de activacion y cache de prompts; el repo completo ocupa 193,4 GB.
- Hardware objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada LPDDR5X-8533 y arquitectura `gfx1151` (RDNA 3.5).
- No cabe en GPU de consumo con 24 GB (RTX 4090) ni en GPUs de 48 GB; requiere al menos ~70 GB de memoria disponible, por lo que encaja en A100 80GB, H100 80GB o en la memoria unificada de Strix Halo.
- Opciones de despliegue: motor faf (`faf-server`) con kernels HIP (`linear_q4.hip`, `linear_wmma.hip`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card afirma cero penalizacion de velocidad en decodificacion y prefill respecto al build RTN, pero no publica cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-faf (esta release) | 125B totales / ~6B activos | no disponible | KLD 0.021393 frente a BF16 | qwen-community-license-1.0 | Hugging Face, formato `.faf` |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / ~6B activos | no disponible | Referencia BF16 | qwen-community-license-1.0 | Hugging Face |
| Build RTN previo de Qwen3.8-Flash-Next en `.faf` | 125B totales / ~6B activos | no disponible | KLD 0.030376 frente a BF16 | qwen-community-license-1.0 | Referencia interna del autor |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El formato `.faf` es propietario del motor faf y no es compatible con safetensors, GGUF ni con los runners habituales; la portabilidad fuera de Strix Halo es muy limitada.
- La cuantizacion `q4g128` en los tres grupos de mayor varianza introduce un error RMS relativo del 13,2%-15,9% por tensor, aunque el GPTQ lo mitiga parcialmente.
- El corpus de calibracion es pequeno (61.440 tokens) y esta sesgado hacia codigo, documentacion de sistemas y trazas en ruso; el rendimiento en otros dominios o idiomas puede degradarse.
- La evaluacion se limita a divergencia KL y MSE de calibracion; no hay resultados de benchmarks publicados que permitan validar capacidades reales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia `qwen-community-license-1.0` no es una licencia permisiva tipo Apache 2.0: impone condiciones comunitarias que deben revisarse antes de uso comercial.
- El modelo base es multimodal, pero la cuantizacion descrita cubre solo los pesos del transformer; no se detalla el tratamiento del codificador de vision.
- El aislamiento de caches depende del `prebuilt_fingerprint`; mezclar `.pcache` de builds RTN con este checkpoint puede producir resultados incorrectos.
- Los datos de descargas (195) y likes (1) indican una adopcion muy baja, con lo que el soporte de la comunidad es escaso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheblan/Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del motor faf: https://github.com/Cheblan/faf
- Coleccion de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Licencia: https://huggingface.co/Cheblan/Qwen3.8-Flash-Next-faf/blob/main/LICENSE
