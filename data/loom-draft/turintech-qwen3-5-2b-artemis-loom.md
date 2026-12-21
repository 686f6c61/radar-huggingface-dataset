# loom-draft/turintech-Qwen3.5-2B-Artemis-loom

## Resumen

`loom-draft/turintech-Qwen3.5-2B-Artemis-loom` es un paquete de ejecucion para la plataforma Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `turintech/Qwen3.5-2B-Artemis-GGUF` en su variante `Q4_K_M`, junto con un fichero `model.json` y programas `.loom` generados automaticamente con la herramienta `loom-port`. No es un modelo nuevo ni un fine-tune adicional: es una conversión de formato orientada a la ejecucion eficiente del modelo Qwen3.5-2B-Artemis sobre GPU AMD, en concreto en la arquitectura Strix Halo (APUs con memoria unificada).

El modelo subyacente es un Qwen3.5 de 2.000 millones de parametros en cuantizacion Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por peticion en el preset de Loom. La relevancia de este paquete radica en que ofrece una via de despliegue alternativa a llama.cpp sobre ROCm para hardware AMD Strix Halo, con mejoras medidas de hasta un 29 % en velocidad de prefill y una velocidad de decodificacion practicamente equivalente (entre un 1 % y un 3 % por debajo) segun los datos del autor.

Es importante senalar que se trata de un runtime en estado de borrador (draft): los programas generados dependen de una revision concreta de `loom-port` y no son servibles con la version publicada `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`. El repo tiene un tamano de 0,0 GB declarado, 42 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el GGUF base puede soportar mas, no confirmado |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Modelo base | turintech/Qwen3.5-2B-Artemis-GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base: la model card se limita a describir el proceso de empaquetado. El modelo subyacente pertenece a la familia Qwen3.5 de 2B parametros, pero no se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, cabezas MTP, etc.).

Lo que si se documenta es la capa de ejecucion: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), sin intervencion de un LLM en el bucle de generacion. El preset de Loom activa espera activa para completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos de hasta ~32k tokens segun los benchmarks de prefill reportados.
- Tool calling / function calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think.
- Sampling: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplica.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa: no aplica (sin drafter ni cabeza MTP).

## Casos de uso

