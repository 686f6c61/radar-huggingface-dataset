# loom-draft/ggml-org-Qwen3-4B-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen3-4B-GGUF`, en su cuantización `Q4_K_M`. Lo publica el usuario `loom-draft` y está generado con la herramienta `loom-next`, que actúa como generador automático sin intervención de un LLM en el proceso. El modelo subyacente es, por tanto, Qwen3-4B de Alibaba Qwen, un transformer denso de 4 mil millones de parámetros con modo de razonamiento opcional.

La relevancia del paquete es de infraestructura: proporciona presets de servicio optimizados para GPUs AMD concretas (Ryzen AI Max+ 395 "Strix Halo" con gfx1151, Radeon AI PRO R9700 con gfx1201 de 32 GB y GPUs gfx1201 de 16 GB como RX 9070 XT y RX 9070), con soporte de decodificación especulativa mediante DFlash. La model card incluye mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, con mejoras de hasta el 49 % en prefill y del 39 % en decodificación de contexto corto en Strix Halo.

El interés práctico es acotado pero claro: sirve para desplegar Qwen3-4B cuantizado en hardware AMD con un runtime alternativo a llama.cpp y con ganancias medidas en prefill, a costa de perder rendimiento en decodificación con contextos muy largos (32k). No aporta pesos nuevos ni fine-tuning; los pesos son los del GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); empaquetado Loom sobre GGUF |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 32k evaluado en las mediciones del paquete; límite nativo de Qwen3-4B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); el borrador especulativo DFlash usa Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parámetros con atención estándar y modo de razonamiento conmutables mediante la opción `enable_thinking` de la plantilla de chat. El paquete no modifica los pesos: toma el GGUF `Qwen3-4B-Q4_K_M.gguf` de `ggml-org/Qwen3-4B-GGUF` y lo envuelve en artefactos Loom generados por `loom-next`. No hay información en la documentación proporcionada sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen3-4B, no a este repositorio.

La innovación técnica del paquete es el runtime Loom y su integración con decodificación especulativa DFlash: se usa `Qwen3-4B-DFlash.Q8_0.gguf` de `AtomicChat/Qwen3-4B-DFlash-GGUF` como modelo borrador, con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 15` en llama.cpp). El servicio se configura con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y precarga de parámetros (`--parameter_mode=preload`). Para GPUs de 16 GB se añade un presupuesto de memoria de 15 GB y slabs de estado y pesos de 4 MiB y 64 MiB respectivamente.

## Capacidades

- Generación de texto y razonamiento con modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking=false` en la API compatible con OpenAI.
- Generación de código y matemáticas, heredadas de Qwen3-4B (no verificadas en este paquete).
- Servicio HTTP con endpoint `/v1/chat/completions` compatible con el esquema de OpenAI.
- Decodificación especulativa con modelo borrador DFlash para reducir latencia en decodificación de un solo flujo.
- Multiplexación de peticiones: la model card reporta rendimiento agregado con 4 flujos paralelos.
- Soporte de contexto largo en prefill (medido hasta 32k tokens de documento).
- Tool calling, agentes y capacidades multilingües: no documentadas en este repositorio; dependen del modelo base Qwen3-4B.

## Casos de uso

- Despliegue de un asistente conversacional local en un Ryzen AI Max+ 395: el preset `chat` con espera activa ofrece 101,3 tok/s de decodificación en contexto corto, suficiente para interacción en tiempo real sin GPU dedicada.
- Procesamiento por lotes de documentos largos en Radeon AI PRO R9700: el prefill de 2.431-3.039 tok/s en documentos de 2k a 8k permite indexar o resumir corpus extensos con buena relación coste-velocidad.
- Servicio multiusuario ligero con 4 flujos paralelos: el rendimiento agregado de 263,8 tok/s en Strix Halo lo hace viable para un equipo pequeño con peticiones concurrentes.
- Evaluación comparativa de runtimes AMD: el paquete incluye una metodología reproducible frente a llama.cpp ROCm b1374, útil para decidir motor de inferencia en hardware gfx1151 o gfx1201.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente al servicio local cambiando solo la URL base.
- Inferencia en GPU de consumo de 16 GB (RX 9070 XT, RX 9070): el preset `chat-16gb` ajusta el presupuesto de memoria a 15 GB, permitiendo ejecutar el modelo en GPUs de gama alta de escritorio.
- Generación asistida con decodificación especulativa: en tareas de un solo flujo donde la latencia importa (autocompletado, chat interactivo), DFlash reduce el coste por token generado.

