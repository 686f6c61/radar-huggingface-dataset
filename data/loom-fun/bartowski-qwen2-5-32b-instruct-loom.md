# loom-fun/bartowski-Qwen2.5-32B-Instruct-loom

## Resumen

`loom-fun/bartowski-Qwen2.5-32B-Instruct-loom` es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen2.5-32B-Instruct-Q4_K_M.gguf` de bartowski, junto con un fichero `model.json` y programas `.loom` específicos para dos aceleradores AMD: el Ryzen AI Max+ 395 "Strix Halo" (iGPU gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). No es un modelo nuevo ni un fine-tuning: es una distribución de inferencia optimizada del Qwen2.5-32B-Instruct original de Alibaba, publicada por el colectivo loom-fun y generada con su flujo de trabajo loom-skills.

El interés del artefacto es el motor: Loom es un runtime de inferencia (hrx-loom 0.3.0) que sirve el GGUF a través de una API compatible con OpenAI (`/v1/chat/completions`) y que, según la model card, supera a llama.cpp en prefill entre un 42 % y un 72 % en Strix Halo, con paridad en decode (en torno a 11 tok/s en contexto corto). Para desarrolladores que trabajan con hardware AMD consumer o workstation y quieren ejecutar un modelo de 32B en Q4_K_M sin depender de CUDA, este paquete elimina la fricción de configuración.

El modelo subyacente, Qwen2.5-32B-Instruct, es un transformer denso de 32.500 millones de parámetros con 128.000 tokens de contexto, licencia Apache 2.0 en origen (el paquete redistribuye bajo MIT) y capacidades sólidas de razonamiento, código y multilingüismo. La relevancia del paquete es, por tanto, de infraestructura: demuestra que un 32B cuantizado puede servirse de forma competitiva en GPUs AMD de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), decodificador causal con RoPE, GQA y SwiGLU |
| Parametros totales | 32.500 millones (32B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base); el preset de Loom sirve hasta 65.536 en Strix Halo y 36.864 en R9700 segun los argumentos de llama.cpp de referencia |
| Tipos de cuantizacion | Q4_K_M (unico incluido en este paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada (Qwen2.5 soporta oficialmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | MIT (paquete Loom); modelo base Qwen2.5-32B-Instruct bajo Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` + `model.json` |
| Tamano del fichero | no disponible (Q4_K_M de un 32B suele rondar 19-20 GB) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0, API compatible con OpenAI en `127.0.0.1:8080` |
| Descargas en Hugging Face | 43 (a fecha de la informacion) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: redistribuye el GGUF Q4_K_M de bartowski, que a su vez es una cuantizacion del Qwen2.5-32B-Instruct de Alibaba. Ese modelo base es un transformer denso de 32B con atención de consultas agrupadas (GQA), RoPE y activación SwiGLU, entrenado por Qwen con un corpus multilingüe a gran escala y posteriormente alineado mediante SFT y optimización por preferencias (DPO) para comportamiento de instrucciones. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición del dataset.

La innovación técnica del paquete está en el motor Loom, no en el modelo. Loom compila el grafo de inferencia para las arquitecturas AMD gfx1151 y gfx1201, usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y permite espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que reduce la latencia de sincronización. Según la model card, la decodificación especulativa no está disponible para este checkpoint (no hay cabeza MTP en el GGUF ni drafter publicado), por lo que las cifras de decode corresponden a decodificación estándar. El paquete incluye presets separados (`chat` y `chat-r9700`) para cada GPU.

## Capacidades

- Generación de texto e instrucciones multi-turno con seguimiento de formato.
- Razonamiento y matemáticas de nivel medio-alto (Qwen2.5-Instruct está entrenado para problemas tipo GSM8K y similares).
- Generación y explicación de código en múltiples lenguajes.
- Soporte de tool calling / function calling (heredado de Qwen2.5-Instruct).
- Capacidades de agente y razonamiento multi-paso.
- Multilingüismo: inglés y chino nativos, con cobertura parcial de otros idiomas (no detallada en la información disponible).
- Salida estructurada (JSON) mediante prompting.
- No incluye visión, audio ni modo thinking explícito (Qwen2.5-Instruct no es un modelo híbrido de razonamiento).
- Servicio vía API compatible con OpenAI (`/v1/chat/completions`).

## Casos de uso

- **Asistente de código en local para equipos con hardware AMD**: desplegar el paquete con `loom-serve` en una estación Strix Halo o R9700 y exponer la API compatible con OpenAI para integrarla en editores (Continue, Cline) sin enviar código a la nube. El contexto de hasta 65k tokens permite incluir varios ficheros en el prompt.
- **Atención al cliente automatizada**: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 128k en el base, 65k en el preset de Loom) y puede mantener el hilo de una sesión con historial extenso, con la ventaja de que los datos no salen del servidor local.
- **Procesamiento de documentos largos**: resumen, extracción de entidades y Q&A sobre contratos o informes de decenas de miles de tokens. El prefill de Loom (442 tok/s en documentos de 1k, 302 tok/s en 32k) hace viable procesar documentos grandes en una sola pasada.
- **Generación de código en pipelines de CI/CD**: el soporte de tool calling y salida estructurada permite usarlo como paso de revisión automática o generación de tests, invocando herramientas del repositorio.
- **Agentes multi-paso con function calling**: construir flujos de agente que consulten APIs internas, dado que el modelo soporta tool calling y el servidor expone el formato de chat de OpenAI, compatible con frameworks como LangChain o LlamaIndex.
- **Prototipado y evaluación de modelos en AMD**: investigadores que necesiten comparar el rendimiento de un 32B en hardware AMD pueden usar el paquete como referencia reproducible, con cifras de decode y prefill publicadas y metodología documentada.
- **Servicio multi-usuario ligero**: la model card reporta 43,7 tok/s agregados con 4 streams en Strix Halo, suficiente para un pequeño equipo interno con peticiones concurrentes moderadas.

