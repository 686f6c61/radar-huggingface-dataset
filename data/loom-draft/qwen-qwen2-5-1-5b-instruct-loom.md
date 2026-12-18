# loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom

## Resumen

Qwen-Qwen2.5-1.5B-Instruct-loom es un paquete de inferencia en formato Loom (archivos `.loom` y una tarjeta `model.json`) generado por el proyecto loom-draft a partir del checkpoint GGUF sin modificar Qwen/Qwen2.5-1.5B-Instruct-GGUF, en concreto la cuantizacion `qwen2.5-1.5b-instruct-q4_k_m.gguf`. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del modelo base Qwen2.5-1.5B-Instruct de Alibaba para ejecutarse sobre el runtime Loom de ROCm/hrx-system en GPUs AMD, con especial atencion a Strix Halo (gfx1151).

El paquete se genera con la herramienta loom-port (sin LLM en el bucle) y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade. Su relevancia es acotada pero concreta: permite ejecutar un modelo instructivo de 1,5 mil millones de parametros en hardware AMD mediante una pila de inferencia alternativa a llama.cpp, con un contexto declarado de 32.768 tokens por peticion.

La ficha se publica como borrador (draft runtime): las medidas de rendimiento y las puertas de correccion frente a llama.cpp no estan re-medidas en Strix Halo, y la version publicada de hrx-loom 0.3.0 aun no puede servir estos programas sin compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), inferida del modelo base |
| Parametros totales | 1.500 millones (1,5B), segun el modelo base Qwen2.5-1.5B-Instruct |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (declarado en la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa los pesos de ese GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como `weights.loom` y programas `*.loom`; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros de la familia Qwen2.5 de Alibaba, afinado para instrucciones. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esos datos corresponden a la model card del modelo base y no aparecen en esta ficha.

El valor tecnico anadido de este paquete no esta en el entrenamiento sino en la pila de ejecucion: loom-port genera programas Loom (kernels y grafo de ejecucion) a partir del GGUF y del `llm_config.json`, con verificacion sha256 de los ficheros fuente mediante `loom-fetch`. La tarjeta define un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF; en esta publicacion todas figuran como "not yet re-measured" en Strix Halo. El paquete declara soporte de decodificacion especulativa como "not applicable" y no incluye vision ni audio.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion, adecuado para documentos de 1k-32k tokens segun las puertas de correccion definidas.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: estado "not determined" en la tarjeta; existe una puerta `agent` para bucles multi-turno de tool calling, pero sin medicion registrada.
- Razonamiento / thinking mode: no aplicable en este paquete.
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined"; hay una puerta `sampling` definida pero sin medicion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no aplicables.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el paquete expone un endpoint compatible con OpenAI, de modo que un cliente existente puede apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo, con 32.768 tokens de contexto para conversaciones multi-turno.
- Procesamiento de documentos medianos en local: con 32k tokens de ventana y 4.096 tokens de salida, es adecuado para resumir, extraer datos o responder preguntas sobre contratos, informes o articulos de hasta unas decenas de paginas.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para validar que la implementacion Loom reproduce la salida de llama.cpp token a token y en distribucion de probabilidades.
- Prototipado de agentes con tool calling: aunque el soporte esta "not determined", la puerta `agent` define el contrato esperado (renderizado exacto del prompt, reutilizacion de historial, llamadas validas) para quien quiera medirlo antes de produccion.
- Integracion en Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom` permite desplegar el modelo en el gestor de servidores locales de Lemonade, util para entornos de desarrollo en escritorio con GPU AMD.
- Banco de pruebas de kernels en Strix Halo (gfx1151): el paquete sirve como caso de prueba reproducible de un modelo Q4_K_M de 1,5B para validar `kernel_tests` y el rendimiento del runtime en Ryzen AI Max+ 395.
- Generacion de codigo y texto corto en entornos con recursos limitados: al ser un modelo de 1,5B en Q4_K_M, cabe en memoria unificada de APU y permite tareas de autocompletado o generacion de fragmentos con baja huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (1,5B en Q4_K_M) la huella de pesos ronda el orden de 1 GB, aunque la tarjeta no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la tarjeta.
- Compatibilidad con GPU consumer: no se documenta soporte en RTX 4090 ni en otras GPU; el runtime es ROCm/hrx-system sobre AMD.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `c78994a957` de loom-port) y Lemonade. La tarjeta advierte que hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas sin esa compilacion.
- Ajustes de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no hay mediciones registradas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-1.5B-Instruct-loom | 1,5B | 32.768 tokens | Loom (`*.loom`, `weights.loom`) sobre AMD | MIT | Borrador; puertas sin re-medir |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (base) | 1,5B | 32.768 tokens (Qwen2.5) | GGUF; llama.cpp y derivados | MIT (segun este paquete) | Publicado y estable |
| Qwen2.5-1.5B-Instruct en formato nativo (safetensors) | 1,5B | 32.768 tokens | safetensors; Transformers, vLLM, TGI | MIT (segun este paquete) | Publicado y estable |

La comparativa se limita al mismo modelo en distintos empaquetados, porque la informacion proporcionada no incluye datos de rendimiento que permitan comparar con otros modelos de 1,5B. La diferencia practica entre las tres filas es el runtime: Loom solo aplica a GPU AMD con hrx-loom, mientras que GGUF y safetensors tienen soporte amplio.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion registrada: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; una puerta sin ejecucion registrada no aporta evidencia.
- Tool calling y sampling sin determinar: la tarjeta marca ambos como "not determined", por lo que no deben asumirse en produccion sin medirlos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de vision, audio, razonamiento ni decodificacion especulativa (marcados como no aplicables).
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue desde esta ficha.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; son los heredados del modelo base Qwen2.5-1.5B-Instruct, no evaluados aqui.
- Licencia MIT declarada en la tarjeta del paquete; conviene verificar la licencia del modelo base en su propia model card antes de uso comercial.
- Dependencia de hardware AMD: el paquete esta orientado a amdgpu y, en particular, a Strix Halo; no se documenta funcionamiento en otras GPU.
- El nombre "Loom" coincide con la herramienta de grabacion de pantalla de Atlassian; los resultados de busqueda web sobre "Loom" no son relevantes para este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom
- Modelo base (GGUF): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
