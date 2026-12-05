# Myric/Ripple-65B-Preview-APEX-GGUF

## Resumen

Ripple-65B-Preview-APEX-GGUF es un repositorio de cuantizacion publicado por el usuario Myric que contiene un drafter DFlash2 en formato GGUF para el modelo denso Ripple-65B-Preview, desarrollado por ricursiveAI. El repositorio no es una cuantizacion objetivo del modelo de 65B, sino un componente auxiliar de decodificacion especulativa (draft speculative decoding) que acelera la inferencia del modelo principal en hardware con ancho de banda de memoria limitado, como la DGX Spark con GB10 y aproximadamente 273 GB/s de memoria unificada.

El modelo base es un transformer denso de 65B parametros (aunque la metadata real de safetensors del repo indica 4.037.752.064 parametros, dato que corresponde al drafter y no al modelo completo). El drafter incluido tiene 7,6 GB en BF16 y se convierte desde ricursiveAI/Ripple-65B-Preview-DFlash2 con llama.cpp. La relevancia de este repositorio radica en que documenta una receta completa de servicio (llama-server con decodificacion especulativa) y un informe de resultados del benchmark agentico APEX, donde el modelo alcanzo 42/42 suites y 253/253 tests.

La licencia es Apache 2.0 y el repositorio esta etiquetado como compatible con endpoints, orientado a conversacion. No se dispone de informacion sobre el pipeline ni sobre los idiomas soportados en la metadata proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base); drafter DFlash2 con block_size=16, selector_top_k=32, selector_rank=256, target_layers=[1,20,39,58,77] |
| Parametros totales | 4.037.752.064 (segun safetensors del repo, corresponde al drafter); modelo base reportado como 65B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (configuracion de servicio con `-c 65536`) |
| Tipos de cuantizacion | BF16 (drafter); el modelo base se sirve con Q4_K_M de la comunidad; existen Q4_0, Q4_K_M y Q8_0 del drafter en ashbash/Ripple-65B-Preview-DFlash2-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Ripple-65B-Preview es un transformer denso de 65B parametros. El repositorio documenta la arquitectura del drafter DFlash2, un modelo de decodificacion especulativa con bloques de tamano 16, selector de top-k 32, rango de selector 256 y capas objetivo en los indices [1, 20, 39, 58, 77] del modelo principal. El drafter fue convertido desde ricursiveAI/Ripple-65B-Preview-DFlash2 con el script `convert_hf_to_gguf.py` de llama.cpp (build 7d7f02875) usando `--target-model-dir` apuntando al tokenizer de Ripple.

La model card no proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO. Se indica explicitamente que Ripple no es un modelo de canal de razonamiento (reasoning-channel model) y debe servirse y evaluarse con el razonamiento desactivado. La innovacion tecnica destacable es el uso de decodificacion especulativa con drafter DFlash2 para amortizar el coste de ancho de banda del modelo denso: cada pasada del drafter (~8 GB) se reparte entre hasta 16 tokens propuestos, lo que permite multiplicar el throughput en hardware de memoria unificada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Ejecucion de tareas agenticas de multiples pasos: el benchmark APEX se ejecuto con el harness OpenCode 2 y el modelo completo 42/42 suites y 253/253 tests.
- Decodificacion especulativa integrada mediante drafter DFlash2, con verificacion contra los logits del modelo objetivo.
- Servicio compatible con endpoints (tag `endpoints_compatible`).
- Soporte de plantillas Jinja (`--jinja` en llama-server).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.
- El modelo no es de canal de razonamiento; se recomienda desactivar el modo thinking (etiquetas think) durante el servicio.

## Casos de uso

