# loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom

## Resumen

`loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `M4-ai/TinyMistral-248M-v2-Instruct-GGUF` (variante Q4_K_M). No es un modelo entrenado por `loom-draft`: el trabajo realizado es la traduccion del grafo de inferencia del GGUF a programas Loom ejecutables sobre el runtime `hrx-loom` de ROCm/hrx-system, orientado a GPUs AMD (etiqueta `strix-halo`, gfx1151).

El modelo subyacente es TinyMistral-248M-v2-Instruct, un transformer de 248 millones de parametros afinado para instrucciones, con una ventana de contexto declarada de 32.768 tokens por peticion en este paquete. Su relevancia no esta en la calidad del modelo, sino en el formato de despliegue: permite servir un LLM pequeno en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp.

Advertencia importante: la propia model card lo etiqueta como *draft runtime*. Los programas se generaron con el commit `c78994a957` de loom-port contra `hrx-system` `4804a0259e`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese commit. Ademas, todas las puertas de correccion y las mediciones de rendimiento en Strix Halo figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, segun el nombre del checkpoint base; detalles de capas y atencion no disponibles) |
| Parametros totales | 248M (segun el identificador del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (declarado en la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json` y `llm_config.json` |

Otros datos del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion simultanea, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`. Checkpoint fuente fijado a `M4-ai/TinyMistral-248M-v2-Instruct-GGUF` en la revision `114104e`.

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint base TinyMistral-248M-v2-Instruct: un transformer decoder-only de 248M de parametros de la familia Mistral, afinado para seguir instrucciones. La informacion disponible no detalla el numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA), tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de alineamiento como RLHF o DPO. Todo ello debe consultarse en la ficha del modelo base.

La innovacion tecnica de este paquete no esta en el modelo sino en el pipeline de despliegue: `loom-port` traduce el GGUF a programas Loom (`.loom`) ejecutables sobre `hrx-loom`, un runtime de inferencia para GPUs AMD. La generacion se hizo con el generador solo, sin LLM en el bucle. El paquete incluye un `model.json.lock` con hashes sha256 de los ficheros fuente, verificados por `loom-fetch`, y un `REPORT.md` con la metodologia de medida. El servidor expone una API estilo OpenAI y admite dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). La decodificacion especulativa no aplica a este paquete.

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Ventana de contexto de 32.768 tokens por peticion, con salida maxima de 4.096 tokens.
- Concurrencia de 1 peticion simultanea (sin paralelismo de peticiones).
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia de que funcione.
- Razonamiento o modo thinking: "not determined"; no se ha verificado.
- Esfuerzo de razonamiento (reasoning effort): "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Vision: no aplica (sin entrada de imagen).
- Audio: no aplica (sin entrada ni salida de audio).
- Decodificacion especulativa: no aplica.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir un chatbot ligero en una GPU AMD Strix Halo: el paquete arranca con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, por lo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo. Es adecuado porque el modelo de 248M en Q4_K_M ocupa poco y el runtime esta pensado para gfx1151.
- Pruebas de integracion de la pila Loom: sirve como modelo de referencia pequeno para validar `loom-fetch`, `loom-serve`, el formato `model.json.lock` y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `agent`) antes de pasar a modelos mayores.
- Evaluacion comparativa frente a llama.cpp: el paquete esta disenado para medirse contra llama.cpp sobre el mismo GGUF (tokens greedy y top-5 log-probs como referencia), de modo que es util como banco de pruebas de paridad numerica del runtime.
- Prototipado de asistentes conversacionales con contexto largo: los 32.768 tokens de ventana permiten pasar documentos de hasta 1k-32k tokens en las pruebas de la puerta `golden`, util para experimentos de resumen o preguntas sobre documentos en un entorno de desarrollo.
- Despliegue en portatiles o mini-PC con GPU integrada AMD: al ser un modelo de 248M cuantizado a Q4_K_M, el requisito de memoria es bajo y encaja en equipos con memoria unificada, siempre que el runtime Loom este compilado en la revision correcta.
- Base para fine-tuning o destilacion en tareas acotadas: al tener licencia MIT y solo 248M de parametros, es un punto de partida barato para clasificacion, extraccion de campos o generacion de respuestas cortas en dominios restringidos.
- Demostracion del ecosistema Loom con Lemonade: una vez que una release de `hrx-loom` incluya la revision necesaria, `lemonade pull loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom` permite probar el flujo completo de instalacion y servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de orden de magnitud, un checkpoint de 248M en Q4_K_M ronda los 150-200 MB de pesos, a lo que hay que sumar el pool de memoria del runtime; el paquete no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- Compatibilidad con GPU NVIDIA o consumer: no disponible; el runtime `hrx-loom` se construye contra ROCm/hrx-system y el dispositivo se selecciona con `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:...:chat`), Lemonade (`lemonade pull ...`), y compilacion manual de `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `c78994a957` de loom-port. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles (sin mediciones registradas).
- Nota operativa: con `completion_spin_ns=4294967295` el proceso consume CPU mientras hay trabajo en GPU; `--pool_backing=fixed` reserva el pool de memoria al arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom | 248M | 32.768 tokens | Loom (`hrx-loom`, AMD) | MIT | Draft runtime, sin mediciones |
| M4-ai/TinyMistral-248M-v2-Instruct-GGUF | 248M | No disponible | GGUF (llama.cpp) | MIT (heredada) | Checkpoint base, publicado |
| Locutusque/TinyMistral-248M-v2-Instruct | 248M | No disponible | Safetensors / Transformers | No disponible | Modelo original referenciado en el ejemplo de la API |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada. La diferencia practica entre el paquete Loom y el GGUF base es el runtime: el primero exige `hrx-loom` en una revision concreta y hardware AMD, mientras que el segundo funciona con llama.cpp en una gama mas amplia de plataformas.

## Limitaciones y advertencias

- Estado de borrador: la model card lo declara *draft runtime*; `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia y hay que compilar `loom-serve` desde el commit indicado.
- Ausencia total de evidencia de correccion: las trece puertas de correccion figuran como "not yet re-measured"; no hay garantia publicada de paridad numerica con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se conocen latencia ni throughput.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo aparecen como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Salida maxima de 4.096 tokens por peticion, inferior a la ventana de contexto de 32.768 tokens.
- Modelo de 248M de parametros: capacidad de razonamiento, codigo y matematicas muy limitada en comparacion con modelos de miles de millones; riesgo alto de alucinacion y de respuestas incoherentes en tareas complejas.
- Idiomas soportados no disponibles; no hay garantia de calidad en castellano.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un checkpoint pequeno y de un dataset de instrucciones no documentado, cabe esperar sesgos no caracterizados.
- Licencia MIT: permite uso comercial, pero el paquete depende de `hrx-loom` y de ROCm/hrx-system, cuyas condiciones deben verificarse por separado.
- Dependencia de hardware concreto: el dispositivo se selecciona como `amdgpu://` y la unica plataforma validada mencionada es gfx1151; en otras GPUs el comportamiento es desconocido.
- El identificador de modelo usado en el ejemplo de la API (`Locutusque/TinyMistral-248M-v2-Instruct`) no coincide con el nombre del paquete; conviene verificar que el servidor acepta ese nombre.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/M4-ai-TinyMistral-248M-v2-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/M4-ai/TinyMistral-248M-v2-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
