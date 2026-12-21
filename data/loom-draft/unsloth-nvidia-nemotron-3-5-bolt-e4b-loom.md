# loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom

## Resumen

`loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF`, concretamente la variante `NVIDIA-Nemotron-3.5-Bolt-E4B-UD-Q4_K_XL.gguf`. El modelo subyacente es NVIDIA Nemotron 3.5 Bolt E4B, un modelo de la familia Nemotron 3.5 orientado a inferencia eficiente con decodificación especulativa (el sufijo "E4B" apunta a un modelo con cabezas de draft/MTP), distribuido en GGUF por Unsloth.

El repositorio no contiene pesos nuevos: su valor es empaquetar el GGUF original para el runtime Loom sobre ROCm, apuntando específicamente a aceleradores AMD Strix Halo (APUs con memoria unificada). El autor publica mediciones comparativas frente a llama.cpp ROCm en ese hardware, mostrando mejoras de decodificación del 5-9 % a cambio de un prefill entre un 39 y un 48 % más lento.

Es relevante ahora porque Loom es un runtime emergente para GPUs AMD y este paquete permite ejecutar Nemotron 3.5 Bolt E4B en Strix Halo con una API compatible con OpenAI, aunque con estado de "draft runtime" y sin evidencia de validación de correctitud publicada. El tamaño del repositorio es de 0,0 GB, lo que indica que los artefactos pesados se descargan aparte mediante `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nemotron 3.5 Bolt E4B; arquitectura exacta no documentada en la informacion proporcionada) |
| Parametros totales | no disponible (denominacion E4B sugiere ~4B efectivos, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO para el modelo base Nemotron 3.5 Bolt E4B; la model card del paquete Loom no documenta nada de esto. Lo unico deducible es que el checkpoint GGUF no incluye cabeza MTP ("no MTP head in the GGUF") y que no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

La innovacion tecnica del repositorio no esta en el modelo sino en el empaquetado: `loom-port` (commit `85a695125d`) genera programas `.loom` y kernels compilados contra ROCm/hrx-system (`cffb8e5e85`) sin bucle de LLM en el proceso de generacion. El paquete expone una API estilo OpenAI (`/v1/chat/completions`) y un preset con `max_tokens` de 4096, concurrencia de 1 peticion y pool de memoria de respaldo fijo (`--pool_backing=fixed`) para evitar crecimiento elastico.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Salida maxima de 4.096 tokens por defecto.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone una API OpenAI, por lo que puede conectarse a clientes existentes (Lemonade, scripts con `curl`) sin adaptar el codigo, aprovechando la memoria unificada de la APU para cargar el GGUF Q4_K_XL.
- Procesamiento de documentos de hasta 32k tokens en local: las mediciones muestran prefill de 1.089 tokens/s con prompts de 32k, suficiente para resumir o extraer informacion de documentos largos en un flujo por lotes en una sola maquina.
- Prototipado de agentes con contexto largo en entornos sin GPU NVIDIA: con 40.960 tokens de ventana y API compatible con OpenAI, se pueden probar pipelines de agente en hardware AMD antes de portarlos a produccion.
- Evaluacion de runtimes alternativos a llama.cpp: el repositorio incluye metodologia y resultados crudos (`info.json`, run de DevLab Dispatch) que permiten reproducir la comparativa de decodificacion y prefill en el mismo GGUF.
- Inferencia de baja concurrencia en entornos de desarrollo: con 1 peticion concurrente y 54,5 tokens/s de decodificacion en contexto corto, es adecuado para uso interactivo individual (chat, generacion de codigo asistida) mas que para servidores multiusuario.
- Banco de pruebas para portar modelos NVIDIA a ROCm: al ser un paquete generado automaticamente con `loom-port`, sirve como referencia para validar la cadena de herramientas Loom sobre otros checkpoints GGUF de la familia Nemotron.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (AMD DevLab Dispatch Strix Halo, limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts; margen frente al mejor llama.cpp entre ROCm y Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 54,5 | +5 % |
| Decode tok/s, contexto 2k | 52,8 | +8 % |
| Decode tok/s, contexto 32k | 43,0 | +9 % |
| Prefill tok/s, documento 1k | 1585,0 | -39 % |
| Prefill tok/s, documento 2k | 1652,0 | -40 % |
| Prefill tok/s, documento 8k | 1616,0 | -44 % |
| Prefill tok/s, documento 16k | 1371,2 | -46 % |
| Prefill tok/s, documento 32k | 1089,0 | -48 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card, es decir, sin evidencia registrada de validacion frente a la referencia de llama.cpp.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_XL de un modelo denominado E4B, por lo que el peso ronda unos pocos GB, pero no se publica la cifra exacta. En Strix Halo se usa memoria unificada.
- GPU objetivo: AMD Strix Halo (APUs con memoria unificada), medido en runners AMD DevLab Dispatch con limite de 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no se documenta soporte CUDA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port con Bazel), Lemonade (`lemonade pull loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom`) y descarga con `loom-fetch`.
- Latencia y throughput: 54,5 tok/s de decodificacion en prompt corto, 43,0 tok/s a 32k de contexto, prefill entre 1.089 y 1.652 tok/s segun longitud del documento.
- Nota de compatibilidad: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hace falta compilar `loom-serve` desde el commit de loom-port indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom | no disponible (E4B) | 40.960 tokens | 54,5 tok/s decode en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom (draft runtime) |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | no disponible (E4B) | no disponible | Referencia GGUF original; ejecutable con llama.cpp | no disponible en la informacion | GGUF en Hugging Face |
| loom-fun/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom | no disponible (E4B) | no disponible | Paquete Loom alternativo del checkpoint oficial nvidia (variante 4GB) | no disponible en la informacion | Paquete Loom |
| unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 30B totales / A3B activos (segun nombre) | no disponible | no disponible | no disponible en la informacion | GGUF listado en Lemonade |

## Limitaciones y advertencias

- Estado de runtime en borrador: los programas se generaron con un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion token a token frente a la referencia de llama.cpp.
- Prefill notablemente mas lento que llama.cpp (entre un 39 y un 48 % por debajo), lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea en el preset; no apto para servidores multiusuario sin cambios.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se aprovecha el potencial de aceleracion del modelo base.
- Vision y audio no soportados por el runtime Loom aunque el modelo upstream si los tenga.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion.
- Mediciones realizadas en un unico tipo de hardware (AMD Strix Halo, 85 W) y con runners que varian entre sesiones; la metodologia indica ruido de +-3 % en el mismo runner.
- Licencia MIT declarada en el paquete, pero la licencia y condiciones del modelo base Nemotron 3.5 Bolt E4B no se detallan en la informacion proporcionada; verificar antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- El repositorio ocupa 0,0 GB: los pesos se obtienen en tiempo de despliegue con `loom-fetch`, no estan incluidos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-NVIDIA-Nemotron-3.5-Bolt-E4B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Paquete Loom alternativo (checkpoint oficial nvidia): https://huggingface.co/loom-fun/nvidia-NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-loom
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server (instalacion y modelos): https://lemonade-server.ai/docs/guide/install/ y https://lemonade-server.ai/docs/models.html
- Run de medicion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50666097789
