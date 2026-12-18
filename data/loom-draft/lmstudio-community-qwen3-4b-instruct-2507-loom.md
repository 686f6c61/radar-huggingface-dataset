# loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Qwen3-4B-Instruct-2507-GGUF`, en su cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` mediante la herramienta `loom-port`, un generador que traduce el grafo del modelo a programas ejecutables sobre el runtime ROCm/hrx-system, sin intervencion de un LLM en el proceso. El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros de la familia Qwen3, en su variante instruct de julio de 2025.

Su relevancia es acotada pero clara: permite ejecutar ese GGUF en GPUs AMD mediante el stack Loom, con una API compatible con OpenAI (`/v1/chat/completions`), en lugar de depender de llama.cpp o de runtimes CUDA. Es un artefacto en estado de borrador (draft runtime): la propia tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que hace falta compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio ocupa 0,0 GB, tiene 47 descargas y 0 likes, y se actualizo por ultima vez el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 4B (heredados del checkpoint base; no se detalla en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, convertido a `weights.loom` y programas `program/*.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Instruct-2507, es un transformer denso de 4.000 millones de parametros de la familia Qwen3, en su version instruct afinada sobre la base de julio de 2025. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

Lo especifico de este repositorio es el proceso de portado: `loom-port` (commit `c78994a957`) genera, sin intervencion de un LLM, un conjunto de programas `.loom` y un fichero `weights.loom` a partir del GGUF `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` (revision `4edb920` del repo de lmstudio-community), compilados contra ROCm/hrx-system (`4804a0259e`) con backports del propio runtime. El paquete expone una API estilo OpenAI, con opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La tarjeta indica explicitamente que la decodificacion especulativa, la entrada de imagen y la entrada/salida de audio no aplican a este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con el identificador de modelo `Qwen/Qwen3-4B-Instruct-2507`.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Soporte de tool calling: marcado como "not determined" en la tarjeta; existe una puerta de validacion `agent` y `agent_think_off` para bucles multi-turno de llamadas a herramientas, pero sin mediciones registradas.
- Modo de razonamiento / thinking: marcado como "not determined"; el campo de esfuerzo de razonamiento (`reasoning effort`) se declara no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined", con puerta `sampling` sin evidencia registrada.
- Concurrencia: 1 peticion simultanea; existe puerta `consistency` para verificar que peticiones concurrentes dan la misma salida, sin mediciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y decodificacion especulativa: no aplicables segun la tarjeta.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, de modo que cualquier cliente que hable ese protocolo puede conectarse sin cambios de codigo. Es adecuado porque el modelo de 4B en Q4_K_M cabe en memoria unificada de APUs como Strix Halo.
- Prototipado de aplicaciones de chat con contexto largo: los 40.960 tokens por peticion permiten pasar documentos completos o historiales extensos en una sola llamada, util para resumen de informes o analisis de contratos en local.
- Evaluacion de la madurez del stack Loom frente a llama.cpp: la tarjeta define puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`, `decision`) que comparan token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; sirve para decidir si el runtime es apto para produccion.
- Generacion de texto por lotes en un unico flujo: con concurrencia 1 y hasta 4.096 tokens de salida, encaja en tareas secuenciales como clasificacion de tickets, extraccion de campos o redaccion de respuestas plantilla donde no se requiere paralelismo.
- Integracion en pipelines de desarrollo para AMD ROCm: al ser un paquete reproducible con ficheros fijados por sha256 (`model.json.lock`) y `loom-fetch`, se puede versionar junto al codigo y desplegar en entornos ROCm sin depender de binarios externos.
- Banco de pruebas de inferencia en APU Strix Halo (gfx1151): el paquete esta etiquetado para esa plataforma y permite medir latencia y correccion en Ryzen AI Max+ 395, aunque las mediciones de rendimiento de esta version aun no se han repetido.
- Uso como base para fine-tuning o destilacion posterior: al derivar de un GGUF Q4_K_M con licencia MIT, se puede redistribuir y adaptar, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete no incluye cifras de MMLU, HumanEval, GSM8K ni similares, y la seccion de rendimiento frente a llama.cpp en Strix Halo (gfx1151) indica literalmente que los resultados de este paquete aun no se han vuelto a medir. Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia del checkpoint base, un modelo de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos; el pool de memoria se reserva de forma fija con `--pool_backing=fixed`, pero la tarjeta no publica el tamano exacto del pool.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el backend `amdgpu://` de `loom-serve`.
- GPU recomendadas: no disponibles en la informacion proporcionada; el paquete esta orientado a ROCm/hrx-system y no se mencionan modelos NVIDIA (A100, H100, RTX 4090) ni otras GPUs AMD.
- Cabe en GPU de consumo: no confirmado; el unico hardware citado es una APU con memoria unificada, no una GPU dedicada de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom`). Los pesos se descargan con `loom-fetch`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles; la tarjeta indica que las mediciones en Strix Halo no se han repetido. El ajuste `completion_spin_ns=4294967295` activa espera activa en CPU para reducir latencia de finalizacion de GPU, a costa de consumo de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-4B-Instruct-2507 en Loom, Q4_K_M) | 4B denso | 40.960 tokens por peticion | Sin mediciones publicadas en esta ficha | MIT | Hugging Face, runtime Loom en estado draft |
| lmstudio-community/Qwen3-4B-Instruct-2507-GGUF | 4B denso | No disponible en esta ficha | Referencia usada por las puertas de correccion de Loom | MIT (heredada) | Hugging Face, ejecutable con llama.cpp/LM Studio |
| Qwen3-4B-Instruct-2507 (original) | 4B denso | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face (formato original) |

La comparativa se limita al mismo checkpoint en distintos empaquetados, porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria. La diferencia practica entre las tres filas es el runtime: el paquete Loom anade ejecucion sobre ROCm/hrx-system y API OpenAI, mientras que el GGUF de lmstudio-community es el artefacto de referencia con el que se valida la correccion.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que los programas provienen de `loom-port` `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos. Hasta que exista una release con esa revision, hay que compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de correccion: las doce puertas de la tarjeta figuran como "not yet re-measured"; no hay prueba registrada de que la salida coincida con la referencia de llama.cpp en tokens, log-probs ni distribuciones.
- Capacidades sin determinar: tool calling, modo thinking y muestreo aparecen como "not determined", por lo que no se puede asumir su funcionamiento en produccion sin validacion propia.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion; no es adecuado para cargas de alta concurrencia sin escalado horizontal.
- Contexto declarado de 40.960 tokens, por debajo de la ventana nativa de 262.144 tokens que suele anunciarse para Qwen3-4B-Instruct-2507; conviene verificar el limite real en el runtime antes de disenar prompts largos.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue depende del modelo base y no esta verificado en el paquete.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible; al ser una cuantizacion Q4_K_M, cabe esperar degradacion adicional frente al modelo en precision completa.
- Licencia MIT: permite uso comercial y redistribucion, pero conviene revisar tambien las condiciones del modelo base Qwen3-4B-Instruct-2507 y de los ficheros de tokenizer incluidos.
- El repositorio ocupa 0,0 GB segun el listado de Hugging Face, lo que sugiere que los pesos no se almacenan en el repo y se obtienen via `loom-fetch`; hay que comprobar la disponibilidad de las fuentes fijadas por sha256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Qwen3-4B-Instruct-2507-loom
- Checkpoint base GGUF: https://huggingface.co/lmstudio-community/Qwen3-4B-Instruct-2507-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla de Atlassian) y a Loom (marca de ropa francesa), que no guardan relacion con el runtime Loom para modelos; se han descartado.
