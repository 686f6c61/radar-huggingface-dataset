# loom-draft/bartowski-Qwen_Qwen3-1.7B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-1.7B-loom` es un paquete de ejecucion para la plataforma AMD Loom (formato `.loom` mas una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3-1.7B-GGUF`, en concreto la cuantizacion `Qwen_Qwen3-1.7B-Q4_K_M.gguf`. El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3, con una ventana de contexto de 32.768 tokens segun la propia tarjeta del paquete. El autor del paquete es `loom-draft`, que lo genera con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) contra la revision `4804a0259e` de `ROCm/hrx-system`.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra la ejecucion de un GGUF de Qwen3 en GPUs AMD Strix Halo mediante el runtime Loom, con mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. Es un paquete en estado de borrador (draft runtime): la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port` indicado por el autor. El repositorio ocupa 0.0 GB y registra 51 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B; no se detalla en la informacion disponible) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programa `.loom` + `model.json` |
| Modelo base | bartowski/Qwen_Qwen3-1.7B-GGUF |
| Runtime | hrx-loom (loom-serve) sobre ROCm/hrx-system |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: sirve el GGUF `Qwen_Qwen3-1.7B-Q4_K_M.gguf` de bartowski sin modificar. La arquitectura corresponde, por tanto, al modelo Qwen3-1.7B de la familia Qwen3, un transformer denso de 1.700 millones de parametros. La informacion proporcionada no detalla el numero de capas, dimensiones de atencion, composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; estos datos corresponden a la documentacion del modelo base y no aparecen en la tarjeta del paquete Loom.

