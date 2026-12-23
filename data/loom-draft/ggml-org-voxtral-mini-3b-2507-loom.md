# loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom

## Resumen

`loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Voxtral-Mini-3B-2507-GGUF`, en su variante cuantizada Q4_K_M. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre AMD Loom, el runtime de ROCm/hrx-system orientado a GPU AMD, en concreto aceleradores Strix Halo (APU con memoria unificada).

El modelo subyacente es Voxtral-Mini-3B-2507, un modelo de 3.000 millones de parametros con capacidades de audio y vision en su version original (segun indica la propia model card: "the upstream model has it"). Este paquete no es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que traduce el GGUF a un preset ejecutable por `loom-serve`, con un backend de inferencia alternativo a llama.cpp.

Su relevancia es acotada pero concreta: permite servir Voxtral-Mini-3B en GPUs AMD con memoria unificada mediante una API compatible con OpenAI, y publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. El paquete se marca explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin ese paso previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Voxtral-Mini-3B-2507; el paquete es un preset Loom, no una arquitectura nueva) |
| Parametros totales | 3.000 millones (segun el nombre del checkpoint base, Voxtral-Mini-3B-2507) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no define arquitectura propia: es un port generado con `loom-port` (commit `85a695125d`) a partir del GGUF `Voxtral-Mini-3B-2507-Q4_K_M.gguf` de `ggml-org`. La generacion se hizo sin LLM en el bucle, es decir, traduccion automatica del grafo y los kernels del checkpoint a programas `.loom` ejecutables por el runtime ROCm/hrx-system (commit `cffb8e5e85`, con backports de runtime de loom-port).

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco hay innovaciones tecnicas propias del paquete mas alla del propio mecanismo de port: el preset fija el pool de memoria (`--pool_backing=fixed`) y permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones de rendimiento. La decodificacion especulativa no aplica: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por defecto.
- Procesamiento de prompts largos (prefill medido hasta 32k tokens de documento).
- Tool calling / function calling: no determinado en la model card ("not determined").
- Razonamiento / modo thinking: no aplicable segun la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada y salida de audio: no determinado ("not determined"), pese a que Voxtral es un modelo con capacidades de audio en su version original.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- Servicio de chat local en APU AMD Strix Halo: desplegar un asistente conversacional de 3B con 40k de contexto usando `loom-serve` y consumirlo desde cualquier cliente compatible con OpenAI. Es adecuado porque el paquete esta calibrado para ese hardware y expone la API estandar.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y prefill medido de 111,7 tok/s en documentos de 32k, permite resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Evaluacion de runtimes alternativos a llama.cpp: util para equipos que comparan Loom frente a llama.cpp ROCm en el mismo GGUF, mismo runner y mismos prompts, con margenes medidos por metrica.
- Prototipado de pipelines de agentes con tool calling: aunque el soporte de tool calling figura como "not determined", la API estilo OpenAI permite integrarlo en frameworks de agentes y validar el comportamiento antes de confirmar la funcionalidad.
- Transcripcion y analisis de audio en local (si se confirma el soporte): Voxtral es un modelo con capacidad de audio en su version original; este paquete abre la puerta a probarlo en GPU AMD, pero el estado de audio figura como no determinado y debe validarse.
- Entorno de pruebas para desarrollo de kernels: los programas `.loom` generados sirven como referencia para quien trabaja en el ecosistema hrx-system o en portabilidad de GGUF a ROCm.
- Inferencia en un unico equipo de desarrollo con memoria unificada: al caber en Strix Halo y usar un pool de memoria fijo, se puede mantener el modelo cargado de forma permanente para consultas interactivas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1412`, en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF, mismo runner y mismos prompts. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 61,3 | -22 % |
| Decode, contexto 2k | 70,1 | -2 % |
| Decode, contexto 32k | 32,3 | -2 % |
| Prefill, documento 1k | no medido | no medido |
| Prefill, documento 2k | 913,4 | -61 % |
| Prefill, documento 8k | 375,9 | -81 % |
| Prefill, documento 16k | 208,0 | -87 % |
| Prefill, documento 32k | 111,7 | -90 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 6 sesiones (cada sesion es la mediana de sus muestras: 2 muestras para decode_32k y prefill_2k, 3 para prefill_8k, 4 para decode_2k, una para el resto). Loom servido con espera activa; llama.cpp con argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de tuning en ninguno de los dos motores. Medicion del 2026-12-20 en runner X2-LA03-S03-D03. Roofline no calculado.

Interpretacion: Loom iguala practicamente a llama.cpp en decode con contexto largo (-2 %) y queda claramente por detras en prefill, con margenes que empeoran a medida que crece el documento (-61 % a 2k, -90 % a 32k). En prompt corto pierde un 22 %. No hay datos de calidad: las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran todas como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es Q4_K_M de un modelo de 3B, por lo que el peso ronda el orden de 2 GB, pero la model card no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en AMD DevLab Dispatch runners a 85 W.
- Compatibilidad con GPU consumer: no disponible; el runtime depende de ROCm/hrx-system y del backend amdgpu.
- Despliegue: `loom-serve` compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Lemonade puede hacer `lemonade pull` del paquete, pero la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Opciones alternativas: llama.cpp ROCm o Vulkan sobre el mismo GGUF (referencia de comparacion en las mediciones).
- Latencia y throughput: decode 61,3 tok/s en prompt corto, 70,1 tok/s a 2k y 32,3 tok/s a 32k; prefill 913,4 tok/s a 2k, 375,9 a 8k, 208,0 a 16k y 111,7 a 32k. Concurrencia limitada a 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom` | 3B | 40.960 | Loom (`.loom` + `model.json`) | MIT | Draft runtime, requiere build especifica |
| `ggml-org/Voxtral-Mini-3B-2507-GGUF` | 3B | no disponible en la informacion | GGUF / llama.cpp | no disponible | Modelo base, estable |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 3B | 65.536 configurado (`-c 65536`) | GGUF / llama.cpp | no disponible | Referencia de rendimiento |

No hay datos publicados en la informacion disponible para comparar con otros modelos de la misma categoria (por ejemplo, otros modelos de 3B con audio o vision) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de loom-port y hrx-system; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. En produccion obliga a fijar y compilar una revision especifica.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento de prefill muy inferior a llama.cpp (hasta -90 % en documentos de 32k), lo que penaliza cargas con prompts largos.
- Concurrencia de 1 peticion: no apto para servir a multiples usuarios simultaneos sin escalado horizontal.
- Sin soporte de imagen en Loom, aunque el modelo original la tenga.
- Tool calling, audio y muestreo figuran como "not determined": no deben asumirse en produccion sin validacion previa.
- Sesgos y riesgo de alucinacion: no hay informacion publicada en la model card sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia MIT declarada en los metadatos y en la model card; conviene verificar la licencia del checkpoint base `ggml-org/Voxtral-Mini-3B-2507-GGUF`, que no se detalla en la informacion disponible.
- Tamano de repo reportado como 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos en el repositorio o que el calculo de metadatos es incorrecto; hay que comprobarlo antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Voxtral-Mini-3B-2507-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50561246850): https://github.com/loom-fun/loom-port/actions/runs/50561246850
