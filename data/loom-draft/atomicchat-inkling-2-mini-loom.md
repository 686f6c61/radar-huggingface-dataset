# loom-draft/AtomicChat-Inkling-2-Mini-loom

## Resumen

AtomicChat-Inkling-2-Mini-loom es un paquete de despliegue para AMD Loom generado a partir del checkpoint GGUF AtomicChat/Inkling-2-Mini-GGUF (concretamente la cuantizacion Q4_K_M). No se trata de un modelo nuevo: es un artefacto de portabilidad que convierte un GGUF existente en programas `.loom` y una tarjeta `model.json` capaces de ejecutarse sobre el runtime hrx-loom de ROCm. Lo publica el usuario loom-draft, con generacion automatizada mediante la herramienta loom-port (sin intervencion de un LLM en el bucle).

Su relevancia es acotada pero tecnica: permite servir el modelo Inkling-2-Mini sobre GPUs AMD Strix Halo (gfx1151) mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. El paquete es un draft runtime: requiere una compilacion concreta de loom-serve (commit `85a695125d` de loom-port, sobre ROCm/hrx-system `cffb8e5e85`) y no funciona con la version publicada hrx-loom 0.3.0 ni con Lemonade en su estado actual.

La ficha describe el paquete tal como se publica; los datos de arquitectura, parametros y entrenamiento del modelo subyacente no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: AtomicChat/Inkling-2-Mini-GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `weights.loom`) |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Esquema de tarjeta | loom-card/3 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo Inkling-2-Mini (tipo de transformer, numero de capas, dimensiones, atencion, etc.). Lo unico documentado es el proceso de empaquetado: loom-port genera, a partir del GGUF `Inkling-2-Mini-Q4_K_M.gguf` (revision `412917a` del repositorio AtomicChat/Inkling-2-Mini-GGUF), un conjunto de programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` con hashes sha256 verificados por `loom-fetch`.

No hay datos sobre tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documenta ninguna innovacion tecnica del modelo en si; las innovaciones relevantes estan en el runtime (Loom sobre ROCm, con opciones como `completion_spin_ns` para espera activa de completions en GPU y `pool_backing=fixed` para reservar el pool de memoria por adelantado).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Maximo de 4.096 tokens de salida por respuesta (limite del preset).
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / thinking: marcado como "not applicable" en la tarjeta del paquete.
- Decodificacion especulativa: marcada como "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined" (sin evidencia de que temperature, top_k, seed, min_p y penalizaciones esten verificados).
- Multilingue: no disponible (idiomas no declarados en los metadatos).

## Casos de uso

- Servicio de chat local sobre AMD Strix Halo: desplegar un endpoint compatible con OpenAI en una maquina con Ryzen AI Max+ 395 para prototipos de asistentes conversacionales sin depender de GPUs NVIDIA. El limite de 1 peticion concurrente lo hace apto para uso personal o de desarrollo, no para produccion multiusuario.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden pasar contratos, informes o articulos completos en una sola peticion para resumen, extraccion de entidades o preguntas y respuestas sobre el contenido.
- Evaluacion de runtimes alternativos: el paquete incluye gates de correctitud (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) pensados para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo convierte en una herramienta util para ingenieros que validan backends de inferencia en ROCm.
- Integracion en pipelines de desarrollo con Lemonade: `lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-loom` permite incorporar el modelo a un entorno de pruebas local, siempre que se resuelva la dependencia del runtime draft.
- Generacion de codigo asistida en local: aunque no hay benchmarks publicados, un modelo cuantizado Q4_K_M servido en GPU integrada permite autocompletado y explicacion de codigo en entornos sin conexion; conviene validar la calidad con prompts propios antes de adoptarlo.
- Base para fine-tuning o experimentacion: al estar bajo licencia MIT y partir de un GGUF estandar, el checkpoint subyacente puede reutilizarse como punto de partida en flujos de investigacion, aunque el paquete `.loom` en si solo sirve para inferencia con hrx-loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud figuran como "not yet re-measured", por lo que no hay evidencia registrada de ninguno de ellos.

## Requisitos de hardware

- VRAM estimada: no disponible (no se declara el numero de parametros del modelo; el repo ocupa 0,0 GB segun metadatos, lo que sugiere que los pesos se referencian desde el repositorio base o no estan contabilizados).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la documentacion.
- Compatibilidad con GPU NVIDIA o consumer convencionales: no disponible; el paquete esta generado contra ROCm/hrx-system.
- Despliegue con Lemonade: `lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-loom` (no operativo con la version publicada de hrx-loom 0.3.0 ni con Lemonade actual, segun el aviso de draft runtime).
- Despliegue directo con loom-serve: requiere compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Comando de ejecucion: `loom-serve --model=Inkling-2-Mini '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles (las mediciones en Strix Halo no se han repetido).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion con alternativas como otros GGUF cuantizados en Q4_K_M o modelos servidos con llama.cpp. La unica referencia comparativa mencionada es llama.cpp, usada como oraculo de correctitud en los gates, pero sin cifras publicadas.

## Limitaciones y advertencias

- Draft runtime: el paquete no funciona con hrx-loom 0.3.0 publicado ni con Lemonade en su estado actual; exige compilar loom-serve desde un commit concreto de loom-port. No es apto para produccion sin ese paso.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Maximo de 4.096 tokens de salida por respuesta, insuficiente para tareas de generacion muy larga.
- Sin evidencia de correctitud: todos los gates (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision, agent, vision, spec) figuran como "not yet re-measured"; un gate sin ejecucion registrada no aporta evidencia.
- Tool calling y sampling sin determinar: no hay confirmacion de que funcionen correctamente en este paquete.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga; no usar para tareas de vision.
- Idiomas no declarados: no hay garantia de soporte multilingue ni de calidad en castellano.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones del modelo base.
- Sesgos conocidos: no disponible.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint base AtomicChat/Inkling-2-Mini-GGUF, ya que el paquete hereda sus pesos.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni issues documentados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-loom
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
