# loom-draft/bartowski-Qwen2.5-3B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-3B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-3B-Instruct-GGUF`, en concreto la cuantizacion `Qwen2.5-3B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no contiene pesos nuevos ni un fine-tuning: es una portabilidad del modelo base Qwen2.5-3B-Instruct de Alibaba al runtime Loom, orientado a GPUs AMD (en concreto Strix Halo) sobre ROCm y el stack `hrx-system`.

El valor del paquete no esta en el modelo en si, sino en el runtime: permite servir Qwen2.5-3B-Instruct con una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, con un preset de ejecucion ya ajustado. Segun las mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, el rendimiento es comparable a llama.cpp ROCm: 92,6 tok/s en decodificacion con prompt corto (+1 % frente al mejor llama.cpp) y 3212,8 tok/s en prefill de 1k tokens (+11 %), aunque cae hasta un -22 % en decodificacion con contexto de 32k.

Es relevante ahora porque el ecosistema de inferencia para GPUs AMD integradas de gran ancho de banda (Strix Halo) esta en fase temprana y este paquete documenta de forma reproducible un caso real de portabilidad GGUF a un runtime alternativo, con benchmarks y metodologia publicados. La licencia es MIT. El paquete se publica como borrador: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, modelo base); empaquetado como programas `.loom` para el runtime Loom |
| Parametros totales | 3B (heredados del checkpoint Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion del paquete |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom` + `model.json`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Dispositivo objetivo | AMD GPU via `amdgpu://` (medido en Strix Halo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen, con entrenamiento post-supervisado para instrucciones. El paquete Loom no modifica los pesos: toma el GGUF Q4_K_M de bartowski y lo traduce a programas `.loom` mediante la herramienta `loom-port` (commit `40c6eb6cf9`), construida contra ROCm/hrx-system `4804a0259e` con backports del runtime. No hay datos disponibles sobre el dataset de entrenamiento, el numero de tokens ni si se aplico RLHF o DPO; esa informacion pertenece a la model card original de Qwen2.5-3B-Instruct, que no forma parte de la informacion proporcionada.

La innovacion tecnica relevante es de runtime, no de arquitectura del modelo: Loom compila el grafo de inferencia a programas especificos para el dispositivo y expone un preset con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. Tampoco hay modo de razonamiento ni etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI.
- Instrucciones en formato chat (`messages` con roles), con `max_tokens` por defecto de 4.096.
- Contexto de hasta 32.768 tokens por peticion, util para documentos largos en prefill.
- Capacidad de codigo, matematicas y razonamiento heredada de Qwen2.5-3B-Instruct (no verificada en el paquete).
- Tool calling / function calling: estado "no determinado" en la tabla de features del autor.
- Muestreo (sampling): estado "no determinado".
- Agentes y razonamiento multi-paso: no documentado en el paquete.
- Vision: no aplicable. Audio: no aplicable. Modo thinking: no aplicable.
- Multilingue: no disponible en la informacion del paquete.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar `loom-serve` con el preset del paquete y exponer `/v1/chat/completions` en `127.0.0.1:8080` para un asistente personal o interno, aprovechando los 92,6 tok/s de decodificacion en prompt corto.
- Procesamiento de documentos largos en local: el prefill de 16k tokens a 1927,7 tok/s y de 32k a 1365,6 tok/s permiten resumir o extraer informacion de documentos de hasta 32k tokens en una sola peticion, sin depender de la nube.
- Evaluacion de runtime para ingenieria de rendimiento: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para comparar motores de inferencia en GPUs AMD.
- Prototipado de aplicaciones con API OpenAI: al ser compatible con `/v1/chat/completions`, se puede apuntar un cliente existente a `loom-serve` cambiando solo la URL base, util para pruebas de integracion sin coste de API.
- Generacion de codigo asistida en entornos sin conexion: con 3B parametros y Q4_K_M cabe en memoria unificada de un dispositivo Strix Halo y permite autocompletado o explicacion de fragmentos en un IDE local, aunque con 1 sola peticion concurrente.
- Generacion de texto por lotes de baja concurrencia: tareas como clasificacion, extraccion de entidades o redaccion de borradores donde no se necesita paralelismo, aprovechando el prefill rapido en prompts de 1k-8k tokens.
- Banco de pruebas para portabilidad de GGUF: usar `loom-port` con este paquete como caso de estudio para portar otros GGUF al runtime Loom y validar la fidelidad numerica frente a llama.cpp.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 92,6 | +1 % |
| Decode tok/s, contexto 2k | 85,3 | -3 % |
| Decode tok/s, contexto 32k | 46,8 | -22 % |
| Prefill tok/s, documento 1k | 3212,8 | +11 % |
| Prefill tok/s, documento 2k | 2867,3 | +4 % |
| Prefill tok/s, documento 8k | 2427,7 | +0 % |
| Prefill tok/s, documento 16k | 1927,7 | -5 % |
| Prefill tok/s, documento 32k | 1365,6 | -11 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Roofline: no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint Q4_K_M de 3B ocupa del orden de 2 GB de pesos, mas el pool de memoria del preset (reserva fija con `--pool_backing=fixed`) y la cache KV para 32k tokens.
- GPU medidas: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S02-D02), Linux, limite de 85 W.
- GPU recomendadas: no hay lista publicada; el runtime usa `amdgpu://` y esta construido sobre ROCm/hrx-system, por lo que el objetivo son GPUs AMD con soporte ROCm.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras NVIDIA en la informacion disponible.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-3B-Instruct-loom`). Para el borrador hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: ver tabla de benchmarks (92,6 tok/s decode en prompt corto; 3212,8 tok/s prefill de 1k; 46,8 tok/s decode a 32k).
- Concurrencia: 1 peticion simultanea; no se midio el agregado de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen2.5-3B-Instruct-loom | 3B | 32.768 | 92,6 tok/s decode (Strix Halo, 85 W); sin benchmarks de calidad | MIT | Paquete Loom (borrador) |
| bartowski/Qwen2.5-3B-Instruct-GGUF (modelo base) | 3B | 32.768 | Referencia de comparacion en los benchmarks del paquete | MIT | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (original) | 3B | 32.768 | No disponible en la informacion | MIT (segun el paquete) | Hugging Face / Qwen |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port.
- Fidelidad numerica no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado adicional.
- Caida de rendimiento con contexto largo: -22 % en decode a 32k y -11 % en prefill de 32k frente a llama.cpp ROCm.
- Tool calling y sampling sin determinar: no se debe asumir soporte de function calling en produccion sin validarlo.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Modelo de 3B: riesgo de alucinacion y menor calidad en razonamiento y codigo que modelos mayores; no hay evaluaciones de calidad publicadas en el paquete.
- Idiomas soportados no disponibles en la informacion del paquete; hay que consultar la model card original de Qwen2.5-3B-Instruct.
- Licencia MIT declarada por el autor del paquete; conviene verificar la licencia del checkpoint base y de los pesos originales antes de uso comercial.
- Rendimiento medido en un unico tipo de dispositivo (Strix Halo a 85 W); los runners varian entre sesiones y no hay datos para otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-3B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen2.5-3B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49471507381
