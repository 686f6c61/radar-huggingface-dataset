# alexwkleung/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling-2-Mini-Metal-GGUF es una cuantización en formato GGUF del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines. El checkpoint lo publica alexwkleung y está específicamente optimizado para ejecutarse en Apple Silicon con Metal, partiendo del fichero UD-Q2_K_XL de unsloth (arquitectura `inkling2_loop`) y aplicando tres cambios de tipo de tensor para mejorar el rendimiento y reducir el tamaño en hardware de Apple. El modelo base cuenta con aproximadamente 26.070 millones de parámetros totales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26B en un portátil con 16 GB de memoria unificada, algo que con cuantizaciones estándar sería inviable. El autor reporta 20,3 tokens/s en decodificación y 169,3 tokens/s en prefill sobre un MacBook Air M2 de 16 GB, frente a 12,9 t/s y 91,9 t/s con llama.cpp estándar y el fichero original de unsloth. Para alcanzar esas cifras es necesario usar un fork parcheado de llama.cpp publicado en el repositorio del autor.

El contexto recomendado es de 32k tokens con KV cache en q8_0; 64k es posible pero roza el límite de memoria cableada de la GPU (14 GiB) y requiere ajustes. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con controladores de bucle; detalles completos no disponibles) |
| Parámetros totales | 26.070.390.272 (~26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32k recomendado (q8_0 KV); 64k carga pero no recomendado en 16 GB |
| Tipos de cuantización | GGUF UD-Q2_K_XL con re-tipado parcial (IQ4_NL, Q6_K, F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-a6c16.gguf`, 8.994.170.560 bytes) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `inkling2_loop`, que según la nomenclatura de llama.cpp incluye tensores de control de bucle ("loop controllers") además de los componentes habituales de un transformer con mezcla de expertos (tensores `ffn_down_exps` para expertos enrutados). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

Esta cuantización concreta introduce tres modificaciones respecto al fichero de unsloth: re-tipado de 11 tensores `ffn_down_exps` de NVFP4 a IQ4_NL (con un coste de ~7,5 % de error RMS relativo en esos tensores, pero ~2,5 % más rápido en prefill en Metal), conversión de 86 tensores de atención de Q8_0 a Q6_K (ahorro de 84 MiB) y conversión de 144 controladores de bucle de F32 a F16 (exacta, ya que originalmente eran bf16). El coste agregado en calidad es de ~0,002 KL respecto al fichero de unsloth, aproximadamente una barra de error. El resto de bytes (gate/up de expertos enrutados, embeddings y cabeza de salida) se copian sin cambios.

## Capacidades

- Generación de texto conversacional (la etiqueta `conversational` figura en los metadatos del repo).
- Razonamiento con esfuerzo configurable: el template de chat admite `reasoning_effort` (por defecto 0,9; el autor recomienda `low` para sesiones de agente prolongadas).
- Soporte de plantilla de chat compatible con `llama-server` y endpoints compatibles (`endpoints_compatible`).
- Cuantización con imatrix de ggml-org aplicada a los tensores re-tipados.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil: el modelo cabe en 16 GB de memoria unificada y permite mantener conversaciones multi-turno con 32k de contexto, suficiente para sesiones de trabajo diarias sin conexión.
- Agente de código en local: el autor desarrolla Reika, un CLI de agente de código orientado a modelos pequeños locales, y este checkpoint está pensado para ese escenario; con `reasoning_effort: low` el modelo completa más tareas en sesiones largas según la experiencia del autor.
- Procesamiento de documentos largos: con 32k de contexto se pueden resumir o extraer información de contratos, informes o hilos de correo sin dividir el texto.
- Prototipado y evaluación de modelos en Apple Silicon: sirve para medir el comportamiento de un modelo de 26B en hardware de consumo antes de escalar a GPUs.
- Inferencia en entornos sin GPU dedicada: cualquier Mac con Metal y suficiente memoria unificada puede servir el modelo vía `llama-server`.
- Investigación sobre cuantización: el repositorio incluye la receta reproducible (`make-gguf.sh build`) que reconstruye el fichero byte a byte, útil para estudiar el impacto de los re-tipados en calidad y velocidad.
- Despliegue de bajo coste en producción ligera: con licencia Apache-2.0 y formato GGUF, se puede integrar en servicios internos sin coste de licencia.

## Benchmarks y rendimiento

Calidad medida como divergencia KL media respecto a Q8_0 de ggml-org sobre wikitext-2 (menor es mejor, 2026-12-02):

| Modelo / fichero | KL media | Mismo token top-1 | PPL |
|---|---|---|---|
| Q8_0 referencia | — | — | 6,055 |
| Fichero de unsloth, llama.cpp estándar | 0,0611 ± 0,0018 | 90,1 % | 6,308 |
| Este fichero, build parcheado | 0,0633 ± 0,0018 | 89,9 % | 6,327 |
| Este fichero, llama.cpp estándar | 0,0635 | 89,9 % | 6,330 |

Rendimiento en MacBook Air M2 base, 16 GB, sin ventilador (2026-12-02, intercalado tras reinicio):

| Configuración | Decodificación (tg64) | Prefill (pp512) |
|---|---|---|
| llama.cpp estándar + fichero de unsloth | 12,9 t/s | 91,9 t/s |
| Build parcheado + este fichero | 20,3 t/s (1,58x) | 169,3 t/s (1,84x) |

Rendimiento sostenido en el mismo equipo:

| Régimen | Decodificación | Prefill |
|---|---|---|
| Benchmark limpio, contexto corto | ~20,3 t/s | ~165 t/s (pp512) |
| ~30k de contexto, tras enfriar | ~13,5 t/s | ~92 t/s |
| Sesiones de agente largas, sostenido (observado) | ~8–9 t/s | ~50–70 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero pesa ~9 GB; con KV cache q8_0 a 32k de contexto cabe en 16 GB de memoria unificada con margen para otras aplicaciones.
- GPU recomendadas: Apple Silicon con Metal (probado en M2 de 16 GB). Para CUDA se recomienda usar los ficheros originales de unsloth, ya que el primer re-tipado es una pérdida que solo Metal necesita.
- GPU de consumo: sí cabe en Macs de 16 GB; en GPUs NVIDIA de consumo no es el objetivo de este checkpoint.
- Despliegue: `llama-server` con el fork parcheado de llama.cpp del repositorio del autor (16 parches, principalmente operaciones Metal fusionadas); llama.cpp estándar también carga el fichero pero a velocidad estándar. Ollama, vLLM y TGI no están documentados para este fichero.
- Latencia y throughput: ver tabla de benchmarks; en sesiones sostenidas se observa caída a 8–9 t/s por calor y coste de atención en profundidad.
- A 64k de contexto el uso roza el límite de memoria cableada de 14 GiB y hay que elevarlo desde el valor por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Metal-GGUF (este) | ~26,07 B | 32k recomendado | GGUF Q2_K_XL re-tipado | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-UD-Q2_K_XL (unsloth) | ~26,07 B | según llama.cpp | GGUF Q2_K_XL | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (Thinking Machines, original) | ~26,07 B | no disponible | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks estándar para comparar con modelos de otras familias; la comparación disponible se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- El primer re-tipado (NVFP4 → IQ4_NL) introduce un error RMS relativo de ~7,5 % en 11 tensores de expertos; es una pérdida deliberada para hardware Metal.
- En CUDA o en Macs con memoria para cuantizaciones mayores conviene usar los ficheros originales de unsloth en lugar de este.
- Las cifras de velocidad de 20,3 t/s requieren el fork parcheado de llama.cpp; con llama.cpp estándar el rendimiento cae a los valores de referencia.
- A 64k de contexto el modelo roza el límite de memoria cableada de la GPU y requiere configuración manual; no se recomienda.
- `reasoning_effort: low` se recomienda por experiencia de uso diario, no por benchmark; puede haber un coste de calidad no medido en problemas difíciles.
- En sesiones largas el rendimiento sostenido cae a 8–9 t/s por calor (equipo sin ventilador) y coste de atención.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base en la documentación disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que el fichero está modificado respecto al original (tipos de tensor cambiados).

## Enlaces

- Hugging Face: https://huggingface.co/alexwkleung/Inkling-2-Mini-Metal-GGUF
- Repositorio del motor y la receta: https://github.com/alexwkleung/inkling-2-mini-metal
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fichero de unsloth (origen): `unsloth/Inkling-2-Mini-UD-Q2_K_XL.gguf_file`
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ko-fi del autor: https://ko-fi.com/alexwkleung
- Proyecto Reika del autor: https://reikacode.com
