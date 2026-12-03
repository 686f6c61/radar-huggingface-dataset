# johnlockejrr/Flint-v1.1-loom

## Resumen

Flint-v1.1-loom es un paquete de despliegue para el checkpoint GGUF `Flint-v1.1-Q4_K_M.gguf` de `ggml-org`, empaquetado por el usuario `johnlockejrr` para el runtime Loom (parte del ecosistema HRX/ROCm). No se trata de un modelo nuevo ni de un fine-tune: el checkpoint subyacente es el mismo GGUF sin modificar, y lo que aporta este repositorio son los programas `.loom` y la tarjeta `model.json` necesarios para servirlo con `loom-serve` sobre hardware AMD, concretamente en una APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo base es un transformer de tipo mezcla de expertos (MoE), segun la etiqueta `moe` de la model card, cuantizado en Q4_K_M. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling, modo de razonamiento siempre activo y una ventana de contexto de 262.144 tokens por peticion con hasta 4 peticiones concurrentes.

Su relevancia es practica: ofrece una via de despliegue optimizada para GPUs integradas AMD, con mediciones que superan a llama.cpp ROCm en decodificacion (hasta +31 % en prompt corto) y prefill (hasta +129 % en documentos de 16k-32k tokens) sobre el mismo hardware y el mismo GGUF. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun etiqueta del autor; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el reparto) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Flint-v1.1-Q4_K_M.gguf`), empaquetado como programa `.loom` + `model.json` |
| Libreria / runtime | loom (`hrx-loom[hf]==0.3.0`), `loom-serve` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon 8060S |

## Arquitectura y entrenamiento

El checkpoint subyacente es `ggml-org/Flint-v1.1-GGUF`, un modelo MoE segun la etiqueta del autor, cuantizado en Q4_K_M. No se dispone de informacion sobre el numero de parametros, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documenta ninguna innovacion de atencion (linear attention, decodificacion especulativa nativa, etc.); de hecho, la model card indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

Lo que si esta documentado es la capa de despliegue: Loom compila kernels especificos para gfx1151 y sirve el GGUF con un preset preajustado. La configuracion recomendada usa `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). Las pruebas de correccion reportadas incluyen `golden` (tokens greedy y top-5 log-probs frente a llama.cpp en prompts cortos y documentos de 1k a 32k), `compare` (salida greedy token a token frente a la referencia, con divergencias solo en empates cercanos) y `consistency` (misma salida con peticiones concurrentes que en ejecucion aislada); la puerta `kernel_tests` figura como "sin evidencia".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling estilo OpenAI: acepta `tools` y emite `tool_calls`.
- Razonamiento / thinking mode: siempre activo, sin parametro de esfuerzo de razonamiento (`reasoning effort` no aplica).
- Contexto largo: hasta 262.144 tokens por peticion, adecuado para documentos extensos o historiales de conversacion largos.
- Concurrencia de 4 peticiones simultaneas con salida consistente respecto a la ejecucion aislada.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Sin vision, sin audio, sin decodificacion especulativa (segun la tabla de features del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes o bases de codigo extensas en una sola peticion y responder preguntas sobre ellas sin trocear el material.
- Asistente conversacional multi-turno: la ventana de contexto permite mantener historiales largos sin resumir; el modo de razonamiento siempre activo es util en preguntas que requieren pasos intermedios.
- Automatizacion con herramientas: el soporte de `tools`/`tool_calls` permite conectarlo a APIs internas (consulta de bases de datos, ticketing, busqueda) en flujos de agente de un solo paso o pocos pasos.
- Despliegue en estaciones de trabajo con GPU integrada AMD: al estar empaquetado para Strix Halo, es una opcion para equipos sin GPU discreta que necesitan servir un LLM localmente con throughput razonable (76,2 tok/s de decodificacion en prompt corto).
- Procesamiento por lotes de prompts largos: el prefill de 2.074-2.861 tok/s en documentos de 1k a 32k lo hace apto para tareas de extraccion o clasificacion sobre corpus de tamano medio en local.
- Servicio interno de bajo volumen: con 4 peticiones concurrentes y 194,7 tok/s agregados en 4 streams, encaja en un equipo de desarrollo que necesite un endpoint compatible con OpenAI para pruebas y prototipado.
- Evaluacion de runtimes alternativos: util como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo hardware.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Pop!_OS 24.04), mismo GGUF y mismas prompts, Loom 0.3.0 frente a llama.cpp ROCm `llamacpp-rocm/b1387`:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 58,3 | 76,2 | +31 % | 100,7 | 76 % |
| Decode tok/s, contexto 2k | 54,8 | 71,3 | +30 % | 96,7 | 74 % |
| Decode tok/s, contexto 32k | 46,8 | 55,5 | +19 % | 70,8 | 78 % |
| Prefill tok/s, documento 1k | 1.332,2 | 2.351,6 | +77 % | 9.092,9 | 26 % |
| Prefill tok/s, documento 2k | 1.280,6 | 2.795,8 | +118 % | 8.868,0 | 32 % |
| Prefill tok/s, documento 8k | 1.282,0 | 2.860,8 | +123 % | 7.783,6 | 37 % |
| Prefill tok/s, documento 16k | 1.107,7 | 2.537,8 | +129 % | 6.692,4 | 38 % |
| Prefill tok/s, documento 32k | 910,5 | 2.074,5 | +128 % | 5.226,9 | 40 % |
| 4 streams, decode agregado tok/s | 154,8 | 194,7 | +26 % | 387,0 | 50 % |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia. El roofline se calcula a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

