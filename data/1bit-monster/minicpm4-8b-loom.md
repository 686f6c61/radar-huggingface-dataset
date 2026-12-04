# 1bit-MONSTER/minicpm4-8b-loom

## Resumen

MiniCPM4-8B Loom es un paquete de despliegue en formato `.loom` para el checkpoint GGUF sin modificar `OpenBMB/MiniCPM4-8B-GGUF` (cuantización Q4_K_M), generado por el usuario 1bit-MONSTER mediante el flujo de trabajo loom-skills sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo". No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de empaquetado que incluye los programas `.loom` y una tarjeta `model.json` para servir el modelo con el runtime Loom (hrx-loom) sobre GPU AMD vía ROCm.

El modelo subyacente, MiniCPM4-8B de OpenBMB, es un transformer denso de 8 mil millones de parámetros con una ventana de contexto nativa de 32.768 tokens. Este paquete Loom está orientado específicamente a hardware Strix Halo (gfx1151) y compite directamente con llama.cpp en el mismo equipo, ofreciendo mejoras medidas fundamentalmente en la fase de prefill.

La relevancia de esta ficha es acotada: el interés no está en capacidades nuevas del modelo, sino en el rendimiento del runtime Loom frente a llama.cpp ROCm sobre un mismo GGUF. La licencia es MIT y el paquete incluye un servidor compatible con la API de OpenAI, pero carece de soporte de tool calling, modo razonamiento, decodificación especulativa y entrada multimodal según la propia tarjeta del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM4-8B); paquete de despliegue Loom sobre GGUF |
| Parámetros totales | 8 mil millones (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantización | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`MiniCPM4-8B-Q4_K_M.gguf`) empaquetado como programa `.loom` + `model.json` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

El modelo base MiniCPM4-8B es un transformer denso de 8B parámetros desarrollado por OpenBMB; los detalles concretos de su entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están recogidos en la información proporcionada y se marcan como no disponibles. El paquete Loom no modifica los pesos: reutiliza el GGUF Q4_K_M original y añade un preset de ejecución con pool de memoria fija (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU.

La innovación técnica de este artefacto es el runtime Loom frente a llama.cpp: según las mediciones del autor, el prefill mejora entre un 84 % y un 115 % según la longitud del documento, mientras que el decode en contexto corto mejora solo un 6 % (43,8 frente a 41,5 tok/s) y el decode agregado con 4 flujos un 33 % (168,2 frente a 126,2 tok/s). El techo roofline calculado para este GGUF en Strix Halo (228 GB/s, 44 TFLOP/s sostenidos a 85 W) sitúa a Loom al 92 % en decode corto pero solo al 50-58 % en prefill, lo que indica margen de optimización pendiente. No hay cabecera MTP en el GGUF ni drafter para este modelo, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: hasta 32.768 tokens de contexto por petición, con prefill eficiente en documentos de 1k a 16k tokens.
- Generación de hasta 4.096 tokens de salida por respuesta (límite del preset).
- Servicio concurrente de hasta 4 peticiones simultáneas con agregación de throughput.
- Tool calling / function calling: no disponible según la tarjeta del autor.
- Modo razonamiento o thinking: no disponible; el autor indica "not applicable" para reasoning y reasoning effort.
- Entrada de imagen o audio: no disponible.
- Decodificación especulativa: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base, sin datos en esta ficha).

## Casos de uso