- Servicio de inferencia en hardware de memoria unificada: la receta de llama-server con drafter DFlash2 permite ejecutar un modelo denso de 65B en una DGX Spark (GB10, ~273 GB/s) a 16,9 t/s con n_max 16, frente a 5,4 t/s sin drafter. Adecuado para prototipos y entornos de investigacion con recursos limitados.
- Evaluacion de agentes autonomos: el modelo se uso con el harness OpenCode 2 sobre el pack APEX, lo que lo hace util para reproducir benchmarks agenticos y validar pipelines de evaluacion.
- Generacion conversacional de contexto largo: la ventana de 65.536 tokens permite gestionar conversaciones multi-turno extensas y documentos largos en una sola sesion.
- Aceleracion de pipelines existentes: el drafter GGUF puede integrarse en despliegues llama.cpp ya existentes para reducir la latencia de generacion sin cambiar el modelo objetivo.
- Investigacion en decodificacion especulativa: el repositorio documenta los parches necesarios en llama.cpp (PR #31904) y los bugs de `graph_max_nodes` y `t_layer_inp`, lo que lo convierte en material de referencia para estudiar drafters de bloque 16.
- Despliegue en entornos con cuantizacion Q4_K_M: el modelo base en Q4_K_M (38,8 GB) mas el drafter BF16 (7,6 GB) suman unos 46 GB, viables en equipos con 64 GB o mas de memoria unificada.

## Benchmarks y rendimiento

Resultados del pack APEX (harness OpenCode 2, GB10, ~160 min de tiempo de tarea, 203,6k tokens de entrada / 91,9k de salida):

| Suite | Passed | Tests |
|---|---:|---:|
| general (25) | 25/25 | 25/25 |
| hard (5) | 5/5 | 59/59 |
| frontier (9) | 9/9 | 142/142 |
| tier4a (3) | 3/3 | 27/27 |
| **total** | **42/42** | **253/253** |

Rendimiento de generacion (512 tokens, llama.cpp 7d7f02875):

| Configuracion | Throughput | Aceleracion |
|---|---:|---:|
| sin drafter | 5,4 t/s | 1,0x |
| n_max 4 | 13,7 t/s | 2,5x |
| n_max 8 | 16,3 t/s | 3,0x |
| n_max 16 | 16,9 t/s | 3,1x |

En el bucle completo del benchmark el modelo sostuvo ~8,5 t/s, con una tasa de aceptacion del drafter del 17,0% de las posiciones y una media de 2,7 a 4,7 tokens aceptados por verificacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: modelo base Q4_K_M de 38,8 GB mas drafter BF16 de 7,6 GB, aproximadamente 46 GB en total.
- GPU recomendadas: DGX Spark con GB10 (memoria unificada, ~273 GB/s) es el hardware de referencia documentado; el modelo tambien puede ejecutarse en GPU con suficiente memoria (A100 80 GB, H100) y en CPU.
- Cabe en consumer GPU: no de forma holgada; se requiere al menos 48 GB de memoria para el conjunto Q4_K_M mas drafter. En GPUs de 24 GB no es viable sin cuantizaciones adicionales no documentadas.
- Opciones de despliegue: llama.cpp (llama-server, build 7d7f02875) con `--spec-type draft-dflash --spec-draft-n-max 16`, `-ngl 99 -ngld 99`, `--jinja -c 65536 --fit off`. Requiere aplicar dos parches (PR #31904) para el correcto funcionamiento del drafter.
- Latencia y throughput: 5,4 t/s sin drafter; hasta 16,9 t/s con n_max 16 en generacion de 512 tokens; ~8,5 t/s sostenidos en el benchmark agentico completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ripple-65B-Preview (este repo, drafter) | 65B denso (base); drafter 4,04B | 65.536 | Apache 2.0 | GGUF | Drafter DFlash2 para decodificacion especulativa |
| prithivMLmods/Ripple-65B-Preview-GGUF | 65B denso | no disponible | Apache 2.0 | GGUF | Cuantizacion Q4_K_M del mismo modelo base, publicada tras el merge del PR #31692 |
| ashbash/Ripple-65B-Preview-DFlash2-GGUF | drafter | no disponible | no disponible | GGUF (Q4_0, Q4_K_M, Q8_0) | Mismo drafter en varias cuantizaciones |

No se dispone de informacion sobre modelos alternativos de otros desarrolladores con los que comparar rendimiento en el mismo rango de tamano y tarea.

## Limitaciones y advertencias

- El repositorio contiene un drafter, no el modelo completo; no debe usarse como modelo de lenguaje autonomo ni evaluarse con metricas de perplejidad o KLD.
- Las cuantizaciones GGUF publicadas desde forks previos al merge del PR #31692 (mrfakename, AtomicChat, DevQuasar) generan salida basura (flujos de puntos y saltos de linea) en llama.cpp mainline, tanto en CUDA como en CPU. Es imprescindible usar conversiones posteriores al merge o convertir el BF16 manualmente.
- Se requieren dos parches en llama.cpp (PR #31904): anadir `res->t_layer_inp[il] = inpL;` en `src/models/ricursive.cpp` y ampliar el presupuesto DFLASH de `12×n_tensors` a `48×n_tensors` (minimo 4096) en `src/llama-context.cpp::graph_max_nodes`. Sin ellos, la decodificacion aborta o falla la reserva del contexto del drafter.
- La opcion `--fit off` es necesaria para evitar bugs de medicion de `--fit`/`ctx_other` (#31610/#31643).
- Ripple no es un modelo de canal de razonamiento; debe servirse con el razonamiento desactivado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes derivados deben verificarse individualmente.
- El rendimiento depende fuertemente del ancho de banda de memoria; en GPUs con mayor ancho de banda el beneficio del drafter puede ser distinto al documentado en GB10.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Ripple-65B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter original: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Drafter GGUF alternativo: https://huggingface.co/ashbash/Ripple-65B-Preview-DFlash2-GGUF
- Cuantizacion Q4_K_M del modelo base: https://huggingface.co/prithivMLmods/Ripple-65B-Preview-GGUF
- Pack de benchmarks APEX: https://huggingface.co/Myric/apex-quant-benchmarks
- PR de llama.cpp #31692: https://github.com/ggml-org/llama.cpp/pull/31692
- PR de llama.cpp #31904: https://github.com/ggml-org/llama.cpp/pull/31904
