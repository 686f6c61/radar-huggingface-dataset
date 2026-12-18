# loom-fun/Inkling-2-Mini-Loom-780M-890M

## Resumen

Inkling-2-Mini-Loom-780M-890M es un paquete de despliegue para el runtime Loom (del proyecto ROCm/hrx-system) que empaqueta el modelo multimodal Inkling-2-Mini en su cuantizacion GGUF `UD-Q4_K_XL`, procedente del repositorio `unsloth/Inkling-2-Mini-GGUF`. No es un modelo nuevo ni un fine-tuning: los pesos son los originales sin modificar, y lo que aporta el autor (loom-fun) es la integracion completa con el motor Loom, incluyendo decodificacion especulativa DFlash, soporte de vision, tool calling y una API compatible con OpenAI.

El paquete esta optimizado para ejecutarse en las GPU integradas AMD Radeon 780M (gfx1103) y Radeon 890M (gfx1150), usando memoria del sistema a traves del GTT de Linux. Su relevancia practica es notable: demuestra que un modelo multimodal con ventana de 65.536 tokens puede servirse a velocidades de decodificacion de 20-28 tokens por segundo en hardware APU de consumo con 32 GB de RAM, superando a llama.cpp ROCm en las mismas condiciones.

El nombre del repositorio ("780M-890M") refleja las dos APU objetivo, y el presupuesto de memoria del preset principal (`chat-25gb`) es de 25 GB, lo que exige una maquina con al menos 32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Inkling-2-Mini; el paquete usa runtime Loom con decodificacion especulativa DFlash) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint), Q8_0 (drafter DSpark), F16 (proyector mmproj) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, con programas propietarios de Loom (`*.loom`) y ficheros de configuracion JSON |
| Pipeline | image-text-to-text (multimodal vision-lenguaje) |
| Concurrencia | 4 peticiones simultaneas |
| Presupuesto de memoria | 25 GB (`chat-25gb`, `--memory_bytes=25000000000`) |
| GPU objetivo | AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, numero de capas, atencion, datos de entrenamiento, uso de RLHF/DPO). Lo que si detalla la model card es la capa de inferencia que anade el paquete Loom:

- **Decodificacion especulativa DFlash** con profundidad 7, activada por defecto, usando el drafter `dspark-Inkling-2-Mini-Q8_0.gguf`. En las pruebas, la decodificacion especulativa produce exactamente la misma salida que con ella desactivada (gate `spec` superado).
- **Proyector de vision** `mmproj-F16.gguf` para entrada de imagenes en formato OpenAI `image_url`.
- **Motor Loom** con slab de estado de 8 MiB y slab de pesos de 64 MiB, ejecutando sobre ROCm y usando memoria del sistema via GTT (el limite por defecto de Linux es la mitad de la RAM; se recomienda subirlo a 24 GiB con `amd-ttm --set 24`).
- **Modo de razonamiento** activado por defecto, con control mediante `chat_template_kwargs: {"enable_thinking": false}` y parametro `reasoning_effort` de `none` a `max` (por defecto `high`).

La verificacion de correctitud incluye gates de salida greedy frente a llama.cpp (token a token, con divergencias solo en empates cercanos), vision, consistencia bajo concurrencia, decodificacion especulativa, agente multi-turno con tool calling y muestreo. Los gates `kernel_tests`, `kl` y `logits` no se ejecutaron.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" configurable (activado por defecto, con niveles `reasoning_effort` de `none` a `max`).
- Entrada de imagenes (image-text-to-text) mediante proyector `mmproj-F16.gguf` y partes `image_url` al estilo OpenAI.
- Tool calling / function calling con esquema OpenAI (`tools` y `tool_calls`), validado en escenarios multi-turno de agente.
- Razonamiento multi-paso y uso de agentes (gate `agent` superado con thinking activado y desactivado).
- Decodificacion especulativa DFlash integrada y activada por defecto (profundidad 7).
- Servidor HTTP con API compatible con OpenAI, hasta 4 peticiones concurrentes y 65.536 tokens de contexto por peticion.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente local en portatil con APU AMD**: el paquete esta disenado para ejecutarse en Ryzen AI 9 HX 375 (Radeon 890M) o Ryzen 9 7940HS (Radeon 780M) con 32 GB de RAM, ofreciendo 20-28 tokens/s de decodificacion y 632-812 tokens/s de prefill, suficiente para un asistente conversacional interactivo sin GPU dedicada.
- **Analisis de imagenes en local**: con el proyector `mmproj-F16.gguf` y el pipeline image-text-to-text, se puede enviar una imagen via `image_url` y obtener descripcion, extraccion de texto o respuesta a preguntas sobre ella, sin enviar datos a la nube.
- **Agentes con tool calling**: la API OpenAI con `tools`/`tool_calls` y el gate `agent` validado permiten integrar el modelo en flujos de agente multi-turno (consulta de APIs, ejecucion de funciones) en entornos locales.
- **Procesamiento de documentos largos**: con 65.536 tokens de contexto por peticion y un prefill de 706-812 tokens/s en documentos de 1k a 32k, es adecuado para resumir o consultar documentos extensos en un solo paso.
- **Servicio concurrente de baja escala**: el soporte de 4 peticiones concurrentes con 41,8-42,1 tokens/s agregados permite atender a un pequeno equipo o a un pipeline de tareas paralelas desde una sola maquina.
- **Desarrollo y evaluacion de motores de inferencia**: al incluir programas Loom, `REPORT.md` e `info.json` con todas las mediciones y comandos, sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en el mismo GGUF.
- **Prototipado de asistentes con razonamiento configurable**: el control de `reasoning_effort` y la posibilidad de desactivar el modo thinking permiten ajustar latencia y calidad segun la tarea (rapido para chat, profundo para problemas complejos).

