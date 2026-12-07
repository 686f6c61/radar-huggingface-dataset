# loom-fun/Qwen-Qwen4-35B-A3B-Q4_K_M-RDNA4-R9700-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura MoE, del que se distribuye aquí un paquete de despliegue optimizado para GPU AMD RDNA 4 (concretamente la Radeon AI PRO R9700, gfx1201). El paquete, identificado como `loom-fun/Qwen-Qwen4-35B-A3B-Q4_K_M-RDNA4-R9700-loom`, no contiene pesos nuevos: empaqueta el checkpoint GGUF original `Qwen4-35B-A3B-Q4_K_M.gguf` junto con programas Loom precompilados, un `model.json` de configuración y el tokenizador, generados mediante el flujo de trabajo loom-skills sobre dicha GPU.

La relevancia de esta ficha no está en el modelo base sino en el formato de entrega: un artefacto listo para servir con `loom-serve`, con decodificación especulativa MTP de profundidad 3 activada por defecto, plantilla de chat compatible con la API de OpenAI, soporte de tool calling, entrada de imagen mediante proyector BF16 y una ventana de contexto de 262.144 tokens mantenida íntegramente en VRAM. Según las mediciones del autor, en una R9700 alcanza 4.820 tok/s de prefill y 114,6 tok/s de decodificación con un prompt de casi 262.000 tokens, con un pico de 31,11 GiB de VRAM.

El modelo base apunta a un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token (la nomenclatura A3B), licencia MIT y capacidad image-text-to-text. No obstante, la información disponible no incluye la model card del checkpoint original, por lo que muchos datos de arquitectura, entrenamiento y benchmarks quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura del modelo; detalles no disponibles) |
| Parametros totales | 35B (según nombre del modelo; no confirmado en la información) |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint) + programas Loom (`.loom`) y `model.json` |
| Salida maxima | 65.536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |
| Muestreo | solo greedy (sin temperature/top_k configurables en esta versión) |
| Entrada multimodal | imagen vía `image_url` (proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Audio | no soportado |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo base. Lo que sí describe es la arquitectura de despliegue: un MoE de 35B totales con ~3B activos, cuantizado a Q4_K_M, servido mediante kernels Loom generados específicamente para RDNA 4 (gfx1201). La inferencia incorpora decodificación especulativa con cabezas MTP (multi-token prediction) de profundidad 3, activada por defecto, y un proyector multimodal BF16 para entrada de imagen. El preset `chat-r9700` reserva 256K tokens en VRAM, usa chunks de prefill de 1.024 tokens y carga los "PLE engrams" de forma perezosa desde disco, lo que reduce la presión de memoria a costa de latencia en el primer acceso.

El aspecto técnico más relevante es la integración con el runtime Loom (paquete `hrx-loom[hf]==0.3.0`), que expone un servidor compatible con `/v1/chat/completions` de OpenAI y permite ajustar el presupuesto de memoria (`--memory_bytes=33800000000`), el slab de estado (8 MiB), el slab de pesos (64 MiB) y el modo de espera activa de la GPU (`completion_spin_ns=4294967295`). No hay información sobre composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento con `reasoning_effort` en tres niveles: low, high y xhigh (por defecto high).
- Entrada de imagen en formato OpenAI `image_url`, con proyector BF16 dedicado.
- Tool calling estilo OpenAI (`tools` y `tool_calls`), apto para bucles de agente multi-turno.
- Decodificación especulativa MTP de profundidad 3, con verificación de equivalencia exacta frente a decodificación sin especulación (6/6 completions exactas en la puerta `spec`).
- Ventana de contexto de 262.144 tokens por petición, con hasta 65.536 tokens de salida.
- Concurrencia de 4 peticiones simultáneas.
- Sin soporte de audio ni de muestreo estocástico (solo greedy en esta versión).
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Análisis de documentos largos con imagen: el modelo puede procesar hasta 262.144 tokens en una sola petición, incluyendo imágenes, lo que permite resumir contratos, informes o papers con figuras incrustadas sin trocear el contenido.
- Asistencia técnica sobre repositorios completos: con contexto de 256K y tool calling, se puede alimentar el código fuente de un proyecto mediano y dejar que el modelo consulte herramientas (búsqueda, ejecución de tests) en un bucle de agente.
- Automatización de soporte multimodal: clasificación y respuesta a tickets que incluyen capturas de pantalla, aprovechando la entrada de imagen y el modo thinking para razonar sobre el error mostrado.
- Extracción estructurada de información: con tool calling y salida de hasta 65.536 tokens, es adecuado para convertir documentos extensos en JSON validado contra un esquema.
- Razonamiento matemático y análisis de datos: el nivel `reasoning_effort: xhigh` permite cadenas de razonamiento más largas en problemas de varios pasos, útil en cuadernos de análisis o generación de informes técnicos.
- Despliegue local en estación de trabajo AMD: al estar empaquetado para RDNA 4 y caber en 31,11 GiB de VRAM en el preset de 256K, permite servir el modelo en una única R9700 sin depender de la nube.
- Prototipado de agentes con API compatible OpenAI: al exponer `/v1/chat/completions`, se puede conectar directamente a frameworks existentes (LangChain, LlamaIndex, SDK de OpenAI) sin adaptadores.

## Benchmarks y rendimiento

Las únicas mediciones publicadas corresponden al rendimiento de inferencia en una Radeon AI PRO R9700, no a benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), que no están disponibles.

