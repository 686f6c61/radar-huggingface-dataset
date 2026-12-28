# gzmo/Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF

## Resumen

Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF es una cuantizacion GGUF optimizada del modelo Qwen/Qwen3.5-9B, publicada por el usuario gzmo. El autor la presenta como una version "Pareto-optimal" de 7,53 GiB que conserva intacta la cabeza de prediccion multitoken (MTP, tensores `blk.32.*` / `mtp.layers.0.*`), algo que, segun la model card, se pierde silenciosamente en el proceso estandar de fusion y guardado de Hugging Face.

La relevancia del artefacto esta en su enfoque conjunto: fusion de cuatro LoRAs especializadas mediante un merge QR de rango bajo (`TSV-M`) con blanqueado de Procrustes, cuantizacion mixta guiada por `imatrix` de cuatro ejes (tensores sensibles en `Q8_0` y FFN en `Q5_K_M`) y decodificacion especulativa con `draft-mtp`. Todo ello orientado a IA en el borde ("edge-ai") y a eficiencia energetica medida con telemetria NVML.

El modelo es solo un artefacto de inferencia (no un entrenamiento nuevo): se apoya en el base Qwen3.5-9B de 9.197.093.888 parametros, con licencia Apache-2.0 y soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de Qwen3.5-9B (con capas de atencion y tensores `ssm_*` por estado, segun el inventario de cuantizacion) + cabeza MTP multitoken conservada |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion (evaluado hasta 16K en RULER/NoLiMa) |
| Tipos de cuantizacion | GGUF mixta: `Q8_0` en `blk.32.*` (MTP), `attn_*`, `ssm_*`, `token_embd` y `output`; `Q5_K_M` en FFN con `imatrix` de 4 ejes (unica receta publicada) |
| Idiomas soportados | Ingles (declarado: `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Wave10SDPOTSVM-MTPQ8-FFNQ5KM-imatrix.gguf`, 7,53 GiB) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo desde cero, sino que parte de Qwen/Qwen3.5-9B y le aplica un procedimiento de fusion y cuantizacion en tres fases. Primero, el autor parte de cuatro LoRAs de rango `r=16` entrenadas sobre la misma base: `w4_sftrpo` (SFT+RPO multidominio), `w4_coding` (RLVR de codigo), `w5_sftrpo` (SFT+RPO dirigido) y `w10_sdpo` (SDPO sobre trazas `bwrap` en vivo). El solapamiento entre subespacios se declara casi ortogonal, con `|cos(v1_i, v1_j)|` entre 0,0117 y 0,0168.

Despues se aplica un merge QR exacto de rango bajo (`TSV-M`) con blanqueado de Procrustes: 248 tensores de adaptador fusionados en 21 s de CPU con un error maximo absoluto de 8,11e-05, mientras se copian literalmente los 527 tensores no LoRA, incluida la cabeza MTP (`mtp.layers.0.*`). Por ultimo se cuantiza con `imatrix` de cuatro ejes, fijando `Q8_0` en los tensores sensibles y `Q5_K_M` en el FFN. El autor declara cero fuga sobre los conjuntos de evaluacion sellados, verificado con solapamiento de 13-gramas y fijado en `pareto_ledger_v2.json` (sha256 `82faae32…`). La innovacion destacable es la conservacion verificada de la cabeza MTP tras el merge, que habilita decodificacion especulativa `draft-mtp` con el servidor `llama.cpp`.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento matematico y resolucion de problemas de nivel escolar y competitivo (evaluado en GSM8K, MATH-500 y AIME 24/25).
- Generacion de codigo y reparacion de codigo en un turno con `bwrap`, evaluada en HumanEval y MBPP.
- Tool calling / function calling, evaluado con BFCL (93,5% de acierto segun el autor).
- Contexto largo: 98% en RULER/NoLiMa 16K segun la model card.
- Decodificacion especulativa multitoken mediante la cabeza MTP intacta (`--spec-type draft-mtp`, `K=2` o `K=4`).
- Uso en agentes e inferencia en el borde con optimizacion energetica medida por NVML.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito, ni etiquetas think en la informacion proporcionada.

## Casos de uso

- Servicio conversacional de baja latencia en el borde: con `-np 1` y `K=4` el autor reporta 201,4 tok/s y 0,51 s por tarea, util para asistentes locales en equipos de un solo usuario.
- Despliegue de alto rendimiento por lotes: con `-np 8` y `K=2` alcanza 551,9 tok/s y 35,40 J por intento, adecuado para procesar peticiones concurrentes en una sola GPU de 16 GiB.
- Generacion y reparacion de codigo asistida: los 83,54% en HumanEval con reparacion `bwrap` permiten integrar el modelo en bucles de correccion automatica de codigo en CI.
- Agentes con llamadas a herramientas: el 93,5% en BFCL lo hace apto para orquestacion de funciones en asistentes de automatizacion.
- Razonamiento sobre documentos largos: el 98% en RULER/NoLiMa 16K respalda tareas de recuperacion y seguimiento de instrucciones con contextos de hasta 16K.
- Despliegue energetico con telemetria: el dataset `gzmo/sovereign-edge-nvml-telemetry` y las cifras de correct/kJ son directamente utiles para estudios de eficiencia de inferencia en hardware de consumo.
- Inferencia en paralelo de datos en dos GPUs: el autor reporta 999,0 tok/s agregados con `2× RTX 5070 Ti`, apto para granjas de inferencia en el borde.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| ext-bench (HumanEval + MBPP + BFCL + GSM8K, n=2.140) | 4-Axis Combined Accuracy | 89,53% |
| BFCL Tool-Calling (n=400) | Accuracy | 93,50% |
| HumanEval Solo + repair `bwrap` en 1 turno (n=164) | Accuracy | 83,54% |

