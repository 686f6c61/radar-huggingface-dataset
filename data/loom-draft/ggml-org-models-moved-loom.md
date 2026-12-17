# loom-draft/ggml-org-models-moved-loom

## Resumen

`loom-draft/ggml-org-models-moved-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `phi-2/ggml-model-q8_0.gguf` del repositorio `ggml-org/models-moved`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF existente (Phi-2, cuantizado en Q8_0) al runtime Loom de AMD, orientado a GPUs Strix Halo (gfx1151) y a la API de ROCm/hrx-system.

El modelo subyacente es Phi-2, un transformer de 2.700 millones de parametros desarrollado por Microsoft, conocido por su rendimiento en razonamiento y codigo para su tamano. Este paquete concreto expone ese checkpoint a traves de un servidor compatible con la API de OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con un contexto declarado de 2.048 tokens por peticion y concurrencia de 1.

Su relevancia es fundamentalmente de infraestructura: sirve como banco de pruebas para el ecosistema Loom en hardware AMD Strix Halo, no como una alternativa de modelo de proposito general. El propio autor advierte de que se trata de un "draft runtime" que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir, y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Phi-2, checkpoint GGUF `phi-2/ggml-model-q8_0.gguf`) |
| Parametros totales | 2.700 millones (Phi-2; no se indica desglose en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom`, `weights.loom`, `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: portar el checkpoint GGUF `phi-2/ggml-model-q8_0.gguf` (Phi-2 de Microsoft, transformer denso de 2.700 millones de parametros cuantizado en Q8_0) a programas Loom mediante la herramienta `loom-port`, en el commit `c78994a957`, compilada contra ROCm/hrx-system `4804a0259e` con backports de runtime. El generador se ejecuto sin bucle de LLM ("the generator alone, no LLM in the loop"). No se proporcionan datos sobre el entrenamiento original de Phi-2 (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La innovacion tecnica del paquete es de runtime, no de modelo: genera kernels y programas Loom especificos para el checkpoint, expone un servidor compatible con OpenAI y define un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar su comportamiento frente a llama.cpp sobre el mismo GGUF. En la model card todas estas puertas aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de la API OpenAI-style `/v1/chat/completions` (heredadas del checkpoint Phi-2: razonamiento basico, codigo y matematicas).
- Contexto de 2.048 tokens por peticion y maximo de 2.048 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card.
- Razonamiento / thinking y effort de razonamiento: estado "not determined".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: estado "not determined" (existe una puerta `vision`, pero sin medicion registrada).
- Entrada/salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de integracion del runtime Loom en AMD Strix Halo: usar el paquete para validar que `loom-serve` sirve un GGUF real por la API OpenAI y comparar salidas token a token frente a llama.cpp mediante las puertas `golden` y `compare`.
- Evaluacion de kernels generados: ejecutar `kernel_tests` y la puerta `kl` sobre el checkpoint Q8_0 para medir la fidelidad numerica de los kernels Loom frente a una ejecucion f32 del mismo GGUF.
- Desarrollo de clientes compatibles con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, sirve para probar SDKs y clientes HTTP contra un backend local sin depender de servicios en la nube.
- Banco de pruebas de cuantizacion Q8_0: comparar la calidad de salida del checkpoint Phi-2 en Q8_0 frente a otras cuantizaciones del mismo modelo en el mismo hardware.
- Validacion de memoria fija (`--pool_backing=fixed`) y del modo de espera activa (`completion_spin_ns=4294967295`): util para medir el impacto de estas opciones de runtime en latencia y uso de CPU mientras el trabajo de GPU esta en vuelo.
- Entorno de laboratorio para evaluar la futura integracion en Lemonade: el paquete se puede traer con `lemonade pull loom-draft/ggml-org-models-moved-loom`, aunque el autor advierte de que la version publicada de Lemonade todavia no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que las puertas de correccion no tienen ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; el checkpoint es Phi-2 en Q8_0 (aproximadamente 2.700 millones de parametros a 8 bits, del orden de 3 GB de pesos, cifra estimada y no confirmada en la model card).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las etiquetas y la seccion de rendimiento del paquete.
- Compatibilidad con GPU consumer NVIDIA u otras: no disponible.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete; tambien `lemonade pull loom-draft/ggml-org-models-moved-loom`, aunque el autor advierte de que la version publicada de Lemonade no puede servirlo todavia.
- Nota de runtime: el autor indica que, hasta que una release de `hrx-loom` incluya el commit `c78994a957`, hay que compilar `loom-serve` desde ese mismo commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no se han vuelto a medir en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-models-moved-loom` (este paquete) | 2.700 M (Phi-2, Q8_0) | 2.048 tokens | MIT | Paquete Loom en HF; runtime draft | Port a Loom para Strix Halo; sin mediciones registradas |
| Phi-2 (checkpoint original de Microsoft) | 2.700 M | 2.048 tokens | MIT (segun el repositorio de origen) | Pesos en HF | Modelo base del que deriva este paquete |
| `ggml-org/models-moved` (`phi-2/ggml-model-q8_0.gguf`) | 2.700 M | 2.048 tokens | MIT | GGUF en HF | Checkpoint GGUF exacto que el paquete consume |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- Runtime en estado draft: el autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957`.
- Sin evidencia de correccion registrada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento frente a llama.cpp en Strix Halo.
- Contexto limitado a 2.048 tokens por peticion y concurrencia de 1, lo que restringe casos de uso con documentos largos o cargas concurrentes.
- Tool calling, razonamiento, vision, audio y muestreo figuran como "not determined": no hay garantia de que funcionen.
- Decodificacion especulativa no aplicable.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los inherentes al checkpoint Phi-2 subyacente.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint de origen antes de uso comercial en produccion.
- El paquete esta pensado para evaluacion del runtime Loom en hardware AMD concreto, no como despliegue de produccion de proposito general.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ggml-org-models-moved-loom
- Checkpoint base en Hugging Face: https://huggingface.co/ggml-org/models-moved
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
