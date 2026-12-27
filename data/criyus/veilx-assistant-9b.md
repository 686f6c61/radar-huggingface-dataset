# criyus/VeilX-Assistant-9B

## Resumen

VeilX-Assistant-9B (version v4.1) es un ajuste fino en turco de `merterbak/Kivilcim-Bilge-9B-Instruct-TR`, publicado por el usuario criyus. Su proposito es actuar como motor de intenciones para la aplicacion de escritorio VeilX, un dock de widgets y "isla dinamica" para Windows escrito en Rust y Win32 API. El modelo traduce lenguaje natural en turco a una unica linea JSON determinista con un array `actions` de hasta 37 comandos, usando contexto de escritorio en vivo.

El modelo parte de un linaje Bilge: `BILGEM-AI/Bilge-9B-base` (base turca con arquitectura Qwen3 de TUBITAK BILGEM), seguida de un ajuste instruct de la comunidad con SFT y DPO. Sobre esa base, criyus aplica QLoRA (r=32, alpha=64) con perdida solo en completions y entrena con 2.978 ejemplos sinteticos de comandos, ruido de STT Whisper y cadenas de varias acciones. El repo publica GGUF Q4_K_M cuantizado con `llama-imatrix` (4,89 BPW, 5,15 GiB) y el adaptador LoRA en safetensors (191 MB).