- Servicio de chat local en estaciones Strix Halo: desplegar un endpoint compatible con OpenAI en una máquina de escritorio con GPU integrada Radeon 8060S, útil para prototipos y asistentes personales sin depender de la nube.
- Procesamiento de documentos largos: el prefill de 1.644 tok/s en documentos de 1k tokens y 1.168 tok/s en 16k permite resumir o extraer información de contratos, informes o transcripciones de hasta 32k tokens con latencia de prefill notablemente inferior a llama.cpp en el mismo hardware.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF, misma máquina y mismos prompts.
- Backend de aplicaciones RAG locales: con 32k de contexto y 4 flujos concurrentes, sirve para indexar y consultar fragmentos de documentación interna en un entorno de oficina sin GPU dedicada.
- Generación de texto por lotes en local: tareas de redacción, reformulación o clasificación de textos cortos donde el throughput agregado de 168 tok/s con 4 flujos es suficiente para volúmenes moderados.
- Desarrollo y pruebas de integraciones con la API de OpenAI: al exponer `/v1/chat/completions`, permite apuntar clientes existentes al endpoint local cambiando solo la URL base, útil para testear pipelines antes de pasar a producción.
- Investigación sobre cuantización Q4_K_M en hardware AMD: analizar la pérdida de calidad y el rendimiento del GGUF cuantizado en gfx1151 frente al modelo en precisión completa.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, mismo GGUF y misma sesión, mediana de 1 sesión:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 41,5 | 43,8 | +6 % | 47,6 | 92 % |
| Decode tok/s, contexto 2k | 38,8 | no medido | — | 46,9 | — |
| Decode tok/s, contexto 32k | n/a | n/a | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 894,4 | 1.644,5 | +84 % | 2.838,9 | 58 % |
| Prefill tok/s, documento 2k | 846,4 | 1.572,7 | +86 % | 2.791,4 | 56 % |
| Prefill tok/s, documento 8k | 686,2 | 1.264,7 | +84 % | 2.537,1 | 50 % |
| Prefill tok/s, documento 16k | 543,1 | 1.168,6 | +115 % | 2.262,3 | 52 % |
| Prefill tok/s, documento 32k | n/a | n/a | n/a | n/a | n/a |
| 4 flujos, decode agregado tok/s | 126,2 | 168,2 | +33 % | 189,0 | 89 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas metodológicas del autor: los valores de decode_32k y prefill_32k se marcan como no aplicables porque el documento supera el contexto nativo de 32.768 tokens; la comparación usa los valores por backend disponibles; la carga de la máquina fue de 1,92 al inicio y 3,2 al final sobre 32 núcleos; las mediciones son de una sola sesión (sin repetición estadística). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente 5 GB de pesos; con overhead del runtime y pool fijo, se recomienda reservar al menos 6-8 GB de memoria gráfica unificada.
- Hardware validado: AMD Ryzen AI Max+ 395 con gráficos Radeon 8060S (gfx1151, Strix Halo), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W según el roofline del autor.
- GPU dedicadas: no hay datos de funcionamiento en A100, H100 ni RTX 4090; el paquete está orientado explícitamente a AMD vía ROCm y al target `amdgpu://`.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer NVIDIA o AMD discretas; el artefacto está generado y validado en Strix Halo.
- Despliegue: runtime Loom (`hrx-loom[hf]==0.3.0`), con `loom-fetch` para descargar el paquete y `loom-serve` para servir; requiere ROCm. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto (el GGUF base sí puede usarse con llama.cpp por separado).
- Latencia y throughput: decode de 43,8 tok/s en contexto corto y 168,2 tok/s agregados con 4 flujos; prefill de 1.644 tok/s en 1k y 1.168 tok/s en 16k, según las mediciones del autor.
- Configuración recomendada: `--pool_backing=fixed` para comprometer el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM4-8B Loom (este paquete) | 8B denso | 32.768 | MIT | GGUF + `.loom` | Runtime Loom, target Strix Halo, sin tool calling ni multimodal |
| OpenBMB/MiniCPM4-8B-GGUF (base) | 8B denso | 32.768 | MIT | GGUF | Mismo checkpoint sin empaquetar; ejecutable con llama.cpp y otros runtimes GGUF |
| llama.cpp ROCm (runtime, no modelo) | no aplica | según modelo | MIT | no aplica | Referencia de rendimiento del autor: 41,5 tok/s decode corto y 894 tok/s prefill 1k en el mismo equipo |

No se dispone de datos para comparar con otros modelos de 8B (Llama 3.1 8B, Qwen3 8B, Gemma 3 8B) en este paquete concreto, ya que la información proporcionada no incluye benchmarks de calidad ni pruebas con esos modelos.

## Limitaciones y advertencias

- El paquete no incluye evidencias de corrección: las puertas `kernel_tests`, `golden`, `compare` y `consistency` figuran como "no evidence" en la tarjeta del autor, por lo que no está verificado que la salida coincida token a token con la referencia de llama.cpp.
- Sin soporte de tool calling, modo razonamiento, decodificación especulativa ni entrada multimodal; no apto para pipelines de agentes o aplicaciones que requieran function calling.
- Las mediciones de rendimiento provienen de una única sesión (mediana de 1), sin repetición estadística; los márgenes dentro de ±3 % se consideran empate según el propio autor.
- La comparación con llama.cpp no registra la build ROCm utilizada ni los argumentos del servidor, lo que limita la reproducibilidad exacta.
- El hardware objetivo es muy específico (Strix Halo, gfx1151); no hay datos de funcionamiento en otras GPUs AMD o NVIDIA.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingüe depende del modelo base y no está verificado aquí.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de 8B cuantizado a Q4_K_M, cabe esperar degradación de calidad frente a precisión completa, aunque no se aportan métricas.
- Licencia MIT permite uso comercial, pero al tratarse de un paquete de terceros sobre un modelo de OpenBMB, conviene verificar también los términos del modelo base y del runtime Loom.
- El paquete tiene 25 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-02) sin validación comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm4-8b-loom
- Modelo base GGUF: https://huggingface.co/OpenBMB/MiniCPM4-8B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
