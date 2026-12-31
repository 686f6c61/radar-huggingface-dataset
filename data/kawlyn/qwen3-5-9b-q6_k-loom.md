# Kawlyn/qwen3.5-9b-q6_k-loom

## Resumen

`Kawlyn/qwen3.5-9b-q6_k-loom` es un paquete de despliegue para **Loom** (`hrx-loom v0.3.0`), una libreria de inferencia orientada a GPUs AMD Radeon, que empaqueta el modelo **Qwen3.5 9B en cuantizacion `Q6_K`** (arquitectura hibrida **Gated DeltaNet**) para su ejecucion en una **AMD Radeon RX 9070 XT** (`gfx1201`, RDNA4, 16 GB de VRAM). No es un modelo entrenado por el autor: el repositorio contiene unicamente la configuracion y los artefactos de despliegue, mientras que los pesos (GGUF `Qwen3.5-9B-Q6_K.gguf`, 7,46 GB) se descargan del repositorio `unsloth/Qwen3.5-9B-GGUF` en una revision fijada por hash.

El valor del paquete esta en el rendimiento en hardware Radeon: segun los datos del autor, con el preset `chat-16gb` (`ctx=65536`, `rows=4`, `prefill=1024`) Loom carga en frio en 2,54 s frente a 5,02 s de `llama.cpp` con ROCm `b12973`, y obtiene mayores tasas de prefill (hasta 6.491,5 tok/s en el caso `8k_dec` frente a 2.535,6 tok/s) y de decodificacion (70,5-74,2 tok/s frente a 52,4-68,1 tok/s). El modelo base es un hibrido de atencion y estado recurrente con 9B parametros, pensado para generacion de texto con ventana de 64K tokens.

Es relevante porque cubre un hueco practico: inferencia de contexto largo sobre GPUs de consumo AMD con RDNA4, un ecosistema tradicionalmente menos optimizado que CUDA, y lo hace con una licencia permisiva Apache 2.0 y despliegue en un solo comando mediante Lemonade Server o `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet (atencion + estado recurrente con compuerta) |
| Parametros totales | 9B (segun denominacion del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (`ctx=65536` en el preset `chat-16gb`) |
| Tipos de cuantizacion | `Q6_K` (unica incluida en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q6_K.gguf`, 7,46 GB) |

Datos adicionales del paquete: libreria `hrx-loom` v0.3.0, preset `chat-16gb`, `rows=4`, `prefill=1024`, `state_slab_bytes=4 MiB`, `weight_slab_bytes=64 MiB`, `memory_bytes=15.000.000.000`, `workers=8`. Revision fijada del GGUF: `3885219b6810b007914f3a7950a8d1b469d598a5`, SHA-256 `91898433cf5ce0a8f45516a4cc3e9343b6e01d052d01f684309098c66a326c59`.

## Arquitectura y entrenamiento

El modelo base Qwen3.5 9B emplea una arquitectura hibrida **Gated DeltaNet**: combina capas de atencion con mecanismos de estado recurrente dotados de compuerta, un diseno que reduce el coste de memoria y calculo del contexto largo frente a un transformer denso puro. El paquete etiqueta el modelo como `hybrid` y `gated-deltanet`, y es solo de texto (`text-generation`, sin vision ni audio). La ventana de contexto configurada en el preset es de 65.536 tokens, coherente con el diseno para contextos extensos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre etapas de RLHF, DPO o refuerzo por retroalimentacion del modelo base. Las innovaciones tecnicas documentadas en este repositorio son de inferencia, no de entrenamiento: slab de estado recurrente de 4 MiB, slab de pesos de 64 MiB, 4 filas (`rows=4`) para procesamiento por lotes de peticiones y un motor propio (`loom-serve`) con backend para `amdgpu` que expone la GPU como URI. El paquete esta cuantizado por el autor de `unsloth/Qwen3.5-9B-GGUF` (Q6_K) y simplemente se referencia por revision, sin modificar los pesos.

## Capacidades

