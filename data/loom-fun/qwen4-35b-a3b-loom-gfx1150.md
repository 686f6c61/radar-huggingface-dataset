# loom-fun/Qwen4-35B-A3B-Loom-gfx1150

## Resumen

Qwen4-35B-A3B-Loom-gfx1150 es un paquete de despliegue para Loom, el runtime de inferencia de ROCm/hrx-system, que permite ejecutar el modelo GGUF Qwen4-35B-A3B (cuantizacion Q4_K_M) en las GPU integradas AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103). Lo publica el usuario loom-fun y se apoya en el checkpoint base loom-fun/Qwen4-35B-A3B-GGUF, sin modificar los pesos. El objetivo es servir un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos en una maquina de 32 GB de RAM compartida con la GPU, un escenario donde llama.cpp ROCm no cabe porque mantiene residente el GGUF completo de 33,5 GiB.

La relevancia de este paquete es que demuestra inferencia util (28 tokens/s en decodificacion, 655-709 tokens/s en prefill) en hardware de portatil con GPU integrada, mediante streaming de tablas n-gram desde el checkpoint y decodificacion especulativa con MTP a profundidad 3. El paquete expone una API compatible con OpenAI, soporte de tool calling y modo de razonamiento configurable. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nombre del modelo base; detalles de capas no disponibles) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas Loom (`*.loom`, `*weights.loom`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: distribuye los programas Loom (`program/*.loom`, `*weights.loom`) y la configuracion (`tokenizer.json`, `llm_config.json`, `config.json`) para ejecutar el GGUF Qwen4-35B-A3B-Q4_K_M. El autor indica que el checkpoint se descarga desde loom-fun/Qwen4-35B-A3B-GGUF en la revision `900d704`. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La innovacion tecnica del paquete es el modo de ejecucion de Loom: en lugar de mantener residente el GGUF completo (33,5 GiB), hace streaming de la tabla n-gram de 26,8 GiB desde el checkpoint y opera con un presupuesto de memoria de 28,5 GB. Ademas, activa decodificacion especulativa con MTP a profundidad 3 por defecto. El paquete esta construido con loom-skills y se sirve mediante `loom-serve` con `--pool_backing=elastic`, `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}` y admite `reasoning_effort` en niveles low, high y xhigh (por defecto high).
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Razonamiento multi-paso y agentes: la puerta `agent` de validacion comprueba tool calling multi-turno con thinking activado y desactivado.
- Decodificacion especulativa MTP a profundidad 3, activada por defecto.
- Concurrencia de 4 peticiones simultaneas con 64 pendientes.
- Muestreo configurable: temperature (1.0 por defecto), top_p (0.95), top_k (20), seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la admite.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil con GPU integrada AMD: el paquete sirve hasta 32.768 tokens de contexto con 4 peticiones concurrentes dentro de un presupuesto de 28,5 GB, lo que permite mantener conversaciones largas sin depender de la nube.
- Agentes con tool calling en entornos de desarrollo: la API OpenAI-style y el soporte de `tools`/`tool_calls` permiten integrar el modelo en flujos de agentes que invocan funciones externas, con thinking activado o desactivado segun la tarea.
- Procesamiento de documentos largos en local: con 655-709 tokens/s de prefill en documentos de 1k a 16k tokens, es viable resumir o extraer informacion de contratos, informes o articulos de hasta 32k tokens en una maquina de 32 GB.
- Generacion de codigo asistida en un IDE local: el modelo expone un endpoint compatible con OpenAI en `127.0.0.1:8080/v1/chat/completions`, por lo que puede conectarse a extensiones de editor que hablen ese protocolo.
- Servicio multiusuario ligero en un equipo compacto: con 4 peticiones concurrentes y 56,6 tokens/s agregados en decodificacion, puede atender a un pequeno equipo de desarrollo en una unica maquina.
- Evaluacion y prototipado de modelos MoE en hardware AMD de gama integrada: el paquete incluye `REPORT.md` e `info.json` con comandos y mediciones reproducibles, util para comparar el rendimiento de Loom frente a llama.cpp ROCm en el mismo equipo.
- Razonamiento con esfuerzo configurable: los niveles `reasoning_effort` (low, high, xhigh) permiten ajustar el coste de computo segun la dificultad de la tarea, desde respuestas rapidas hasta analisis mas profundos.

## Benchmarks y rendimiento

Mediciones del autor en Radeon 890M, tokens por segundo, mediana de 3 sesiones, con MTP a profundidad 3:

| Metrica | Loom |
|---|---|
| Decodificacion, prompt corto | 28,0 |
| Decodificacion tras 2k de contexto | 26,4 |
| Prefill, documento de 1k | 655 |
| Prefill, documento de 8k | 709 |
| Prefill, documento de 16k | 660 |
| Decodificacion agregada, 4 streams | 56,6 |

Entorno de medida: Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500, Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0, medido el 2026-12-14. El autor senala que llama.cpp ROCm b1397 no cabe en esta maquina porque mantiene residente el GGUF completo de 33,5 GiB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Puertas de validacion ejecutadas en Radeon 890M (loom-benchmark `gates.sh`, LEVEL=dev, 2026-12-14):

| Puerta | Que comprueba | Resultado |
|---|---|---|
| `golden` / `compare` | Salida greedy frente a llama.cpp con el mismo GGUF, token a token | pasa |
| `spec` | La decodificacion especulativa produce exactamente la misma salida que desactivada | pasa |
| `agent` | Tool calling multi-turno, con thinking activado y desactivado | pasa |
| `sampling` | Parametros de muestreo y distribucion del primer token frente a llama.cpp | pasa |
| `consistency` | Peticiones concurrentes coinciden con las mismas ejecutadas en solitario | falla: tras peticiones concurrentes, una peticion posterior en solitario sobre 2 de 4 prompts puede elegir una palabra casi empatada distinta (diferencia de log-prob de 0,18 en llama.cpp) |
| `kernel_tests`, `kl`, `logits` | | no ejecutadas |

## Requisitos de hardware

- Maquina de 32 GB de RAM como minimo; el presupuesto de memoria configurado es de 28,5 GB (`--memory_bytes=28500000000`).
- GPU: AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103). El autor solo ha medido en la 890M y no lo ha ejecutado aun en una 780M.
- La GPU usa RAM del sistema a traves de GTT, que Linux limita por defecto a la mitad de la RAM; hay que elevarlo a 27 GiB con `sudo amd-ttm --set 27` (paquete Ubuntu `amd-debug-tools`) y reiniciar.
- Limite de memoria bloqueada ilimitado: `echo '* - memlock unlimited' | sudo tee /etc/security/limits.d/90-memlock.conf` y volver a iniciar sesion.
- Despliegue mediante `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`; el endpoint es compatible con OpenAI.
- No cabe en GPU consumer de escritorio convencionales (no hay datos para A100, H100 o RTX 4090 en la informacion disponible); el diseno apunta a portatiles con GPU integrada AMD y memoria compartida.
- Latencia y throughput: 28,0 tokens/s en decodificacion con prompt corto, 26,4 tras 2k de contexto, 655-709 tokens/s de prefill y 56,6 tokens/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-gfx1150 | 35B totales / 3B activos | 32.768 tokens | 28,0 tok/s decodificacion en 890M | MIT | Paquete Loom en Hugging Face |
| Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible | no disponible | MIT (segun el paquete derivado) | GGUF en Hugging Face |
| llama.cpp ROCm b1397 con el mismo GGUF | 35B totales / 3B activos | no disponible | No cabe en la maquina de 32 GB (GGUF residente de 33,5 GiB) | MIT | Runtime generico |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La puerta `consistency` falla: tras peticiones concurrentes, una peticion posterior en solitario sobre 2 de 4 prompts puede elegir una palabra casi empatada distinta (diferencia de log-prob de 0,18 en llama.cpp). Es un caveat relevante para produccion con concurrencia.
- Las puertas `kernel_tests`, `kl` y `logits` no se han ejecutado.
- Solo se ha medido en Radeon 890M; el rendimiento en Radeon 780M (gfx1103) no esta verificado.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream la admite.
- Requiere ajustes de sistema (GTT a 27 GiB y memlock ilimitado) que implican reinicio y cierre de sesion; sin ellos el despliegue falla.
- Riesgo de alucinacion y sesgos del modelo base: no hay informacion disponible en la model card.
- Idiomas soportados: no disponible.
- La licencia MIT figura en el paquete; conviene verificar la licencia del checkpoint base Qwen4-35B-A3B-GGUF antes de uso comercial.
- El paquete tiene 32 descargas y 1 like en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramientas loom-skills: https://github.com/loom-fun/loom-skills
- Evidencias de rendimiento y puertas de validacion: `REPORT.md` e `info.json` incluidos en el repositorio del paquete