Su interes practico radica en la especializacion: frente a modelos generalistas, un 9B con prompt compacto logra un 97,50% de exactitud de accion y un 93,75% de coincidencia exacta de parametros en un benchmark OOD de 80 comandos no vistos, con latencias de 0,77 s en GPU NVIDIA L4. Es un caso realista de fine-tuning estrecho para function calling en un idioma de recursos medios como el turco, aunque limitado a su dominio de 37 acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (heredada de Bilge-9B-base); ajuste con QLoRA |
| Parametros totales | ~9B (deducido del nombre y del base model; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 4096 tokens recomendados en la configuracion publicada (`-c 4096`); contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix (4,89 BPW); adaptador LoRA en PEFT safetensors |
| Idiomas soportados | Turco (`tr`) |
| Licencia | `bilge-community-1.0` (Bilge Community License, TUBITAK) |
| Formato de pesos | GGUF y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del base Bilge-9B, un transformer denso de la familia Qwen3 entrenado en turco. Sobre el instruct `Kivilcim-Bilge-9B-Instruct-TR` (que ya incorpora SFT y DPO comunitarios), criyus aplico un ajuste QLoRA con rango 32 y alpha 64, sin dropout, con `train_on_responses_only` (mascara `-100` sobre 1768 tokens y supervision de 24 tokens por ejemplo). El entrenamiento se ejecuto en una NVIDIA L4 en bf16, con batch efectivo 16, tasa de aprendizaje 1,5e-4 con decaimiento coseno, 2 epocas y 374 pasos en 56,04 minutos; se reporta `train_loss=0,0998` y `best_eval_loss=0,1951` en el checkpoint 374.

El conjunto de datos contiene 2.978 ejemplos unicos que cubren las 37 acciones, con un 81,4% en formato compacto y un 18,6% con prompt de sistema completo, un 61,7% con contexto en vivo de la forma `[Durum: ...]`, ruido de STT Whisper, 285 cadenas multi-accion, 250 lecturas de estado en forma de pregunta, 150 ejemplos de rechazo (alarmas, acciones no soportadas, campos vacios) y contrastes para el caso `weather_get` sin datos. Se anaden 200 ejemplos de validacion y 80 comandos OOD de prueba sin fuga de datos. La cuantizacion se hizo con `llama-imatrix` sobre 180 lineas ChatML en turco y `llama-quantize` en Q4_K_M.

## Capacidades

- Generacion de una unica linea JSON determinista que contiene un array `actions` con hasta 37 comandos de escritorio.
- Function calling con parametros tipados y multi-accion encadenada (por ejemplo, ajustar volumen y abrir un accesorio en una sola respuesta).
- Lectura de contexto de escritorio en vivo mediante el formato `[Durum: ...]` inyectado en el prompt.
- Gestion de acciones de sistema: volumen, microfono, multimedia, temporizadores, brillo, Wi-Fi, Bluetooth, modo oscuro, modo de enfoque, planes de energia y estado del sistema.
- Gestion de UI de la aplicacion: widgets, temas, pestanas, launcher y shelf, portapapeles, tareas y notificaciones.
- Redaccion en turco de respuestas conversacionales cuando no hay accion aplicable (accion `chat`).
- Rechazo explicito de acciones no soportadas, alarmas y solicitudes con campos vacios.
- Compatible con `llama.cpp` (`llama-server`), Ollama y endpoints compatibles con la API de OpenAI.
- No se reportan capacidades de vision, audio ni modo razonamiento extendido aparte de las etiquetas think heredadas del base, que no se documentan en el repo.

## Casos de uso

- Control de escritorio por voz desde la barra superior: el cliente transcribe con Whisper, envia `[Durum: ...]` y el comando, y el modelo devuelve JSON para volumen, brillo, Wi-Fi o Bluetooth con parametros tipados.
- Asistente de atajos y accesos rapidos: el usuario pide "anade este enlace al launcher" y el modelo emite `add_quick_link` u `open_quick_link` con la URL normalizada.
- Gestion de tareas y recordatorios: el modelo produce `todo_add`, `todo_toggle` y `todo_clear_done` encadenados en una sola respuesta.
- Automatizacion multimedia y capturas: `media_control` y `capture` se invocan con parametros exactos, sustituyendo comandos de teclado manuales.
- Panel de notificaciones: `push_notification` y `clear_notifications` permiten integrar avisos del sistema generados por el propio asistente.
- Consulta de estado y clima con contexto en vivo: `system_status` y `weather_get` leen el bloque `[Durum: ...]` inyectado por el cliente, de modo que el modelo devuelve parametros coherentes con el estado actual.
- Integracion en clientes compatibles con OpenAI: gracias a `endpoints_compatible`, el modelo se puede exponer desde un servidor local y consumir desde aplicaciones Rust o cualquier SDK de chat completions.

## Benchmarks y rendimiento

Benchmark OOD de 80 comandos no vistos, ejecutado con `temperature=0.0` en `llama-server -c 4096 -np 1 -fa on` sobre NVIDIA L4:

| Metrica | v4 Q4_K_M (2.478 ejemplos) | v4.1 Q4_K_M (2.978 ejemplos) | Cambio |
|---|---|---|---|
| Validez JSON | 98,75% (79/80) | 98,75% (79/80) | 0,00 |
| Exactitud de accion | 85,00% (68/80) | 97,50% (78/80) | +12,50 puntos |
| Coincidencia exacta de parametros | 77,50% (62/80) | 93,75% (75/80) | +16,25 puntos |
| Latencia media (L4) | 0,761 s | 0,774 s | +0,013 s |
| Tamano del archivo | 5.531.046.688 bytes | 5.531.046.688 bytes | sin cambio |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados del benchmark OOD estan disponibles en `ood_benchmark_v4.1.json` en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 5,15 GiB; con contexto de 4096 y offload completo (`-ngl 99`) se recomienda al menos 8 GB de VRAM o memoria unificada efectiva.
- GPU recomendadas por categoria: NVIDIA L4 o T4 para despliegue en servidor pequeno; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores para escritorio; A10G, L40S, A100 y H100 si se requiere servicio concurrente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M; en 6 GB seria necesario bajar de cuantizacion, aunque el repo no publica otros niveles.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama y servidores compatibles con la API de OpenAI. El ejemplo del repositorio usa `-c 4096 -np 1 -fa on` con un unico slot.
- Latencia y throughput: 0,774 s de media por respuesta en L4 con el benchmark OOD. Throughput en tokens por segundo no disponible.
- No se recomienda batching alto: la configuracion publicada usa `-np 1`, pensada para una sola peticion simultanea desde la aplicacion de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeilX-Assistant-9B v4.1 | ~9B densos | 4096 (recomendado) | JSON determinista con 37 acciones en turco | bilge-community-1.0 | Hugging Face + GitHub |
| Kivilcim-Bilge-9B-Instruct-TR (base) | ~9B densos | no disponible | asistente general turco | no disponible en la informacion | Hugging Face |
| Bilge-9B-base | ~9B densos | no disponible | base turca sin instrucciones | no disponible en la informacion | Hugging Face |

No se dispone de datos de comparativas frente a modelos generalistas de 7B a 9B con function calling, ni de resultados de estos en el benchmark OOD del repositorio; no disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo genera las 37 acciones documentadas y no razona fuera del esquema JSON previsto.
- Validez JSON del 98,75% en condiciones OOD: el propio autor recomienda fijar `response_format: {"type": "json_object"}` o una gramatica GBNF para garantizar el 100%.
- Unico idioma soportado: turco. El uso en castellano o ingles no esta documentado y no se garantiza.
- Aviso legal del autor: el proyecto es independiente y no cuenta con afiliacion, asociacion ni respaldo oficial de TUBITAK ni de TUBITAK BILGEM.
- Licencia `bilge-community-1.0` con terminos especificos de la Bilge Community License, que incluyen obligaciones de atribucion y uso de la marca segun `LICENSE`, `NOTICE` y `TRADEMARK.md`; revisar antes de usar en produccion comercial.
- Sesgos y alucinaciones: al ser un ajuste de un modelo turco de la comunidad, puede heredar sesgos de su base; el autor reporta ejemplos de antialucinacion en el ajuste, pero no hay mediciones independientes.
- No se han verificado los parametros exactos del repo; la cifra de 9B procede del nombre y del base, no de un recuento oficial.
- No apto para preguntas generales: si el usuario pide informacion fuera de dominio, el modelo recurre a la accion `chat` y puede responder de forma generica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/criyus/VeilX-Assistant-9B
- Repositorio GitHub del proyecto: https://github.com/criyus/veilx-assistant-9b
- Modelo base instruct: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Licencia Bilge: https://bilge.gov.tr/license
- Modelo base original Bilge-9B: disponible en Hugging Face bajo la organizacion BILGEM-AI, sin URL exacta en la informacion proporcionada
