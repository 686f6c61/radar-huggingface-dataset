# loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` generados por la herramienta `loom-port` a partir de un checkpoint GGUF ya existente, `Qwen3.8-27B-Uncensored-AD-Q4_K_M.gguf`, publicado por el usuario AtomicChat en Hugging Face. El autor del paquete es `loom-draft` y la licencia declarada es MIT.

El objetivo es ejecutar el checkpoint Qwen3.8-27B-Uncensored cuantizado en Q4_K_M sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante el servidor `loom-serve` y una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador: segun la propia model card, las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion estan pendientes de repetir en Strix Halo.

La relevancia es acotada pero clara para quien trabaje con hardware AMD: permite probar un modelo de 27B en cuantizacion Q4_K_M sobre una APU con memoria unificada, con una ventana de contexto de 40.960 tokens por peticion y concurrencia de una sola peticion. No hay informacion publicada sobre arquitectura interna, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base Qwen3.8-27B; sin detalle de arquitectura en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado: `Qwen3.8-27B-Uncensored-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (sin pesos descargables en este repo; se obtienen via `loom-fetch`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Runtime | hrx-loom (compilado desde el commit `c78994a957` de loom-port) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.8-27B-Uncensored: la model card de este repositorio no describe capas, atencion, tipo de transformer ni si emplea mezcla de expertos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. El sufijo "Uncensored" del nombre del checkpoint sugiere un ajuste para reducir rechazos, pero no se documenta el procedimiento.

Lo que si describe la model card es la capa de despliegue: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra ROCm/hrx-system (`4804a0259e`) con backports del runtime. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) existen pero ninguna tiene medicion registrada en Strix Halo. La decodificacion especulativa figura como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos medios y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling / function calling: estado "no determinado" en la model card; existe una puerta `agent` para bucles multi-turno con herramientas, pero sin evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; tambien hay puerta `agent_think_off` sin medicion.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tendria segun la model card.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Evaluacion de modelos de 27B en APUs AMD: el paquete permite medir latencia y throughput de un Q4_K_M sobre Strix Halo con `loom-serve`, comparando despues con llama.cpp cuando se publiquen las mediciones pendientes.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y API OpenAI, se puede integrar en un cliente existente cambiando solo la URL base y el nombre de modelo.
- Procesado de documentos medios en local: resumenes y preguntas sobre textos de hasta decenas de miles de tokens sin salir del equipo, util en entornos con requisitos de privacidad.
- Pruebas de generacion de codigo en local: el modelo base es de la familia Qwen, pero el soporte de tool calling no esta verificado en este paquete, por lo que solo es adecuado para generacion de codigo sin integracion de herramientas hasta que se midan las puertas `agent`.
- Banco de pruebas de kernels y runtime: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para validar la fidelidad numerica frente a llama.cpp, lo que convierte al paquete en un caso de prueba para desarrolladores de Loom.
- Comparativa de cuantizaciones: al estar fijado el checkpoint en Q4_K_M, sirve como referencia base para comparar con otras cuantizaciones del mismo modelo en el mismo hardware.
- Despliegue en entornos sin GPU NVIDIA: unica via documentada para ejecutar este checkpoint concreto sobre gfx1151 mediante Loom, siempre que se compile `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que ninguna de las puertas de correccion tiene medicion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; el checkpoint es un 27B en Q4_K_M, lo que en la practica requiere del orden de 16-18 GB de memoria para pesos, mas overhead de contexto y runtime. En Strix Halo la memoria es unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para NVIDIA ni para otras GPU AMD.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras tarjetas; el paquete esta generado para el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` compilado desde el commit `c78994a957` de loom-port, o Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom`), aunque la model card advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no pueden servir estos programas todavia.
- Opciones de ejecucion documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completaciones GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; pendientes de medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom` | 27B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Paquete de despliegue para AMD Strix Halo; sin benchmarks ni puertas medidas |
| `AtomicChat/Qwen3.8-27B-Uncensored-GGUF` | 27B | no disponible | GGUF | MIT | Checkpoint base del que se genera este paquete; ejecutable con llama.cpp |
| Otras cuantizaciones del mismo checkpoint | 27B | no disponible | GGUF | MIT | No referenciadas en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: la model card indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion tiene medicion registrada en Strix Halo; no hay garantia documentada de equivalencia numerica con llama.cpp.
- Sin benchmarks: no hay datos publicados de calidad ni de rendimiento.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor con carga paralela.
- Salida maxima de 4.096 tokens por respuesta, restriccion relevante para generacion de documentos largos.
- Sin soporte de imagen en Loom aunque el modelo upstream si la tenga; sin audio.
- Tool calling y modo thinking sin determinar: no se recomienda su uso en pipelines de agentes hasta que se publiquen las mediciones de las puertas `agent` y `agent_think_off`.
- El sufijo "Uncensored" implica un ajuste orientado a reducir rechazos; no se documenta el procedimiento ni los posibles sesgos introducidos, por lo que conviene evaluar el comportamiento antes de un uso en produccion.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue.
- Licencia MIT declarada en el paquete; el checkpoint base tambien figura como MIT, pero conviene verificar los terminos del modelo upstream antes de un uso comercial.
- El repositorio no contiene pesos (0,0 GB): la descarga se realiza con `loom-fetch` desde el repositorio del checkpoint base.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/loom-draft/AtomicChat-Qwen3.8-27B-Uncensored-loom)
- [Checkpoint base: AtomicChat/Qwen3.8-27B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen3.8-27B-Uncensored-GGUF)
- [ROCm/hrx-system](https://github.com/ROCm/hrx-system)
- [loom-port](https://github.com/loom-fun/loom-port)
- [Commit de loom-port usado para generar el paquete](https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7)
- [Sitio del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
- [Documentacion de Lemonade](https://lemonade-server.ai/docs/guide/install/)