| Metrica | Valor |
|---|---|
| Prompt | 261.945 tokens (incluye imagen 1.024×1.024) + 192 generados |
| Prefill | 4.820 tok/s |
| Decodificacion | 114,6 tok/s |
| TTFT | 54,35 s |
| VRAM pico | 31,11 GiB |
| Contexto en VRAM | 262.144 tokens |
| Chunks de prefill | 1.024 tokens |
| MTP | profundidad 3 |
| Entorno | Intel Core i9-14900KF, Radeon AI PRO R9700, Linux, hrx-loom 0.3.0 |

En cuanto a las puertas de corrección (correctness gates), solo la puerta `spec` tiene evidencia registrada (6/6 completions exactas frente a decodificación sin especulación, ejecución local del 2026-12-07). El resto de puertas (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `agent`, `agent_think_off`, `sampling`, `logits`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: 31,11 GiB en el preset `chat-r9700` con contexto de 256K y entrada de imagen.
- Presupuesto de memoria configurado: `--memory_bytes=33800000000` (~33,8 GB).
- GPU objetivo: AMD Radeon AI PRO R9700 (RDNA 4, gfx1201). El paquete está generado específicamente para esta arquitectura; no se garantiza su funcionamiento en otras GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, RX 7900 XTX con 24 GB) con este contexto; requeriría reducir contexto o presupuesto de memoria, algo no documentado.
- Despliegue: `loom-serve` con el preset `chat-r9700`, instalado vía `pipx install "hrx-loom[hf]==0.3.0"` y descargado con `loom-fetch`.
- Latencia y throughput medidos: TTFT de 54,35 s para 261.945 tokens de prompt; 114,6 tok/s de decodificación; 4.820 tok/s de prefill.
- Concurrencia soportada: 4 peticiones simultáneas.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto; el checkpoint GGUF subyacente sí podría usarse con llama.cpp, pero sin los kernels Loom ni la configuración de MTP.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El checkpoint base (`loom-fun/Qwen4-35B-A3B-GGUF`) sería el término de comparación natural, pero no se incluyen sus especificaciones ni resultados. Tampoco se aportan datos de otros MoE de tamaño similar (por ejemplo, variantes de 30-40B con ~3B activos) que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Q4_K_M RDNA4 R9700 (este paquete) | 35B totales / ~3B activos | 262.144 | MIT | GGUF + Loom | 114,6 tok/s decode en R9700 |
| Checkpoint base Qwen4-35B-A3B-GGUF | no disponible | no disponible | MIT | GGUF | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo decodificación greedy: no hay soporte de temperature, top_k, top_p ni seed, lo que limita la diversidad de respuestas y la reproducibilidad estocástica.
- Las puertas de corrección distintas de `spec` no tienen evidencia registrada; en particular, no hay verificación publicada de equivalencia con llama.cpp para texto, visión, tool calling ni concurrencia.
- El paquete está generado para RDNA 4 (gfx1201) y depende de kernels Loom específicos; no es portable a otras GPU sin regeneración.
- La carga perezosa de PLE engrams desde disco puede introducir latencia adicional en el primer acceso o con caché fría.
- El rendimiento medido (4.820 tok/s de prefill) se obtuvo con páginas de PLE calientes y una imagen de 1.024×1.024; con caché fría los valores pueden degradarse.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- La licencia MIT del paquete aplica al artefacto de despliegue; deben verificarse las condiciones del checkpoint base y del modelo original Qwen4-35B-A3B antes de uso comercial.
- El número de descargas y likes es cero en el momento de la consulta, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- El modelo base se distribuye bajo un identificador de autor no oficial (`loom-fun`), no bajo el repositorio oficial de Qwen; conviene confirmar la procedencia de los pesos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-Q4_K_M-RDNA4-R9700-loom
- Checkpoint base GGUF: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Informe de validación (REPORT.md): incluido en el repositorio del paquete, no accesible como URL independiente en la información proporcionada.
