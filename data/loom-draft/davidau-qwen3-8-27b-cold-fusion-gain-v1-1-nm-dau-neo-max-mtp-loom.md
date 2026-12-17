# loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom

## Resumen

Paquete Loom (programas `.loom` y ficha `model.json`) para el checkpoint GGUF `Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP` en cuantizacion Q4_K_M, generado por el autor `loom-draft` con la herramienta `loom-port` (sin LLM en el bucle) a partir del GGUF original de `DavidAU`. El modelo base es un fine-tune de la familia Qwen de 27.000 millones de parametros, orientado a generacion de texto y razonamiento, con soporte de vision en el modelo original (no en Loom).

El paquete no distribuye pesos nuevos: es un port de ejecucion para el runtime AMD Loom sobre ROCm/hrx-system, pensado para GPUs AMD (en concreto Strix Halo / gfx1151, Ryzen AI Max+ 395). Su relevancia es de nicho: permite servir el GGUF en hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), aunque el propio autor advierte de que es un runtime en borrador y que las mediciones de rendimiento y las puertas de correccion aun no se han re-medido para este paquete.

El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta; la licencia declarada es MIT. No hay pipeline, idiomas ni datos de entrenamiento documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen; el paquete Loom no la documenta) |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint, 27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom sobre ROCm/hrx-system (borrador, commit `c78994a957`) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base: la ficha solo describe el proceso de port. El checkpoint de origen es un fine-tune de Qwen de 27B publicado por `DavidAU` en formato GGUF Q4_K_M, con sufijos del autor que sugieren ajustes propios (Cold-Fusion, GAIN, NEO, MAX, MTP), pero no se proporcionan detalles sobre dataset, numero de tokens, composicion ni si hubo RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica del paquete es el propio port: `loom-port` genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM, y el runtime `loom-serve` los ejecuta en GPU AMD mediante ROCm/hrx-system. El paquete usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). La decodificacion especulativa se marca como no aplicable en este paquete.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado no determinado en la ficha del paquete.
- Razonamiento / modo thinking: estado no determinado (la model card no confirma soporte de etiquetas think).
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutar el GGUF Q4_K_M en un Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, aprovechando la memoria unificada del APU para cargar un modelo de 27B cuantizado.
- Prototipado de API compatible con OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (por ejemplo, scripts con `curl` o SDKs OpenAI) sin adaptar el codigo, util para pruebas de integracion en local.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`) para comparar token a token frente a llama.cpp sobre el mismo GGUF.
- Documentos largos de hasta 40k tokens: el preset admite 40.960 tokens por peticion, adecuado para resumen o preguntas sobre documentos extensos en una unica pasada.
- Asistencia conversacional de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en escenarios de chat personal o estaciones de trabajo individuales.
- Banco de pruebas de portabilidad de GGUF: util para desarrolladores que quieran validar la generacion de programas `.loom` con `loom-port` sobre checkpoints fine-tuneados de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada para este paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 27B ocupa del orden de 15-17 GB de pesos, pero la ficha no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan requisitos para GPUs NVIDIA.
- GPU consumer: el paquete esta orientado a APUs AMD con memoria unificada; no se indica compatibilidad con RTX 4090 u otras GPU consumer.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Nota de runtime: la version publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Cold-Fusion GAIN V1.1, Loom) | 27B | 40.960 tokens | `.loom` / GGUF Q4_K_M | MIT | Runtime AMD en borrador, sin benchmarks re-medidos |
| GGUF original de DavidAU (mismo checkpoint) | 27B | no disponible | GGUF Q4_K_M | MIT (segun este paquete) | Ejecutable con llama.cpp; referencia de correccion del port |
| Modelos Qwen de 27B de la familia oficial | 27B | no disponible | safetensors / GGUF | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de rendimiento comparativo disponibles para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con un commit concreto de `loom-port` y no son servibles con hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "no re-medidas"; no hay garantia publicada de equivalencia con llama.cpp.
- Sin benchmarks de rendimiento: no se han publicado cifras de latencia ni throughput para este paquete en Strix Halo.
- Capacidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y parametros de muestreo figuran como "not determined".
- Sin vision en Loom: el modelo original admite imagen, pero el runtime Loom no la soporta.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion multiusuario.
- Idiomas no declarados: no se puede asumir soporte multilingue sin verificacion.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos del fine-tune ni sobre tasas de alucinacion.
- Licencia MIT declarada en el paquete, pero no se documentan las condiciones del checkpoint base de DavidAU ni de la familia Qwen original; conviene verificar antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline ni idiomas declarados; el proyecto no muestra senales de mantenimiento o soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom
- Modelo base (GGUF): https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
