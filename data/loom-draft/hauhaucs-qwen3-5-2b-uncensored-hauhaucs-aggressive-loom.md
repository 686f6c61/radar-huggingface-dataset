# loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`. El modelo subyacente es un derivado de Qwen3.5 de 2.000 millones de parametros, ajustado por el usuario HauhauCS para eliminar los filtros de rechazo del modelo original ("uncensored") y con un estilo de respuesta marcado como "aggressive". El paquete lo publica el usuario `loom-draft` y esta orientado a la ejecucion sobre GPUs AMD mediante el runtime `hrx-loom`.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeno (2B) y cuantizado en Q4_K_M, apto para equipos con recursos limitados; por otro, documenta un formato de empaquetado experimental (Loom) con un runtime en estado de borrador que, segun la propia model card, todavia no puede servirse con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde un commit concreto.

El paquete incluye medidas de rendimiento comparativas frente a llama.cpp ROCm sobre AMD Strix Halo a 85 W, con ganancias de entre el 4 % y el 71 % segun la metrica, pero no aporta ninguna evidencia de correccion (pruebas de kernel, comparacion golden frente a llama.cpp) ni datos sobre tool calling, razonamiento o multimodalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5; la model card no detalla la arquitectura) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo: se limita a indicar que empaqueta el GGUF `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` sin modificarlo, generado con `loom-port` en el commit `85a695125d` y sin ningun LLM en el bucle de generacion. El modelo base es un fine-tune de Qwen3.5-2B realizado por HauhauCS, cuyo objetivo declarado en el nombre es eliminar los mecanismos de rechazo ("uncensored") y adoptar un tono "aggressive". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: Loom compila programas especificos para el checkpoint y los ejecuta sobre GPUs AMD a traves de `hrx-system`. La model card indica que el paquete se construyo contra `ROCm/hrx-system` en el commit `cffb8e5e85` con backports de runtime de `loom-port`, y advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas. Como alternativa, indica compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida configurado en el preset (`max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento o modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom, aunque la model card senala que el modelo upstream si la soporta.
- Entrada y salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el modelo cabe en un unico archivo Q4_K_M de 2B y se sirve con `loom-serve` sobre `amdgpu://`, por lo que es viable para prototipos de chat en hardware de consumo o en equipos Strix Halo sin depender de CUDA.
- Evaluacion del runtime Loom frente a llama.cpp: el paquete incluye medidas reproducibles (decode y prefill a distintos tamanos de contexto) y un `info.json` con los datos brutos, lo que permite validar el rendimiento de Loom en un caso concreto antes de adoptarlo.
- Procesamiento de documentos de hasta 32k tokens: las medidas de prefill a 8k, 16k y 32k (6.356,9; 5.334,8 y 4.272,5 tok/s respectivamente en Strix Halo) lo hacen adecuado para tareas de resumen o extraccion sobre textos largos cuando la latencia de prefill es el cuello de botella.
- Integracion en pipelines con API compatible con OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin adaptadores propios, util para pruebas de integracion en entornos de desarrollo.
- Experimentacion con modelos sin filtros de rechazo: al tratarse de un fine-tune "uncensored", puede emplearse en investigacion sobre comportamiento de modelos alineados y no alineados, siempre que se respete la licencia MIT y se asuma la ausencia de garantias de seguridad.
- Banco de pruebas de cuantizacion Q4_K_M en 2B: permite medir el impacto de la cuantizacion de 4 bits en un modelo pequeno y comparar la calidad de salida frente a versiones sin cuantizar del mismo fine-tune.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento del runtime (throughput), no de calidad del modelo. Se midieron en AMD DevLab Dispatch Strix Halo a 85 W comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 141,9 | +10 % |
| Decode, contexto de 2k | 135,0 | +11 % |
| Decode, contexto de 32k | 106,8 | +4 % |
| Prefill, documento de 1k | 6.599,5 | +71 % |
| Prefill, documento de 2k | 6.118,5 | +54 % |
| Prefill, documento de 8k | 6.356,9 | +56 % |
| Prefill, documento de 16k | 5.334,8 | +38 % |
| Prefill, documento de 32k | 4.272,5 | +23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card indica que las puertas de correccion `kernel_tests` (pruebas unitarias de los kernels generados frente a implementaciones de referencia) y `golden` (comparacion de tokens greedy y top-5 log-probs frente a llama.cpp sobre el mismo GGUF) no tienen evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 2B ocupa del orden de 1,5 GB de pesos, pero la model card no publica el consumo real del preset Loom.
- GPU recomendadas: el paquete esta construido para GPUs AMD mediante `amdgpu://`; las medidas se tomaron en AMD Strix Halo (runner X2-LA03-S01-D07) a 85 W.
- Compatibilidad con GPU de consumo: no confirmada; el runtime depende de ROCm y de `hrx-loom`, por lo que no se indica soporte en GPUs NVIDIA ni en GPUs AMD de escritorio concretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`), aunque la model card advierte de que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Latencia y throughput: 141,9 tok/s de decode con prompt corto, 106,8 tok/s a 32k de contexto y hasta 6.599,5 tok/s de prefill con documento de 1k, medidos en Strix Halo a 85 W con espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`pool_backing=fixed`).
- Concurrencia: una sola peticion simultanea segun el preset; la fila de 4 streams figura como no medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom | 2B | 40.960 tokens (preset Loom) | Loom (`.loom` + `model.json`) | MIT | 126 descargas, 0 likes; runtime en estado de borrador |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive | 2B | no disponible | GGUF (Q4_K_M) | MIT | Modelo base del paquete |
| Qwen3.5-2B (modelo original de Qwen) | 2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad para ninguno de los tres, por lo que la comparativa se limita a parametros, formato y licencia. El paquete Loom no modifica los pesos del GGUF base: la unica diferencia respecto al modelo de HauhauCS es el formato de empaquetado y el runtime de ejecucion.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d` contra `ROCm/hrx-system` en `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia, y la model card exige compilar `loom-serve` manualmente.
- Sin evidencia de correccion: las puertas `kernel_tests` y `golden` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la de llama.cpp sobre el mismo GGUF.
- Modelo "uncensored": el fine-tune base elimina los filtros de rechazo y adopta un estilo "aggressive"; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales y puede producir contenido inapropiado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad ni de fidelidad factual.
- Capacidades no determinadas: tool calling, razonamiento, muestreo y audio figuran como "not determined" en la model card.
- Multimodalidad limitada por el runtime: el modelo upstream admite entrada de imagen, pero Loom no la soporta.
- Concurrencia limitada a una peticion simultanea en el preset.
- Licencia MIT: permite uso comercial, pero no incluye garantias ni condiciones de seguridad sobre el contenido generado.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Las medidas de rendimiento se tomaron en un unico tipo de hardware (AMD Strix Halo a 85 W) y los propios runners cambian entre sesiones, segun la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Herramienta `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50561998838
