# johnlockejrr/Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue publicado por el usuario johnlockejrr (bajo la organizacion loom-fun) que empaqueta el checkpoint GGUF sin modificar Qwen4-35B-A3B-Q4_K_M.gguf de ggml-org dentro del formato `.loom`, un runtime propietario de la familia Loom orientado a GPUs AMD. No se trata de un modelo entrenado desde cero ni de un fine-tune de pesos: los pesos son identicos al GGUF original de Qwen4-35B-A3B; lo que anade el paquete son programas `.loom`, kernels IR y una tarjeta `model.json` que permiten servir el modelo con `loom-serve` sobre hardware AMD concreto.

El interes practico esta en el soporte de hardware: el paquete incluye presets especificos para el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y para la AMD Radeon AI PRO R9700 (gfx1201, 32 GB), dos plataformas que no siempre reciben atencion en los stacks de inferencia dominantes. Ademas incorpora decodificacion especulativa via MTP (multi-token prediction) con profundidad 3 activada por defecto, toggle de modo thinking, soporte de tool calling estilo OpenAI y entrada de imagen mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.

La relevancia actual es doble: por un lado demuestra que el ecosistema Loom ya puede servir un modelo MoE de 35B con contexto de hasta 262.144 tokens en una APU consumer de gama alta; por otro, sirve como referencia de como empaquetar un GGUF existente con un runtime alternativo sin tocar los pesos. La licencia MIT y la disponibilidad publica en Hugging Face facilitan su evaluacion, aunque el estado de validacion (las puertas de correctness aparecen como "not yet re-measured") obliga a tratarlo como un artefacto en fase de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; pesos originales Qwen4-35B-A3B, empaquetados en runtime Loom |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | 262.144 tokens por peticion en Strix Halo (techo del kernel IR de Loom); 32.768 tokens en Radeon AI PRO R9700 (limite de memoria); contexto nativo del GGUF: 1.048.576 |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete); proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf) empaquetado como artefacto `.loom` con `model.json`; proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` |
| Tamano del repositorio | 0.0 GB reportado en Hugging Face (los pesos se referencian desde el repo base) |
| Descargas | 736 |
| Likes | 1 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-04 |
| Libreria | loom (runtime `hrx-loom[hf]==0.3.0`) |
| Pipeline | text-generation (con soporte image-text-to-text) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso manteniendo la capacidad de un modelo grande. Los pesos no han sido modificados por el autor del paquete: el checkpoint es el Q4_K_M publicado por ggml-org. Por tanto, no hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni sobre fases de RLHF o DPO; esos detalles corresponderian a la model card original de Qwen4-35B-A3B, que no se incluye en la informacion proporcionada.

La innovacion tecnica del paquete reside en el runtime. Loom compila el grafo del modelo a kernels IR especificos para la GPU objetivo (gfx1151 en Strix Halo, gfx1201 en R9700) y expone un servidor compatible con la API de OpenAI. Incluye decodificacion especulativa basada en MTP con profundidad 3, activada por defecto, y un sistema de presets de memoria (`--pool_backing=fixed`) que reserva el pool por adelantado en lugar de crecer de forma elastica. El paquete tambien incorpora un proyector multimodal BF16 separado para entrada de imagen.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante `/v1/chat/completions` con formato OpenAI.
- Tool calling estilo OpenAI (`tools`/`tool_calls`); las respuestas XML incompletas o con `name=` se suavizan para no devolver HTTP 500.
- Modo thinking con toggle por peticion (`enable_thinking=true`) y control de esfuerzo de razonamiento (`none`, `low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Decodificacion especulativa MTP con profundidad 3, activada por defecto, con la garantia declarada de que la salida coincide con la de la decodificacion especulativa desactivada (pendiente de re-medicion).
- Entrada de imagen via `image_url` en el formato OpenAI, usando el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`; prueba de humo con PNG rojo devolviendo "Red".
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens por peticion (preset `max_tokens`).
- Soporte de audio de entrada/salida y de muestreo: no determinado en la model card.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo AMD: con 262.144 tokens por peticion en Strix Halo, se puede cargar un repositorio mediano o un corpus documental extenso y mantener conversaciones con referencias cruzadas sin truncar.
- Agente de tool calling en local: el soporte de `tools`/`tool_calls` y el bucle multi-turno permiten construir agentes que consulten APIs internas o bases de datos; conviene desactivar thinking (`enable_thinking=false`) para reducir latencia y evitar XML malformado.
- Analisis de documentos con imagen: la entrada multimodal permite procesar capturas, diagramas o formularios escaneados junto con texto, util en tareas de extraccion de datos y verificacion documental.
- Prototipado de pipelines RAG sobre hardware AMD: el contexto nativo de 1.048.576 tokens del GGUF, aunque limitado por el kernel IR a 262.144, permite indexar y consultar grandes volumentes de texto en una sola maquina.
- Inferencia en el borde con Radeon AI PRO R9700: con 32 GB de VRAM y contexto de 32.768 tokens, el paquete sirve para desplegar un asistente tecnico en una estacion de trabajo sin depender de la nube.
- Evaluacion comparativa de runtimes: util para medir el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF y el mismo hardware, ya que la model card documenta explicitamente las puertas de correctness y las comparaciones previstas.
- Generacion de codigo asistida en local: el modelo base Qwen4-35B-A3B es adecuado para tareas de codigo; el paquete permite integrarlo en editores o pipelines CI/CD mediante la API OpenAI, aunque el limite de 4.096 tokens de salida restringe la generacion de parches grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp para Strix Halo y Radeon AI PRO R9700 "no se han vuelto a medir todavia", y que las puertas de correctness (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`) figuran como "not yet re-measured" en ambas GPUs. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada: los pesos Q4_K_M de un modelo de 35B ocupan del orden de 20-22 GB; a ello se suma el proyector BF16 y el pool de memoria reservado por el preset. En la R9700 (32 GB) el preset limita el contexto a 32.768 tokens por peticion, lo que sugiere que el pool consume el resto de la VRAM disponible.
- GPU soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU consumer: si, en las dos plataformas AMD anteriores; no hay soporte documentado para GPUs NVIDIA ni para GPUs AMD de gama media.
- Opciones de despliegue: `loom-serve` (runtime `hrx-loom[hf]==0.3.0`) o Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete, aunque el GGUF base si puede servirse con llama.cpp.
- Latencia y throughput: no disponibles; la model card no incluye mediciones para este paquete.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom (este paquete) | 35B totales, ~3B activos | 262.144 en Strix Halo; 32.768 en R9700 | MIT | Hugging Face, runtime Loom | Enfocado a GPUs AMD; validacion pendiente |
| ggml-org/Qwen4-35B-A3B-GGUF (base) | 35B totales, ~3B activos | 1.048.576 nativo | no disponible en la informacion | Hugging Face | Mismo checkpoint sin empaquetar; sirve con llama.cpp |
| Alternativas de ~35B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de informacion suficiente para comparar rendimiento con modelos de la misma categoria; la model card no publica cifras propias ni de terceros.