## Benchmarks y rendimiento

Rendimiento medido en tokens por segundo (mediana de 3 sesiones) frente a llama.cpp ROCm b1394 con el mismo GGUF y los mismos prompts. Ambos motores usan DSpark para draft en flujo unico (Loom profundidad 7, llama.cpp profundidad 3). La cifra de 4 flujos de llama.cpp es sin draft.

| Metrica | 890M Loom | 890M llama.cpp | 780M Loom | 780M llama.cpp |
|---|---|---|---|---|
| Decode, prompt corto | 27,2 | 10,0 | 28,2 | 12,1 |
| Decode tras 2k de contexto | 22,7 | 14,8 | 24,1 | 16,4 |
| Decode tras 32k de contexto | 19,8 | 10,5 | 20,4 | 10,0 |
| Prefill, documento de 1k | 807 | 180 | 700 | 178 |
| Prefill, documento de 8k | 812 | 184 | 725 | 181 |
| Prefill, documento de 32k | 706 | 106 | 632 | 86 |
| 4 flujos, decode agregado | 41,8 | 22,7 | 42,1 | 26,5 |

Equipos de prueba: Radeon 890M en Ryzen AI 9 HX 375 con 32 GB LPDDR5X-7500; Radeon 780M en Ryzen 9 7940HS con 32 GB DDR5-5600. Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0, medido el 2026-12-14. En la 780M, la ejecucion de llama.cpp con draft y 4 flujos provoco un cierre de la GPU, por lo que se muestra la cifra sin draft.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **Memoria**: 32 GB de RAM en la maquina; el preset `chat-25gb` reserva 25 GB (`--memory_bytes=25000000000`) y sirve hasta 65.536 tokens por peticion.
- **GPU**: AMD Radeon 890M (gfx1150) o Radeon 780M (gfx1103), usando memoria del sistema via GTT. No se mencionan GPU dedicadas (A100, H100, RTX 4090) en la informacion disponible.
- **Ajustes de sistema obligatorios**: subir el limite GTT a 24 GiB (`sudo amd-ttm --set 24`, paquete Ubuntu `amd-debug-tools`) y establecer `memlock unlimited` en `/etc/security/limits.d/90-memlock.conf`, con reinicio y nuevo inicio de sesion.
- **Despliegue**: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- **Latencia y throughput**: decodificacion de 19,8-28,2 tokens/s y prefill de 632-812 tokens/s segun contexto y APU (ver tabla de benchmarks). Hasta 4 peticiones concurrentes con 41,8-42,1 tokens/s agregados.
- **Almacenamiento**: el repo de Hugging Face ocupa 0,0 GB porque los pesos se descargan bajo demanda desde `unsloth/Inkling-2-Mini-GGUF` (commit `8078d14`).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion disponible es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1394 |
|---|---|---|
| Decode, prompt corto (890M) | 27,2 tok/s | 10,0 tok/s |
| Prefill 8k (890M) | 812 tok/s | 184 tok/s |
| Decode 4 flujos (890M) | 41,8 tok/s | 22,7 tok/s |
| Decodificacion especulativa | DFlash, profundidad 7 | DSpark, profundidad 3 |
| Estabilidad en 780M con 4 flujos y draft | Correcta | Cierre de GPU |

## Limitaciones y advertencias

- La ficha no documenta sesgos conocidos del modelo base; no hay informacion al respecto.
- No hay datos publicados de tasas de alucinacion ni de evaluaciones de calidad (MMLU, HumanEval, GSM8K, etc.).
- Los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue.
- La licencia MIT permite uso comercial, pero se aplica al paquete; conviene verificar la licencia del modelo base `unsloth/Inkling-2-Mini-GGUF` antes de produccion.
- Requiere configuracion manual del sistema (GTT a 24 GiB y `memlock unlimited`) y un minimo de 32 GB de RAM; sin ello, el servicio no arranca o falla.
- El rendimiento depende de la APU concreta: la 780M con DDR5-5600 es entre un 10 y un 15 % mas lenta que la 890M con LPDDR5X-7500 en prefill.
- Concurrencia limitada a 4 peticiones simultaneas; no es adecuado para cargas de alta concurrencia.
- Los gates `kernel_tests`, `kl` y `logits` no se ejecutaron, por lo que la validacion numerica frente a la implementacion de referencia es parcial.
- Los pesos no se incluyen en el repositorio: dependen de la disponibilidad del repo `unsloth/Inkling-2-Mini-GGUF` en el commit fijado.
- El paquete esta atado a una version concreta del runtime (`hrx-loom 0.3.0`) y a Linux (Ubuntu 26.04, kernel 7.0 en las pruebas).

## Enlaces

- [Repositorio en Hugging Face: loom-fun/Inkling-2-Mini-Loom-780M-890M](https://huggingface.co/loom-fun/Inkling-2-Mini-Loom-780M-890M)
- [Modelo base: unsloth/Inkling-2-Mini-GGUF](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- [Runtime Loom (ROCm/hrx-system)](https://github.com/ROCm/hrx-system)
- [loom-skills](https://github.com/loom-fun/loom-skills)
- Ficheros de evidencia incluidos en el repo: `REPORT.md`, `info.json`, `model.json`, `model.json.lock`

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con este modelo; se han descartado.
