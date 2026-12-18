# loom-draft/abenzerps-Spark-X2.5-4B-loom

## Resumen

`loom-draft/abenzerps-Spark-X2.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `abenzerps/Spark-X2.5-4B-GGUF`, concretamente el archivo `Spark-X2.5-4B-Q4_K_M.gguf`. No se trata de un modelo nuevo ni de un ajuste fino: es una reempaquetado de un modelo de 4.000 millones de parametros cuantizado en Q4_K_M para ejecutarse sobre el runtime Loom de ROCm (`hrx-system`).

Su relevancia es de infraestructura mas que de modelado: sirve para ejecutar el modelo base en GPUs AMD Strix Halo (APUs con memoria unificada) con un servidor compatible con la API OpenAI (`/v1/chat/completions`) y con mejoras de rendimiento medidas frente a llama.cpp ROCm. El paquete se publica como borrador (`Draft runtime`) y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

La informacion disponible es escasa en cuanto al modelo base: no se documentan arquitectura, datos de entrenamiento, idiomas ni benchmarks de calidad. La tarjeta se centra en el rendimiento del runtime y en las caracteristicas de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `abenzerps/Spark-X2.5-4B-GGUF`, sin detalle en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `abenzerps/Spark-X2.5-4B-GGUF` en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

Lo que si describe la tarjeta es la capa de ejecucion: el paquete Loom contiene kernels generados por `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`), con backports de runtime. El servidor `loom-serve` expone una API compatible con OpenAI y permite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de usar backing elastico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Sampling: no determinado en la informacion disponible.
- Vision: no aplica (entrada de imagen no soportada).
- Audio: no aplica (entrada/salida de audio no soportada).
- Decodificacion especulativa: no aplica (sin MTP head ni drafter publicado).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el modelo se sirve con `loom-serve` y una API compatible con OpenAI, lo que permite integrarlo en aplicaciones de chat sin depender de la nube y aprovechando la memoria unificada del chip.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en un unico paso, con velocidades de prefill medidas de 2.174 a 2.945 tokens/s segun el tamano del documento.
- Prototipado de pipelines de IA en hardware AMD: al exponer una API compatible con OpenAI, se puede sustituir un endpoint en la nube por este servidor local para desarrollo y pruebas sin cambiar el codigo cliente.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye mediciones frente a llama.cpp ROCm (b1410) sobre el mismo GGUF y las mismas prompts, util para decidir que motor desplegar en Strix Halo.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse completamente en local sobre GPU AMD, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Despliegue de un unico flujo con una peticion concurrente: con concurrencia de 1 peticion, es adecuado para uso personal o herramientas internas de baja concurrencia donde la simplicidad de despliegue prima sobre el throughput agregado.
- Integracion con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/abenzerps-Spark-X2.5-4B-loom`, aunque la tarjeta advierte de que las versiones publicadas de Lemonade todavia no pueden servirlo hasta que `hrx-loom` incluya la revision necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tarjeta si incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410`, con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo (limite de 85 W) y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 67,1 | +15 % |
| Decode tok/s, contexto de 2k | 64,1 | +17 % |
| Decode tok/s, contexto de 32k | 47,8 | +16 % |
| Prefill tok/s, documento de 1k | 2776,2 | +75 % |
| Prefill tok/s, documento de 2k | 2945,7 | +75 % |
| Prefill tok/s, documento de 8k | 2931,2 | +72 % |
| Prefill tok/s, documento de 16k | 2606,9 | +65 % |
| Prefill tok/s, documento de 32k | 2174,7 | +61 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Notas de metodologia: los valores son la mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto); Loom se cronometra desde el cliente y llama.cpp desde su servidor; sin barrido de ajustes en ningun motor; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %; medicion del 2026-12-17 en runner X2-LA03-S04-D05; roofline no calculado. La tarjeta tambien indica que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 4B en cuantizacion Q4_K_M y el paquete esta pensado para memoria unificada de AMD Strix Halo, con un pool de memoria configurable (`--pool_backing=fixed`).
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), segun las mediciones en runners AMD DevLab Dispatch.
- Compatibilidad con GPU consumer: no disponible; no se documenta soporte para NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/abenzerps-Spark-X2.5-4B-loom`) y `loom-fetch` para descargar el paquete. La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: decode de 47,8 a 67,1 tokens/s y prefill de 2.174,7 a 2.945,7 tokens/s en Strix Halo a 85 W, segun la tabla de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de calidad ni de especificaciones del modelo base que permitan una comparativa fiable con otros modelos de 4B. La unica comparativa documentada es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1410 |
|---|---|---|
| Modelo | Spark-X2.5-4B Q4_K_M | Spark-X2.5-4B Q4_K_M |
| Hardware | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Decode, prompt corto | 67,1 tok/s | base de comparacion (Loom +15 %) |
| Prefill, documento de 1k | 2776,2 tok/s | base de comparacion (Loom +75 %) |
| API | OpenAI-style `/v1/chat/completions` | servidor llama.cpp |
| Concurrencia | 1 peticion | no disponible |
| Estado | borrador, requiere build concreta | build publicada |

Comparativa con modelos alternativos de la misma categoria (4B, licencia permisiva): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la informacion proporcionada, por lo que no hay garantia documentada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente y salida maxima de 4.096 tokens por peticion, lo que restringe escenarios de alto trafico o respuestas muy largas.
- Tool calling, razonamiento y sampling figuran como "no determinado": no se debe asumir su funcionamiento en produccion sin verificacion previa.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `abenzerps/Spark-X2.5-4B-GGUF` y del runtime ROCm/hrx-system.
- Las mediciones de rendimiento se tomaron en runners AMD DevLab Dispatch concretos y pueden variar entre sesiones y equipos; el margen de ruido declarado es de +-3 %.
- El rendimiento documentado aplica solo a AMD Strix Halo; no hay datos para otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/abenzerps-Spark-X2.5-4B-loom
- Modelo base: https://huggingface.co/abenzerps/Spark-X2.5-4B-GGUF
- Repositorio loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49983052179
- `info.json` del paquete (throughput y fuentes de medicion): incluido en el repositorio de Hugging Face del paquete