- Generacion de texto en modo chat y continuacion, con ventana de hasta 64K tokens.
- Contextos largos: el preset `chat-16gb` esta dimensionado para procesar por encima de 8K tokens de prompt y decodificacion en el mismo ciclo de inferencia (casos `8k_pp` y `8k_dec` reportados).
- Razonamiento y generacion de codigo: el autor incluye un caso de benchmark especifico para codigo (`code`), aunque no se publican resultados de calidad, solo de rendimiento.
- Inferencia por lotes (`rows=4`) y servidor HTTP local (`--listen=127.0.0.1:8080`, 8 workers), orientado a servir peticiones concurrentes.
- Integracion con Lemonade Server para descarga y ejecucion con un solo comando.
- No se documentan: tool calling / function calling, soporte de agentes, modo thinking, vision, audio ni conteo explicito de idiomas. No disponible.

## Casos de uso

- **Asistente local de contexto largo en una estacion de trabajo**: el preset admite 65.536 tokens de contexto y 7,46 GB de pesos caben en los 16 GB de la RX 9070 XT, por lo que se puede analizar documentacion extensa, informes o repositorios completos sin salir del equipo ni pagar API.
- **Servidor de chat para un equipo pequeno**: `loom-serve` con 8 workers y `rows=4` permite atender varias conversaciones simultaneas en local; con 70-74 tok/s de decodificacion por debajo de 1,5 s de TTFT en prompts cortos, la experiencia es interactiva.
- **Analisis de codigo y generacion asistida en un repositorio**: el caso `code` valida un prefill de 1.513,6 tok/s, lo que hace viable indexar ficheros grandes y responder preguntas sobre ellos; los runs de `8k_pp` y `8k_dec` confirman que el coste escala de forma manejable en prompts largos.
- **Herramienta de investigacion en entornos con presupuesto cerrado**: la licencia Apache 2.0 permite uso comercial y modificacion sin obligaciones de redistribucion copyleft, y el peso Q6_K mantiene calidad cercana a 8 bits a cambio de 7,46 GB de disco.
- **Evaluacion de ecosistemas AMD/RDNA4**: como paquete comparativo frente a `llama.cpp` ROCm, sirve para benchmarks reproducibles sobre `gfx1201` y como referencia para portar otros GGUF al formato de Loom.
- **Prototipado offline de aplicaciones de texto**: la descarga de pesos por hash fijado y el despliegue sin dependencias de nube facilitan entornos aislados o con datos sensibles que no deben salir del equipo.
- **Traduccion y resumen de documentos largos**: siempre que el modelo base soporte los idiomas requeridos (no documentado en esta ficha), la ventana de 64K permite resumir sin troceado agresivo.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a **rendimiento de inferencia**, no a calidad (no hay MMLU, HumanEval ni GSM8K en la informacion disponible). Entorno: RX 9070 XT, preset `chat-16gb` (`ctx=65536`, `rows=4`, `prefill=1024`), comparado con `llama.cpp` ROCm `b12973`. Carga en frio: 2,54 s en Loom frente a 5,02 s (2,0x mas rapido).

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 33,8 | 185,4 | 73,6 | 52,4 | 710,8 | 129,4 |
| `essay` | 34,3 | 148,7 | 74,2 | 66,6 | 904,4 | 208,4 |
| `code` | 24,4 | 130,8 | 73,7 | 68,1 | 1513,6 | 282,9 |
| `1k_pp` | 174,0 | 539,7 | 73,2 | 67,3 | 5884,5 | 1897,3 |
| `2k_dec` | 341,2 | 956,0 | 72,7 | 67,2 | 5966,7 | 2129,8 |
| `8k_pp` | 1406,4 | 3067,3 | 70,6 | 65,4 | 5705,3 | 2616,0 |
| `8k_dec` | 1238,2 | 3170,0 | 70,5 | 65,6 | 6491,5 | 2535,6 |

Lectura: la ganancia principal esta en TTFT (3,2x a 5,5x segun caso) y en prefill (3,4x a 5,5x), con una ventaja mas moderada en decodificacion (1,1x a 1,4x). Los datos son autocertificados por el autor y no hay replicacion independiente en la informacion disponible.

## Requisitos de hardware

