# loom-draft/unsloth-Qwen3-14B-loom

## Resumen

`loom-draft/unsloth-Qwen3-14B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/Qwen3-14B-GGUF` (variante `Qwen3-14B-UD-Q4_K_XL.gguf`), sin modificar los pesos. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre el runtime AMD Loom (`hrx-system` de ROCm), orientado a aceleradores como el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Qwen3-14B en cuantizacion dinámica UD-Q4_K_XL de Unsloth: un transformer denso de 14.000 millones de parametros con modo de razonamiento (etiquetas think) y ventana de contexto nativa de 40.960 tokens por peticion en esta configuracion. El interes del paquete es que permite servir ese checkpoint en hardware AMD integrado mediante un runtime experimental alternativo a llama.cpp, con API compatible con OpenAI.

Es un artefacto en estado de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, etc.) aparecen como "not yet re-measured" en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B), empaquetado como programas Loom generados por loom-port |
| Parametros totales | 14.000 millones (heredados de Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom); contexto nativo de Qwen3-14B: 32.768 tokens, ampliable con RoPE scaling |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete); no se listan otras |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Pesos GGUF fuente empaquetados en `weights.loom` y programas `.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), via `amdgpu://` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer denso de la familia Qwen3 con 14.000 millones de parametros, entrenado con un pipeline que incluye preentrenamiento multilingue a gran escala y fases de post-entrenamiento con refuerzo y preferencias (la model card original de Qwen3 documenta entrenamiento en dos etapas: razonamiento y modo no-razonamiento fusionados en un mismo modelo). Qwen3-14B soporta alternar entre modo con razonamiento (etiquetas think) y modo directo, y su ventana nativa es de 32.768 tokens, extensible hasta 131.072 mediante YaRN.

Sobre ese checkpoint, `loom-port` (commit `c78994a957`) genera codigo de kernel y programas Loom sin bucle de LLM: traduce el grafo de inferencia del GGUF a programas `.loom` y produce `model.json`, `model.json.lock`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime usado es `hrx-system` de ROCm en el commit `4804a0259e`, con backports propios de loom-port. No hay fine-tuning adicional: los pesos son los de la cuantizacion UD-Q4_K_XL de Unsloth, sin modificar. No se documentan innovaciones de decodificacion especulativa ni atencion lineal; la tarjeta marca `speculative decoding` como no aplicable.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades de Qwen3-14B, incluido el modo de pensamiento con etiquetas think (la tarjeta Loom marca `reasoning / thinking` como "not determined").
- Codigo y matematicas: capacidades propias de Qwen3-14B (la tarjeta Loom no las verifica de forma independiente).
- Tool calling / function calling: la tarjeta Loom marca `tool calling` como "not determined"; no hay evidencia registrada de la puerta `agent`.
- Agentes y razonamiento multi-paso: no verificado en este paquete (puertas `agent` y `agent_think_off` sin medir).
- Multilingue: no disponible en la informacion proporcionada; depende de Qwen3-14B.
- Vision: no aplicable (el paquete no incluye proyector de imagen).
- Audio: no aplicable.
- API HTTP compatible con OpenAI para chat completions.
- Muestreo: la tarjeta marca `sampling` como "not determined".
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un mini-PC con AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone `/v1/chat/completions`, de modo que un cliente compatible con OpenAI puede usarlo sin GPU dedicada, con 40.960 tokens de contexto por peticion.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; util para quien desarrolla o audita el runtime.
- Prototipado de aplicaciones de chat con contexto largo: 40.960 tokens permiten pegar documentos de decenas de miles de tokens (por ejemplo, un informe tecnico o un expediente) y hacer preguntas sobre ellos en una sola peticion.
- Generacion de codigo asistida en estaciones de trabajo sin GPU NVIDIA: Qwen3-14B es competitivo en tareas de codigo; el paquete ofrece una via de despliegue en hardware AMD integrado, aunque el tool calling no esta verificado en esta configuracion.
- Razonamiento matematico y analisis paso a paso: el modo de pensamiento de Qwen3-14B (etiquetas think) permite cadenas de razonamiento largas; util para resolver problemas de varios pasos en local.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: al fijar la cuantizacion y el checkpoint (`a04a82c`), sirve para medir el impacto de Q4_K_XL en calidad frente a otras cuantizaciones del mismo modelo.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-14B-loom` esta documentado, aunque el autor advierte de que las versiones publicadas de Lemonade aun no pueden servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta Loom indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con cuantizacion UD-Q4_K_XL (aproximadamente 4,5 bits por peso) un modelo de 14.000 millones de parametros ocupa del orden de 8-9 GB de pesos; el runtime usa un pool de memoria fijo (`--pool_backing=fixed`) que se reserva por adelantado, por lo que el consumo real depende del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el paquete esta generado contra el backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Parametros de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-14B-loom` | 14.000 M (denso) | 40.960 tokens por peticion | Loom (`.loom` + `weights.loom`), runtime hrx-loom | MIT | Publicado en HF; runtime en estado de borrador |
| `unsloth/Qwen3-14B-GGUF` | 14.000 M (denso) | 32.768 nativos (ampliable) | GGUF (UD-Q4_K_XL y otras), llama.cpp / Ollama / LM Studio | MIT (heredada de Qwen3-14B) | Publicado y ampliamente usado |
| Qwen3-14B (oficial) | 14.000 M (denso) | 32.768 nativos, 131.072 con YaRN | safetensors, transformers / vLLM / SGLang | Apache 2.0 (segun la publicacion de Qwen3; verificar en la model card oficial) | Publicado |
| Qwen3-8B | 8.000 M (denso) | 32.768 nativos, 131.072 con YaRN | safetensors / GGUF | Apache 2.0 (verificar) | Publicado |

No hay datos de rendimiento del paquete Loom que permitan comparar calidad o velocidad frente a las alternativas; la unica diferencia verificable es el formato de despliegue y el runtime objetivo (AMD Strix Halo).

## Limitaciones y advertencias

- Estado de borrador: el autor advierte de que `hrx-loom` 0.3.0 y Lemonade publicados no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured" en Strix Halo; no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling y modo de razonamiento sin determinar en este paquete: la tarjeta marca ambas capacidades como "not determined".
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por defecto.
- Licencia MIT en la tarjeta del paquete, pero los pesos derivan de Qwen3-14B; conviene verificar la licencia del modelo base antes de uso comercial (la publicacion de Qwen3 emplea Apache 2.0, aunque no se cita en la informacion proporcionada).
- Idiomas soportados no documentados en el paquete; depende del modelo base.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este paquete; son los propios de Qwen3-14B.
- Cuantizacion unica (UD-Q4_K_XL): no se ofrecen variantes de mayor o menor precision en este repositorio.
- Tamano del repositorio reportado como 0.0 GB en la metadata de Hugging Face, lo que sugiere que los pesos pueden no estar completamente subidos o que la medicion no se ha actualizado; verificar antes de descargar.
- Ecosistema muy nicho: 63 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-14B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3-14B-GGUF
- Runtime AMD Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
