# Kawlyn/hermes-4-14b-q4_k_m-loom

## Resumen

Hermes 4 14B (Q4_K_M) empaquetado como Loom (`hrx-loom v0.3.0`) es un artefacto de distribucion, no un modelo nuevo: contiene la configuracion y los metadatos necesarios para ejecutar Hermes 4 14B en cuantizacion Q4_K_M sobre una AMD Radeon RX 9070 XT (16 GB de VRAM, arquitectura RDNA4, `gfx1201`). Los pesos no se alojan en este repositorio: se descargan del GGUF de referencia de `bartowski/NousResearch_Hermes-4-14B-GGUF` (9,00 GB, revision fijada por commit y SHA-256).

El modelo subyacente es Hermes 4 14B de Nous Research, derivado de la familia Qwen3, orientado a generacion de texto, razonamiento y uso de herramientas. El paquete resuelve un problema operativo concreto: servir ese GGUF en GPUs AMD consumer con un servidor (`loom-serve`) y una integracion con Lemonade Server, sin depender de la pila ROCm de `llama.cpp`.

Su relevancia radica en los datos medidos por el autor: en el preset `chat-16gb` (contexto de 27648 tokens, `rows=4`, `prefill=1024`), Loom carga en frio en 2,55 s frente a 64,1 s de `llama.cpp` ROCm `b12973`, y sostiene entre 49,6 y 61,7 tok/s de decodificacion frente a 31,9-54,4 tok/s del backend de referencia, con un TTFT de 35,0 ms en el caso `short` frente a 66,7 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (arquitectura del modelo base; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 14B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 27648 tokens en el preset `chat-16gb` |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`NousResearch_Hermes-4-14B-Q4_K_M.gguf`, 9,00 GB); el repo solo contiene el paquete Loom y metadatos |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo: no hay datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF, DPO u otra etapa de alineamiento. La unica informacion tecnica disponible es la del paquete de despliegue: `hrx-loom v0.3.0`, libreria `hrx-loom`, con soporte de `loom-serve`, presets de memoria (`chat-16gb`), slab de estado (`state_slab_bytes=4mib`), slab de pesos (`weight_slab_bytes=64mib`) y backend `amdgpu://` con `completion_spin_ns`.

El modelo base integra las etiquetas `qwen3` y `hermes`, lo que apunta a una derivacion sobre Qwen3, pero la model card no aporta detalles de atencion, decodificacion especulativa ni innovaciones internas. El valor tecnico anadido esta en el runtime: prefill, decodificacion y carga en frio medidos frente a `llama.cpp` ROCm, con ganancias de hasta 25,1x en tiempo de arranque.

## Capacidades

- Generacion de texto y razonamiento segun el modelo base Hermes 4 14B (Qwen3): no hay detalle en la model card sobre modos de pensamiento.
- Uso de herramientas y function calling: capacidad esperable de la familia Hermes, aunque no se documenta explicitamente en la informacion disponible.
- Razonamiento multi-paso y flujos de agente: no documentado en la model card.
- Generacion de codigo: no documentado; en los benchmarks se incluye un caso `code` de rendimiento del servidor, no una evaluacion de calidad de codigo.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio esta vacio).
- Capacidades especiales (vision, audio): no disponibles; el pipeline es `text-generation`.
- Integracion de despliegue: `lemonade pull` y `loom-serve`, con opciones de workers y presupuesto de memoria.

## Casos de uso

- Inferencia local en GPU AMD consumer: ejecutar Hermes 4 14B Q4_K_M en una RX 9070 XT de 16 GB con el preset `chat-16gb` y `--memory_bytes=15000000000`, sin configurar manualmente la pila ROCm.
- Servicio de chat con ventana amplia: con 27648 tokens de contexto, atender conversaciones multi-turno largas, analisis de documentos extensos o resumenes largos en local.
- Inferencia de codigo asistida en local: usar el caso de prefill `code` (1325,3 tok/s de prefill y 61,3 tok/s de decodificacion en Loom) para autocompletado y generacion de codigo con baja latencia inicial (35,5 ms de TTFT).
- Procesado de prompts de 1k a 8k tokens: el prefill se mantiene en 3294,6 tok/s para 1k y 3126,9 tok/s para 8k, adecuado para tareas de clasificacion, extraccion o resumen con entradas largas.
- Generacion de respuestas largas en tiempo casi constante: en el caso `2k_dec`, 57,1 tok/s de decodificacion con TTFT de 569,1 ms, util para informes o articulos generados en local.
- Agentes locales con multiples pasos: combinar prefill rapido (hasta 3593,7 tok/s en `2k_dec`) con `--workers=8` para iteraciones cortas de prompt-respuesta con uso de herramientas.
- Punto de exposicion local en red interna: `--listen=127.0.0.1:8080` con estado y pesos en slabs definidos, para integrarlo con clientes en el mismo host.
- Entorno de investigacion con reproducibilidad: descarga fijada por revision de commit y verificacion por SHA-256, sin rehostear pesos.

