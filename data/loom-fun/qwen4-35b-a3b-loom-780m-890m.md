# loom-fun/Qwen4-35B-A3B-Loom-780M-890M

## Resumen

Qwen4-35B-A3B-Loom-780M-890M es un paquete de despliegue (formato Loom) que empaqueta el modelo Qwen4-35B-A3B en cuantizacion Q4_K_M (GGUF de 33,5 GiB) para ejecutarlo sobre las GPU integradas AMD Radeon 780M (gfx1103) y Radeon 890M (gfx1150), que comparten memoria del sistema mediante GTT. Lo publica el usuario loom-fun y se apoya en el runtime Loom (`hrx-loom`, del proyecto ROCm/hrx-system) y en la herramienta loom-skills. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura A3B.

El paquete resuelve un problema muy concreto: ejecutar un modelo de 35B en un portatil o mini-PC con 32 GB de RAM y GPU integrada AMD, donde llama.cpp ROCm no cabe porque mantiene residente el GGUF completo de 33,5 GiB. Loom en cambio hace streaming de la tabla n-gram de 26,8 GiB desde el checkpoint y aplica decodificacion especulativa MTP (multi-token prediction) con profundidad 3, logrando 28,0 tokens/s en decodificacion de prompt corto sobre una Radeon 890M (Ryzen AI 9 HX 375).

Es relevante ahora porque demuestra inferencia de un MoE grande con presupuesto de memoria de 28,5 GB y ventana de 32.768 tokens por peticion en hardware de consumo, con API compatible con OpenAI y soporte de tool calling. La licencia es MIT. Solo se ha medido en la 890M; el autor indica que aun no se ha ejecutado en la 780M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura A3B del modelo base); empaquetado y runtime Loom |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF base); el paquete incluye programas Loom y tabla n-gram de 26,8 GiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) + programas Loom (`program/*.loom`, `*weights.loom`) |
| Presupuesto de memoria | 28,5 GB (`--memory_bytes=28500000000`) |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |
| Concurrencia | 4 peticiones concurrentes, 64 pendientes |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. El paquete Loom no modifica el GGUF: lo carga tal cual y lo ejecuta mediante programas compilados para las arquitecturas gfx1150 (Radeon 890M) y gfx1103 (Radeon 780M). La innovacion principal no esta en el entrenamiento del modelo, sino en el runtime: Loom hace streaming de la tabla n-gram de 26,8 GiB desde el checkpoint en lugar de mantenerla residente, y usa decodificacion especulativa con MTP a profundidad 3 para acelerar la generacion.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO, ya que la ficha del modelo base no esta incluida en la informacion proporcionada. El paquete se construyo con loom-skills y fija el checkpoint de origen en `loom-fun/Qwen4-35B-A3B-GGUF` en el commit `900d704`.

## Capacidades

- Generacion de texto y razonamiento: modo de razonamiento activado por defecto, con `reasoning_effort` configurable en low, high y xhigh (por defecto high). Se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling / function calling: soporta el esquema OpenAI de `tools` y `tool_calls`.
- Agentes y razonamiento multi-paso: validado en la puerta `agent` con tool calling multi-turno, con razonamiento activado y desactivado.
- Decodificacion especulativa MTP a profundidad 3, activada por defecto, con salida identica a la version sin especulacion (puerta `spec` superada).
- Multilingue: no disponible (idiomas no declarados en la informacion).
- Vision: el modelo base tiene entrada de imagen, pero Loom no la soporta en este paquete.
- Muestreo configurable: temperature (por defecto 1.0), top_p (0.95), top_k (20), seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- API HTTP compatible con OpenAI para chat completions.

## Casos de uso

- Asistente local en portatil o mini-PC con GPU integrada AMD: ejecutar un MoE de 35B en 32 GB de RAM con ventana de 32.768 tokens, usando el runtime Loom con presupuesto de 28,5 GB y streaming de la tabla n-gram, sin necesidad de GPU dedicada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 32.768 tokens por peticion y 4 peticiones concurrentes, mediante la API compatible con OpenAI y tool calling para consultar sistemas internos.
- Agentes de codigo con herramientas: el soporte de `tools`/`tool_calls` y el razonamiento multi-paso permiten integrar el modelo en pipelines que invocan funciones externas (busqueda, ejecucion de tests, acceso a repositorios).
- Razonamiento con esfuerzo configurable: usar `reasoning_effort` en low para tareas rapidas y en high o xhigh para tareas complejas, desactivando el modo think cuando se prioriza latencia.
- Procesamiento de documentos largos: prefill de 655 a 709 tokens/s en documentos de 1k a 16k tokens, adecuado para resumir o extraer informacion de documentos de hasta 32k tokens.
- Servicio multiusuario ligero: 4 peticiones concurrentes con 64 pendientes y 56,6 tokens/s de decodificacion agregada en 4 flujos, suficiente para un equipo pequeno o un entorno de desarrollo compartido.
- Evaluacion y benchmarking de runtimes: el paquete incluye `REPORT.md` e `info.json` con comandos y mediciones, util para reproducir comparativas frente a llama.cpp ROCm en hardware AMD.

