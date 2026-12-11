# edward-lcl/Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF es un repositorio de cuantizaciones GGUF de baja huella del modelo Qwen4-35B-A3B-OBLITERATED, una variante con el mecanismo de rechazo eliminado (abliterated) del Qwen4-35B-A3B original desarrollado por el equipo Qwen. El modelo base es una arquitectura MoE (mixture of experts) de 35B parametros totales y 3B activos por token, con atencion hibrida Gated DeltaNet mas atencion dispersa, hyper-connections y licencia Apache-2.0. Este repositorio, publicado por el usuario edward-lcl, no entrena ni modifica pesos: unicamente recuantiza los pesos ya publicados por OBLITERATUS para ofrecer variantes mas pequenas que el Q4_K_M original de 35,5 GB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de 35B en GPUs de consumo de 12 a 24 GB y en Macs de 24 a 32 GB, mediante cuantizaciones Q3_K_M, IQ3_XXS e IQ2_M con una mezcla de tensores "protegida" que preserva en Q5_K/Q6_K los tensores pequenos criticos (hyper-connections, compuertas DeltaNet, proyecciones de atencion y expertos compartidos) y degrada solo los expertos enrutados. Segun el autor, una Q3_K_M estandar destruye esta arquitectura (perplejidad 14,09 frente a 7,73); la receta personalizada mantiene la perplejidad en 7,859 con Q3_K_M.

El contexto maximo no figura en la informacion disponible; las pruebas se realizaron a 16K de contexto con cache KV q8_0. El modelo esta pensado para generacion de texto conversacional y razonamiento, con soporte de modo thinking, y su licencia Apache-2.0 permite uso comercial, aunque al tratarse de un modelo sin rechazo las implicaciones legales y eticas recaen en el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: Gated DeltaNet + atencion dispersa, hyper-connections (cadena de arquitectura `qwen4exp`) |
| Parametros totales | 55.518.065.792 (55,5B en safetensors); el nombre comercial indica 35B totales / 3B activos |
| Parametros activos | 3B por token (segun model card) |
| Longitud de contexto | no disponible (pruebas realizadas a 16K con cache KV q8_0) |
| Tipos de cuantizacion | Q3_K_M, IQ3_XXS, IQ2_M (mezcla custom "protected" con tensores en Q5_K/Q6_K y embedding por capa en Q4_0); referencia upstream Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, combinando Gated DeltaNet (un mecanismo de estado lineal recurrente) con atencion dispersa y hyper-connections, que mezclan cuatro flujos residuales mediante tensores `hc_*`. Esta combinacion busca eficiencia en contexto largo y en inferencia, ya que solo se activa una fraccion pequena de los expertos por token. La variante OBLITERATED aplica una tecnica de eliminacion de rechazo descrita como "zero-LoRA iterative representation surgery", con mezcla de pesos escalada por profundidad y "output-only lexotomy"; no se dispone de detalles sobre el dataset de calibracion ni sobre si hubo RLHF o DPO en el modelo original.

Este repositorio concreto solo recuantiza. El autor partio del Q4_K_M upstream (revision `f0e908ccd78b6138c1282bf95c45c3750c72a148`) y aplico `--allow-requantize` con una importance matrix generada con `llama-imatrix` sobre el texto `combined_all_small` del dataset `eaddario/imatrix-calibration`. La innovacion tecnica destacable es la mezcla de tensores "protected": los tensores pequenos pero criticos (`hc_*`, `ssm_beta_alpha`, `attn_q`, `attn_k`, `_shexp`, `ssm_out`, `token_embd`, `ple_key`, `ple_value`, `attn_qkv_gate`) se mantienen en Q5_K/Q6_K, mientras que solo los expertos enrutados bajan a 3 o 2 bits. Ademas, la tabla `per_layer_token_embd` (160M filas x 128) representa cerca del 40% de los pesos y se mantiene en Q4_0 (11,5 GB) porque sus filas de 128 no admiten K-quants; llama.cpp la mantiene en memoria de CPU y lee solo las filas de los tokens actuales, lo que explica que la VRAM necesaria sea mucho menor que el tamano del archivo.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable (las etiquetas think se usan en la decodificacion).
- Razonamiento matematico basico verificado en las pruebas del autor (GSM8K-30: 30/30 en las tres cuantizaciones).
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU-Pro-60 como sanity check, no benchmark).
- Al no estar censurado (refusal-removed), responde a peticiones que el modelo original rechaza.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con Q3_K_M (~17,2 GB de VRAM a 16K de contexto) se puede desplegar un MoE de 35B en una RTX 4090 de 24 GB o en un Mac de 32 GB, gestionando conversaciones multi-turno con cache KV cuantizada q8_0.
- Razonamiento y resolucion de problemas en estaciones de trabajo modestas: IQ2_M reduce la VRAM a ~12,6 GB, lo que permite ejecutar el modelo en GPUs de 12-16 GB para tareas de analisis y sintesis donde la latencia no es critica.
- Generacion de contenido sin restricciones de rechazo: util para investigacion sobre alineacion, red teaming y evaluacion de mecanismos de seguridad, comparando respuestas con el modelo original.
- Procesamiento por lotes en servidores con llama.cpp: el throughput de prefill (~1.100-1.300 t/s en pp512 en un M5 Pro) y la decodificacion (~60-65 t/s en tg128) permiten procesar documentos largos en pipelines offline.
- Prototipado de aplicaciones conversacionales en local: sirve como backend de pruebas con `llama-server` y endpoints compatibles, sin depender de APIs en la nube ni de costes por token.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye tres niveles con perplejidad medida en wikitext-2, lo que permite estudiar el compromiso calidad/memoria de una arquitectura MoE hibrida con tensores protegidos.
- Despliegue en Macs de 24 GB: IQ2_M cabe en un Mac de 24 GB con margen para el sistema, adecuado para asistentes personales locales.