- **VRAM objetivo**: el preset esta dimensionado para 16 GB (`--memory_bytes=15000000000`, aprox. 14 GB reales) en una AMD Radeon RX 9070 XT; los pesos Q6_K ocupan 7,46 GB, el resto se reserva para cache KV, slabs de estado y pesos auxiliares.
- **GPU recomendada**: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4). El paquete asume el backend `amdgpu` de Loom; no hay garantia documentada sobre otras RDNA4, RDNA3 o GPUs NVIDIA.
- **Cabe en consumer GPU**: si, esta disenado para una GPU de consumo de 16 GB. No se documenta comportamiento con tarjetas de 8 GB o 12 GB.
- **Opciones de despliegue**: `lemonade pull Kawlyn/qwen3.5-9b-q6_k-loom` (Lemonade Server) o `loom-serve` con `--preset=chat-16gb` y el GGUF descargado por `hf download` con revision fijada. No es un paquete compatible directamente con vLLM, TGI ni Ollama en su forma actual; `llama.cpp` solo figura como referencia de comparacion.
- **Latencia y throughput**: TTFT de 24,4-34,3 ms en prompts cortos y de 1.238-1.406 ms con 8K tokens; decodificacion de 70,5-74,2 tok/s; prefill de 710,8 a 6.491,5 tok/s segun carga; carga en frio de 2,54 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hardware propuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kawlyn/qwen3.5-9b-q6_k-loom | 9B (Q6_K, 7,46 GB) | 65.536 | 70,5-74,2 tok/s dec; TTFT 24-1406 ms (RX 9070 XT, Loom) | Apache 2.0 | HF + Lemonade + `loom-serve` |
| unsloth/Qwen3.5-9B-GGUF (mismo modelo, sin empaquetar) | 9B (varias cuantizaciones) | No disponible | No disponible | Apache 2.0 | HF / llama.cpp / Ollama |
| Qwen3.5 9B en `llama.cpp` ROCm `b12973` (referencia del autor) | 9B | 65.536 en el mismo preset | 52,4-68,1 tok/s dec; TTFT 130-3170 ms | Apache 2.0 | Compilacion local |
| Alternativas de 9B con contexto largo (Gemma 2 9B, Llama 3.1 8B) | 8-9B | 8K-128K segun modelo | No disponible en la informacion proporcionada | Licencias variadas | No evaluadas aqui |

La comparativa es limitada: no hay datos de calidad (benchmarks de razonamiento o codigo) que permitan situar a Qwen3.5 9B frente a otros modelos de su talla, solo datos de motor sobre la misma GPU.

## Limitaciones y advertencias

- **Solo texto**: el paquete no incluye vision, audio ni procesamiento multimodal.
- **Idiomas no documentados**: la model card no declara la lista de idiomas soportados; no se debe asumir cobertura multilingue sin verificar con pruebas propias.
- **Sin benchmarks de calidad**: no hay resultados de MMLU, HumanEval, GSM8K ni de alucinacion; el modelo base de 9B presenta el riesgo habitual de alucinacion en tareas factuales y de trazabilidad, y no hay datos para acotarlo.
- **Hardware muy especifico**: paquete optimizado para RX 9070 XT (`gfx1201`); en otras GPUs el rendimiento o la compatibilidad del backend `amdgpu` pueden degradarse o fallar.
- **Dependencia de terceros**: los pesos no se alojan en el repositorio; se descargan de `unsloth/Qwen3.5-9B-GGUF` en una revision concreta. Si ese repositorio o revision cambia, el procedimiento puede romperse.
- **Ecosistema incipiente**: `hrx-loom v0.3.0` no tiene la madurez de `llama.cpp` (sin integracion documentada con vLLM, TGI o Ollama) y tiene solo 19 descargas y 0 likes, por lo que el soporte comunitario es minimo.
- **Licencia Apache 2.0**: permisiva para uso comercial y derivados; los requisitos efectivos vendran de la licencia del modelo base Qwen3.5 y de `unsloth/Qwen3.5-9B-GGUF`, que deben verificarse antes de produccion.
- **Mediciones autocertificadas**: los numeros de rendimiento los publica el autor del paquete, sin replicacion independiente disponible.
- **Uso de memoria ajustado**: el preset reserva 15 GB de los 16 GB de la GPU; con coexistencia de otras aplicaciones graficas o drivers que consuman VRAM puede producirse OOM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-9b-q6_k-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio del autor con scripts y reportes: https://github.com/kawlyn/rx9070xt-loom-models
- Revision fijada del GGUF: `unsloth/Qwen3.5-9B-GGUF` @ `3885219b6810b007914f3a7950a8d1b469d598a5`