## Requisitos de hardware

- Hardware medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada; el modelo se sirve en la APU, no en una GPU discreta.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M y el preset de Loom reserva un pool de memoria fijo, pero no se publica su tamano.
- GPU compatibles: el paquete esta generado y probado para gfx1151 (Strix Halo). No hay evidencia de funcionamiento en otras GPU AMD o NVIDIA.
- GPU de consumo: si, en el sentido de que corre en una APU integrada; no se documenta soporte para RTX 4090, A100, H100 ni otras tarjetas discretas.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:johnlockejrr/Flint-v1.1-loom:chat --materialize=copy --output=Flint-v1.1` y `loom-serve --model=Flint-v1.1 '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. Tambien es posible servir el GGUF original con llama.cpp, ya que el checkpoint es el mismo.
- Latencia y throughput: 76,2 tok/s de decodificacion en prompt corto, 55,5 tok/s a 32k de contexto, 2.074-2.861 tok/s de prefill en documentos de 1k a 32k y 194,7 tok/s agregados con 4 streams (cifras del autor en el hardware indicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-v1.1-loom (Q4_K_M sobre Loom) | no disponible (MoE) | 262.144 | 76,2 tok/s decode, 2.861 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime Loom |
| Flint-v1.1-GGUF sobre llama.cpp ROCm | no disponible (MoE) | configurable (32k en la prueba) | 58,3 tok/s decode, 1.332 tok/s prefill (mismo hardware) | MIT (heredada del base) | Hugging Face, llama.cpp |
| Otros modelos MoE de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante en la informacion disponible es la del mismo modelo sobre dos runtimes distintos; no se aportan datos de modelos alternativos de tamano o tarea comparable.

## Limitaciones y advertencias

- No es un modelo nuevo: es un empaquetado de despliegue del GGUF `ggml-org/Flint-v1.1-GGUF` sin modificar. Cualquier limitacion del modelo base aplica integramente.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad; no hay datos para estimarlos.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas con los que se entreno el modelo base.
- La ventana de 262.144 tokens es la configurada por el preset; el rendimiento a esa longitud no se ha medido (la prueba mas larga es de 32k).
- Sin vision, sin audio y sin decodificacion especulativa: no apto para tareas multimodales ni para acelerar la generacion con drafter.
- El modo de razonamiento esta siempre activo y no es configurable, lo que incrementa el consumo de tokens de salida en tareas simples.
- La salida maxima esta limitada a 4.096 tokens por peticion en el preset, muy por debajo de la ventana de contexto.
- Solo 4 peticiones concurrentes: no es un servidor para cargas de produccion de alto volumen.
- Soporte de hardware restringido a gfx1151 (Strix Halo); no hay evidencia de funcionamiento en otras GPU.
- La puerta de correccion `kernel_tests` figura como "sin evidencia"; las demas pruebas de correccion pasan, pero la validacion de kernels generados no esta cubierta.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base `ggml-org/Flint-v1.1-GGUF` antes de redistribuir en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnlockejrr/Flint-v1.1-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Runtime Loom (HRX system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