## Benchmarks y rendimiento

Preset `chat-16gb` (`ctx=27648`, `rows=4`, `prefill=1024`), RX 9070 XT, Loom frente a `llama.cpp` ROCm `b12973`. Carga en frio: 2,55 s (Loom) frente a 64,1 s (25,1x mas rapido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 35,0 | 66,7 | 61,7 | 31,9 | 971,6 | 509,5 |
| `essay` | 35,6 | 144,4 | 61,7 | 50,7 | 1151,3 | 284,0 |
| `code` | 35,5 | 94,5 | 61,3 | 54,4 | 1325,3 | 497,4 |
| `1k_pp` | 313,8 | 463,8 | 59,9 | 52,9 | 3294,6 | 2229,2 |
| `2k_dec` | 569,1 | 943,3 | 57,1 | 52,2 | 3593,7 | 2168,0 |
| `8k_pp` | 2569,3 | 3754,7 | 51,0 | 47,1 | 3126,9 | 2139,7 |
| `8k_dec` | 2305,1 | 4179,1 | 49,6 | 47,7 | 3490,9 | 1925,5 |

No se han publicado resultados de calidad en benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: GPU objetivo de 16 GB (RX 9070 XT) con presupuesto de memoria configurado en `--memory_bytes=15000000000`; el GGUF Q4_K_M ocupa 9,00 GB en disco.
- GPU recomendadas: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4) es el objetivo declarado. Otras GPU AMD o NVIDIA: no disponibles en la documentacion.
- GPU consumer: disenado explicitamente para GPU consumer AMD de 16 GB; no cabe en GPUs de 8 GB por el presupuesto de memoria y el contexto de 27648 tokens.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/hermes-4-14b-q4_k_m-loom`) y `loom-serve` con el preset `chat-16gb`, con `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, `--listen=127.0.0.1:8080` y `--workers=8`. No se mencionan vLLM, Ollama ni TGI para este paquete.
- Latencia: TTFT de 35,0-35,6 ms en casos cortos, 313,8 ms para 1k de prefill, 569,1 ms en `2k_dec`, 2569,3 ms en `8k_pp`.
- Throughput: 49,6-61,7 tok/s de decodificacion; 971,6-3593,7 tok/s de prefill segun el caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes 4 14B Q4_K_M Loom (este paquete) | 14B | 27648 (preset `chat-16gb`) | 51,0-61,7 tok/s dec; 971,6-3593,7 tok/s pp en RX 9070 XT | Apache 2.0 | Paquete `hrx-loom`; pesos en `bartowski/NousResearch_Hermes-4-14B-GGUF` |
| `llama.cpp` ROCm `b12973` + mismo GGUF | 14B | no indicado | 31,9-54,4 tok/s dec; 284,0-2229,2 tok/s pp en la misma GPU | Apache 2.0 (modelo) | Backend general; no es un paquete de modelo |
| Hermes 4 14B GGUF (bartowski, Q4_K_M) | 14B | no indicado | no disponible | Apache 2.0 | Repositorio de pesos GGUF |
| Otros modelos de 14B en Q4_K_M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no almacena pesos: si el repositorio de `bartowski` cambia o desaparece, el despliegue depende de la revision fijada por commit y del SHA-256 indicado.
- El rendimiento medido corresponde exclusivamente a una RX 9070 XT con el preset `chat-16gb`; no hay datos para otras GPU, otros presets ni otros tamaños de contexto.
- Los benchmarks son de timeframe de servidor (TTFT, prefill, decodificacion), no de calidad del modelo: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alineamiento.
- Idiomas soportados: campo vacio en el repositorio, por lo que no se puede garantizar un comportamiento multilingue concreto.
- No hay informacion sobre el proceso de entrenamiento, riesgos de alucinacion, sesgos de la familia Hermes o Qwen3, ni sobre modos de razonamiento (etiquetas think).
- El modelo subyacente declara licencia Apache 2.0, pero conviene verificar los terminos de la licencia del modelo base y del repositorio de peswoes antes de uso comercial.
- Paquete con 20 descargas y 0 likes: la validacion de la comunidad es muy limitada; conviene probarlo en entorno controlado antes de produccion.
- `loom-serve` es una libreria y un servidor poco extendidos (`hrx-loom v0.3.0`); el soporte, la documentacion y el ecosistema de herramientas son muy reducidos en comparacion con `llama.cpp` o vLLM.
- No hay datos de latencia bajo concurrencia alta ni estres de servidor con `--workers=8`.

## Enlaces

- Hugging Face: https://huggingface.co/Kawlyn/hermes-4-14b-q4_k_m-loom
- Modelo base GGUF: https://huggingface.co/bartowski/NousResearch_Hermes-4-14B-GGUF
- Repositorio de scripts e informes: https://github.com/kawlyn/rx9070xt-loom-models
