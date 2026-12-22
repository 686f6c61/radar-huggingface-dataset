# loom-fun-staging/Muse-Glimmer-1.5-30B-Q4_K_M-loom

## Resumen

Muse-Glimmer-1.5-30B-Q4_K_M-loom es un paquete de despliegue para el runtime Loom de AMD, publicado por el usuario loom-fun-staging, que empaqueta el checkpoint GGUF ya existente ggml-org/Muse-Glimmer-1.5-30B-GGUF (fichero Muse-Glimmer-1.5-30B-Q4_K_M.gguf) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo entrenado desde cero, sino una distribucion lista para ejecutar un modelo de 30.000 millones de parametros cuantizado en Q4_K_M sobre GPUs AMD, concretamente generada en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con el flujo de trabajo loom-skills.

El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, modo de razonamiento siempre activo con niveles `reasoning_effort` (low, medium, high, xhigh), decodificacion especulativa DFlash con profundidad 3 activada por defecto usando el drafter `dflash-Muse-Glimmer-1.5-30B-Q8_0.gguf`, y una ventana de contexto declarada de 786.432 tokens por peticion con hasta 4 peticiones concurrentes.

Su relevancia radica en que ofrece una via de despliegue nativa en ROCm/AMD para un modelo de 30B con contexto muy largo y decodificacion especulativa, algo poco habitual fuera del ecosistema NVIDIA. La licencia es MIT. No obstante, el propio autor indica que las mediciones de rendimiento y las puertas de correccion en Strix Halo "aun no se han vuelto a medir", por lo que no hay evidencia publicada de rendimiento ni de fidelidad numerica en esta tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de tipo transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 786.432 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint principal); Q8_0 para el drafter DFlash |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

Otros datos del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 4 peticiones, esquema de tarjeta `loom-card/3`, runtime `hrx-loom` (version desconocida en la tarjeta), generador de tarjeta `ccb275c`.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica si es un transformer denso o MoE, ni el numero de tokens de entrenamiento, composicion del dataset o si hubo RLHF/DPO. Lo unico que se puede afirmar es que el checkpoint subyacente es un GGUF de 30.000 millones de parametros cuantizado en Q4_K_M, distribuido por ggml-org, y que el paquete Loom anade un drafter DFlash cuantizado en Q8_0 para decodificacion especulativa con profundidad 3.

