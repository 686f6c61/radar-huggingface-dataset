# loom-draft/0bserverx-RVN-Glimmer-loom

## Resumen

0bserverx-RVN-Glimmer-loom es un paquete de despliegue para la plataforma Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M de 0bserverx/RVN-Glimmer, un modelo de 30.000 millones de parametros. No es un modelo nuevo: es una conversion del checkpoint original a programas `.loom` y una tarjeta `model.json` generados automaticamente con la herramienta loom-port, sin intervencion de un LLM en el proceso. El autor del paquete es loom-draft y el modelo base pertenece a 0bserverx.

Su relevancia radica en que permite ejecutar el checkpoint GGUF sin modificar sobre hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante un servidor compatible con la API de OpenAI (`/v1/chat/completions`), ofreciendo una alternativa a llama.cpp en el ecosistema ROCm. El paquete esta marcado como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde un commit concreto de loom-port.

La informacion disponible sobre el modelo subyacente (arquitectura, entrenamiento, idiomas, benchmarks) es practicamente nula en esta ficha; los datos tecnicos proceden casi exclusivamente de la model card del paquete Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de 30B; arquitectura interna no especificada) |
| Parametros totales | 30B (segun el nombre del archivo `RVN-Glimmer-30B-Heretic-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base RVN-Glimmer no se detalla en la informacion proporcionada. Se sabe que el checkpoint pesa 30.000 millones de parametros, esta cuantizado en Q4_K_M y se distribuye como GGUF, lo que sugiere una arquitectura de transformer denso o MoE compatible con llama.cpp, pero no hay confirmacion en la documentacion disponible. El sufijo "Heretic" en el nombre del archivo no viene acompanado de explicacion.

El paquete Loom no anade entrenamiento: es una generacion automatica de kernels y programas `.loom` a partir del GGUF original, producida por loom-port (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`). No se documentan datos de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado ("not determined").
- Razonamiento / thinking: no aplicable.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no determinado.
- Entrada/salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta disenado especificamente para gfx1151 (Ryzen AI Max+ 395), permitiendo ejecutar un modelo de 30B cuantizado en Q4_K_M sobre una APU con memoria unificada, sin depender de llama.cpp.
- Servidor compatible con OpenAI en estaciones de trabajo AMD: al exponer `/v1/chat/completions`, puede integrarse como backend en aplicaciones existentes que ya consumen la API de OpenAI, cambiando solo la URL base.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en un unico turno.
- Evaluacion de la plataforma Loom: sirve como caso de prueba real para validar los kernels generados por loom-port y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, etc.) frente a la referencia de llama.cpp.
- Prototipado de asistentes conversacionales de un solo hilo: la concurrencia de 1 peticion y la salida maxima de 4.096 tokens lo hacen apto para demos y prototipos monousuario, no para cargas concurrentes.
- Investigacion sobre portabilidad de GGUF a ROCm: util para estudiar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp en el mismo checkpoint, aunque las mediciones de esta tarjeta aun no se han re-medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 30B en Q4_K_M ocupa aproximadamente 17-19 GB de pesos, pero la model card no confirma cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete esta orientado a Strix Halo; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/0bserverx-RVN-Glimmer-loom`), aunque ambas requieren la compilacion manual de `loom-serve` desde el commit `85a695125d` de loom-port porque las versiones publicadas no sirven estos programas.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aun no se han re-medido.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa fiable. La unica referencia mencionada es llama.cpp como implementacion de referencia para las puertas de correccion, pero sin cifras de rendimiento publicadas en esta ficha.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay garantia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, vision, audio y sampling: marcados como "not determined", lo que impide asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas multiusuario.
- Salida maxima de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas.
- Modelo base sin documentacion en esta ficha: se desconocen sesgos, idiomas soportados, datos de entrenamiento y riesgo de alucinacion del checkpoint RVN-Glimmer.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base 0bserverx/RVN-Glimmer, que no se detalla aqui.
- El sufijo "Heretic" del archivo GGUF no viene explicado; no se puede asumir que el checkpoint haya sido modificado o no respecto al modelo original.
- El repositorio tiene 0,0 GB y 0 descargas, lo que sugiere un paquete recien creado y sin validacion comunitaria.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/0bserverx-RVN-Glimmer-loom
- Modelo base: https://huggingface.co/0bserverx/RVN-Glimmer
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
