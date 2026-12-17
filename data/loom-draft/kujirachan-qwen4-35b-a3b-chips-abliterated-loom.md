# loom-draft/Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom

## Resumen

Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom es un paquete de despliegue en formato Loom (no un modelo nuevo) publicado por el usuario loom-draft. Empaqueta el checkpoint GGUF `Qwen4-35B-A3B-CHiPS-Abliterated-UD-Q4_K_XL` (derivado de Qwen4-35B-A3B, un modelo MoE de aproximadamente 35B parametros totales y 3B activos) en programas `.loom` y una tarjeta `model.json` generados automaticamente con la herramienta loom-port, sin intervencion de un LLM en el proceso.

El objetivo del paquete es ejecutar el checkpoint GGUF en GPUs AMD mediante el runtime Loom (hrx-loom) sobre ROCm, en concreto en hardware Strix Halo (gfx1151, Ryzen AI Max+ 395). Es relevante porque demuestra la portabilidad de pesos GGUF a un runtime alternativo a llama.cpp con API compatible con OpenAI (`/v1/chat/completions`), aunque se trata de un borrador de runtime con soporte limitado y sin mediciones publicadas.

El modelo base es una variante "abliterated" (sin las capas de rechazo habituales) y cuantizada en UD-Q4_K_XL, lo que reduce el peso en memoria a costa de cierta perdida de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, segun el nombre Qwen4-35B-A3B) |
| Parametros totales | ~35B (inferido del nombre; no confirmado en la model card) |
| Parametros activos | ~3B (inferido del nombre; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) + programas `.loom` y `weights.loom` |
| Tamano de salida maximo | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de aproximadamente 35.000 millones de parametros totales de los que unos 3.000 millones estarian activos por token. La variante "CHiPS-Abliterated" implica un ajuste fino posterior orientado a eliminar el comportamiento de rechazo (abliteration). No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El paquete Loom en si no modifica los pesos: los programas `.loom` son kernels y planificacion de ejecucion generados por loom-port a partir del GGUF, mas el tokenizador (`tokenizer.json`) y la configuracion (`llm_config.json`). La innovacion tecnica relevante es la generacion automatica de kernels especificos para AMD ROCm/gfx1151 sin bucle de LLM, y la exposicion de una API compatible con OpenAI. No se ha validado la decodificacion especulativa (marcada como no aplicable en la tarjeta).

## Capacidades

- Generacion de texto en chat multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta (no verificado).
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: estado "not determined" (se menciona una puerta de validacion `vision`, pero sin medicion).
- Entrada/salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para ejecutar el modelo en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, aprovechando la memoria unificada del APU. Es adecuado porque el formato `.loom` esta generado especificamente para esa arquitectura.
- Prototipado con API OpenAI-compatible: permite sustituir un endpoint de OpenAI por `http://127.0.0.1:8080/v1/chat/completions` en scripts y clientes existentes sin cambiar el codigo, util para pruebas de integracion en local.
- Evaluacion de runtimes alternativos a llama.cpp: sirve como banco de pruebas para comparar la correccion de kernels Loom frente a llama.cpp (puertas `golden`, `compare`, `kl`, `logits`), aunque en esta publicacion aun no hay mediciones.
- Asistentes conversacionales de contexto largo: con 40.960 tokens de ventana y un MoE de ~3B activos, es viable para resumenes y preguntas sobre documentos largos en un unico equipo, siempre que se acepte la concurrencia de 1.
- Generacion de codigo y tareas tecnicas: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y razonamiento; el paquete lo expone en local para entornos sin acceso a la nube, aunque las capacidades de tool calling no estan verificadas.
- Experimentacion con modelos abliterated: util para investigacion sobre comportamiento de rechazo y alineacion, ya que la variante CHiPS-Abliterated elimina las capas de rechazo del modelo original.
- Despliegue en entornos air-gapped: al ser un paquete local con licencia MIT y pesos descargables, encaja en entornos sin conexion donde no se puede usar un servicio en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no re-medidas. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con cuantizacion UD-Q4_K_XL y ~35B parametros totales, el peso en disco/memoria ronda los 18-20 GB, pero la tarjeta no lo confirma.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Es el unico hardware mencionado.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para ROCm/AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`). La tarjeta advierte que hrx-loom 0.3.0 y Lemonade publicados aun no pueden servir estos programas; hace falta compilar `loom-serve` desde el commit indicado.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (sin mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom | ~35B totales / ~3B activos | 40.960 tokens | Loom (.loom + GGUF origen) | MIT | Borrador, sin mediciones |
| Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF | ~35B / ~3B activos | no disponible | GGUF | MIT (segun este paquete) | Checkpoint origen |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B / ~3B activos | no disponible | GGUF | no disponible | Referencia citada en la tarjeta |

La comparativa con modelos de la misma categoria (por ejemplo, otros MoE de ~30-35B como Qwen3-30B-A3B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: los programas provienen de loom-port `c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de validacion figuran como no re-medidas en Strix Halo, por lo que no hay evidencia de que la salida coincida con llama.cpp.
- Capacidades sin verificar: tool calling, razonamiento, vision, audio y muestreo estan marcados como "not determined".
- Concurrencia de 1 peticion y salida maxima de 4.096 tokens: limita el uso en produccion con multiples usuarios.
- Modelo abliterated: la eliminacion de capas de rechazo puede aumentar la probabilidad de respuestas inapropiadas o daninas; requiere filtros adicionales en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos para esta variante.
- Idiomas soportados: no disponibles; no se puede garantizar un buen comportamiento multilingue.
- Licencia MIT: permite uso comercial, pero el checkpoint origen y el modelo base deben verificarse de forma independiente.
- Sesgos conocidos: no disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Kujirachan-Qwen4-35B-A3B-CHiPS-Abliterated-loom
- Checkpoint origen: https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Modelo de referencia citado en la tarjeta: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
