# loom-fun-staging/unsloth-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini (UD-Q4_K_XL) para AMD Loom es un paquete de despliegue en formato `.loom` publicado por `loom-fun-staging` que empaqueta el checkpoint GGUF sin modificar `unsloth/Inkling-2-Mini-GGUF` (concretamente `Inkling-2-Mini-UD-Q4_K_XL.gguf`) junto con un `model.json` y los programas necesarios para servirlo mediante `loom-serve` sobre GPUs AMD. No es un modelo nuevo ni un fine-tune: es una distribución de inferencia optimizada para el runtime Loom del ecosistema ROCm/hrx-system.

El modelo subyacente es multimodal (image-text-to-text), con soporte de razonamiento opcional, tool calling y decodificación especulativa DFlash. El paquete se generó en un AMD Ryzen AI Max+ 395 "Strix Halo" y está pensado para ese hardware; el autor indica explícitamente que la Radeon AI PRO R9700 (gfx1201) queda fuera de alcance porque sus kernels de atención no compilan para RDNA4 con el SDK 0.3.0.

Su relevancia es doble: por un lado demuestra el rendimiento del runtime Loom frente a llama.cpp ROCm sobre el mismo GGUF (hasta +254 % en decodificación a 2k de contexto y +645 % en prefill de 2k), y por otro ofrece una vía llave en mano para servir un modelo multimodal con 262.144 tokens de contexto en hardware AMD integrado. La licencia es MIT, aunque el repo ocupa 0.0 GB y las descargas son aún muy bajas (84).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); proyector de vision mmproj-F16.gguf |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se indica que es un modelo multimodal de tipo image-text-to-text con un proyector de vision separado (`mmproj-F16.gguf`) y que soporta razonamiento con niveles de esfuerzo (`reasoning_effort`: minimal, low, medium, high, xhigh, max, none; por defecto high). No se detallan numero de parametros, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo RLHF o DPO.

Lo que si se documenta es la capa de inferencia: el paquete Loom incluye decodificacion especulativa DFlash con profundidad 3 activada por defecto, usando como drafter el mismo repositorio `unsloth/Inkling-2-Mini-GGUF`. En las mediciones del autor, el 64 % de los tokens propuestos por el drafter fueron aceptados. El runtime expone una API compatible con OpenAI (`/v1/chat/completions`), admite 4 peticiones concurrentes y un maximo de 65.536 tokens de salida por peticion. La configuracion recomendada usa `completion_spin_ns=4294967295` (espera activa de las completaciones de GPU) y `--pool_backing=fixed`.

## Capacidades

