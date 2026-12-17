# loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom

## Resumen

`loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) generado a partir del checkpoint GGUF `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF`, concretamente del fichero cuantizado `Nemotron-3.5-Bolt-E4B-Artemis-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce un GGUF ya existente a programas Loom ejecutables sobre ROCm/hrx-system.

El objetivo es ejecutar el modelo sobre GPU AMD integrada (Strix Halo, gfx1151) mediante el runtime Loom, una alternativa a llama.cpp orientada a aceleracion ROCm. El paquete se genero con `loom-port` (commit `c78994a957`) sin intervencion de un LLM en el proceso, y esta etiquetado como "draft runtime": la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

Es relevante porque documenta el estado temprano de una via de ejecucion alternativa para modelos Nemotron en hardware AMD, aunque con evidencia de validacion incompleta: el propio autor indica que las mediciones y las puertas de correccion aun no se han re-medido en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un port Loom del GGUF base; no se detalla la arquitectura del modelo subyacente) |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere ~4B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (checkpoint de origen); el paquete Loom usa pesos `weights.loom` generados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `weights.loom` / `program/*.loom` (paquete Loom) |

Otros datos del paquete: `max_tokens` del preset = 4.096; concurrencia = 1 peticion concurrente; API OpenAI-style `/v1/chat/completions`; esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, composicion del dataset ni si hubo RLHF/DPO). La model card del paquete no describe el modelo en si, sino el proceso de portabilidad: `loom-port` genera programas Loom (`program/*.loom`) y un fichero `weights.loom` a partir del GGUF `Nemotron-3.5-Bolt-E4B-Artemis-Q4_K_XL.gguf`, junto con `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y versiones.

La innovacion tecnica del artefacto es el propio runtime: Loom compila kernels especificos para ROCm/hrx-system (revision `4804a0259e`) y expone un servidor compatible con la API de chat completions de OpenAI. El paquete se construyo contra una revision concreta de `loom-port` que incluye backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, por lo que el autor indica que hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado) en la tabla de features.
- Razonamiento / thinking: estado "not determined"; reasoning effort no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no disponible.
- Capacidades de agente y razonamiento multi-paso: no determinadas; las puertas `agent` y `agent_think_off` figuran como no re-medidas.

## Casos de uso

- Ejecucion local en AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete esta pensado para servir el modelo via `loom-serve` sobre ROCm en GPU integrada, con `--pool_backing=fixed` y `completion_spin_ns=4294967295` para espera activa de finalizaciones GPU. Es el escenario principal del artefacto.
- Evaluacion de runtime alternativo a llama.cpp: util para comparar kernels Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas `golden`, `compare` y `kl` definidas en `loom-benchmark` (`gates.sh`).
- Prototipado de servidor compatible con OpenAI en local: la API `/v1/chat/completions` permite integrar el modelo con clientes que ya hablan el protocolo OpenAI (por ejemplo, un `curl` directo o un frontend de chat) sin adaptar el codigo.
- Pruebas de portabilidad de checkpoints GGUF a Loom: el paquete sirve como referencia de como `loom-port` transforma un GGUF cuantizado Q4_K_XL en programas `.loom` y `weights.loom` verificables por sha256 con `loom-fetch`.
- Documentos largos de hasta 40.960 tokens: el contexto por peticion permite tareas de resumen o consulta sobre documentos extensos, siempre que el runtime supere las puertas de correccion (actualmente no re-medidas).
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom` esta documentado, aunque el propio autor advierte que Lemonade todavia no puede servir estos programas con las versiones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es Q4_K_XL de un modelo con nomenclatura "E4B", pero no se publica el tamano exacto de pesos ni el consumo medido.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- GPU NVIDIA: no se mencionan; el paquete esta orientado a `amdgpu://` y al backend ROCm.
- Cabe en GPU consumer: si, en el caso de Strix Halo con memoria unificada, segun el proposito del paquete; no hay mediciones confirmadas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit de `loom-port` indicado), Lemonade (documentado pero no funcional con las versiones publicadas), `loom-fetch` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Estado de validacion |
|---|---|---|---|---|
| `loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom` | Paquete Loom sobre GGUF Q4_K_XL | 40.960 tokens | MIT | Puertas de correccion no re-medidas; runtime draft |
| `turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF` | GGUF | no disponible | MIT (segun el paquete derivado) | Modelo de origen del port |
| `NVIDIA/Nemotron-3.5-Bolt-E4B-BF16` | BF16 (referenciado en los comandos de la tarjeta) | no disponible | no disponible | No evaluado aqui |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime draft: el paquete se genero contra una revision concreta de `loom-port` (`c78994a957`) y ROCm/hrx-system (`4804a0259e`); hrx-loom 0.3.0 y Lemonade publicados no pueden servirlo, y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) estan sin re-medir en Strix Halo.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Sin vision ni audio: Loom no soporta entrada de imagen ni audio, aunque el modelo upstream si los tiene.
- Concurrencia de 1 peticion: no apto para cargas con paralelismo real sin escalado adicional.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`), inferior al contexto de 40.960 tokens.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint de origen y de los componentes de NVIDIA referenciados.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano del repo 0.0 GB, lo que sugiere que los pesos no estan alojados en este repositorio y se obtienen via `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/turintech-Nemotron-3.5-Bolt-E4B-Artemis-loom
- Modelo base (GGUF): https://huggingface.co/turintech/Nemotron-3.5-Bolt-E4B-Artemis-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
