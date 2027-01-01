# loom-draft/mradermacher-Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-loom

## Resumen

El paquete `loom-draft/mradermacher-Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-loom` es un empaquetado de inferencia generado por el proyecto Loom, publicado por el usuario `loom-draft`, para servir en GPUs AMD mediante el runtime ROCm/hrx-system. Aunque el repositorio simula un modelo, no contiene pesos propios: agrupa los programas `.loom` generados por la herramienta `loom-port` y una tarjeta `model.json` que referencian el checkpoint GGUF original de mradermacher, `Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2.i1-Q4_K_M.gguf`.

El modelo subyacente es un Mistral Nemo 12B Instruct (2407) ajustado significativamente por DavidAU bajo la variante "Deep-Thinking-Claude-Gemini-GPT5.2", orientada a razonamiento en etiquetas think y generación paso a paso. El paquete Loom lo cuantiza implícitamente a Q4_K_M y expone una API compatible con OpenAI (`/v1/chat/completions`) con un tamaño de contexto de 40 960 tokens por petición y un máximo de 4 096 tokens de salida.

Es relevante ahora para el ecosistema de inferencia en hardware AMD de gama integrada, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), donde Loom busca ofrecer una alternativa nativa ROCm a llama.cpp. Sin embargo, se trata de un runtime en estado de borrador: la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral Nemo); pesos en GGUF con runtime Loom |
| Parametros totales | 12 000 millones (≈12B, segun nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (el checkpoint GGUF referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `program/*.loom`, `weights.loom` generados a partir de GGUF Q4_K_M; `tokenizer.json`, `llm_config.json` |
| Modelo base | mradermacher/Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-GGUF |
| Tamaño del repo | 0.0 GB reportado (sin pesos embebidos en el inventario) |
| API | Estilo OpenAI `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Max. tokens de salida | 4 096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: reempaqueta el GGUF `Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2.i1-Q4_K_M.gguf` publicado por mradermacher, que a su vez deriva del finetune de DavidAU sobre Mistral Nemo 12B Instruct 2407. El ajuste "Deep-Thinking" introduce trazas de razonamiento que el modelo utiliza en etiquetas think antes de responder; el sufijo "Claude-Gemini-GPT5.2" indica que el autor declara entrenamiento sobre trazas de esos modelos, aunque el paquete no aporta detalles de dataset, número de tokens, RLHF o DPO.

Técnicamente, los programas `program/*.loom` y `weights.loom` se generaron con `loom-port` (commit `85a695125d5336f3c8181ad08d9732ee4263f94f`), construido contra ROCm/hrx-system `cffb8e5e85`. La conversión es estructural: no se modifica el GGUF, se generan kernels que ejecutan el mismo cómputo que la referencia en llama.cpp. Las puertas de corrección listadas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) están todas marcadas como "not yet re-measured" en Strix Halo, por lo que no hay evidencia publicada de fidelidad numérica frente a llama.cpp.

Según la tabla de características, `tool calling`, `reasoning / thinking`, `reasoning effort` y `speculative decoding` figuran como "not applicable". Tampoco se ha determinado la entrada de imagen, audio ni el comportamiento de muestreo, pese a que el nombre del modelo base alude a trazas de razonamiento.

## Capacidades

- Generación de chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por petición, útil para documentos largos en inferencia.
- Salida limitada a 4 096 tokens por respuesta según el preset.
- Capacidad de razonamiento en etiquetas think heredada del finetune base, aunque en este paquete figura como "not applicable" y el renderizado del tokenizador del modelo base puede exponerlas.
- Tool calling: no aplicable según la tabla de características del paquete.
- Agentes y razonamiento multi-paso: las puertas `agent` y `agent_think_off` existen pero no están medidas.
- Decodificación especulativa: no aplicable.
- Multilingüismo: no disponible (idiomas no declarados).
- Visión y audio: sin determinar.
- Sampler: sin determinar (`temperature`, `top_k`, `seed`, `min_p`, penalizaciones no verificados).
- Decisiones (choice, score, noul): puerta `decision` sin medir.

## Casos de uso

- Asistente local en un Ryzen AI Max+ 395: el paquete Loom permite servir el chat vía `loom-serve` en un equipo Strix Halo sin GPU discreta, con 40 960 tokens de contexto para conversaciones con documentos extensos.
- Prototipado de aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente existente (SDKs de OpenAI, LibreChat, Open WebUI) apuntando a `http://127.0.0.1:8080` sin cambiar el código de aplicación.
- Evaluación de Loom frente a llama.cpp: uso experimental para comparar salida codiciosa y log-probabilities con la referencia en llama.cpp sobre el mismo GGUF Q4_K_M, dentro del protocolo `loom-benchmark` (puertas `golden`, `compare`, `kl`).
- Investigación en inferencia ROCm: el paquete es un artefacto válido para validar kernels `.loom` generados por `loom-port` sobre gfx1151, con la opción `completion_spin_ns=4294967295` que fuerza espera activa de GPU.
- Generación de texto de una sola petición concurrente: útil para entornos de escritorio donde un usuario lanza una consulta a la vez (resumen, redacción, extracción de datos de un fragmento de hasta 40k tokens).
- Pruebas de razonamiento con etiquetas think: aunque el paquete no las declare como capacidad activa, el checkpoint Deep-Thinking permite experimentar con trazas de razonamiento si el tokenizador las expone; sirve para estudios comparativos locales del efecto del finetune.
- Reproducibilidad y trazabilidad de artefactos: el repositorio incluye `model.json`, `model.json.lock`, `info.json` y `REPORT.md`, lo que permite auditar versiones y hashes sha256 fijados por `loom-fetch`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que "the results for this package are not yet re-measured" en Strix Halo (gfx1151) y que todas las puertas de corrección están pendientes de medición.

## Requisitos de hardware

- VRAM estimada (cuantización Q4_K_M sobre 12B): alrededor de 7-8 GB para pesos; sumando KV cache de 40 960 tokens y overhead del runtime, previsiblemente entre 10 y 14 GB según el backend, aunque el dato concreto no está publicado.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único dispositivo objetivo declarado.
- GPU de consumo: el paquete está orientado a hardware integrado AMD; cabe en un Strix Halo con memoria unificada, pero en tarjetas NVIDIA no se ha validado (Loom usa ROCm/hrx-system).
- Despliegue: `loom-serve` (instalación `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull ...`). Para esta revisión, la model card indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir aún los programas: hay que compilar `loom-serve` desde el commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de servido: API HTTP local en `127.0.0.1:8080`, concurrencia 1, `max_tokens=4096`.
- Latencia y throughput: no medidos en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Estado |
|---|---|---|---|---|---|
| Este paquete (Loom, Mistral Nemo 12B finetune) | 12B | 40 960 | MIT | Loom / ROCm | Borrador, sin mediciones |
| mradermacher/Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-GGUF | 12B | no disponible | MIT (según base) | llama.cpp / GGUF | GGUF de referencia |
| Mistral Nemo 12B Instruct 2407 | 12B | 128k (referencia oficial) | Mistral AI Research / Apache-2.0 | llama.cpp, vLLM, TGI | Estable |
| Mistral 7B Instruct | 7B | 8k/32k | Apache-2.0 | múltiple | Estable, menor tamaño |

La comparativa concreta con benchmarks no está disponible: no hay mediciones publicadas para el paquete Loom ni comparativas numéricas en la model card. Como alternativa en el mismo tamaño y tarea, llama.cpp con el GGUF Q4_K_M de mradermacher ofrece la referencia estándar (y es la que el paquete usa como gate de corrección), mientras que Mistral Nemo 12B Instruct 2407 es el punto de partida original con soporte de contexto más amplio.

## Limitaciones y advertencias

- Runtime en borrador: la model card avisa de que hrx-loom 0.3.0 y Lemonade publicados no sirven estos programas; hay que compilar desde un commit específico (`loom-port 85a695125d`), lo que aumenta el coste de adopción.
- Sin mediciones de rendimiento ni de corrección en Strix Halo: todas las puertas (`golden`, `kl`, `compare`, `agent`, `sampling`, `consistency`, `spec`, `vision`, `decision`, `logits` y `kernel_tests`) están sin re-medir; es un riesgo en producción.
- Capacidades declaradas como "not applicable": no hay soporte documentado de tool calling, razonamiento, reasoning effort ni decodificación especulativa.
- Muestreo y entrada multimodal sin determinar.
- Idiomas no declarados: el paquete no especifica cobertura lingüística; no asumir castellano.
- Concurrencia limitada a 1 petición: no sirve para escenarios de alto throughput.
- Salida máxima 4 096 tokens: insuficiente para generaciones largas (por ejemplo, informes extensos o refactorizaciones grandes).
- Riesgo de alucinación: inherente al modelo base y al finetune; el finetune "Deep-Thinking" orientado a trazas de razonamiento puede inducir explicaciones plausibles pero incorrectas; no hay sistema de citas ni validación.
- Sesgos: no documentados en la model card ni en el README; el autor no describe composición del dataset de finetune.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint de mradermacher y del modelo base original (Mistral Nemo 2407) debe verificarse antes de uso comercial; no hay confirmación explícita de compatibilidad.
- Tamaño del repositorio 0.0 GB en el listado: los pesos no están en el inventario mostrado; conviene descargar los archivos `program/*.loom` y `weights.loom` y verificar hashes con `loom-fetch` antes de servir.
- La documentación está en inglés; no hay ficha en castellano ni documentación de soporte adicional.
- El nombre del paquete sugiere modelos (Claude, Gemini, GPT5.2) que podrían inducir a confusión: se refiere a trazas de entrenamiento según el autor, no a un modelo híbrido real.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Mistral-Nemo-2407-Instruct-12B-Deep-Thinking-Claude-Gemini-GPT5.2-i1-GGUF
- Proyecto Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: las búsquedas web devueltas para "Loom" corresponden a productos no relacionados (grabador de pantalla de Loom y tienda de ropa Loom) y no aportan documentación técnica sobre este paquete.
