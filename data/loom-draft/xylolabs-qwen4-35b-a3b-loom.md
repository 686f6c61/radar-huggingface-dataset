# loom-draft/Xylolabs-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/Xylolabs-Qwen4-35B-A3B-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Xylolabs/Qwen4-35B-A3B-GGUF`, en su variante `Qwen4-35B-A3B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el proceso. No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado y compilacion de kernels para ejecutar el modelo base sobre el runtime Loom de ROCm (`hrx-system`), orientado a GPUs AMD, en concreto Strix Halo (gfx1151).

El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura MoE y aproximadamente 3B de parametros activos (segun la nomenclatura `35B-A3B`), cuantizado en Q4_K_M. La relevancia de este paquete es de infraestructura mas que de modelado: demuestra la ruta de despliegue de un MoE grande cuantizado sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI.

El repositorio tiene 0 descargas y 0 likes, tamano de 0.0 GB y fue creado el 17 de diciembre de 2026. La model card lo marca explicitamente como "draft runtime": los programas requieren una revision concreta de `hrx-loom` que no esta en la version publicada 0.3.0 ni en Lemonade, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun nomenclatura `35B-A3B` del modelo base; detalles internos no disponibles |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | ~3B (segun identificador `A3B`) |
| Longitud de contexto | 40.960 tokens por peticion (limite del runtime Loom en este paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` del repositorio `Xylolabs/Qwen4-35B-A3B-GGUF` (revision `4b9f97b`) y genera, mediante `loom-port`, un conjunto de programas `.loom` y un fichero `weights.loom` que compilan los kernels de inferencia para el runtime Loom de ROCm (`hrx-system`, revision `4804a0259e` con backports de `loom-port`). El modelo base es un MoE de 35B parametros totales con unos 3B activos por token, cuantizado en Q4_K_M.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco se documentan innovaciones de arquitectura propias del modelo; la innovacion relevante de este repositorio es de runtime: generacion automatica de kernels (sin LLM en el bucle), pool de memoria fijo (`--pool_backing=fixed`), espera activa de completions en GPU (`completion_spin_ns=4294967295`) y una bateria de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp. En este paquete, todos los gates aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; el paquete incluye un gate `agent_think_off` para probar el bucle de tool calling con thinking desactivado, pero sin resultados registrados.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene; existe un gate `vision` sin medir.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado; hay gate `sampling` sin resultados.
- Multilingue: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35B en hardware AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta compilado especificamente para gfx1151 y permite servir el modelo cuantizado en Q4_K_M sin depender de CUDA, usando `loom-serve` o Lemonade como cliente.
- Servicio de chat compatible con OpenAI en una estacion de trabajo unica: expone `/v1/chat/completions` en `127.0.0.1:8080`, adecuado para prototipos y herramientas internas que ya hablan el protocolo de OpenAI y solo necesitan cambiar la URL base.
- Evaluacion de la ruta de runtime Loom frente a llama.cpp: el paquete incluye gates de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`) disenados para comparar token a token y distribuciones de siguiente palabra contra la referencia de llama.cpp sobre el mismo GGUF; util para equipos que quieran validar kernels alternativos antes de adoptarlos.
- Procesamiento de documentos largos de hasta 40k tokens: el limite de contexto por peticion permite resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo de varias decenas de miles de tokens en una sola llamada, con salida acotada a 4.096 tokens.
- Generacion de codigo asistida en local: con un MoE de 3B activos, la inferencia es mas barata por token que en un modelo denso de 35B; encaja en flujos de autocompletado o explicacion de codigo en entornos con GPU AMD integrada, siempre que se valide antes la calidad (los gates de tool calling y sampling no estan medidos).
- Banco de pruebas para desarrollo de kernels ROCm: al ser un paquete "draft" con instrucciones de compilacion de `loom-serve`, sirve como caso de prueba reproducible para ingenieros que trabajen en `hrx-system` o `loom-port`, con `REPORT.md` documentando el setup y los comandos de medida.
- Integracion con Lemonade: `lemonade pull loom-draft/Xylolabs-Qwen4-35B-A3B-loom` permite descargar el paquete desde un gestor de modelos local, aunque la model card advierte que la version publicada de Lemonade aun no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un GGUF Q4_K_M de 35B parametros totales suele ocupar del orden de 18-22 GB en pesos, mas la cache KV para 40.960 tokens, que depende de la configuracion de atencion del modelo base (no disponible).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card y el tag `strix-halo`.
- GPU recomendadas: no hay lista publicada; el paquete esta orientado a AMD ROCm, no a NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; Strix Halo es un APU de gama alta con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade. llama.cpp, vLLM, Ollama y TGI no aparecen como opciones para este paquete concreto.
- Latencia y throughput: no disponibles; las medidas frente a llama.cpp en Strix Halo no se han vuelto a realizar.
- Configuracion recomendada por el autor: `completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|
| `loom-draft/Xylolabs-Qwen4-35B-A3B-loom` | 35B totales, ~3B activos (MoE) | 40.960 tokens por peticion | MIT | Loom (`.loom`, `weights.loom`), runtime `hrx-loom` | No disponible (gates sin medir) |
| `Xylolabs/Qwen4-35B-A3B-GGUF` | 35B totales, ~3B activos (MoE) | no disponible | no disponible | GGUF (Q4_K_M entre otras) | No disponible |
| Modelos Qwen de la misma familia (p. ej. variantes Qwen3 MoE) | no disponible | no disponible | no disponible | GGUF, safetensors | no disponible |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas. La unica comparacion documentada es la del propio autor frente a llama.cpp sobre el mismo GGUF, y sus resultados estan pendientes de re-medicion.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` commit `c78994a957` contra `hrx-system` `4804a0259e`; las versiones publicadas `hrx-loom 0.3.0` y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay garantia publicada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se ha verificado que el bucle de tool calling funcione, ni el comportamiento de `temperature`, `top_k`, `seed`, `min_p` o penalizaciones.
- Sin soporte de vision en Loom: el modelo upstream acepta imagenes, pero este runtime no; cualquier caso de uso multimodal queda fuera.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`), insuficiente para tareas de generacion muy larga.
- Repositorio sin traccion: 0 descargas y 0 likes, tamano 0.0 GB reportado y creado en diciembre de 2026; no hay historial de uso ni soporte comunitario.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue sin evaluacion propia.
- Licencia MIT declarada en la model card; conviene verificar la licencia del modelo base `Xylolabs/Qwen4-35B-A3B-GGUF`, que no aparece en la informacion disponible, antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un MoE cuantizado en Q4_K_M, la cuantizacion puede degradar ligeramente la calidad respecto al modelo en precision completa.
- Hardware muy especifico: orientado a AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPU AMD ni en NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Xylolabs-Qwen4-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (cliente de modelos locales): https://lemonade-server.ai/docs/guide/install/