La innovacion tecnica del paquete es el propio runtime: `loom-port` (commit `c78994a957`) traduce el GGUF a programas `.loom` y una tarjeta `model.json` que `loom-serve` ejecuta sobre `amdgpu://`. El autor documenta el uso de espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) para reservar la memoria por adelantado en lugar de crecer de forma elastica. La decodificacion especulativa no esta habilitada: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. La tabla de caracteristicas marca tool calling, reasoning/thinking y sampling como "not determined"; reasoning effort, image input y audio no son aplicables.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion, con hasta 4.096 tokens de salida por defecto.
- Procesamiento de prompts largos: el autor mide prefill de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Tool calling: estado "not determined" en la tarjeta del paquete.
- Razonamiento / thinking: estado "not determined"; no se confirma soporte de etiquetas think en este empaquetado.
- Capacidades de agente y razonamiento multi-paso: no determinadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Vision y audio: no aplicables segun la tarjeta.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Evaluacion de rendimiento en GPUs AMD Strix Halo: el paquete incluye un banco de pruebas reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1410`) con el mismo GGUF, los mismos prompts y el mismo runner, util para comparar motores de inferencia en hardware AMD de consumo y portatil de gama alta.
- Servicio local de chat con API OpenAI: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, de modo que un cliente compatible con OpenAI puede apuntar a un endpoint local sin reescribir codigo, con 32.768 tokens de contexto y hasta 4.096 tokens de salida.
- Procesamiento de documentos largos en local: el prefill de 2.774 tok/s a 32k tokens y de 6.282 tok/s a 2k tokens permite resumir o extraer informacion de documentos extensos en una maquina Strix Halo sin enviar datos a la nube.
- Prototipado de pipelines de IA en entornos AMD: al estar empaquetado como `.loom` con `model.json` y ejecutarse sobre ROCm/hrx-system, sirve para validar la cadena de herramientas `loom-fetch` + `loom-serve` antes de portar modelos mayores.
- Integracion con Lemonade: la tarjeta documenta `lemonade pull loom-draft/bartowski-Qwen_Qwen3-1.7B-loom`, pensado para un flujo de gestion de modelos similar a Ollama; hoy requiere la advertencia del runtime borrador.
- Validacion de kernels generados: aunque las compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", el paquete sirve como caso de prueba para quien quiera contribuir evidencia de correccion numerica al proyecto loom-port.
- Inferencia de baja latencia en un solo flujo: 146,0 tok/s de decodificacion en prompt corto y 128,8 tok/s tras 2k de contexto lo hacen apto para asistentes interactivos de un unico usuario, no para servicios multiusuario (concurrencia de 1).

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 146,0 | -2 % |
| Decode tok/s, contexto 2k | 128,8 | +3 % |
| Decode tok/s, contexto 32k | 38,9 | -11 % |
| Prefill tok/s, documento 1k | 5.875,9 | +15 % |
| Prefill tok/s, documento 2k | 6.282,6 | +29 % |
| Prefill tok/s, documento 8k | 4.737,4 | +22 % |
| Prefill tok/s, documento 16k | 3.698,3 | +23 % |
| Prefill tok/s, documento 32k | 2.774,0 | +29 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: sin decodificacion especulativa en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; margen dentro de +-3 % considerado empate. Medido el 2026-12-17 en un runner X2-LA03-S02-D04. El techo roofline no fue calculado. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 1.7B, lo que en la practica se sitúa en el rango de 1 a 2 GB de pesos, mas el pool de memoria del runtime (`--pool_backing=fixed` reserva el pool por adelantado).
- GPU medidas: AMD Strix Halo (runner DevLab Dispatch X2-LA03-S02-D04) a 85 W de limite de potencia.
- Cabe en GPU de consumo: si, en iGPU Strix Halo y, por tamano de pesos, en GPUs discretas de gama media; no hay mediciones publicadas para RTX 4090, A100 ni H100 en la informacion disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 con backports del runtime, o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-1.7B-loom`) y `loom-fetch` para descargar el paquete. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete `.loom`.
- Latencia y throughput: 146,0 tok/s de decode en prompt corto, 38,9 tok/s a 32k de contexto y entre 2.774 y 6.282 tok/s de prefill segun longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion concurrente; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-1.7B-loom | 1,7B | 32.768 | `.loom` + `model.json` sobre hrx-loom | MIT | Runtime borrador; solo AMD (amdgpu) documentado |
| bartowski/Qwen_Qwen3-1.7B-GGUF | 1,7B | 32.768 (segun modelo base) | GGUF (Q4_K_M y otras) | MIT | Mismo checkpoint sin empaquetar; ejecutable con llama.cpp y derivados |
| llama.cpp ROCm (`llamacpp-rocm/b1410`) sirviendo el mismo GGUF | 1,7B | 65.536 configurado (`-c 65536`) | GGUF | MIT (herramienta) | Referencia de comparacion del autor; margen de Loom entre -11 % y +29 % |
| Qwen3-1.7B (modelo original en safetensors) | 1,7B | 32.768 | safetensors | MIT | Punto de partida de la cadena de cuantizacion |

No se dispone de comparativas de calidad (benchmarks) entre estas variantes en la informacion proporcionada; la unica comparacion cuantitativa es de rendimiento de motor en Strix Halo.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra hrx-system `4804a0259e` con backports; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos todavia. Es obligatorio compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las compuertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente; no apto para servir a varios usuarios simultaneamente.
- Decodificacion especulativa no disponible (sin cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput en contextos largos (38,9 tok/s a 32k).
- Tool calling, reasoning/thinking y sampling aparecen como "not determined": no se debe asumir su funcionamiento en produccion sin verificacion previa.
- Idiomas soportados no disponibles en la informacion del paquete; el comportamiento multilingue depende del modelo base y no esta documentado aqui.
- Licencia MIT en el paquete y en el checkpoint base: permite uso comercial, pero conviene revisar los terminos del modelo Qwen3 original y de las herramientas loom-port/hrx-system por separado.
- Rendimiento medido en un unico tipo de hardware (AMD Strix Halo a 85 W); no hay datos para GPUs discretas NVIDIA o AMD de datacenter.
- El repositorio ocupa 0.0 GB segun la ficha de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o no contabilizados; conviene verificar la descarga antes de desplegar.
- Los resultados de busqueda web disponibles corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, sin relacion con este paquete; no aportan informacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-1.7B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50014216964
