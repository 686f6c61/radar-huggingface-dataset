# ksmithdev/unsloth-Muse-Glimmer-1.5-30B-loom

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text de 30.000 millones de parametros, publicado originalmente por el usuario unsloth en formato GGUF (variante de cuantizacion UD-Q4_K_XL). La ficha que nos ocupa no es el modelo original, sino un paquete de despliegue para AMD Loom generado por ksmithdev, que incluye programas `.loom` y una tarjeta `model.json` para servir el checkpoint GGUF sin modificar en GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete resuelve un problema de infraestructura: ejecutar un modelo de 30B con vision en hardware AMD de consumo y memoria unificada, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra que el GGUF original puede servirse con tool calling, modo de razonamiento siempre activo, entrada de imagen y concurrencia de 4 peticiones sobre una plataforma AMD, con verificacion de correctitud frente a llama.cpp.

La informacion disponible no incluye detalles de la arquitectura interna del modelo base (tipo de transformer, datos de entrenamiento, composicion del dataset) ni resultados de benchmarks de calidad; esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; tipo de transformer no especificado) |
| Parametros totales | 30B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); proyector de vision en BF16 (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Modo de razonamiento | siempre activo; `reasoning_effort` con valores low, medium, high, xhigh (por defecto xhigh) |
| Decodificacion especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base: la model card del paquete Loom no describe el tipo de transformer, el numero de capas, la dimension de atencion ni si emplea mecanismos como atencion lineal o hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico verificable es que se trata de un modelo multimodal que acepta texto e imagen (pipeline `image-text-to-text`) y que el checkpoint GGUF se sirve sin modificar.

La innovacion tecnica documentada pertenece al runtime, no al modelo: el paquete Loom genera kernels propios para la GPU gfx1151 y los valida contra implementaciones de referencia (71/71 tests de kernel superados). El servidor incluye espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y precarga de parametros en host (`--parameter_mode=preload`). La correctitud se comprueba frente a llama.cpp en tokens greedy, top-5 log-probs, entrada de imagen, consistencia bajo concurrencia y bucles multi-turno de tool calling.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo y control de esfuerzo (`reasoning_effort`: low, medium, high, xhigh).
- Entrada de imagen mediante partes `image_url` en estilo OpenAI, con proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`.
- Tool calling / function calling en estilo OpenAI (`tools` y `tool_calls`), validado en bucles agente multi-turno con reutilizacion de historial.
- Agentes y razonamiento multi-paso: el gate `agent` verifica renderizado exacto del prompt, reutilizacion de historial y validez de las llamadas a herramientas.
- API compatible con OpenAI en `/v1/chat/completions`.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de 4 peticiones con consistencia verificada (misma salida que en ejecucion aislada).
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Audio: no determinado (la model card lo marca como "?").

## Casos de uso

- Asistente multimodal local en estacion de trabajo AMD: servir el paquete con `loom-serve` sobre un Ryzen AI Max+ 395 permite consultas de texto e imagen sin depender de la nube, con 32k tokens de contexto por peticion y API compatible con OpenAI.
- Agente con herramientas en bucle multi-turno: el soporte de `tools`/`tool_calls` y la verificacion del gate `agent` lo hacen adecuado para flujos donde el modelo encadena llamadas a funciones con historial reutilizado, por ejemplo consulta a bases de datos internas seguidas de sintesis.
- Analisis de documentos largos con imagen: con 32k tokens de contexto y entrada de imagen, se pueden procesar informes con graficos o capturas junto a texto extenso en una sola peticion.
- Prototipado de aplicaciones con SDK de OpenAI: al exponer `/v1/chat/completions`, cualquier cliente existente puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo, lo que facilita migrar prototipos a inferencia local.
- Razonamiento con esfuerzo graduable: ajustar `reasoning_effort` entre low y xhigh permite equilibrar latencia y profundidad segun la tarea, por ejemplo low para clasificacion rapida y xhigh para problemas de varios pasos.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia de comparacion frente a llama.cpp ROCm sobre el mismo GGUF, prompts y runner, util para decidir el motor de despliegue en hardware Strix Halo.
- Servicio de chat concurrente de baja escala: con 4 peticiones simultaneas y salidas de hasta 4.096 tokens, cubre equipos pequenos o entornos de desarrollo compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

La tabla de rendimiento frente a llama.cpp incluida en la model card esta vacia: todas las filas de decode y prefill (contexto corto, 2k, 32k, documentos de 1k a 32k y 4 streams) figuran con "—" (no medido). La metodologia si esta documentada: comparacion con llama.cpp ROCm sobre el mismo GGUF, mismo runner y mismos prompts, sin barrido de ajustes, con la roofline del hardware fijada en 228 GB/s y 44 TFLOP/s sostenidos a 85 W para gfx1151.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es UD-Q4_K_XL de un modelo de 30B, y el paquete esta pensado para memoria unificada de un Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con roofline de 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- Compatibilidad con GPU de consumo: el despliegue documentado es exclusivamente sobre AMD gfx1151 mediante Loom; no se indica soporte para NVIDIA ni para otras GPU AMD.
- Opciones de despliegue: `hrx-loom[hf]==0.2.0` con `loom-fetch` y `loom-serve` (dispositivo `amdgpu://`, `--pool_backing=fixed`, `--parameter_mode=preload`); como referencia de correctitud se usa llama.cpp ROCm con el mismo GGUF.
- Latencia y throughput: no disponibles (las celdas de la tabla de rendimiento estan sin medir).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este paquete) | 30B | 32.768 | MIT | GGUF empaquetado en Loom | Vision, tool calling, razonamiento siempre activo; despliegue AMD gfx1151 |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | MIT (heredada) | GGUF | Checkpoint base sin empaquetar; sirve con llama.cpp u otros runtimes GGUF |
| Alternativas de 30B multimodales | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Sin benchmarks de calidad publicados: no hay evidencia en la informacion disponible sobre MMLU, codigo, matematicas u otras tareas.
- La tabla de rendimiento frente a llama.cpp esta vacia; no se puede afirmar ninguna ventaja de velocidad de Loom sobre llama.cpp con los datos disponibles.
- Decodificacion especulativa no aplicable: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Concurrencia limitada a 4 peticiones y salida maxima de 4.096 tokens por peticion (preset); contextos de 32k con salidas largas pueden requerir ajustes.
- El modo de razonamiento esta siempre activo y por defecto en `xhigh`, lo que incrementa el consumo de tokens y la latencia si no se baja `reasoning_effort`.
- Soporte de audio no determinado.
- Idiomas soportados no declarados; no hay garantia documentada de calidad multilingue.
- Despliegue atado a AMD Loom y a gfx1151: no se documenta compatibilidad con NVIDIA, otras GPU AMD ni CPU.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF` antes de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, debe mitigarse con verificacion externa en flujos criticos.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de repo de 0,0 GB, lo que sugiere que los artefactos pueden no estar materializados o que el paquete es muy reciente; conviene comprobar la integridad de los ficheros antes de usarlo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/ksmithdev/unsloth-Muse-Glimmer-1.5-30B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
