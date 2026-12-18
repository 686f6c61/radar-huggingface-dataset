# loom-fun/Inkling-2-Mini-Loom-gfx1150

## Resumen

Inkling-2-Mini-Loom-gfx1150 es un paquete de despliegue para el runtime Loom (hrx-loom 0.3.0) del modelo multimodal Inkling-2-Mini en cuantizacion UD-Q4_K_XL. Lo publica el usuario loom-fun y no contiene pesos propios: los ficheros GGUF (checkpoint, drafter DSpark y proyector `mmproj-F16.gguf`) se descargan de `unsloth/Inkling-2-Mini-GGUF` en la revision fijada `8078d14`. El paquete incluye los programas Loom, la configuracion del modelo y la evidencia de mediciones.

Su relevancia es especifica: permite ejecutar un modelo de imagen-texto a texto con decodificacion especulativa (DFlash, profundidad 7) sobre las GPU integradas AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103), usando memoria del sistema a traves de GTT. El autor reporta mejoras de 2 a 4 veces en prefill y de 1,5 a 2,7 veces en decodificacion frente a llama.cpp ROCm b1394 sobre el mismo GGUF.

La ficha describe el paquete de despliegue y el modelo subyacente; los datos de arquitectura, parametros y entrenamiento del modelo base no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto a texto; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por peticion (preset `chat-25gb`) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); drafter DSpark en Q8_0; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (descargados de `unsloth/Inkling-2-Mini-GGUF`); programas y pesos en formato Loom (`*.loom`, `*weights.loom`) |
| Runtime | hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`) |
| API | OpenAI-compatible `/v1/chat/completions` |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | DFlash, profundidad 7, activada por defecto |
| Presupuesto de memoria | 25 GB (`--memory_bytes=25000000000`) |
| Hardware objetivo | AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base. Lo que si se describe es el esquema de inferencia: un checkpoint GGUF multimodal acompanado de un proyector de vision `mmproj-F16.gguf` y de un modelo borrador (drafter) DSpark en Q8_0 para decodificacion especulativa con profundidad 7. El runtime Loom ejecuta programas compilados (`program/*.loom`) que implementan la atencion, el prefill y la decodificacion sobre la GPU integrada, accediendo a la RAM del sistema mediante GTT.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). El modelo subyacente se distribuye como GGUF por unsloth; la cuantizacion es UD-Q4_K_XL. La innovacion tecnica del paquete es el motor Loom con decodificacion especulativa DFlash y soporte de vision sobre iGPU AMD, con verificacion de correccion frente a llama.cpp (gates `golden`, `vision`, `consistency`, `spec`, `agent`, `sampling`).

## Capacidades

- Generacion de texto y razonamiento: modo de razonamiento activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`; parametro `reasoning_effort` de `none` a `max` (por defecto `high`).
- Entrada de imagen: partes `image_url` en estilo OpenAI, mediante el proyector `mmproj-F16.gguf`.
- Tool calling: `tools` y `tool_calls` en estilo OpenAI, con soporte multi-turno (gate `agent` superado con razonamiento activado y desactivado).
- Decodificacion especulativa DFlash (profundidad 7) activada por defecto, con salida identica a la version sin especulacion (gate `spec`).
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de 4 peticiones con resultados consistentes frente a ejecuciones aisladas (gate `consistency`).
- Contexto de hasta 65.536 tokens por peticion dentro del presupuesto de 25 GB.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente local con vision en portatiles AMD: ejecutar un modelo imagen-texto a texto en un Ryzen AI 9 HX 375 o Ryzen 9 7940HS sin GPU dedicada, usando la iGPU y 25 GB de RAM del sistema; adecuado para prototipos y uso personal con documentos o capturas.
- Analisis de documentos largos: el contexto de 65.536 tokens permite procesar informes o expedientes completos en una sola peticion; el prefill de 807 tokens/s (890M) con documentos de 1k y 706 tokens/s con 32k hace viable el procesamiento de textos extensos.
- Agentes con tool calling: el soporte de `tools`/`tool_calls` multi-turno y el modo de razonamiento permiten construir agentes que encadenan llamadas a funciones; el gate `agent` valida el comportamiento con razonamiento activado y desactivado.
- Atencion al cliente o chat multi-turno: la API compatible con OpenAI permite integrar el modelo en aplicaciones existentes sin cambios de cliente; la concurrencia de 4 peticiones cubre cargas ligeras.
- Procesamiento por lotes en local: con 4 flujos concurrentes y 41,8 tokens/s agregados en la 890M, es adecuado para tareas de resumen o clasificacion por lotes en un equipo de escritorio.
- Evaluacion y desarrollo de motores de inferencia: los gates de correccion y las mediciones reproducibles (REPORT.md, info.json) sirven para comparar motores y validar cuantizaciones GGUF frente a llama.cpp.
- Vision aplicada a capturas o imagenes de producto: el soporte de `image_url` permite describir o extraer informacion de imagenes en flujos locales sin envio de datos a la nube.

## Benchmarks y rendimiento

Mediciones del autor con el mismo GGUF y prompts, mediana de 3 sesiones, frente a llama.cpp ROCm b1394. Ambos motores usan DSpark en flujos de un solo stream (Loom profundidad 7, llama.cpp profundidad 3); la cifra de 4 flujos de llama.cpp no usa especulacion.

| Metrica | 890M Loom | 890M llama.cpp | 780M Loom | 780M llama.cpp |
|---|---|---|---|---|
| Decodificacion, prompt corto (tok/s) | 27,2 | 10,0 | 28,2 | 12,1 |
| Decodificacion tras 2k de contexto (tok/s) | 22,7 | 14,8 | 24,1 | 16,4 |
| Decodificacion tras 32k de contexto (tok/s) | 19,8 | 10,5 | 20,4 | 10,0 |
| Prefill, documento de 1k (tok/s) | 807 | 180 | 700 | 178 |
| Prefill, documento de 8k (tok/s) | 812 | 184 | 725 | 181 |
| Prefill, documento de 32k (tok/s) | 706 | 106 | 632 | 86 |
| 4 flujos, decodificacion agregada (tok/s) | 41,8 | 22,7 | 42,1 | 26,5 |

Entorno: Radeon 890M en Ryzen AI 9 HX 375 con 32 GB LPDDR5X-7500; Radeon 780M en Ryzen 9 7940HS con 32 GB DDR5-5600; Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0, medido el 2026-12-14. En la 780M, la ejecucion de llama.cpp con 4 flujos y especulacion provoco un fallo de GPU, por lo que se muestra la cifra sin especulacion.

Gates de correccion superados en la 890M (loom-benchmark `gates.sh`, LEVEL=dev, 2026-12-14): `golden`/`compare`, `vision`, `consistency`, `spec`, `agent` y `sampling`. `consistency` y `spec` tambien pasaron en la 780M. `kernel_tests`, `kl` y `logits` no se ejecutaron. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Maquina con 32 GB de RAM como minimo; el preset `chat-25gb` usa un presupuesto de 25 GB (`--memory_bytes=25000000000`).
- GPU objetivo: AMD Radeon 890M (gfx1150) o Radeon 780M (gfx1103), integradas en Ryzen AI 9 HX 375 y Ryzen 9 7940HS respectivamente.
- La GPU usa RAM del sistema via GTT; Linux la limita por defecto a la mitad de la RAM. Hay que subirla a 24 GiB con `sudo amd-ttm --set 24` (paquete `amd-debug-tools` de Ubuntu) y reiniciar.
- Limite de memoria bloqueada: hay que fijar `memlock unlimited` en `/etc/security/limits.d/90-memlock.conf` y volver a iniciar sesion.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete; llama.cpp solo aparece como referencia de comparacion.
- Latencia y throughput: ver la tabla de benchmarks (decodificacion de 27,2 tok/s en la 890M con prompt corto; prefill de 807 tok/s con 1k).

## Comparativa con modelos similares

No hay informacion sobre modelos comparables en la informacion disponible. La unica referencia de comparacion es el motor llama.cpp ROCm b1394 ejecutando el mismo GGUF, cuyos resultados aparecen en la tabla de benchmarks.

| Alternativa | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama.cpp ROCm b1394 + mismo GGUF | no disponible | no disponible | 10,0 tok/s decodificacion corta en 890M; 180 tok/s prefill 1k | no disponible | no disponible |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD concreto (gfx1150 y gfx1103) y al runtime hrx-loom 0.3.0; no se documenta funcionamiento en otras GPU ni en CPU.
- Requiere 32 GB de RAM y ajustes del sistema (GTT a 24 GiB, `memlock unlimited`) antes de funcionar.
- El repositorio ocupa 0,0 GB porque no incluye los pesos: `loom-fetch` los descarga de `unsloth/Inkling-2-Mini-GGUF` en la revision `8078d14`, por lo que se necesita conexion y acceso a Hugging Face.
- La cuantizacion UD-Q4_K_XL introduce perdida de precision frente al modelo original; no hay evaluacion de calidad (benchmarks academicos) en la informacion disponible.
- Los gates `kernel_tests`, `kl` y `logits` no se ejecutaron, por lo que la correccion numerica de los kernels no esta verificada.
- En la Radeon 780M, llama.cpp con especulacion y 4 flujos provoco un fallo de GPU; no se documenta si Loom tiene riesgos equivalentes.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial; el modelo base se distribuye bajo la misma licencia segun las etiquetas.
- El modo de razonamiento esta activado por defecto y consume tokens adicionales; conviene desactivarlo cuando no se necesite.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/Inkling-2-Mini-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Herramientas loom-skills: https://github.com/loom-fun/loom-skills
- Evidencia de mediciones y gates: `REPORT.md` e `info.json` incluidos en el repositorio
