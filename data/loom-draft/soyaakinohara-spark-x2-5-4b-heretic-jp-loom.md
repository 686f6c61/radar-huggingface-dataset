# loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom

## Resumen

`loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system), no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf` (variante Q4_K_M) como programas `.loom` y un `model.json`, generados automaticamente con la herramienta `loom-port` a partir de un commit concreto (`c78994a957`). El modelo subyacente es un transformer de 4B de parametros, orientado aparentemente al idioma japones (sufijo `-jp`), aunque la model card no aporta detalles de arquitectura ni de entrenamiento.

Su relevancia es de nicho pero concreta: permite ejecutar un LLM cuantizado en GPUs AMD integradas tipo Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el stack Loom, con una API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida. Es un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit especifico de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de 4B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible (el sufijo `-jp` sugiere japones, sin confirmacion en la informacion) |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Spark-X2.5-4B-Heretic-jp`: no se indican tipo de transformer, atencion, numero de capas, dimensiones ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico verificable es que se trata de un checkpoint de 4B de parametros en formato GGUF, cuantizado en Q4_K_M, del que este repositorio solo redistribuye una conversion al formato de ejecucion de Loom.

El componente diferencial no es el modelo sino el pipeline de conversion: `loom-port` genera codigo de kernels y programas `.loom` a partir del GGUF y de `llm_config.json`, sin intervencion de un LLM en el bucle de generacion. El paquete fija las versiones exactas (commit de `loom-port`, revision `4804a0259e` de ROCm/hrx-system, revision `f01809e` del GGUF) y verifica los ficheros fuente mediante SHA-256 en `loom-fetch`. La card incluye un esquema de compuertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero ninguna tiene mediciones registradas en Strix Halo: todas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la card; no hay evidencia publicada.
- Razonamiento / modo thinking: estado "not determined"; el campo de "reasoning effort" figura como no aplicable.
- Sampling (temperature, top_k, seed): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el nombre sugiere orientacion al japones, sin datos que lo confirmen.

## Casos de uso

- Inferencia local en equipos con GPU AMD Strix Halo (gfx1151): el paquete esta disenado especificamente para el Ryzen AI Max+ 395, lo que permite ejecutar un modelo de 4B en cuantizacion Q4_K_M sin GPU dedicada NVIDIA, usando el stack ROCm/hrx-system.
- Asistentes conversacionales de contexto largo: con 40.960 tokens por peticion, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos (hasta 32k tokens, segun las pruebas de referencia que la card describe para las compuertas `golden` y `kl`), aunque con una sola peticion concurrente.
- Prototipado de integraciones OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de orquestacion) cambiando solo la URL base, sin adaptar el codigo.
- Evaluacion del runtime Loom frente a llama.cpp: el repositorio esta pensado como banco de pruebas de kernels generados, con compuertas de correccion definidas (comparacion token a token, KL de probabilidades, consistencia concurrente), lo que lo hace util para equipos que validan backends de inferencia en AMD.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion e integracion en productos internos, siempre que se respete la licencia del modelo base (no detallada en la informacion).
- Experimentacion con modelos japoneses cuantizados: si se confirma la orientacion al japones del checkpoint base, serviria para tareas de generacion de texto en japones en hardware AMD, aunque la falta de benchmarks impide garantizar calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y que todas las compuertas de correccion estan pendientes de re-medicion. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano (4B en Q4_K_M, aproximadamente 2,5-3 GB de pesos) cabe previsiblemente en la memoria unificada de una GPU integrada Strix Halo, aunque la card no publica cifras de consumo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend ROCm/hrx-system y no se documenta soporte en otras plataformas.
- Despliegue: `lemonade pull` (Lemonade) o `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`. Importante: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el GGUF original podria usarse con llama.cpp, pero no se aportan datos al respecto.
- Latencia y throughput: no disponibles; la card menciona que las mediciones de rendimiento se hicieron con `completion_spin_ns=4294967295` y `--pool_backing=fixed`, pero no publica valores.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (4B cuantizados para hardware AMD) ni cifras de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el propio paquete se compara en la card con llama.cpp, pero sin resultados registrados.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no lo sirven. No es apto para produccion sin ese paso de compilacion.
- Sin evidencia de correccion: todas las compuertas de correccion (kernel_tests, golden, compare, kl, consistency, agent, sampling, logits, decision) figuran como "not yet re-measured" en Strix Halo; no hay garantia publicada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y sampling sin determinar: la card marca estos campos como "not determined", por lo que no se debe asumir soporte de function calling ni de modo thinking.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos sin replicar instancias.
- Idiomas no documentados: no hay lista de idiomas soportados; el sufijo `-jp` sugiere japones, pero no se confirma ni se detalla el nivel de competencia en castellano u otros idiomas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Licencia: el paquete es MIT, pero la licencia y condiciones del checkpoint base `soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf` no se detallan en la informacion; conviene verificarla antes de uso comercial.
- Descargas y adopcion minimas (66 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/soyaakinohara-Spark-X2.5-4B-Heretic-jp-loom
- Modelo base (GGUF): https://huggingface.co/soyaakinohara/Spark-X2.5-4B-Heretic-jp-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web sobre "Loom" devolvieron resultados de la herramienta de grabacion de pantalla de Loom (loom.com) y de la marca de ropa Loom (loom.fr), no relacionados con este paquete; no se han incluido por no ser relevantes.
