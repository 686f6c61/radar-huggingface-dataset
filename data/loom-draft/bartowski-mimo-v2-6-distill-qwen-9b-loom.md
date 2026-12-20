# loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom

## Resumen

`loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF`, en su cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin intervencion de un LLM en el proceso), apuntando al runtime ROCm/hrx-system y a hardware AMD Strix Halo.

El modelo subyacente es `XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B`, una destilacion de 9B parametros de la familia MiMo V2.6 de Xiaomi sobre una base Qwen de 9B. El interes de este repositorio no es el modelo en si, sino el runtime: ofrece una alternativa a llama.cpp en GPUs AMD con backend ROCm, con mediciones de throughput publicadas en el propio paquete.

Es relevante ahora porque demuestra inferencia de un LLM de 9B en un APU Strix Halo con hasta 40.960 tokens de contexto por peticion, con cifras de prefill entre un 11 % y un 25 % superiores a llama.cpp ROCm en documentos de 1k a 16k tokens. La contrapartida es que se trata de un runtime en estado de borrador, sin pruebas de correccion publicadas y con soporte limitado a una sola peticion concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilacion de MiMo-V2.6 sobre base Qwen; detalles no disponibles) |
| Parametros totales | 9B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (no se ha publicado el peso real) |
| Descargas | 92 |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo subyacente: solo indica que es un checkpoint GGUF de 9B derivado de `MiMo-V2.6-Distill-Qwen-9B` y que se sirve sin modificar. Por el nombre, se trata de un modelo destilado de la familia MiMo V2.6 de Xiaomi sobre una base Qwen de 9B, pero no se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o destilacion supervisada. Tampoco se detalla si emplea atencion lineal, decodificacion especulativa o cabezas MTP; de hecho, la metodologia del benchmark senala explicitamente que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto.

Lo que si describe el repositorio es la capa de ejecucion: `loom-port` genera programas `.loom` a partir del GGUF y el runtime `loom-serve` los ejecuta sobre ROCm/hrx-system. El paquete se construyo contra el commit `cffb8e5e85` de hrx-system con backports de runtime de loom-port (`85a695125d`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde ese commit de loom-port. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (memoria reservada por adelantado).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la tabla de caracteristicas del autor.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutar un modelo de 9B en Q4_K_M sobre GPUs integradas AMD con ROCm, usando `loom-serve` o Lemonade como cliente. Es el escenario principal y el unico validado por el autor.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.308 tok/s en documentos de 1k y 937,5 tok/s en documentos de 32k, el modelo es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o expedientes que no caben en ventanas de 8k.
- Asistente conversacional de un solo usuario: la limitacion a 1 peticion concurrente lo hace apto para uso personal o de escritorio, no para servir a varios usuarios simultaneamente.
- Evaluacion comparativa de runtimes AMD: el repositorio incluye una metodologia reproducible (mismos prompts, mismo runner, misma cuantizacion) que sirve para medir Loom frente a llama.cpp ROCm en tareas de decode y prefill.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente existente cambiando solo la URL base y el nombre del modelo (`XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B`).
- Generacion de codigo y texto general: el modelo base es un Qwen de 9B destilado, categoria habitual para asistencia de codigo y redaccion, aunque el repositorio no publica evaluaciones que lo confirmen.
- Pruebas de integracion en CI con hardware AMD: el flujo `loom-fetch` + `loom-serve` permite levantar un servidor local en runners con GPU AMD para tests de humo de aplicaciones LLM.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, sobre el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D06) a 85 W y los mismos prompts. Valores en tokens por segundo; la mediana de 3 sesiones por fila.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 37,7 | +0 % | no calculado |
| Decode, contexto 2k | 37,3 | -1 % | no calculado |
| Decode, contexto 32k | 31,7 | +0 % | no calculado |
| Prefill, documento 1k | 1308,1 | +25 % | no calculado |
| Prefill, documento 2k | 1350,7 | +24 % | no calculado |
| Prefill, documento 8k | 1302,7 | +18 % | no calculado |
| Prefill, documento 16k | 1182,1 | +11 % | no calculado |
| Prefill, documento 32k | 937,5 | -3 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Un margen dentro de +-3 % se considera empate segun la metodologia del autor. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Para un modelo de 9B en Q4_K_M, el peso ronda los 5-6 GB, pero el autor no publica la cifra; el preset reserva memoria fija con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo sobre el que se midieron los datos de rendimiento.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete esta construido contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port, o `pipx install "hrx-loom[hf]==0.3.0"` para el fetch), Lemonade (`lemonade pull loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom`) y la API OpenAI-compatible en `http://127.0.0.1:8080/v1/chat/completions`.
- Latencia y throughput: decode de 37,7 tok/s en prompt corto y 31,7 tok/s con 32k de contexto; prefill de 1.308 tok/s en documentos de 1k y 937,5 tok/s en documentos de 32k, medidos con espera activa de GPU.
- Limitacion de concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (MiMo-V2.6-Distill-Qwen-9B Q4_K_M en Loom) | 9B | 40.960 tokens | Loom / ROCm (Strix Halo) | MIT | Borrador, sin pruebas de correccion |
| bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF | 9B | no disponible | llama.cpp, Ollama y otros | MIT | Publicado; es el checkpoint base de este paquete |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | Transformers y otros | no disponible | Modelo original; soporta entrada de imagen |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 9B | 65.536 tokens configurados (`-c 65536`) | llama.cpp ROCm | MIT | Referencia de rendimiento usada por el autor |

No se dispone de datos de otros modelos comparables de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tabla de correccion del autor. No hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a una peticion; no apto para servir a multiples usuarios.
- Sin soporte de imagen en Loom, aunque el modelo original si la soporta.
- Tool calling, modo de razonamiento y muestreo figuran como "no determinado".
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- El margen frente a llama.cpp es negativo en prefill de 32k (-3 %) y neutro en decode; las ganancias se concentran en prefill de 1k a 16k.
- Mediciones realizadas en runners distintos entre sesiones, con una sola muestra en la mayoria de las filas y sin barrido de ajuste en ninguno de los dos motores.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo original antes de uso comercial en produccion.
- El repositorio ocupa 0,0 GB, por lo que los pesos pueden no estar realmente alojados en el mismo; el flujo de `loom-fetch` los descarga desde Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-MiMo-V2.6-Distill-Qwen-9B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50515337002