## Benchmarks y rendimiento

Mediciones del autor sobre Radeon 890M (Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500, Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0, 2026-12-14). Tokens por segundo, mediana de 3 sesiones, con MTP a profundidad 3:

| Metrica | Loom |
|---|---|
| Decodificacion, prompt corto | 28,0 |
| Decodificacion tras 2k de contexto | 26,4 |
| Prefill, documento de 1k | 655 |
| Prefill, documento de 8k | 709 |
| Prefill, documento de 16k | 660 |
| Decodificacion agregada, 4 flujos | 56,6 |

Puertas de correctitud ejecutadas en la Radeon 890M (loom-benchmark `gates.sh`, LEVEL=dev, 2026-12-14):

| Puerta | Que comprueba | Resultado |
|---|---|---|
| `golden` / `compare` | Salida greedy frente a llama.cpp con el mismo GGUF, token a token; toda divergencia es un empate cercano | pasa |
| `spec` | La decodificacion especulativa activada da exactamente la misma salida que desactivada | pasa |
| `agent` | Tool calling multi-turno, con razonamiento activado y desactivado | pasa |
| `sampling` | Los parametros de muestreo se comportan segun lo especificado; la distribucion del primer token coincide con llama.cpp | pasa |
| `consistency` | Peticiones concurrentes coinciden con las mismas ejecutadas en solitario | falla: tras peticiones concurrentes, una peticion posterior en solitario sobre 2 de 4 prompts puede elegir una palabra casi empatada distinta (diferencia de log-prob de 0,18 en llama.cpp) que en un servidor recien arrancado |
| `kernel_tests`, `kl`, `logits` | no ejecutadas | no ejecutadas |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: requiere una maquina con 32 GB de RAM. El presupuesto de memoria de Loom es de 28,5 GB (`--memory_bytes=28500000000`).
- GPU: Radeon 890M (gfx1150) y Radeon 780M (gfx1103). Solo se ha medido en la 890M; no se ha ejecutado en la 780M.
- Memoria grafica compartida: la GPU usa RAM del sistema via GTT, que Linux limita por defecto a la mitad de la RAM. Hay que elevarla a 27 GiB con `sudo amd-ttm --set 27` (paquete Ubuntu `amd-debug-tools`) y reiniciar.
- Limite de memoria bloqueada: Loom necesita `memlock` ilimitado (Ubuntu por defecto 8 MiB); se configura con `echo '* - memlock unlimited' | sudo tee /etc/security/limits.d/90-memlock.conf` y hay que cerrar y reabrir sesion.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. llama.cpp ROCm b1397 no cabe en esta maquina porque mantiene residente el GGUF completo de 33,5 GiB.
- Latencia y throughput: 28,0 tokens/s en decodificacion de prompt corto, 26,4 tras 2k de contexto, 56,6 tokens/s agregados con 4 flujos, y prefill de 655 a 709 tokens/s segun longitud del documento (890M).
- No cabe en GPU de consumo con VRAM dedicada insuficiente (por ejemplo, 8-16 GB) sin el esquema de memoria compartida de Loom; no hay datos de despliegue en A100, H100 ni RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Loom-780M-890M | 35B totales / 3B activos | 32.768 tokens | 28,0 tok/s decodificacion en Radeon 890M | MIT | Paquete Loom en Hugging Face |
| Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | no disponible en la informacion | no disponible | MIT (segun el paquete) | GGUF en Hugging Face |
| llama.cpp ROCm b1397 sobre el mismo GGUF | 35B totales / 3B activos | no disponible | no cabe en la maquina de 32 GB (GGUF de 33,5 GiB residente) | MIT (runtime) | Disponible, pero no ejecutable en este hardware |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La puerta de consistencia falla: tras peticiones concurrentes, una peticion posterior en solitario sobre 2 de 4 prompts puede elegir una palabra casi empatada distinta (diferencia de log-prob de 0,18 en llama.cpp) que en un servidor recien arrancado. Es un caveat relevante para produccion con concurrencia.
- Las puertas `kernel_tests`, `kl` y `logits` no se ejecutaron.
- Solo se ha medido en la Radeon 890M; no hay evidencia de funcionamiento en la Radeon 780M.
- La entrada de imagen no esta soportada por Loom, aunque el modelo base la tiene.
- Requiere ajustes del sistema (GTT a 27 GiB, memlock ilimitado) y una maquina de 32 GB; sin ellos el despliegue falla.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de calidad, sesgos o tasas de alucinacion del modelo base.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-GGUF y del runtime Loom por separado.
- El paquete tiene 18 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-15) con poca validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-Loom-780M-890M
- Modelo base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramienta loom-skills: https://github.com/loom-fun/loom-skills
- Evidencia de mediciones y puertas: `REPORT.md` e `info.json` dentro del repositorio del paquete