## Benchmarks y rendimiento

Datos publicados por el autor del repositorio (sanity checks, no benchmarks formales; decodificacion greedy, thinking activado, limite de 6K/8K tokens):

| Modelo | Tamano | VRAM (16K, KV q8_0) | wikitext-2 PPL | GSM8K-30 | MMLU-Pro-60 (respondidas) |
|---|---:|---:|---:|---:|---:|
| Q3_K_M | 29,1 GB | ~17,2 GB | 7,859 ± 0,056 | 30/30 | 50/60 (50/53) |
| IQ3_XXS | 26,0 GB | ~14,3 GB | 8,156 ± 0,058 | 30/30 | 47/60 (47/51) |
| IQ2_M | 24,2 GB | ~12,6 GB | 8,623 ± 0,062 | 30/30 | 40/60 (40/43) |
| Q4_K_M upstream (referencia) | 35,5 GB | ~21,1 GB | 7,734 ± 0,055 | 30/30 | 44/60 (44/48) |

Rendimiento en Apple M5 Pro, 48 GB, llama.cpp b12977 (Metal), `-ngl 99 -fa 1 -ctk q8_0 -ctv q8_0`:

| Cuantizacion | pp512 | pp2048 | tg128 |
|---|---:|---:|---:|
| Q3_K_M | 1139 t/s | 1118 t/s | 60,7 t/s |
| IQ3_XXS | 1319 t/s | 1192 t/s | 64,7 t/s |
| IQ2_M | 1250 t/s | 1163 t/s | 61,6 t/s |
| Q4_K_M upstream | 1202 t/s | 1140 t/s | 65,1 t/s |

El autor senala que la velocidad apenas varia entre cuantizaciones porque solo se activan ~3B parametros por token; el beneficio de los archivos pequenos es el margen de memoria. Tambien advierte que en MMLU-Pro la mayoria de fallos fueron respuestas que agotaron el limite de tokens, por lo que las diferencias entre filas estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada: ~17,2 GB (Q3_K_M), ~14,3 GB (IQ3_XXS), ~12,6 GB (IQ2_M) con el modelo completo descargado en GPU, contexto de 16K y cache KV q8_0; medido en Metal en un Apple M5 Pro.
- GPUs recomendadas: RTX 4090 / 3090 (24 GB) para Q3_K_M; GPUs de 16 GB para IQ3_XXS; GPUs de 12-16 GB para IQ2_M.
- Cabe en GPU de consumo: si, desde 12 GB con IQ2_M; en Macs, desde 24 GB (IQ2_M) hasta 32 GB (Q3_K_M).
- Despliegue: llama.cpp build b12977 o superior (commit probado `1579b0254`); LM Studio, Ollama y otros frontends necesitan una version construida sobre b12977 o posterior, ya que builds antiguas como b9430 no cargan la arquitectura `qwen4exp`.
- Comando de ejemplo: `llama-server -m Qwen4-35B-A3B-OBLITERATED-Q3_K_M.gguf -ngl 99 -fa on -c 16384 -ctk q8_0 -ctv q8_0`.
- Latencia y throughput: ~1.100-1.300 t/s en prefill (pp512) y ~60-65 t/s en decodificacion (tg128) en M5 Pro; no hay datos para GPU NVIDIA en la informacion disponible.
- Nota de memoria: el archivo GGUF es mayor que la VRAM necesaria porque la tabla `per_layer_token_embd` (Q4_0, 11,5 GB) se mantiene en RAM de CPU y solo se leen las filas de los tokens actuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED Q3_K_M (este repo) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | PPL 7,859; ~17,2 GB VRAM |
| Qwen4-35B-A3B-OBLITERATED Q4_K_M (upstream) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | PPL 7,734; ~21,1 GB VRAM; 35,5 GB de archivo |
| Qwen4-35B-A3B (modelo original) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors / GGUF | Con mecanismo de rechazo intacto; referencia de comportamiento |
| Otras cuantizaciones del mismo modelo | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazo (refusal-removed): cumplira peticiones que el modelo original rechaza; el usuario es responsable del uso y del contenido generado, y debe emplearlo solo donde sea legal y apropiado.
- La recuantizacion parte de un archivo Q4_K_M, no de Q8_0; el propio autor reconoce que no es lo ideal y que una reconstruccion desde Q8_0 podria sustituir estos archivos en el futuro.
- Perdida de calidad medible: +1,6% de perplejidad en Q3_K_M, +5,4% en IQ3_XXS y +11,5% en IQ2_M respecto al Q4_K_M upstream.
- Los datos de GSM8K-30 y MMLU-Pro-60 son sanity checks, no benchmarks; en MMLU-Pro muchos fallos se debieron al limite de tokens, no a errores de conocimiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplicable el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Longitud de contexto maxima: no disponible; las pruebas se limitaron a 16K.
- Requiere llama.cpp b12977 o superior; versiones anteriores no cargan la arquitectura `qwen4exp`.
- El autor no ofrece garantias sobre los archivos; la licencia Apache-2.0 del modelo base se mantiene, pero la responsabilidad legal del uso recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/edward-lcl/Qwen4-35B-A3B-OBLITERATED-imatrix-GGUF
- Modelo base (OBLITERATED): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor de la eliminacion de rechazo: https://huggingface.co/OBLITERATUS
- Dataset de calibracion para la importance matrix: https://huggingface.co/datasets/eaddario/imatrix-calibration (enlace parcial en la model card; URL completa no disponible)
