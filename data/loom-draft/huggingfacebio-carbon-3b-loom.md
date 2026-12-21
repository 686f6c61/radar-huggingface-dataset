# loom-draft/HuggingFaceBio-Carbon-3B-loom

## Resumen

Carbon-3B-loom es un paquete de despliegue para el runtime AMD Loom, generado a partir del checkpoint GGUF no modificado `carbon-3b-q4_k_m.gguf` de HuggingFaceBio/Carbon-3B-GGUF. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, producida con la herramienta loom-port en su commit `85a695125d`, sin intervención de un LLM en el proceso de generación.

El paquete está orientado a GPUs AMD con arquitectura gfx1151, en concreto el Ryzen AI Max+ 395 "Strix Halo", y expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. La relevancia actual es de infraestructura más que de modelado: permite ejecutar un modelo de 3B cuantizado en Q4_K_M sobre hardware AMD integrado, fuera del ecosistema habitual de llama.cpp o vLLM.

El estado del paquete es de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección sobre Strix Halo aparecen como no re-medidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete envuelve un GGUF; la arquitectura del modelo base no se detalla en la informacion proporcionada) |
| Parametros totales | 3B (segun el nombre del checkpoint Carbon-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) y programas `.loom` + `weights.loom` (formato del runtime Loom) |

Otros datos del paquete: max output tokens 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo Carbon-3B ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. Lo unico verificable es que el checkpoint de origen es un GGUF cuantizado en Q4_K_M y que el paquete Loom se genero a partir de el con loom-port, compilado contra ROCm/hrx-system en el commit `cffb8e5e85` con backports del runtime.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: los programas `.loom` se generan para ejecutarse sobre AMD Loom, con opciones como `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). La tarjeta declara que no aplica decodificacion especulativa, ni entrada de imagen, ni entrada o salida de audio.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos de 1k-32k tokens segun las pruebas de referencia descritas.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento y modo thinking: estado "no determinado".
- Ajuste de esfuerzo de razonamiento: estado "no determinado".
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.
- Vision, audio y decodificacion especulativa: no aplicables segun la tarjeta.
- Concurrencia: 1 peticion simultanea.
- Salida maxima: 4.096 tokens.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta pensado para ejecutar Carbon-3B en el Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, sin depender de CUDA ni de llama.cpp. Es el escenario principal y el unico documentado por el autor.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente existente (por ejemplo, un frontend o un SDK de OpenAI) apuntando a `http://127.0.0.1:8080` sin reescribir la capa de integracion.
- Procesamiento de documentos medianos: con 32.768 tokens de contexto por peticion, el modelo puede recibir documentos de hasta 1k-32k tokens en una sola pasada, segun el rango que cubren las pruebas de referencia de la tarjeta.
- Pruebas de portabilidad de runtime: util para equipos que evaluan Loom frente a llama.cpp sobre el mismo GGUF, ya que la tarjeta define puertas de correccion comparativas (tokens greedy, top-5 log-probs, divergencias de empate cercano).
- Integracion con Lemonade: el flujo previsto es `lemonade pull loom-draft/HuggingFaceBio-Carbon-3B-loom`, aunque la tarjeta advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Evaluacion de cuantizacion Q4_K_M en hardware integrado: permite medir latencia y consumo de un 3B en Q4_K_M sobre GPU AMD integrada, siempre que se construya `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan otros dispositivos.
- VRAM estimada para inferencia: no disponible. El checkpoint es Q4_K_M de 3B, pero la tarjeta no publica cifras de memoria.
- GPU recomendadas: unicamente la gfx1151 citada; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete apunta a una APU con GPU integrada AMD; no se indica soporte para GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como cliente previsto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Aviso de compilacion: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| HuggingFaceBio/Carbon-3B-loom | 3B | 32.768 | GGUF + `.loom` | MIT | Paquete de runtime para AMD Loom (gfx1151); sin mediciones publicadas |
| HuggingFaceBio/Carbon-3B-GGUF | 3B | no disponible | GGUF (Q4_K_M) | MIT (segun el paquete derivado) | Checkpoint de origen, sin modificaciones |
| Alternativas de 3B en GGUF | 3B | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de rendimiento del paquete que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: el runtime necesario no esta en ninguna release publicada de hrx-loom ni en Lemonade; requiere compilacion manual desde un commit concreto.
- Ausencia total de evidencia de correccion: las doce puertas de la tarjeta figuran como no re-medidas, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se puede estimar latencia ni throughput a partir de la informacion disponible.
- Capacidades sin determinar: tool calling, razonamiento, esfuerzo de razonamiento y muestreo aparecen como "not determined", lo que impide recomendar el paquete para flujos de agentes o function calling en produccion.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Salida maxima de 4.096 tokens, inferior a la ventana de contexto de 32.768 tokens.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento en castellano.
- Licencia MIT declarada en la tarjeta, pero la licencia del checkpoint de origen no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio con tamano de 0.0 GB y 46 descargas, sin likes: senal de proyecto muy incipiente y sin validacion de la comunidad.
- La opcion `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU, lo que afecta al consumo energetico en despliegues continuos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/HuggingFaceBio-Carbon-3B-loom
- Checkpoint base: https://huggingface.co/HuggingFaceBio/Carbon-3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