## Benchmarks y rendimiento

La model card publica mediciones de throughput del motor Loom frente a llama.cpp en Strix Halo (gfx1151). No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica (Strix Halo, gfx1151) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 11,4 | +2 % | 103 % |
| Decode tok/s, contexto 2k | 10,9 | +1 % | 101 % |
| Decode tok/s, contexto 32k | 7,8 | -1 % | 99 % |
| Prefill tok/s, documento 1k | 442,4 | +42 % | 47 % |
| Prefill tok/s, documento 2k | 457,2 | +47 % | 49 % |
| Prefill tok/s, documento 8k | 411,1 | +50 % | 47 % |
| Prefill tok/s, documento 16k | 353,3 | +53 % | 44 % |
| Prefill tok/s, documento 32k | 301,9 | +72 % | 43 % |
| 4 streams, decode agregado tok/s | 43,7 | +11 % | 101 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Metodología: comparación contra llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF y mismos prompts, mediana de 3 sesiones (4 streams: mediana de 2). Roofline calculado para 216 GB/s de ancho de banda efectivo y 59 TFLOP/s. Las mediciones de Loom son del 2026-12-01 (run 46581006738) y las de llama.cpp del 2026-11-13 (run 43399002251). Las cifras de la Radeon AI PRO R9700 no estaban completas en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada**: el GGUF Q4_K_M de un 32B ocupa aproximadamente 19-20 GB (dato no confirmado en la información disponible); el preset de Loom reserva el pool de memoria por adelantado con `--pool_backing=fixed`.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM). No se menciona soporte para GPUs NVIDIA ni para otras AMD.
- **Consumer GPU**: Strix Halo es un APU de consumo profesional; el paquete está pensado para ese segmento. No hay datos de ejecución en RTX 4090 u otras GPU consumer NVIDIA.
- **Despliegue**: `loom-serve` (runtime propietario del ecosistema Loom) o Lemonade (`lemonade pull loom-fun/bartowski-Qwen2.5-32B-Instruct-loom`). No se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp para este paquete concreto, aunque el GGUF subyacente sí es compatible con llama.cpp.
- **Latencia y throughput**: 11,4 tok/s de decode en contexto corto y 442 tok/s de prefill en documentos de 1k en Strix Halo; 43,7 tok/s agregados con 4 streams. Para R9700 no se dispone de cifras completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-Instruct (este paquete) | 32B denso | 128k (65k en preset Loom) | MIT (paquete) / Apache 2.0 (base) | GGUF Q4_K_M + `.loom` | Optimizado para AMD Strix Halo y R9700 |
| Qwen2.5-32B-Instruct-GGUF (bartowski) | 32B denso | 128k | Apache 2.0 | GGUF (multiples cuantizaciones) | Checkpoint original; requiere llama.cpp u otro runtime |
| Qwen2.5-Coder-32B-Instruct | 32B denso | 128k | Apache 2.0 | safetensors, GGUF | Especializado en código; misma familia y tamano |
| Llama 3.3 70B Instruct | 70B denso | 128k | Llama 3.3 Community License | safetensors, GGUF | Mayor calidad pero requiere ~40 GB en Q4; no cabe en R9700 de 32 GB |

La comparación relevante es de empaquetado: frente al GGUF de bartowski, este paquete añade presets y un runtime con mejor prefill en AMD; frente a alternativas de mayor tamaño como Llama 3.3 70B, el 32B Q4_K_M cabe en 32 GB y es más rápido en decode, a costa de menor calidad absoluta.

## Limitaciones y advertencias

- **Sesgos**: hereda los sesgos del corpus de entrenamiento de Qwen2.5; no se documenta ninguna mitigación adicional en el paquete.
- **Alucinación**: como todo LLM de 32B, puede inventar hechos, APIs o citas; no hay evaluación de factualidad publicada en la información disponible.
- **Contexto efectivo**: aunque el modelo base soporta 128k, los presets de Loom sirven 65.536 tokens en Strix Halo y 36.864 en R9700 según los argumentos de referencia; usar más contexto degrada el decode (7,8 tok/s a 32k frente a 11,4 en contexto corto).
- **Idiomas**: la información no detalla la cobertura; el soporte fuerte es inglés y chino, con calidad variable en castellano.
- **Licencia**: el paquete es MIT, pero el modelo base es Apache 2.0; conviene conservar los avisos de ambas licencias en redistribuciones.
- **Dependencia de hardware**: solo funciona en las dos GPUs AMD documentadas; no hay soporte para NVIDIA, Apple Silicon ni otras AMD en la información disponible.
- **Madurez del runtime**: hrx-loom 0.3.0 es una versión temprana; la model card no documenta estabilidad a largo plazo ni hoja de ruta.
- **Sin decodificación especulativa**: no hay drafter ni cabeza MTP para este checkpoint, por lo que no se puede acelerar el decode con esa técnica.
- **Cifras de rendimiento con caveats**: las mediciones comparan runs de fechas distintas y runners potencialmente distintos; el propio autor advierte que la diferencia dentro de ±3 % es empate.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/bartowski-Qwen2.5-32B-Instruct-loom
- GGUF base (bartowski): https://huggingface.co/bartowski/Qwen2.5-32B-Instruct-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor compatible): https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46581006738
- Run de medicion llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43399002251/job/131796943033
