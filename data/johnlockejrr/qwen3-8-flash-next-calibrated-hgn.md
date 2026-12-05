# johnlockejrr/Qwen3.8-Flash-Next-calibrated-HGN

## Resumen

Qwen3.8-Flash-Next-calibrated-HGN es un paquete de pesos cuantizados en formato nativo Halogen `.hgn`, derivado del modelo base Qwen/Qwen3.8-Flash-Next de Alibaba Qwen en su snapshot oficial BF16. Lo publica el usuario johnlockejrr (no el equipo oficial de Qwen) y su proposito es servir de checkpoint listo para montar en el runtime halogen-flash-server. Se trata de una cuantizacion GPTQ de los expertos enrutados con precision I4R, guiada por matrices Hessianas por experto calculadas sobre aproximadamente 920 000 tokens de calibracion multdominio.

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen 3.8, con cabeza MTP (multi-token prediction) embebida, torre de vision y tabla n-gram auxiliar. Este paquete concreto no es un modelo nuevo ni un fine-tune: solo cambia la seleccion de codigos de los expertos enrutados respecto al pack estandar v2 del mismo autor, manteniendo identicas las politicas de HT, Q4C-P, vision y n-gram.

Es relevante porque demuestra un flujo de compresion de un MoE grande a un formato propietario de ~111 GiB descargables, con verificacion de procedencia criptografica, y porque su evaluacion interna en tool-eval-bench (95,3 ± 1,5, Pass^3 del 91,3 %) sugiere que la calibracion Hessiana preserva el comportamiento de tool calling pese a la cuantizacion agresiva. No obstante, sus pesos no cargan en Transformers, vLLM ni llama.cpp: solo funcionan en Halogen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP embebido y torre de vision (base Qwen3.8-Flash-Next) |
| Parametros totales | no disponible (repo de 118,8 GB; payload `model.hgn` ~63 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | I4R en expertos enrutados (GPTQ calibrado), HT, Q4C-P; pesos BF16 de origen |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | Halogen `.hgn` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen 3.8, que incorpora una cabeza de prediccion multi-token (MTP) integrada en el checkpoint principal —no existe un `mtp.hgn` separado—, una torre de vision opcional y una tabla de lookup n-gram de ~48 GiB que el runtime requiere junto al checkpoint. El paquete incluye ademas el tokenizador y la plantilla de chat extraidos del snapshot BF16 original (131 shards).

La conversion se realizo con la herramienta `bf16-to-hgn` 0.1.0 (build CUDA, arch 86), perfil v2, calidad `calibrated`, politica `bf16-hgn-v2-calibrated-gptq-i4r-v1` y damping `--gptq-percdamp 1.0`. La calibracion consistio en un sidecar de Hessianas por experto en bloque diagonal (block_size 128, formato version 1) sobre ~920 000 tokens (449×2048) de una mezcla multdominio (PerfectBlend, RazorCal, WikiText y dialogo). Solo se recalibraron los expertos "calientes" con suficientes tokens enrutados; los expertos frios o con menos de 256 tokens enrutados caen al esquema Optimal sin calibracion. La verificacion (`verify`) reporto `provenance_attested: true`, con re-hash del indice del sidecar y de los ficheros de bloque contra el manifiesto. No es una afirmacion de equivalencia BF16: el objetivo calibrado es el error de salida ponderado por Hessiana en expertos I4R, no la perplejidad.

## Capacidades

- Generacion de texto y razonamiento propios del modelo base Qwen3.8-Flash-Next (no verificadas de forma independiente en esta ficha).
- Tool calling y function calling: evaluado en el banco interno `tool-eval-bench` con puntuacion de 95,3 ± 1,5 y Pass^3 del 91,3 % (86 despliegues).
- Razonamiento multi-paso y uso como agente, segun el diseno del modelo base.
- Vision: torre de vision incluida en `qwen38-flash-next-vision.hgn` (~0,84 GiB), activable con `HALOGEN_VISION_TOWER=1`.
- Prediccion multi-token (MTP) para decodificacion especulativa, embebida en `model.hgn`.
- Tabla n-gram de lookup para aceleracion de decodificacion (requerida por el runtime).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de agentes con tool calling en produccion: el pack esta pensado para montarse en halogen-flash-server y servir una API compatible, con un rendimiento validado en tool-eval-bench (Pass^3 del 91,3 %), lo que lo hace adecuado para pipelines de agentes que invocan funciones externas de forma repetida.
- Inferencia de un MoE grande en hardware de memoria unificada: al ocupar ~63 GiB residentes mas la tabla n-gram mapeada en memoria, encaja en hosts tipo Strix Halo con memoria unificada, permitiendo servir un modelo de escala grande sin GPUs discretas de gama alta.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de la calibracion Hessiana por experto frente al pack estandar v2 del mismo autor, ya que ambos comparten politica salvo en los codigos I4R.
- Reproduccion de pipelines de conversion: el `conversion-manifest.json` y el `sha256.txt` permiten auditar la procedencia y repetir el proceso con `bf16-to-hgn`, lo que sirve para validar flujos de compresion en entornos de investigacion.
- Tareas multimodales ligeras: con la torre de vision activada, el pack puede emplearse para descripcion de imagenes o respuesta a preguntas visuales, aunque el coste de memoria adicional es minimo (~0,84 GiB).
- Benchmarking de latencia y throughput en Halogen: util para equipos que evaluen el runtime halogen-flash-server frente a vLLM o llama.cpp en cargas de tool calling, dado que el pack incluye MTP y n-gram para decodificacion especulativa.

## Benchmarks y rendimiento

Unica evaluacion publicada en la model card, sobre el banco interno `tool-eval-bench` en modo greedy (temperature 0):

| Run | Score | Pass^3 | Deploy |
|---|---|---|---|
| `calibrated-temp0` (este pack) | 95,3 ± 1,5 | 91,3 % | 86 |
| `thinkingcap-temp0` (referencia en el mismo banco) | 96,0 ± 0,0 | 94,2 % | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte que para benchmarks a temperatura 0 en Halogen conviene usar `--parallel 1`, ya que una concurrencia mayor puede provocar fallos en `k_argmax_part`.

## Requisitos de hardware

- Descarga total: ~111 GiB (63 GiB de `model.hgn` + 48 GiB de tabla n-gram + 0,84 GiB de vision + tokenizer y metadatos).
- Checkpoint residente en memoria: ~63 GiB, mas espacio para la tabla n-gram mapeada en memoria y la KV cache del runtime.
- Clase de hardware recomendada: host dedicado con memoria unificada de gran capacidad (el autor cita explicitamente Strix Halo como clase de despliegue), no una GPU consumer convencional.
- GPU discretas: no disponible; el modelo no cabe en GPUs consumer de 24 GB ni en configuraciones tipicas de 48 GB sin particionado no documentado.
- Despliegue: exclusivamente mediante halogen-flash-server (contenedor Podman, dispositivos `/dev/kfd` y `/dev/dri`, `--ipc=host`, `--ulimit memlock=-1:-1`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-calibrated-HGN (este) | no disponible (MoE) | no disponible | Halogen `.hgn` | qwen-community-1.0 | halogen-flash-server |
| johnlockejrr/Qwen3.8-Flash-Next-HGN (pack estandar v2) | identicos al base | no disponible | Halogen `.hgn` | qwen-community-1.0 | halogen-flash-server |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | identicos al base | no disponible | safetensors BF16 | qwen-community-1.0 | Transformers, vLLM, etc. |

La diferencia entre el pack calibrado y el estandar v2 se limita a los codigos I4R de los expertos enrutados; HT, Q4C-P, vision y n-gram son identicos. Frente al BF16 original, el pack calibrado reduce el espacio en disco y memoria a costa de una perdida de precision no medida en perplejidad. No se dispone de datos de rendimiento del pack estandar v2 ni del BF16 original en el mismo banco para una comparacion cuantitativa.

## Limitaciones y advertencias

- Los pesos solo cargan en halogen-flash-server o un runtime Halogen equivalente; no funcionan en Transformers, vLLM, llama.cpp ni Ollama.
- El autor declara explicitamente que no es una afirmacion de equivalencia BF16: el objetivo calibrado es el error ponderado por Hessiana en expertos I4R, no la perplejidad, por lo que la fidelidad respecto al modelo original no esta cuantificada.
- Los expertos frios o con menos de 256 tokens enrutados usan codigos Optimal sin calibracion, lo que puede introducir degradacion desigual entre expertos.
- El benchmark publicado es interno (`tool-eval-bench`) y no esta estandarizado; no hay MMLU, HumanEval ni GSM8K para contextualizar.
- La licencia `qwen-community-1.0` impone restricciones de uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en produccion; el campo `license` de la model card figura como `other`.
- El repositorio es de un tercero (johnlockejrr), no oficial de Qwen; la trazabilidad depende del manifiesto de conversion y del `sha256.txt`, no de una publicacion oficial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar cargas multilingues o de contexto largo con garantias.
- El uso de `--parallel` mayor que 1 en benchmarks a temperatura 0 puede provocar fallos en `k_argmax_part`, lo que sugiere inestabilidad del runtime bajo concurrencia alta.
- El comando de descarga de la model card contiene una errata en el nombre del repositorio (`Qwen3.8-Flash-Next-calibratedHGN` sin guion), que debe corregirse al invocar `hf download`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen3.8-Flash-Next-calibrated-HGN
- Pack hermano estandar v2: https://huggingface.co/johnlockejrr/Qwen3.8-Flash-Next-HGN
- Modelo base BF16: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