- Asistente conversacional local en APUs AMD Strix Halo: el paquete permite servir un modelo de 2B en Q4_K_M con hasta 40.960 tokens de contexto y 125,5 tok/s de decodificacion en prompt corto, lo que lo hace viable para chatbots interactivos en equipos con memoria unificada.
- Procesamiento de documentos largos en local: con 5.246 tok/s de prefill para un documento de 1k tokens y 3.645 tok/s para 32k, el modelo puede resumir o responder preguntas sobre contratos, informes o articulos extensos sin salir del equipo.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir llamadas a la nube por un servidor local en pruebas de integracion, siempre que se acepte la limitacion de una sola peticion concurrente.
- Evaluacion de rendimiento de kernels ROCm: el paquete incluye mediciones frente a llama.cpp ROCm y sirve como banco de pruebas para validar el stack hrx-loom en hardware AMD antes de adoptarlo en produccion.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: al ser un modelo de 2B en Q4_K_M, cabe en memoria unificada de APUs y puede ofrecer autocompletado o explicacion de fragmentos de codigo en IDE locales.
- Investigacion sobre portabilidad GGUF a formatos alternativos: el flujo `loom-port` documentado permite estudiar como se traduce un checkpoint GGUF a programas `.loom` y comparar fidelidad numerica frente a llama.cpp mediante las puertas `kernel_tests`, `golden`, `compare` y `kl` (todas sin evidencia registrada en la model card).
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT, el paquete se puede integrar en productos comerciales sin restricciones de copyleft, siempre que se asuma el estado de borrador del runtime.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 125,5 | -3 % |
| Decode tok/s, contexto 2k | 122,7 | -1 % |
| Decode tok/s, contexto 32k | 100,9 | -1 % |
| Prefill tok/s, documento 1k | 5.246,1 | +19 % |
| Prefill tok/s, documento 2k | 5.362,9 | +29 % |
| Prefill tok/s, documento 8k | 5.145,4 | +23 % |
| Prefill tok/s, documento 16k | 4.382,8 | +12 % |
| Prefill tok/s, documento 32k | 3.645,7 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: medianas de 6 sesiones (3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto), sin barrido de ajuste en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en runner X2-LA03-S02-D03, Linux, con `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El techo roofline no se calculo. Los margenes dentro de ±3 % se consideran empate segun la propia model card.

## Requisitos de hardware

- VRAM estimada: el modelo es de 2B en Q4_K_M, por lo que la huella de pesos ronda los 1,2-1,5 GB; el pool de memoria de Loom se reserva de forma fija (`--pool_backing=fixed`) y debe cubrir pesos, cache KV para hasta 40.960 tokens y buffers de ejecucion. No se publica una cifra exacta de VRAM.
- GPU objetivo: AMD Strix Halo (APUs con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: no hay datos de compatibilidad con RTX 4090, A100 ni H100; el paquete esta orientado a ROCm/AMD y no documenta soporte NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y compilacion manual de `loom-serve` con Bazel desde el commit `85a695125d` de `loom-port` para el runtime de borrador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 125,5 tok/s de decode en prompt corto, 100,9 tok/s a 32k de contexto, y prefill entre 3.645 y 5.362 tok/s segun longitud del documento, todo en Strix Halo a 85 W con espera activa.
- Concurrencia: 1 peticion simultanea en el preset actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| turintech-Qwen3.5-2B-Artemis-loom (este) | 2B | 40.960 (preset Loom) | MIT | `.loom` + `model.json` | Runtime de borrador, solo AMD Strix Halo validado |
| turintech/Qwen3.5-2B-Artemis-GGUF | 2B | no disponible | MIT (heredada) | GGUF Q4_K_M | Checkpoint base sin empaquetar; sirve con llama.cpp |
| Qwen3.5-2B (familia upstream) | 2B | no disponible | no disponible en la informacion | safetensors / GGUF | Modelo original; soporta imagen segun la model card |
| llama.cpp ROCm (motor, no modelo) | n/a | configurable | MIT | binario | Referencia de rendimiento usada en los benchmarks |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de 2B en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` requieren `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavia.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de fidelidad numerica frente a llama.cpp.
- Capacidades sin determinar: tool calling, modo thinking y sampling aparecen como "not determined".
- Sin soporte de imagen en Loom aunque el modelo upstream si la soporta.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida en el preset.
- Contexto efectivo de 40.960 tokens por peticion; el rendimiento cae con la longitud (de 125,5 a 100,9 tok/s entre prompt corto y 32k).
- Sesgos y riesgo de alucinacion: no se documentan sesgos conocidos ni evaluaciones de alucinacion en la informacion disponible; al ser un modelo de 2B, el riesgo de alucinacion es estructuralmente relevante en tareas de conocimiento factual.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Licencia MIT: permisiva para uso comercial, pero el empaquetado y el runtime de borrador pueden cambiar sin aviso.
- Sin datos de VRAM exacta ni de compatibilidad con GPU NVIDIA; el despliegue esta validado unicamente en AMD Strix Halo a 85 W.
- El repo declara 0,0 GB de tamano, lo que sugiere que los pesos no estan alojados directamente en este repositorio (se descargan via `loom-fetch`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/turintech-Qwen3.5-2B-Artemis-loom
- Modelo base GGUF: https://huggingface.co/turintech/Qwen3.5-2B-Artemis-GGUF
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50652855632
- Fichero info.json con datos brutos: https://huggingface.co/loom-draft/turintech-Qwen3.5-2B-Artemis-loom/blob/main/info.json