## Limitaciones y advertencias

- Los pesos son identicos al GGUF de ggml-org; cualquier sesgo, alucinacion o limitacion linguistica del modelo base Qwen4-35B-A3B se hereda sin cambios.
- La validacion de correctness esta pendiente: todas las puertas (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`) figuran como "not yet re-measured", por lo que no hay garantia publicada de equivalencia con llama.cpp en este paquete.
- `tool_choice=required` no se aplica por gramatica en Loom, segun la propia model card.
- El modo thinking esta desactivado por defecto; activarlo puede provocar XML malformado en tool calling, aunque el paquete ya no devuelve HTTP 500 en esos casos.
- El contexto efectivo depende del preset: 262.144 tokens en Strix Halo y solo 32.768 en R9700, muy por debajo del contexto nativo de 1.048.576 del GGUF.
- Limite de 4.096 tokens de salida por peticion en el preset.
- Concurrencia maxima de 4 peticiones; no apto para servir cargas concurrentes altas.
- Solo se documenta soporte para dos GPUs AMD concretas; no hay soporte declarado para NVIDIA ni para otras AMD.
- El estado de audio y de muestreo figura como "not determined".
- La licencia MIT del paquete cubre el empaquetado; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio reporta 0.0 GB y 736 descargas, lo que sugiere que los pesos no se alojan en este repo sino que se referencian desde el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