- Generacion de texto multimodal: acepta entradas de imagen mediante partes `image_url` al estilo OpenAI, ademas de texto.
- Razonamiento con modo thinking: activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`; niveles de esfuerzo configurables.
- Tool calling / function calling: soporta `tools` y `tool_calls` con esquema OpenAI.
- Decodificacion especulativa DFlash integrada (profundidad 3, activa por defecto).
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de hasta 4 peticiones simultaneas.
- Contexto de 262.144 tokens por peticion y hasta 65.536 tokens de salida.
- Audio de entrada o salida: no determinado segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens permite procesar informes, contratos o expedientes completos junto con capturas o escaneos en una sola peticion, sin trocear el contenido.
- Asistentes con razonamiento controlado: el parametro `reasoning_effort` permite ajustar el coste computacional por consulta (de `minimal` a `xhigh`), util para alternar entre respuestas rapidas y analisis profundos en el mismo servicio.
- Agentes con tool calling: la API compatible con OpenAI y el soporte de `tools`/`tool_calls` permiten integrarlo en frameworks de agentes existentes sin adaptadores propios.
- Procesamiento de imagenes en pipelines internos: la entrada `image_url` con proyector F16 habilita tareas de descripcion, extraccion de datos de capturas o clasificacion visual dentro de flujos automatizados.
- Servicio de inferencia en hardware AMD integrado: el paquete esta medido en Strix Halo (Ryzen AI Max+ 395), lo que lo hace adecuado para estaciones de trabajo o nodos edge con GPU AMD y sin aceleradores NVIDIA.
- Despliegue de alta concurrencia moderada: con 4 peticiones concurrentes y 106,8 tok/s agregados en decodificacion, encaja en equipos de trabajo pequenos o servicios internos con trafico contenido.
- Evaluacion comparativa de runtimes: sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD Ryzen AI Max+ 395 "Strix Halo" (Loom 0.3.0 frente a llama.cpp ROCm b1383, mismo GGUF, mediana de 3 sesiones):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 15,7 | 54,4 | +247 % |
| Decode tok/s, contexto 2k | 14,9 | 52,7 | +254 % |
| Decode tok/s, contexto 32k | 10,7 | 44,9 | +319 % |
| Prefill tok/s, documento 1k | 292,8 | 1856,5 | +534 % |
| Prefill tok/s, documento 2k | 278,6 | 2074,9 | +645 % |
| Prefill tok/s, documento 8k | 241,5 | 2168,8 | +798 % |
| Prefill tok/s, documento 16k | 203,9 | 2120,6 | +940 % |
| Prefill tok/s, documento 32k | 158,1 | 2010,3 | +1172 % |
| 4 streams, decode agregado tok/s | 39,4 | 106,8 | +171 % |
| Tokens draft aceptados (especulativa) | no aplica | 64 % | no disponible |

Notas de metodologia: llama.cpp se midio el 2026-11-22 y Loom el 2026-12-02, en runners distintos del mismo tipo (DevLab Dispatch Strix Halo); llama.cpp no se volvio a medir para este paquete. En las filas de un solo stream Loom usa DFlash profundidad 3 y llama.cpp ROCm no usa drafting, por lo que la comparacion no es equivalente en ese aspecto. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (GPU integrada con memoria unificada). El paquete se genero y midio en ese equipo.
- Radeon AI PRO R9700 (gfx1201, 32 GB): explicitamente fuera de alcance en la version 0.3.0 porque los kernels de atencion no compilan para RDNA4.
- VRAM estimada: no disponible de forma explicita; el checkpoint es UD-Q4_K_XL, por lo que el peso del modelo en Q4 ronda los 4 bits por parametro, pero no se publica el numero de parametros para calcularlo.
- GPU consumer: no se documenta compatibilidad con GPUs de escritorio NVIDIA o AMD consumer; el soporte esta centrado en el runtime Loom sobre AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, seguido de `loom-fetch` y `loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (llama.cpp aparece solo como referencia de comparacion).
- Throughput medido: 54,4 tok/s en decodificacion con prompt corto, 44,9 tok/s a 32k de contexto, 2010-2168 tok/s en prefill de documentos de 8k a 32k, y 106,8 tok/s agregados con 4 streams.
- Latencia: no se publican valores de latencia por peticion (time to first token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (UD-Q4_K_XL) para Loom | no disponible | 262.144 | MIT | GGUF empaquetado en `.loom` | Paquete de inferencia para AMD Loom; soporte multimodal y tool calling |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | no disponible | GGUF | Checkpoint base sin modificar; tambien actua como drafter |
| llama.cpp ROCm (runtime) | no aplica | 38.000 en la medicion | no aplica | no aplica | Referencia de rendimiento en la misma GPU; sin drafting en las filas comparadas |

No se dispone de informacion sobre otros modelos de la misma categoria (mismo tamano o misma tarea) para establecer una comparativa de calidad o de capacidades.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion del checkpoint `unsloth/Inkling-2-Mini-GGUF` se hereda sin cambios.
- Compatibilidad de hardware muy restringida: solo Strix Halo esta medido; la R9700 queda fuera por fallo de compilacion de kernels en RDNA4 con el SDK 0.3.0.
- La comparacion de rendimiento no es equivalente: Loom usa decodificacion especulativa en las filas de un stream y llama.cpp no, y las mediciones se tomaron en fechas y runners distintos.
- El autor reconoce que no hay evidencia de tests de kernels (`kernel_tests`: sin evidencia) y que la verificacion contra referencia llama.cpp (`golden`) aparece incompleta en la model card.
- Idiomas soportados no documentados: riesgo de comportamiento irregular fuera del ingles y de los idiomas vistos en el entrenamiento original.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo thinking activado por defecto puede incrementar el coste y la latencia si no se desactiva.
- Concurrencia limitada a 4 peticiones simultaneas y 65.536 tokens de salida maximos por peticion.
- Repositorio con 0.0 GB declarados y solo 84 descargas: madurez y soporte comunitario muy limitados; conviene fijar la version exacta (`hrx-loom==0.3.0`) en produccion.
- La licencia MIT se declara en la model card, pero no se detallan las condiciones del modelo base mas alla de la referencia a `unsloth/Inkling-2-Mini-GGUF`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Inkling-2-Mini-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de medicion DevLab Dispatch: https://github.com/loom-fun/loom-skills/actions/runs/46778362158
