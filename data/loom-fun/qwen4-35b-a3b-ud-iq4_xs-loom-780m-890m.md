# loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M es un paquete de despliegue de Loom creado por loom-fun que empaqueta el GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF` en su cuantizacion UD-IQ4_XS. No es un modelo nuevo: es una distribucion optimizada para ejecutar el modelo base Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos) sobre GPU integradas AMD Radeon 780M (gfx1103) y 890M (gfx1150) mediante el runtime Loom, que utiliza la memoria del sistema a traves del GTT.

La relevancia practica del paquete es que permite servir un modelo MoE de 35B en un equipo de 32 GB de RAM sin GPU dedicada, con una ventana de 32.768 tokens por peticion dentro de un presupuesto de memoria de 25 GB (23,3 GiB). Incluye decodificacion especulativa con MTP a profundidad 3 activada por defecto, API compatible con OpenAI, soporte de tool calling y modo de razonamiento configurable.

Los datos de rendimiento publicados corresponden unicamente a la Radeon 890M (Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500, Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0); el autor indica explicitamente que el paquete no se ha ejecutado todavia en una 780M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B, MoE segun el nombre del modelo) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF); borrador MTP en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (el checkpoint se descarga desde unsloth/Qwen4-35B-A3B-GGUF @ 3260a77); el paquete incluye programas Loom (`program/*.loom`, `*weights.loom`) |

## Arquitectura y entrenamiento

El paquete no modifica los pesos del modelo base: el checkpoint GGUF (29,8 GiB en disco, 10,7 GiB de tabla n-grama que Loom transmite en streaming) y el borrador MTP (`mtp-Qwen4-35B-A3B-Q4_K.gguf`) se obtienen de `unsloth/Qwen4-35B-A3B-GGUF` en el commit `3260a77`. La arquitectura interna del modelo base (tipo de transformer, composicion del dataset de entrenamiento, numero de tokens, uso de RLHF o DPO) no se detalla en la informacion disponible.