Competicion declarada en el resumen del autor (tarjeta de modelo):

| Configuracion | ext-bench (n=2.140) | Energia por intento | Throughput | Eficiencia |
|---|---|---|---|---|
| Qwen3.5-9B-Q8_0 (base) | 85,46% | 415,7 J | — | 2,165 correct/kJ |
| Este GGUF (`-np 1`, `mtp K=4`) | 89,53% | 99,9–102,6 J | 201,4 tok/s | 9,263 correct/kJ |
| Este GGUF (`-np 8`, `mtp K=2`) | 89,53% | 35,40 J | 551,9 tok/s | 27,545 correct/kJ |
| DP en dos GPU (`2× -np 8`) | 89,53% | 36,30 J | 999,0 tok/s | 25,479 correct/kJ |

Evaluacion sin saturacion declarada por el autor (`n=912`, NVML aislado):

| Conjunto | Aciertos / Total | Tasa | Energia media |
|---|---:|---:|---:|
| MATH-500 L4–L5 | 148 / 262 | 56,49% | 401,2 J |
| AIME 24/25 | 4 / 60 | 6,67% | 814,9 J |
| LiveCodeBench v5/v6 | 87 / 342 | 25,44% | 366,2 J |
| BigCodeBench-Hard | 7 / 148 | 4,73% | 163,4 J |
| RULER/NoLiMa 16K | 98 / 100 | 98,00% | 600,5 J |
| Combinado | 344 / 912 | 37,72% | 398,6 J |

El autor declara que el modelo empata estadisticamente con el `Q8_0` completo de 9,11 GiB (89,67%, p = 0,461) y gana +4,07 pp a Qwen3.5-9B-Q8_0 de serie (p < 10⁻¹⁰).

## Requisitos de hardware

- VRAM estimada: el archivo pesa 7,53 GiB; con la cache KV configurada por el autor (`-ctk q8_0 -ctv q4_0`) cabe comodamente en una GPU de 16 GiB. No hay cifra oficial de VRAM total medida en la informacion proporcionada.
- GPU recomendadas segun el autor: RTX 5070 Ti 16 GiB (medida directa); configuración en paralelo de datos con 2× RTX 5070 Ti.
- Cabe en GPU de consumo: si, segun la configuración validada en una 16 GiB.
- Opciones de despliegue: llama.cpp / `llama-server` (comandos verificados proporcionados), GROQ/TSVM no mencionados; no se citan vLLM, TGI ni Ollama.
- Latencia y throughput declarados: 0,51 s/tarea (`-np 1`, `K=4`), 0,185 s/tarea (`-np 8`, `K=2`) y 0,1019 s/tarea en la configuración dual-GPU.
- Nota: no se han publicado requisitos para GPU de datacenter (A100, H100) ni cifras de memoria para cuantizaciones mas agresivas.

## Comparativa con modelos similares

El autor solo compara con el propio Qwen3.5-9B-Q8_0; no hay comparativa oficial contra otros modelos.

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|
| Este GGUF (Qwen3.5-9B Wave10, 7,53 GiB) | 9.197.093.888 | hasta 16K evaluado | 89,53% ext-bench; 93,5% BFCL; 83,54% HumanEval | Apache-2.0 |
| Qwen3.5-9B-Q8_0 | 9.197.093.888 | no disponible | 85,46% ext-bench | Apache-2.0 (base) |
| Dory2.0-4B (`L=4`) | no disponible | no disponible | 3,26× mas energia que este en la prueba del autor | no disponible |
| Bolt-E4B | no disponible | no disponible | comparado en la prueba del autor, sin valores | no disponible |

No disponible informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- `ext-bench` esta practicamente saturado en torno al 90%, por lo que las diferencias de pocos puntos porcentuales no son discriminatorias.
- Rendimiento bajo en pruebas dificiles segun el propio autor: AIME 24/25 con 6,67%, BigCodeBench-Hard con 4,73% y LiveCodeBench v5/v6 con 25,44%.
- Solo declara soporte en ingles; no hay evaluacion multilingue publicada.
- Los benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Advertencia del autor: no aplicar un ajuste fino posterior con Cross-Entropy dura sobre la cabeza MTP (`blk.32.*`) con conjuntos SFT pequenos, porque colapsa la tasa de aceptacion del borrador y provoca una regresion energetica de 2×.
- Verificar los terminos de licencia del modelo base Qwen/Qwen3.5-9B antes de despliegues comerciales, aunque el artefacto declara Apache-2.0.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo transformador generativo de 9B, debe validarse en dominios criticos.
- Las cifras de energia y throughput dependen de la configuracion exacta de `llama-server` y del hardware declarado por el autor (RTX 5070 Ti); no son extrapolables sin medicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gzmo/Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF
- Sitio del autor: https://www.gzmo.at
- Espacio de demostracion: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Dataset declarado: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
