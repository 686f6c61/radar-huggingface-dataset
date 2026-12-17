# loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom

## Resumen

`loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo entrenado por el autor del repositorio, sino un artefacto de portabilidad: traduce el grafo y los pesos de un modelo Gemma 4 de 31.000 millones de parametros, ajustado para eliminar los filtros de rechazo ("uncensored-heretic"), a un runtime propio orientado a GPUs AMD, en concreto el acelerador integrado Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es de nicho pero tecnica: demuestra un flujo de compilacion automatico de modelos de lenguaje hacia un runtime alternativo a llama.cpp sobre ROCm, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete expone 40.960 tokens de contexto por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Conviene subrayar que se trata de un borrador de runtime: los programas generados dependen de una revision concreta de `hrx-loom` y no son servibles con la version publicada 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el paquete Loom no detalla el tipo de transformer) |
| Parametros totales | 31.000 millones (segun el nombre del checkpoint, 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via ROCm/hrx-system |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base: se limita a referenciar el GGUF `gemma-4-31B-it-uncensored-heretic-Q4_K_M.gguf` de `llmfan46`. Por el nombre se infiere una familia Gemma 4 en version instruction-tuned de 31.000 millones de parametros, pero no se aportan datos sobre numero de capas, dimension de atencion, tipo de atencion (global/local, sliding window), ni sobre el proceso de entrenamiento o ajuste (tokens de preentrenamiento, composicion del dataset, uso de RLHF o DPO).

Lo que si se describe con detalle es la capa de portabilidad: `loom-port` (commit `c78994a957`) genera los programas `.loom` contra `ROCm/hrx-system` (commit `4804a0259e`) sin intervencion de un LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json` con la configuracion usada para generar los programas, `info.json` con mediciones y evidencia de gates, y `REPORT.md` con la metodologia. Se mencionan gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero todos aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada en esta version.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Capacidad de vision e imagen: el modelo base la tiene, pero Loom **no la soporta** segun la tabla de features del paquete.
- Capacidad de audio: el modelo base la tiene, pero Loom **no la soporta**.
- Tool calling / function calling: estado "not determined" (sin determinar).
- Razonamiento / modo thinking: estado "not determined".
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible (no se listan idiomas).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion de runtimes alternativos sobre AMD: el paquete sirve para medir el rendimiento y la fidelidad numerica de Loom frente a llama.cpp en Strix Halo, comparando tokens generados y log-probabilidades con los gates de correccion descritos.
- Asistente conversacional local en un Ryzen AI Max+ 395: con 40.960 tokens de contexto y una unica peticion concurrente, es adecuado para un asistente personal de un solo usuario que procesa documentos largos (por ejemplo, resumenes de informes de mas de 30.000 tokens) sin salir del equipo.
- Generacion de texto sin filtros de rechazo en entornos de investigacion: la variante "uncensored-heretic" esta pensada para estudios sobre comportamiento de modelos y evaluacion de sesgos, donde interesa observar respuestas sin las capas de rechazo del ajuste original.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, permite apuntar clientes existentes (SDKs de OpenAI, frameworks de agentes) al endpoint local `http://127.0.0.1:8080` cambiando solo la URL base.
- Analisis de documentos tecnicos de gran extension: con 32.000 tokens de entrada documentados en los gates `golden` y `kl` (prompts de 1k a 32k), el modelo puede resumir o extraer informacion de contratos, papers o codigo extenso en una sola pasada.
- Banco de pruebas de cuantizacion Q4_K_M: util para comparar la perdida de calidad de la cuantizacion de 4 bits frente a ejecuciones en f32 del mismo GGUF, tal como propone el gate `kl`.
- Despliegue en entornos con restricciones de memoria: al estar cuantizado en Q4_K_M y orientado a memoria unificada de un SoC, permite ejecutar un modelo de 31B en un equipo de escritorio sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo "are not yet re-measured" y que todos los gates de correccion aparecen sin medicion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (31B) en cuantizacion Q4_K_M se situa en el entorno de 17-19 GB de pesos, a lo que hay que sumar el pool de memoria del runtime (configurado con `--pool_backing=fixed`).
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es el unico hardware para el que se describe el paquete.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para Radeon discretas en esta tarjeta.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este borrador hay que compilarlo desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull`), con la advertencia de que la version publicada de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas.
- Parametros de ejecucion relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: no disponibles (no se han vuelto a medir en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom` | 31B | 40.960 tokens | Loom (`.loom`), ROCm/Strix Halo | MIT | Borrador de runtime; gates sin medir; sin vision ni audio |
| `llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF` | 31B | no disponible | GGUF (llama.cpp) | MIT | Checkpoint de origen; referencia usada por los gates |
| Gemma 4 31B instruct estandar | 31B | no disponible | GGUF / safetensors | Licencia Gemma | Version con filtros de rechazo del ajuste original |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas generados no funcionan con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit indicado de `loom-port`.
- Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medicion registrada en Strix Halo: no hay evidencia publicada de fidelidad numerica frente a llama.cpp.
- Tool calling y modo thinking estan sin determinar; no se recomienda asumir su funcionamiento en produccion.
- Vision y audio no estan soportados por Loom aunque el modelo base si los tenga.
- Concurrencia limitada a 1 peticion: no apto para servidores multiusuario sin escalado adicional.
- La variante "uncensored-heretic" ha sido ajustada para reducir los rechazos del modelo; esto implica un mayor riesgo de generar contenido inapropiado, sesgado o inseguro, y exige controles adicionales en cualquier despliegue.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados no documentados.
- La licencia MIT del paquete no aclara necesariamente los terminos del modelo base Gemma subyacente; conviene revisar la licencia del checkpoint original antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y ocupa 0,0 GB: se trata de un artefacto recien creado y sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/llmfan46-gemma-4-31B-it-uncensored-heretic-v1-loom
- Checkpoint GGUF de origen: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF
- Herramienta de portabilidad loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
