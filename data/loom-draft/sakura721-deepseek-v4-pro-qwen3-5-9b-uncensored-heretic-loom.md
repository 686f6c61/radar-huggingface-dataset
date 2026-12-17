# loom-draft/Sakura721-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom

## Resumen

`loom-draft/Sakura721-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Sakura721/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado desde cero: es un artefacto de compilacion de kernels y runtime para ejecutar un GGUF existente sobre GPUs AMD mediante ROCm/hrx-system.

El modelo subyacente, segun su nombre, es un fine-tune de 9B parametros derivado de la familia Qwen3.5 (con nomenclatura comercial "DeepSeek-V4-Pro" en el nombre del checkpoint), sin censura ("uncensored") y con modificaciones de tipo "heretic". El paquete Loom esta pensado para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es limitada y experimental: el propio autor lo marca como "draft runtime", con 0 descargas y 0 likes, y todas las puertas de correccion y las mediciones de rendimiento aparecen como "not yet re-measured". Es util como ejemplo de portabilidad de GGUF a runtime Loom sobre hardware AMD, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 de 9B segun nomenclatura; no confirmado en la informacion) |
| Parametros totales | 9B (segun nombre del checkpoint; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`, `weights.loom`) generado desde GGUF Q4_K_M |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se indica si es transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimension de embedding. El nombre del checkpoint sugiere una base Qwen3.5 de 9B parametros con un fine-tune posterior, pero no hay model card del autor original en los datos proporcionados que confirme detalles de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

Lo que si esta documentado es la capa de despliegue: `loom-port` (commit `c78994a957`) genera programas `.loom` y `weights.loom` a partir del GGUF sin intervencion de un LLM en el bucle ("the generator alone, no LLM in the loop"). El paquete se compila contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios. No se documentan innovaciones tecnicas del modelo como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling / function calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la propia tarjeta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de portabilidad GGUF a Loom: el paquete sirve para comprobar que un GGUF Q4_K_M de 9B se ejecuta correctamente sobre ROCm/hrx-system en Strix Halo, comparando salidas frente a llama.cpp con las puertas `golden` y `compare`.
- Pruebas de integracion con Lemonade: `lemonade pull` permite desplegar el paquete en un flujo local de servidor de inferencia y validar la API OpenAI-style con peticiones `curl`.
- Desarrollo de kernels y runtime AMD: los programas `.loom` generados son material de referencia para depurar kernels en gfx1151 y medir el efecto de `completion_spin_ns` y `--pool_backing=fixed`.
- Chat local de contexto largo en hardware de escritorio: con 40.960 tokens de ventana y 4.096 de salida, es apto para resumir documentos extensos o mantener conversaciones multi-turno en un APU Strix Halo, siempre que se acepte el estado experimental.
- Banco de pruebas de cuantizacion: al partir de Q4_K_M, permite estudiar el impacto de la cuantizacion en la calidad de salida frente a una ejecucion f32 de referencia (puerta `kl`).
- Prototipado de agentes con tool calling: solo si se valida previamente la puerta `agent`, hoy sin medicion registrada; en su estado actual no es recomendable para flujos de agentes en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas con llama.cpp.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- VRAM estimada: no disponible en la informacion proporcionada; un GGUF Q4_K_M de 9B suele requerir del orden de 5-6 GB de pesos mas overhead de contexto, pero no hay medicion publicada para este paquete.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se compila contra ROCm/hrx-system.
- Despliegue: `loom-serve` (build desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull`). La version publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Sakura721-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom | 9B (segun nombre) | 40.960 tokens | Loom (desde GGUF Q4_K_M) | MIT | Draft runtime, 0 descargas |
| Sakura721/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9B (segun nombre) | no disponible | GGUF | MIT (segun este paquete) | Modelo base del que deriva |
| Alternativas de 9B en GGUF para llama.cpp | no disponible | no disponible | GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta como "draft runtime"; hrx-loom 0.3.0 y Lemonade no pueden servir estos programas sin compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correccion: ninguna de las puertas de calidad (`golden`, `kl`, `agent`, `sampling`, `vision`, etc.) tiene medicion registrada; no hay garantia de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir soporte funcional de function calling ni de modo thinking.
- Vision no soportada en Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas multi-usuario.
- Modelo "uncensored" y "heretic": cabe esperar menor adherencia a filtros de seguridad y mayor riesgo de generar contenido inapropiado; requiere evaluacion propia antes de cualquier uso publico.
- Riesgo de alucinacion no evaluado; sin benchmarks publicados no hay medida de calidad.
- Idiomas soportados no disponibles; no se puede confirmar un buen rendimiento en castellano.
- Licencia MIT declarada en este paquete, pero no se ha verificado la licencia del checkpoint base ni las condiciones de los datos de entrenamiento del fine-tune.
- Tamano del repo de 0.0 GB y 0 descargas: el artefacto puede estar incompleto o sin validar por terceros.
- Hardware restringido a AMD Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para GPUs AMD de escritorio.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Sakura721-DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-loom
- Modelo base GGUF: https://huggingface.co/Sakura721/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
