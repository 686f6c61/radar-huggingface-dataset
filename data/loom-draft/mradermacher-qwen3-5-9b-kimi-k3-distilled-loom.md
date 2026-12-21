# loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom` es un paquete de inferencia en formato Loom (`.loom` más una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF`, en su cuantización `Q4_K_M`. No es un modelo nuevo: es un empaquetado específico para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientado a hardware Strix Halo.

El interés del paquete es de infraestructura más que de modelado. La model card publica una comparativa frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y los mismos prompts, reportando alrededor de 39 tok/s de decodificación (empate técnico con llama.cpp, +1 %) y entre +10 % y +57 % de margen en prefill según la longitud del documento.

La versión del runtime es un borrador: los programas provienen de `loom-port` `85a695125d` compilado contra `rocm/hrx-system` `cffb8e5e85`, y ni hrx-loom 0.3.0 publicado ni Lemonade pueden servirlos todavía; hace falta compilar `loom-serve` desde ese mismo commit. La licencia declarada es MIT y el repo ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el modelo base se llama Qwen3.5-9B; no se detalla la arquitectura interna) |
| Parametros totales | No disponible explicitamente; el nombre del checkpoint indica 9B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el benchmark mide hasta 32k de contexto |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom sirve ese preset |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` para el runtime Loom |
| Modelo base | `mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Lo unico documentado es la cadena de derivacion: el checkpoint GGUF `Qwen3.5-9B-Kimi-k3-Distilled.Q4_K_M.gguf` de `mradermacher`, a su vez derivado de un modelo Qwen3.5-9B destilado con datos de Kimi-k3 segun el nombre del checkpoint, se convierte en un paquete Loom mediante `loom-port` en el commit `85a695125d`, sin LLM en el bucle de generacion.

La innovacion tecnica del paquete es el runtime, no el modelo: los `.loom` son programas generados para `hrx-system` sobre ROCm, con soporte de memoria de pool fijada (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo concreto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones de un solo flujo.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom, con salida acotada a 4.096 tokens.
- Concurrencia limitada a una peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; el paquete no expone control de esfuerzo de razonamiento (marcado como no aplicable).
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Decodificacion especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete esta pensado para servir un modelo de 9B cuantizado en Q4_K_M sobre ROCm con `loom-serve` o Lemonade, con una ventana de 40.960 tokens y ~39 tok/s de decodificacion a 85 W, adecuado para asistentes personales en equipos con memoria unificada.
- Procesamiento de documentos largos: el prefill de 1.638 tok/s con documentos de 1k y de 1.061 tok/s con documentos de 32k permite resumir o extraer informacion de contratos, informes o articulos de decenas de miles de tokens en una sola peticion, siempre que la salida quepa en 4.096 tokens.
- Evaluacion de runtimes de inferencia: la model card incluye una metodologia reproducible (mismo GGUF, mismo runner, mismos prompts, mediana de 3 sesiones) que sirve como referencia para comparar Loom frente a llama.cpp ROCm en prefill y decodificacion.
- Desarrollo de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, permite apuntar clientes existentes a `http://127.0.0.1:8080` cambiando solo la URL base, util para prototipos que luego migran a otro backend.
- Integracion en pipelines de CI para validacion de kernels: las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) definidas en la model card orientan a quien quiera verificar que los kernels generados reproducen la referencia de llama.cpp token a token.
- Destilacion y evaluacion de modelos derivados: como el paquete parte de un checkpoint destilado de Qwen3.5-9B con datos de Kimi-k3, sirve para medir en hardware AMD el comportamiento de ese linaje de destilaciones con cuantizacion Q4_K_M.

## Benchmarks y rendimiento

Mediciones publicadas en la model card: AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts; mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 39,9 | +1 % |
| Decodificacion, contexto 2k | 39,1 | +1 % |
| Decodificacion, contexto 32k | 32,7 | +1 % |
| Prefill, documento 1k | 1638,7 | +57 % |
| Prefill, documento 2k | 1658,5 | +53 % |
| Prefill, documento 8k | 1565,5 | +43 % |
| Prefill, documento 16k | 1388,7 | +31 % |
| Prefill, documento 32k | 1061,1 | +10 % |
| 4 flujos, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion de la model card (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- Hardware medido: AMD Strix Halo (runner DevLab Dispatch X2-LA05-S01-D01), Linux, limite de potencia de 85 W.
- VRAM estimada: no disponible en la informacion proporcionada; el peso es un GGUF de 9B en Q4_K_M, que cabe en la memoria unificada de Strix Halo.
- GPUs recomendadas: AMD Strix Halo con ROCm; el paquete depende de `rocm/hrx-system` y no se documenta soporte para NVIDIA.
- GPU de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos para otras GPU de consumo.
- Despliegue: `loom-serve` (compilado desde `loom-port` `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade con `lemonade pull loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas todavia.
- Latencia y throughput: ~39 tok/s de decodificacion y 1.061-1.659 tok/s de prefill segun longitud, en el hardware y configuracion descritos.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Qwen3.5-9B destilado) | llama.cpp ROCm con el mismo GGUF | hrx-loom 0.3.0 / Lemonade publicados |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | No pueden servir este paquete |
| Parametros | 9B (segun nombre del checkpoint) | 9B | No aplica |
| Contexto | 40.960 tokens por peticion | Hasta 65.536 configurado en el benchmark (`-c 65536`) | No aplica |
| Decodificacion (prompt corto) | 39,9 tok/s | ~39,5 tok/s (margen +1 %) | No aplica |
| Prefill 1k | 1638,7 tok/s | ~1044 tok/s (margen +57 %) | No aplica |
| Licencia | MIT | MIT (heredada del checkpoint) | No aplica |
| Disponibilidad | Repo Hugging Face, runtime en borrador | Ampliamente disponible | No disponible para este paquete |

No se dispone de datos para comparar con otros modelos de 9B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no los sirven.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia de una sola peticion y salida maxima de 4.096 tokens en el preset, lo que limita cargas multiusuario y generaciones largas.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, modo de razonamiento y muestreo sin determinar.
- Decodificacion especulativa no disponible: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al ser un modelo destilado de 9B en cuantizacion Q4_K_M, la cuantizacion introduce perdida adicional de precision frente a pesos de mayor bit depth.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del idioma de entrenamiento.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base y del modelo Qwen3.5-9B original antes de uso comercial.
- Las mediciones se tomaron en runners DevLab que varian entre sesiones y con una unica configuracion de potencia (85 W); no hay barrido de ajuste en ninguno de los dos motores.
- El repo ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en el propio repo del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50607010798): https://github.com/loom-fun/loom-port/actions/runs/50607010798
