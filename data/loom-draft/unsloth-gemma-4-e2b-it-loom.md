# loom-draft/unsloth-gemma-4-E2B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E2B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con `loom-next` a partir del checkpoint GGUF sin modificar `unsloth/gemma-4-E2B-it-GGUF`, en su cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tuning: los pesos son los del Gemma 4 E2B instruct original, empaquetados para servirse con el runtime `loom-serve` del ecosistema AMD Loom (repositorio `ROCm/hrx-system`). El paquete esta pensado para tres clases de hardware AMD: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la Radeon AI PRO R9700 (gfx1201, 32 GB) y las Radeon gfx1201 de 16 GB como la RX 9070 XT y la RX 9070.

La relevancia del artefacto es de infraestructura, no de modelado: ofrece un preset listo para servir, con decodificacion especulativa configurada mediante un modelo asistente (drafter) y mediciones comparativas frente a llama.cpp ROCm en el mismo GGUF y los mismos prompts. En Strix Halo reporta entre un 20 % y un 50 % mas de throughput en prefill y hasta un 59 % mas de decode agregado con 4 streams, segun la metodologia que describe la propia model card.

El modelo subyacente es un Gemma 4 de la variante E2B (tamano efectivo de 2B parametros), multimodal de entrada imagen-texto, con modo thinking opcional desactivable por plantilla de chat. El repositorio no incluye pesos (tamano de 0,0 GB): solo contiene el paquete de despliegue. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; el paquete Loom no describe la arquitectura interna) |
| Parametros totales | no disponible (variante E2B, tamano efectivo de 2B segun nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones cubren prompts y documentos de hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el drafter asistente se distribuye en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni su proceso de entrenamiento; esa informacion corresponde a la model card de Gemma 4 E2B, no a este paquete. Lo que si describe es la capa de despliegue: un preset de `loom-serve` generado automaticamente por `loom-next` (sin LLM en el bucle) que incluye configuracion de memoria (`--pool_backing=fixed`), precarga de parametros (`--parameter_mode=preload`), espera activa de completaciones en GPU (`completion_spin_ns=4294967295`) y presupuestos de memoria especificos para la variante de 16 GB (`--memory_bytes=15000000000`, slabs de 4 MiB para estado y 64 MiB para pesos).

La innovacion tecnica destacable del paquete es la decodificacion especulativa con un modelo asistente separado (`AtomicChat/gemma-4-E2B-it-assistant-GGUF`, Q8_0) y profundidad de borrador 2 en Loom. Las mediciones de la model card comparan Loom contra llama.cpp ROCm `llamacpp-rocm/b1374` con el mismo GGUF, el mismo runner y los mismos prompts, mediana de 3 sesiones, sin barrido de tuning en ninguno de los dos motores. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con `/v1/chat/completions`.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), heredada del modelo base.
- Modo thinking opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}` en la peticion.
- Decodificacion especulativa con modelo asistente para reducir latencia en generacion token a token.
- Servicio concurrente: la configuracion medida soporta 4 streams en paralelo con throughput agregado.
- Procesamiento de documentos largos en prefill, con mediciones hasta 32k tokens.
- No se documentan en este repositorio capacidades de tool calling, function calling, agentes o audio; deben consultarse en la model card del modelo base.

## Casos de uso

- Servicio de chat en GPU de consumo AMD: el preset de 16 GB (`chat-16gb`) permite servir el modelo en una RX 9070 XT o RX 9070 con un presupuesto de memoria fijado en 15 GB, util para prototipos y demos locales sin depender de la nube.
- Asistente conversacional de baja latencia en Strix Halo: con 148,3 tok/s de decode en prompt corto y 149,2 tok/s a 2k de contexto, es adecuado para interfaces de chat interactivas en un mini-PC con GPU integrada.
- Analisis de documentos largos: el prefill de 6.721 tok/s a 32k tokens permite ingerir informes, contratos o transcripciones extensas y responder preguntas sobre ellos en una sola pasada.
- Atencion al cliente automatizada multi-turno: el soporte de 4 streams concurrentes con 394,6 tok/s agregados permite atender varias conversaciones simultaneas en un solo nodo.
- Procesamiento de imagenes con descripcion textual: al ser un modelo image-text-to-text, sirve para clasificar, describir o extraer informacion de capturas y fotografias en flujos internos.
- Evaluacion comparativa de motores de inferencia: el paquete incluye la metodologia y las cifras frente a llama.cpp, lo que lo convierte en una referencia reproducible para medir el rendimiento de Loom en hardware AMD concreto.
- Despliegue en estaciones de trabajo con Radeon AI PRO R9700: los 32 GB de VRAM permiten servir el preset completo con margen para contexto largo y decodificacion especulativa.

## Benchmarks y rendimiento

Rendimiento de inferencia en Strix Halo (gfx1151), Loom frente a llama.cpp ROCm b1374, mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 109,7 | 148,3 | +35 % |
| Decode tok/s, contexto 2k | 117,0 | 149,2 | +28 % |
| Decode tok/s, contexto 32k | 76,3 | 105,8 | +39 % |
| Prefill tok/s, documento 1k | 6.902,8 | 8.457,8 | +23 % |
| Prefill tok/s, documento 2k | 7.433,5 | 8.904,1 | +20 % |
| Prefill tok/s, documento 8k | 7.122,6 | 9.602,6 | +35 % |
| Prefill tok/s, documento 16k | 6.024,9 | 8.424,4 | +40 % |
| Prefill tok/s, documento 32k | 4.494,6 | 6.721,2 | +50 % |
| 4 streams, decode agregado tok/s | 247,4 | 394,6 | +59 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las filas de 1 stream se midieron con decodificacion especulativa activa en ambos motores (profundidad 2 en Loom, valor por defecto de `--spec-draft-n-max` en llama.cpp); las de 4 streams, con drafting desactivado.

## Requisitos de hardware

- VRAM estimada: el preset de 16 GB fija `--memory_bytes=15000000000` (unos 14 GiB) para la variante `chat-16gb`; los presets para Strix Halo y R9700 no declaran cifra explicita en la informacion disponible.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB), AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU de consumo: si, en la clase RX 9070 / RX 9070 XT con el preset de 16 GB. No hay datos para GPUs NVIDIA ni para modelos inferiores.
- Despliegue: exclusivamente mediante `hrx-loom[hf]==0.2.0` (`loom-fetch` para descargar el paquete y `loom-serve` para servirlo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Throughput medido: 148,3 tok/s de decode en prompt corto y 8.457,8 tok/s de prefill en Strix Halo; 394,6 tok/s de decode agregado con 4 streams.
- Latencia: no se publican cifras de time-to-first-token ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-gemma-4-E2B-it-loom | no disponible (base E2B) | no disponible | 148,3 tok/s decode en Strix Halo | MIT | Hugging Face, runtime Loom |
| unsloth/gemma-4-E2B-it-GGUF | no disponible (base E2B) | no disponible | Referencia de pesos; sin cifras en esta ficha | no disponible | Hugging Face |
| llama.cpp ROCm (motor, mismo GGUF) | no aplica | no aplica | 109,7 tok/s decode en Strix Halo | no disponible | Repositorio llama.cpp |

La comparativa relevante en la informacion disponible es de motor de inferencia, no de modelo: Loom frente a llama.cpp sobre el mismo checkpoint. No se aportan datos de otros modelos de tamano o tarea comparable.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamano de 0,0 GB): es un paquete de despliegue que referencia el GGUF de `unsloth/gemma-4-E2B-it-GGUF`.
- Las cifras de rendimiento solo estan validadas en Strix Halo (gfx1151); para R9700 y gfx1201 de 16 GB no se publican mediciones.
- Dependencia fuerte del runtime `hrx-loom` version 0.2.0 y del ecosistema ROCm; no es portable a otros motores sin conversion.
- El rendimiento medido usa espera activa en GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo; en entornos con CPU limitada puede degradarse.
- La decodificacion especulativa requiere cargar un segundo modelo (drafter Q8_0), lo que incrementa el consumo de memoria.
- No se documentan sesgos, tasas de alucinacion ni limitaciones linguisticas del modelo base en este repositorio; deben consultarse en la model card de Gemma 4 E2B.
- Licencia MIT declarada en el paquete, pero el uso comercial del modelo base puede estar sujeto a los terminos de Gemma; conviene verificar la licencia del checkpoint original antes de producción.
- Cero descargas y cero likes en el momento de la consulta: el artefacto no tiene validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E2B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Modelo asistente para decodificacion especulativa: https://huggingface.co/AtomicChat/gemma-4-E2B-it-assistant-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
