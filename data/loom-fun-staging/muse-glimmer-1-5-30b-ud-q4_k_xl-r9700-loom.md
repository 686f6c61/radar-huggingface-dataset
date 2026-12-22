# loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun-staging a partir del checkpoint GGUF `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante cuantizada UD-Q4_K_XL. No se trata de un modelo entrenado desde cero, sino de una adaptacion de inferencia optimizada para GPU AMD Radeon AI PRO R9700 (arquitectura gfx1201, 32 GB de VRAM), pensada para ejecutarse con el runtime `loom-serve` del ecosistema Loom de ROCm/hrx.

El paquete resuelve el problema de ejecutar un modelo de 30.000 millones de parametros en cuantizacion Q4_K_XL sobre hardware AMD consumer/profesional con decodificacion especulativa activada por defecto (DFlash, profundidad 15) y una API compatible con OpenAI. Su relevancia radica en que demuestra un flujo de empaquetado reproducible (`loom-fetch`, `loom-skills`) para modelos GGUF de terceros sobre GPUs Radeon, con soporte de tool calling, modo de razonamiento con niveles de esfuerzo y contexto de 163.840 tokens por peticion.

La ficha describe el paquete de despliegue; los datos de arquitectura y entrenamiento del modelo subyacente no estan documentados en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF de 30B; arquitectura interna no documentada en la ficha) |
| Parametros totales | 30B (segun el nombre del checkpoint `Muse-Glimmer-1.5-30B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 163.840 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (checkpoint principal); Q4_K_M (drafter DFlash) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes, 32 pendientes |
| Decodificacion especulativa | DFlash, profundidad 15, activada por defecto |
| Runtime | loom-serve (hrx-loom 0.3.0), API OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO). El paquete Loom no modifica el checkpoint GGUF: genera programas `.loom` y `weights.loom` a partir de `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` y del drafter `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, ambos del repositorio `unsloth/Muse-Glimmer-1.5-30B-GGUF` en la revision `3fd47b6`.

La innovacion tecnica destacable de este paquete es la integracion de decodificacion especulativa DFlash con profundidad 15 activada por defecto, junto con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida frente a la referencia de llama.cpp, aunque en la fecha de la ficha ninguna de ellas aparece re-medida en la R9700.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling en estilo OpenAI (`tools` y `tool_calls`).
- Modo de razonamiento siempre activo, con parametro `reasoning_effort` en cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Decodificacion especulativa DFlash con profundidad 15, activada por defecto.
- Contexto de 163.840 tokens por peticion.
- Concurrencia de 4 peticiones simultaneas y hasta 32 pendientes.
- Entrada de imagen: no determinada.
- Entrada/salida de audio: no determinada.
- Muestreo (temperatura, top_k, seed, penalizaciones): no determinado en la ficha.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos largos gracias a su ventana de 163.840 tokens por peticion y a la concurrencia de 4 peticiones simultaneas, adecuada para un servidor de chat de baja/media carga.
- Agentes con tool calling: el soporte nativo de `tools` y `tool_calls` en estilo OpenAI permite integrar el modelo en bucles de agente multi-paso sobre `loom-serve`, con historial reutilizado entre turnos.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` (low, medium, high, xhigh) permite ajustar el coste computacional por peticion, usando `low` para respuestas rapidas y `xhigh` para tareas de analisis complejo.
- Procesamiento de documentos largos: con 163.840 tokens de contexto se pueden pasar contratos, informes o bases de codigo extensas en una sola peticion para resumen, extraccion de entidades o preguntas y respuestas.
- Despliegue local en estacion de trabajo AMD: el paquete esta pensado para ejecutarse en una Radeon AI PRO R9700 de 32 GB con `loom-serve`, lo que permite inferencia privada sin depender de la nube.
- Evaluacion y benchmarking de runtimes: las puertas de correccion incluidas (`golden`, `compare`, `kl`, `spec`, `agent`, etc.) sirven para validar la fidelidad de Loom frente a llama.cpp en el mismo GGUF, util en equipos que comparan backends de inferencia.
- Integracion via Lemonade: el comando `lemonade pull loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom` permite incorporar el modelo a un servidor local gestionado por Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de rendimiento frente a llama.cpp indica explicitamente que los resultados para este paquete en la Radeon AI PRO R9700 "not yet re-measured", y todas las puertas de correccion aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: el checkpoint UD-Q4_K_XL de un modelo de 30B ocupa aproximadamente 16-18 GB en disco; con el drafter Q4_K_M adicional y el pool fijo de memoria, se recomienda una GPU de 32 GB. No hay mediciones publicadas en la ficha.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB), unica plataforma para la que se ha generado el paquete.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta etiquetado para `radeon-r9700` y no se documenta soporte en otras GPUs.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0) y Lemonade (`lemonade pull`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; la ficha indica que las mediciones de rendimiento no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom | 30B | 163.840 tokens | MIT | Paquete Loom para R9700 |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (checkpoint base) | 30B | no disponible | no disponible en esta ficha | GGUF generico, multiplataforma |
| Modelos GGUF de 30B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no tienen evidencia registrada en la R9700: no hay validacion publicada de fidelidad frente a llama.cpp.
- El rendimiento frente a llama.cpp no se ha re-medido para este paquete.
- El paquete esta orientado a una GPU concreta (Radeon AI PRO R9700, gfx1201); no se documenta compatibilidad con otras GPU AMD o NVIDIA.
- La entrada de imagen, audio y el comportamiento de muestreo aparecen como "not determined".
- No se documentan idiomas soportados ni sesgos conocidos del modelo base.
- El modelo base es de terceros (unsloth); las limitaciones de alucinacion, sesgos y calidad del modelo subyacente no se detallan en la ficha.
- La licencia MIT del paquete no necesariamente cubre el modelo base; conviene verificar la licencia del checkpoint original antes de uso comercial.
- El repositorio aparece con tamano 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos se descargan mediante `loom-fetch` desde el repositorio base y no se almacenan en este repo.
- El modo de razonamiento esta siempre activo, lo que incrementa el coste de tokens frente a modelos sin thinking.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom
- Checkpoint base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