La innovacion tecnica destacable de este paquete no esta en el modelo sino en el runtime: programas `.loom` generados automaticamente a partir de `llm_config.json`, un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado, y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) para reducir latencia. El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, pero todas aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento siempre activo, con control de esfuerzo mediante `reasoning_effort` en cuatro niveles: low, medium, high y xhigh (por defecto xhigh).
- Tool calling y function calling con el esquema OpenAI (`tools` y `tool_calls`), validado por la puerta `agent` de bucle multi-turno.
- Decodificacion especulativa DFlash con profundidad 3 activada por defecto, usando el drafter `dflash-Muse-Glimmer-1.5-30B-Q8_0.gguf`.
- Contexto muy largo: 786.432 tokens por peticion, con pruebas de referencia previstas en documentos de 1k a 32k tokens.
- Concurrencia de hasta 4 peticiones simultaneas, con una puerta de consistencia que verifica que la salida concurrente coincide con la ejecucion aislada.
- Entrada de imagen: estado "not determined" (la puerta `vision` existe pero no se ha medido).
- Entrada y salida de audio: estado "not determined".
- Muestreo configurable (temperature, top_k, seed, y en paquetes que lo incluyan min_p y penalizaciones de presencia, frecuencia y repeticion): estado "not determined".

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos de referencia muy largos gracias a la ventana de 786.432 tokens, manteniendo el historial completo sin truncar y con tool calling para consultar sistemas internos.
- Analisis de documentos extensos: resumen, extraccion de datos y preguntas sobre contratos, informes o bases de codigo de decenas de miles de tokens en una sola peticion, algo inviable con ventanas de 8k-32k.
- Agentes con bucle de tool calling: integracion en flujos multi-paso donde el modelo decide que herramienta invocar, interpreta el resultado y continua; la puerta `agent` valida el renderizado exacto del prompt y la reutilizacion de historial.
- Asistente de programacion en local: generacion y revision de codigo con razonamiento configurable (bajar a `reasoning_effort: low` para autocompletado rapido y subir a `xhigh` para depuracion compleja).
- Despliegue en estaciones de trabajo AMD: ejecucion de un modelo de 30B cuantizado en Q4_K_M sobre Ryzen AI Max+ 395 con ROCm, sin depender de GPUs NVIDIA, usando Lemonade o `loom-serve` directamente.
- Servicio de inferencia de baja concurrencia: hasta 4 peticiones simultaneas con salida maxima de 4.096 tokens, adecuado para equipos pequenos o entornos de desarrollo y staging (de ahi el sufijo "staging" del repositorio).
- Aceleracion mediante decodificacion especulativa: en cargas interactivas donde la latencia por token importa, DFlash con profundidad 3 puede reducir el tiempo de generacion manteniendo la misma salida que sin especulacion (segun la puerta `spec`, pendiente de medir).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que "the results for this package are not yet re-measured" en Strix Halo (gfx1151), y todas las puertas de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni comparativas de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Un checkpoint de 30B en Q4_K_M ocupa del orden de 17-18 GB de pesos, mas el drafter Q8_0 y el pool de memoria fijo; el paquete esta pensado para la memoria unificada de Strix Halo.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm.
- GPU recomendadas: no disponible; el paquete esta generado y orientado a AMD con ROCm, no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es un APU de consumo profesional con memoria unificada; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: Lemonade (`lemonade pull loom-fun-staging/Muse-Glimmer-1.5-30B-Q4_K_M-loom`) y `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. El checkpoint GGUF subyacente es compatible con llama.cpp, que se usa como referencia de correccion.
- Latencia y throughput estimados: no disponible; las mediciones en Strix Halo estan pendientes de repetir.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. A continuacion se comparan solo aspectos estructurales conocidos.

| Aspecto | Muse-Glimmer-1.5-30B-Q4_K_M-loom | ggml-org/Muse-Glimmer-1.5-30B-GGUF | llama.cpp (referencia) |
|---|---|---|---|
| Parametros | 30B | 30B | no aplica (runtime) |
| Contexto | 786.432 tokens por peticion | no disponible en la informacion | depende de la configuracion |
| Cuantizacion | Q4_K_M + drafter Q8_0 | Q4_K_M y otros GGUF | soporta GGUF |
| Licencia | MIT | no disponible | MIT |
| Runtime | Loom (ROCm, AMD) | multiplataforma | multiplataforma |
| Decodificacion especulativa | DFlash, profundidad 3, por defecto | no disponible | soportada, configurable |
| API | OpenAI-compatible | no aplica | servidor propio |
| Rendimiento medido | no disponible | no disponible | usado como referencia |

## Limitaciones y advertencias

- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) no tienen ejecucion registrada en Strix Halo: no hay evidencia publicada de que la salida coincida con llama.cpp.
- Las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir; no se puede afirmar ninguna ventaja de velocidad.
- El estado de entrada de imagen, audio y muestreo figura como "not determined"; no asumir soporte multimodal.
- El repositorio tiene 47 descargas y 0 likes, y el nombre incluye "staging": es un paquete en fase de pruebas, no un artefacto consolidado.
- La salida maxima esta limitada a 4.096 tokens por defecto (preset `max_tokens`) y la concurrencia a 4 peticiones.
- El modo de razonamiento esta siempre activo, lo que anade tokens de pensamiento y coste computacional; requiere ajustar `reasoning_effort` segun la tarea.
- La configuracion `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en la GPU; en equipos compartidos puede afectar a otros procesos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en la documentacion proporcionada.
- La licencia MIT del paquete no necesariamente cubre el checkpoint base; la licencia de ggml-org/Muse-Glimmer-1.5-30B-GGUF no se indica en la informacion disponible y debe verificarse antes de uso comercial.
- La tarjeta declara versiones de herramientas parcialmente desconocidas (`hrx-loom unknown`) y un kit editado tras la copia, lo que reduce la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/Muse-Glimmer-1.5-30B-Q4_K_M-loom
- Checkpoint base: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
