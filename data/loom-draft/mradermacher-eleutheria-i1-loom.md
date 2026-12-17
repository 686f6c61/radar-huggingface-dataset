# loom-draft/mradermacher-Eleutheria-i1-loom

## Resumen

`loom-draft/mradermacher-Eleutheria-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Eleutheria-i1-GGUF` (concretamente el fichero `Eleutheria.i1-Q4_K_M.gguf`). No es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce pesos GGUF existentes a un runtime especifico de AMD, generado con la herramienta `loom-port` sin intervencion de un LLM en el proceso.

El paquete esta orientado a hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y su interes radica en que permite ejecutar el modelo sobre la pila ROCm/hrx-system con una API compatible con OpenAI (`/v1/chat/completions`). Su estado es de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavia no puede servir estos programas, y las mediciones de rendimiento y de correccion frente a llama.cpp no se han vuelto a medir.

La informacion disponible sobre el modelo subyacente (arquitectura, parametros, datos de entrenamiento) es muy limitada en la model card, que se centra en el empaquetado y en el proceso de generacion de los programas Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen); programas `.loom` y `weights.loom` en el paquete |

Otros datos del paquete: `max_tokens` de salida 4.096, concurrencia de 1 peticion simultanea, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo subyacente: no se indica si es un transformer denso, un MoE o un modelo hibrido, ni el numero de parametros, tokens de entrenamiento, composicion del dataset o si hubo RLHF/DPO. El paquete Loom se limita a generar programas de kernel (`program/*.loom`) y un volcado de pesos (`weights.loom`) a partir del GGUF original, junto con `tokenizer.json` y `llm_config.json`, que contiene la configuracion desde la que se generaron los programas.

La innovacion tecnica relevante en este artefacto no esta en el modelo sino en el runtime: Loom compila el modelo a programas especificos para AMD (ROCm/hrx-system) y expone un servidor compatible con la API de chat completions de OpenAI. El paquete se construyo contra ROCm/hrx-system en la revision `4804a0259e` con backports de runtime de loom-port (commit `c78994a957`), lo que implica que solo funciona con una build de `loom-serve` de esa misma revision.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene, segun la tarjeta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en un Ryzen AI Max+ 395 usando `loom-serve`, util para prototipos de asistente en equipos con GPU integrada AMD sin depender de CUDA.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/mradermacher-Eleutheria-i1-loom` esta previsto para desplegar el modelo desde el gestor de Lemonade, aunque el autor advierte de que la version publicada todavia no puede servir estos programas.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede usarse para resumir o consultar documentos extensos en una sola pasada, siempre que el limite de 4.096 tokens de salida sea suficiente.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye un conjunto de gates de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`, `vision`, `spec`) pensados para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Base para portar otros GGUF a Loom: el flujo documentado (`loom-port` + `loom-fetch`) sirve como plantilla reproducible para empaquetar checkpoints GGUF adicionales en el formato `.loom`.
- Pruebas de inferencia en un unico hilo de ejecucion: al limitar a 1 peticion concurrente, el paquete es adecuado para entornos de desarrollo y validacion donde no se requiere escalado horizontal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento para Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correccion aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible (el checkpoint de origen es un GGUF Q4_K_M, pero no se indica el numero de parametros ni el tamano en disco).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime Loom esta orientado a AMD (`--device=amdgpu://...`).
- Despliegue:
  - Lemonade (`lemonade pull loom-draft/mradermacher-Eleutheria-i1-loom`), aunque el autor advierte de que la version publicada no sirve todavia estos programas.
  - `loom-serve` desde `hrx-loom[hf]==0.3.0` con `loom-fetch` y `--pool_backing=fixed`.
  - Build propia de `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - llama.cpp: no es un formato soportado directamente por este paquete, aunque la tarjeta lo usa como referencia de correccion.
- Latencia y throughput: no disponibles (no se han vuelto a medir).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo subyacente que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un runtime no publicado; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y es necesario compilar `loom-serve` desde un commit concreto.
- Todas las mediciones de rendimiento y los gates de correccion estan sin re-medir en Strix Halo, por lo que no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que impide usar el paquete en escenarios de produccion con carga concurrente.
- Entrada de imagen no soportada por Loom, aunque el modelo original la tenga.
- Tool calling, modo thinking, esfuerzo de razonamiento y comportamiento de muestreo no estan determinados.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo subyacente.
- Licencia MIT declarada en el paquete; no se especifican restricciones adicionales, pero conviene verificar la licencia del checkpoint de origen (`mradermacher/Eleutheria-i1-GGUF`) antes de uso comercial.
- El identificador de modelo en las peticiones (`CVLTAI/Eleutheria`) no coincide con el ID del repositorio, lo que puede causar confusion en integraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Eleutheria-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