## Benchmarks y rendimiento

Mediciones del paquete en Strix Halo (gfx1151) frente a llama.cpp ROCm `llamacpp-rocm/b1374`, mismo GGUF y mismos prompts, mediana de 6 sesiones:

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 72,8 | 101,3 | +39 % |
| Decode tok/s, contexto 2k | 68,6 | 81,5 | +19 % |
| Decode tok/s, contexto 32k | 34,8 | 28,7 | -18 % |
| Prefill tok/s, documento 1k | 2112,9 | 2954,3 | +40 % |
| Prefill tok/s, documento 2k | 2125,6 | 3038,9 | +43 % |
| Prefill tok/s, documento 8k | 1677,2 | 2431,1 | +45 % |
| Prefill tok/s, documento 16k | 1279,5 | 1813,6 | +42 % |
| Prefill tok/s, documento 32k | 857,2 | 1281,3 | +49 % |
| 4 flujos, decode agregado tok/s | 209,4 | 263,8 | +26 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento de inferencia. La model card no incluye mediciones para R9700 ni para gfx1201 de 16 GB.

## Requisitos de hardware

- VRAM estimada: el preset de 16 GB fija un presupuesto de servicio de 15.000.000.000 bytes; en Strix Halo y R9700 se usa memoria unificada o dedicada sin ese límite explícito.
- GPUs soportadas explícitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB), AMD Radeon RX 9070 XT y RX 9070 (gfx1201, 16 GB).
- GPU de consumo: sí, en RX 9070 XT y RX 9070 mediante el preset `chat-16gb`.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch`, `loom-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete; llama.cpp solo aparece como referencia comparativa.
- Throughput medido: 101,3 tok/s de decodificación en contexto corto y 2.954-3.039 tok/s de prefill en Strix Halo; 263,8 tok/s agregados con 4 flujos.
- Modelo borrador adicional: requiere `Qwen3-4B-DFlash.Q8_0.gguf` para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (Loom, este paquete) | 4B denso | hasta 32k medido | MIT | GGUF + `.loom` | Runtime Loom, presets AMD, DFlash |
| Qwen3-4B (GGUF original, llama.cpp) | 4B denso | hasta 32k medido | MIT (modelo base) | GGUF | Referencia de la comparativa; menor prefill, mayor decode a 32k |
| Qwen3-4B (pesos originales) | 4B denso | no disponible | Apache 2.0 según modelo base | safetensors | Sin empaquetado Loom ni optimizaciones AMD |

La comparativa de rendimiento con llama.cpp está en la sección de benchmarks. No se dispone de datos para comparar con otras alternativas de 4B en este hardware.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación de Qwen3-4B (sesgos, alucinación, cobertura idiomática) se hereda sin cambios.
- El rendimiento en decodificación con contexto de 32k es un 18 % inferior a llama.cpp en Strix Halo; el paquete no es la mejor opción para cargas con contextos muy largos y generación sostenida.
- Las mediciones solo cubren Strix Halo; no hay datos publicados para R9700 ni para gfx1201 de 16 GB, por lo que el rendimiento en esas GPUs es desconocido.
- Dependencia de un runtime específico (`hrx-loom==0.2.0`) y de hardware AMD con soporte ROCm; no hay ruta documentada para NVIDIA ni para CPU.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en sistemas con CPU limitada puede degradar otras cargas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria; la licencia MIT se aplica al paquete, pero conviene verificar la licencia del modelo base para uso comercial.
- No se documentan idiomas soportados ni resultados de calidad; no se debe asumir un rendimiento multilingüe sin evaluarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-4B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-4B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
