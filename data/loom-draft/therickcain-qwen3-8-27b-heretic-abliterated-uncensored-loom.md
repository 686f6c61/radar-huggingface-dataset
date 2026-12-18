# loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario `loom-draft` para ejecutar el checkpoint GGUF `therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (fichero `RVN-Q4_K_M.gguf`) sobre GPUs AMD mediante el runtime hrx-loom, con soporte declarado para AMD Strix Halo (gfx1151).

No se trata de un modelo nuevo ni de un fine-tuning adicional: es una portabilidad del GGUF base a un runtime alternativo a llama.cpp, generada automaticamente con la herramienta `loom-port` (sin LLM en el bucle). El autor lo etiqueta explicitamente como *draft runtime*: los programas se generaron contra una revision concreta de ROCm/hrx-system y no pueden servirse con hrx-loom 0.3.0 publicado ni con Lemonade hasta que exista una release que incluya esa revision.

Su relevancia es acotada pero util: demuestra el estado del ecosistema de inferencia alternativo para APUs AMD de memoria unificada (Strix Halo), expone una API compatible con OpenAI (`/v1/chat/completions`) y documenta un conjunto de puertas de correccion (`gates.sh`) frente a llama.cpp. El modelo subyacente apunta a 27B de parametros, cuantizacion Q4_K_M y una ventana de contexto de 40.960 tokens por peticion segun la configuracion del paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen3; detalles concretos no disponibles) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | hrx-loom (ROCm/hrx-system), dispositivo `amdgpu://` |
| API | Compatible OpenAI `/v1/chat/completions` |
| Tamano del repo | 0,0 GB (metadatos; los pesos se descargan via `loom-fetch`) |
| Descargas / likes | 93 / 0 |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se sabe que procede de un checkpoint GGUF de 27B etiquetado como Qwen3.8, modificado por el autor `therickcain` con las tecnicas que sugiere el nombre (*Heretic*, *Abliterated*, *Uncensored*), es decir, intervenciones orientadas a eliminar o atenuar los mecanismos de rechazo del modelo original. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles de la ablacion aplicada.

Lo que si documenta la tarjeta es la capa de despliegue: los programas `.loom` se generaron con `loom-port` en el commit `c78994a957`, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El paquete incluye `llm_config.json` (configuracion desde la que se generaron los programas), `tokenizer.json`, `info.json` (mediciones y evidencia de gates) y `REPORT.md` (metodologia de medicion). No se aplica decodificacion especulativa (marcada como "not applicable") y no hay soporte de entrada de imagen en Loom, aunque el modelo upstream si la tenga.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; el modelo upstream probablemente soporta etiquetas think, pero el paquete no lo confirma.
- Reasoning effort: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta pensado para ejecutar un 27B Q4_K_M sobre memoria unificada de APU AMD con el runtime hrx-loom, evitando depender de CUDA o de llama.cpp para este hardware.
- Experimentacion con runtimes alternativos: util para desarrolladores que evaluan hrx-loom frente a llama.cpp en terminos de correccion (gates `golden`, `compare`, `kl`) y rendimiento, con una API compatible con OpenAI que simplifica la comparacion.
- Asistente conversacional de contexto largo: con 40.960 tokens por peticion puede mantener conversaciones extensas o procesar documentos de decenas de miles de tokens en una sola llamada, siempre que el caso no requiera mas de una peticion concurrente.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes) a `http://127.0.0.1:8080` sin reescribir codigo.
- Evaluacion de modelos sin censura para investigacion: el checkpoint base esta modificado para reducir rechazos, lo que puede interesar en estudios de seguridad, sesgos o comportamiento de modelos alineados, con las cautelas legales y eticas correspondientes.
- Pruebas de integracion en CI de infraestructura de inferencia: los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) permiten validar que una build de hrx-loom reproduce el comportamiento de llama.cpp sobre el mismo GGUF.
- Despliegue en entornos sin GPU NVIDIA: al estar orientado a `amdgpu://`, cubre escenarios donde solo hay hardware AMD y se necesita un servidor local de chat con API estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM/memoria estimada: un checkpoint de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos; en Strix Halo se usa memoria unificada, por lo que el requisito practico es un sistema con al menos ~24-32 GB de memoria compartida disponible para el runtime.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico dispositivo mencionado en la tarjeta. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de compatibilidad con GPUs consumer NVIDIA; el paquete esta orientado a `amdgpu://`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom`). La tarjeta advierte que hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (mediciones pendientes de rehacer).

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa numerica. A nivel estructural:

| Modelo / paquete | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (loom-draft) | 27B | 40.960 tokens | Loom (`.loom` + GGUF Q4_K_M) | MIT | Runtime hrx-loom, orientado a AMD Strix Halo; gates sin medir |
| therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B | no disponible | GGUF | MIT | Checkpoint base del que deriva este paquete; ejecutable con llama.cpp |
| Qwen3 27B (familia original) | 27B | no disponible | safetensors / GGUF | no disponible | Modelo de referencia de la familia; sin las modificaciones *Heretic/Abliterated* |

La comparativa con alternativas concretas (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision no publicada de hrx-loom; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Rendimiento no medido: no hay cifras de throughput ni latencia en Strix Halo para este paquete.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined".
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens; el contexto efectivo es 40.960 tokens por peticion, no necesariamente el del modelo original.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tenga.
- Modelo base modificado para eliminar rechazos (*uncensored*): mayor riesgo de generar contenido danino, sesgado o inexacto; requiere filtros y supervision en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- Idiomas soportados no declarados; no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- Licencia MIT declarada en la tarjeta, pero conviene verificar las condiciones del checkpoint base y del modelo Qwen original antes de uso comercial.
- El repositorio ocupa 0,0 GB: los pesos no estan en el repo y se descargan mediante `loom-fetch`, con verificacion sha256 de los ficheros fijados en `model.json.lock`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/therickcain-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/therickcain/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