La innovacion tecnica del paquete es el runtime Loom: ejecuta el modelo sobre GPU integradas AMD usando memoria del sistema a traves del GTT, con slabs de estado (8 MiB) y de pesos (64 MiB) y un pool con respaldo elastico. La decodificacion especulativa con MTP a profundidad 3 viene activada por defecto, y una de las puertas de verificacion (`spec`) comprueba que la salida con decodificacion especulativa activada coincide exactamente con la obtenida desactivandola.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`; niveles de `reasoning_effort` low, high y xhigh (por defecto high).
- Tool calling al estilo OpenAI (`tools` y `tool_calls`), verificado con la puerta `agent` en conversaciones multi-turno con razonamiento activado y desactivado.
- Decodificacion especulativa con MTP (profundidad 3) activada por defecto.
- Concurrencia de 4 peticiones simultaneas con hasta 64 pendientes.
- Parametros de muestreo: temperature (por defecto 1.0), top_p (0.95), top_k (20), seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la admite.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en un portatil o mini-PC con Ryzen AI y 32 GB de RAM: el paquete sirve un modelo MoE de 35B sin GPU dedicada usando el GTT, con hasta 32.768 tokens por peticion, lo que permite mantener conversaciones largas en local sin enviar datos a la nube.
- Procesamiento de documentos largos: la puerta de rendimiento confirma que un prompt de 31.027 tokens se completa dentro del presupuesto de 25 GB (pico de uso de GTT de 24,85 GB), con velocidades de prefill de 631 a 673 tokens/s para documentos de 1k a 16k, adecuado para resumen y analisis de contratos, informes o expedientes.
- Agentes con tool calling en entornos de desarrollo: la API compatible con OpenAI y el soporte de `tools`/`tool_calls` verificado en multi-turno permiten integrar el modelo en frameworks de agentes existentes sin adaptadores propios.
- Razonamiento con esfuerzo configurable: los niveles `reasoning_effort` (low, high, xhigh) permiten ajustar el coste computacional por consulta, util para clasificacion y triaje rapido (low) frente a analisis complejos (xhigh).
- Servicio multi-cliente en local: con 4 peticiones concurrentes y 66,1 tokens/s de decodificacion agregada, puede atender a un pequeno equipo de desarrollo o un laboratorio con varios usuarios compartiendo el mismo servidor.
- Evaluacion e investigacion de decodificacion especulativa: el paquete incluye `REPORT.md` e `info.json` con cada ejecucion y sus comandos, y puertas de verificacion reproducibles (`golden`/`compare`, `spec`, `sampling`), lo que lo convierte en una base practica para estudiar MTP y decodificacion especulativa en hardware integrado.
- Despliegue en equipos con GPU integrada AMD sin CUDA: para entornos donde llama.cpp ROCm no cabe en memoria (mantiene residente el GGUF completo de 29,8 GiB), Loom ofrece una alternativa que si cabe en 32 GB.

## Benchmarks y rendimiento

Radeon 890M (Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500), tokens por segundo, mediana de 3 sesiones, medido el 2026-12-15:

| Metrica | Loom |
|---|---|
| Decode, prompt corto | 33,7 |
| Decode tras 2k de contexto | 40,1 |
| Prefill, documento de 1k | 631 |
| Prefill, documento de 8k | 673 |
| Prefill, documento de 16k | 632 |
| 4 streams, decode agregado | 66,1 |

Resultados de las puertas de correccion (ejecutadas en la Radeon 890M contra referencias de llama.cpp b1397 registradas en un Strix Halo con el mismo GGUF):

| Puerta | Que comprueba | Resultado |
|---|---|---|
| `golden` / `compare` | Salida greedy frente a llama.cpp token a token | pasa en 13 de 14 prompts |
| `spec` | Decodificacion especulativa activada da exactamente la misma salida que desactivada | pasa |
| `agent` | Tool calling multi-turno con razonamiento activado y desactivado | pasa |
| `sampling` | Parametros de muestreo y distribucion del primer token frente a llama.cpp | pasa |
| `consistency` | Peticiones concurrentes coinciden con las mismas ejecutadas en solitario | falla: tras peticiones concurrentes, en 2 de 4 prompts una peticion posterior en solitario puede elegir una palabra casi empatada distinta (diferencia de log-prob en llama.cpp de 0,04 a 0,53) |
| `kernel_tests`, `kl`, `logits` | | no ejecutadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: equipo de 32 GB de RAM; presupuesto de memoria de 25 GB (23,3 GiB) para el preset `chat-25gb`. Pico de uso de GTT de 24,85 GB con un prompt de 31.027 tokens.
- GPU: AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103). Medido solo en la 890M; no se ha ejecutado en la 780M.
- Configuracion del sistema necesaria: limite de GTT a 24 GiB (`sudo amd-ttm --set 24`, paquete Ubuntu `amd-debug-tools`, requiere reinicio) y limite de memoria bloqueada ilimitado (`echo '* - memlock unlimited' | sudo tee /etc/security/limits.d/90-memlock.conf`, requiere cerrar sesion).
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`). llama.cpp ROCm b1397 no cabe en esta maquina porque mantiene residente el GGUF completo de 29,8 GiB.
- Latencia y throughput: 33,7 tokens/s en decode con prompt corto, 40,1 tokens/s tras 2k de contexto, 631-673 tokens/s en prefill y 66,1 tokens/s de decode agregado con 4 streams.
- No cabe en GPU consumer con VRAM dedicada por el tamano del peso; el enfoque del paquete es precisamente la ejecucion sobre GPU integrada con memoria del sistema.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B (Loom, UD-IQ4_XS) | Qwen4-35B-A3B (llama.cpp ROCm b1397) | Qwen4-35B-A3B (unsloth GGUF, sin empaquetar) |
|---|---|---|---|
| Parametros | 35B totales, 3B activos | 35B totales, 3B activos | 35B totales, 3B activos |
| Contexto | 32.768 tokens por peticion | no disponible | no disponible |
| Memoria residente | 25 GB de presupuesto, GTT con streaming de la tabla n-grama de 10,7 GiB | 29,8 GiB (GGUF completo residente) | depende del runtime |
| Encaje en 32 GB con GPU integrada | si (medido en 890M) | no cabe en la maquina medida | depende del runtime |
| Decodificacion especulativa | MTP, profundidad 3, por defecto | no disponible | no disponible |
| Licencia | MIT | MIT (modelo base) | MIT (modelo base) |
| Disponibilidad | paquete Loom en Hugging Face (153 descargas) | runtime publico | GGUF publico en Hugging Face |

## Limitaciones y advertencias

- La puerta `consistency` falla: tras peticiones concurrentes, una peticion posterior en solitario puede elegir una palabra casi empatada distinta (diferencia de log-prob en llama.cpp de 0,04 a 0,53) respecto a un servidor recien iniciado. Relevante para cargas con concurrencia y requisitos de reproducibilidad estricta.
- En la puerta `golden`, 1 de 14 prompts diverge de llama.cpp ("Write a haiku about compilers."): Loom escribe "juxtaposition." donde llama.cpp escribe "juxtaposition/cutting" (diferencia de log-prob en llama.cpp de 2,0 a 3,4). El propio autor senala que llama.cpp tampoco es exacto en la cuantizacion Q4_K_M (desviacion de hasta 3,4 en sus peores posiciones).
- Las puertas `kernel_tests`, `kl` y `logits` no se ejecutaron.
- No medido en Radeon 780M; el rendimiento en gfx1103 es desconocido.
- La entrada de imagen no esta soportada por Loom aunque el modelo original si la admite.
- Requiere ajustes del sistema (limite de GTT a 24 GiB y memlock ilimitado) que implican reinicio y cierre de sesion; sin ellos el paquete no funciona correctamente.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Herramienta loom-skills: https://github.com/loom-fun/loom-skills
- Evidencia de mediciones: REPORT.md e info.json incluidos en el repositorio del paquete
