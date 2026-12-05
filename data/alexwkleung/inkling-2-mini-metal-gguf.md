# alexwkleung/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling-2-Mini-Metal-GGUF es una cuantización GGUF de 2 bits del modelo Inkling-2-Mini de Thinking Machines, adaptada específicamente para ejecutarse con eficiencia en Apple Silicon (Metal). El modelo base es un transformer de 26.070.390.272 parámetros (unos 26 mil millones) con arquitectura de bucle (`inkling2_loop`), y esta variante lo comprime hasta 8,99 GB mediante una receta de cuantización UD-Q2_K_XL con tres re-tipados de tensores sobre el fichero original de unsloth, orientados a maximizar el rendimiento en GPU integrada de Apple.

La relevancia de este checkpoint es práctica: demuestra que un modelo de 26B puede ejecutarse a velocidades utilizables (~20 t/s en decodificación) en un MacBook Air M2 de 16 GB sin ventilador, mediante un llama.cpp parcheado con 16 patches (principalmente operaciones Metal fusionadas). El autor, alexwkleung, publica tanto el motor parcheado como la receta reproducible que reconstruye el fichero byte a byte desde la cuantización de unsloth.

Se distribuye bajo licencia Apache-2.0, la misma del modelo base, e incluye un fichero GGUF único con soporte de contexto de hasta 32k tokens recomendado en hardware de 16 GB. La ficha se centra en esta variante cuantizada; los datos de arquitectura y entrenamiento del modelo base original no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (`inkling2_loop`), pesos base en bf16 |
| Parámetros totales | 26.070.390.272 (~26B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32k recomendado (KV cache q8_0); 64k carga pero no recomendado en 16 GB |
| Tipos de cuantización | UD-Q2_K_XL con re-tipados: `ffn_down_exps` NVFP4 → IQ4_NL (11 tensores), atención Q8_0 → Q6_K (86 tensores), controladores de bucle F32 → F16 (144 tensores) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-a6c16.gguf`, 8.994.170.560 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de bucle (`inkling2_loop`), un diseño que repite bloques del transformer para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. La información disponible no detalla el número de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo original de Thinking Machines, que no se incluye en la información proporcionada.

La contribución técnica de esta variante es la adaptación de los tipos de tensor para Metal. El cambio principal convierte 11 tensores `ffn_down_exps` de NVFP4 a IQ4_NL porque Metal ejecutaba NVFP4 en CPU a 2,1 t/s; el re-tipado introduce un 7,5 % de error RMS relativo en esos tensores, pero resulta ~2,5 % más rápido en prefill y empata en decodificación con llama.cpp estándar. Los otros dos cambios (atención a Q6_K y controladores de bucle a F16) son exactos o de coste despreciable. En conjunto, los tres re-tipados cuestan ~0,002 KL de divergencia, aproximadamente una barra de error. El fichero se reconstruye de forma reproducible desde la cuantización de unsloth en unos 8 minutos mediante `make-gguf.sh build`, con el mismo sha256.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repo indica uso orientado a diálogo multi-turno.
- Razonamiento con esfuerzo configurable: el chat template admite `reasoning_effort` (valor por defecto 0.9, alto; el autor recomienda `low` en sesiones de agente prolongadas).
- Sesiones de agente multi-paso: el autor reporta uso diario en sesiones de agente de varias horas, donde `low` reduce el sobre-razonamiento y permite avanzar más en las tareas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con APIs compatibles con OpenAI.
- Inferencia local en Apple Silicon: soporte completo en llama.cpp con el build parcheado, incluyendo operaciones Metal fusionadas para el grafo de Inkling.
- Capacidades multilingües, de código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil: un MacBook Air M2 de 16 GB puede servir un chatbot multi-turno con 32k de contexto a ~20 t/s en decodificación y ~165 t/s en prefill, suficiente para uso interactivo sin conexión a la nube.
- Agente de código en local: el autor desarrolla Reika, un CLI de agente de programación diseñado para modelos locales pequeños; este checkpoint encaja como motor de un agente que opera sobre el repositorio del usuario sin enviar código a terceros.
- Sesiones de agente de larga duración: con `reasoning_effort: low` y 32k de contexto, el modelo mantiene sesiones de varias horas a 8-9 t/s sostenidos, útil para tareas de refactorización o investigación que requieren muchos pasos.
- Prototipado y evaluación de modelos de 26B sin GPU dedicada: investigadores pueden probar el comportamiento de un modelo de este tamaño en hardware de consumo antes de desplegarlo en infraestructura mayor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con pesos Apache-2.0, es apto para procesar datos sensibles sin salida a Internet.
- Servicio de inferencia ligero con llama-server: el binario parcheado expone una API compatible con endpoints, lo que permite montar un servicio interno en una máquina Apple con 16 GB de memoria unificada.
- Reproducción de cuantizaciones: la receta reproducible (`make-gguf.sh build`) sirve como referencia para quien quiera generar variantes propias a partir de la cuantización de unsloth.

## Benchmarks y rendimiento

Calidad medida como divergencia KL media respecto a Q8_0 de ggml-org en wikitext-2 (menor es mejor; 2026-12-02):

| Modelo / fichero | KL media | Mismo token top-1 | PPL |
|---|---|---|---|
| Q8_0 (referencia) | — | — | 6,055 |
| Fichero de unsloth, llama.cpp estándar | 0,0611 ± 0,0018 | 90,1 % | 6,308 |
| Este fichero, build parcheado | 0,0633 ± 0,0018 | 89,9 % | 6,327 |
| Este fichero, llama.cpp estándar | 0,0635 | 89,9 % | 6,330 |

Rendimiento en MacBook Air M2 base, 16 GB, sin ventilador (2026-12-02, máquina recién reiniciada):

| Configuración | Decodificación (tg64) | Prefill (pp512) |
|---|---|---|
| llama.cpp estándar + fichero de unsloth | 12,9 t/s | 91,9 t/s |
| Build parcheado + este fichero | 20,3 t/s (1,58x) | 169,3 t/s (1,84x) |

Rendimiento por régimen en el mismo hardware:

| Régimen | Decodificación | Prefill |
|---|---|---|
| Benchmark limpio, contexto corto | ~20,3 t/s | ~165 t/s (pp512) |
| ~30k de contexto, tras enfriamiento | ~13,5 t/s | ~92 t/s |
| Sesiones de agente largas, sostenido (observado) | ~8-9 t/s | ~50-70 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero ocupa 8,99 GB; con KV cache q8_0 y 32k de contexto cabe cómodamente en 16 GB de memoria unificada. Con 64k se alcanza el límite de 14 GiB de GPU wired, que debe elevarse desde el valor por defecto.
- GPU recomendadas: Apple Silicon (M2 base validado). El autor indica explícitamente que en CUDA o en Macs con capacidad para una cuantización mayor conviene usar los ficheros originales de unsloth.
- GPU de consumo: sí, en MacBook Air M2 de 16 GB (sin ventilador). No hay datos para GPUs NVIDIA de consumo en la información disponible.
- Opciones de despliegue: llama.cpp con el build parcheado del repositorio `inkling-2-mini-metal` (16 patches, principalmente operaciones Metal fusionadas); `llama-server` con `--chat-template-kwargs '{"reasoning_effort":"low"}'`. El fichero también carga y funciona correctamente en llama.cpp estándar, a velocidad estándar.
- Latencia y throughput: ver tabla de benchmarks; en decodificación sostenida en sesiones largas se observan 8-9 t/s, limitado principalmente por calor (sin ventilador) y coste de atención en profundidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Metal-GGUF (esta ficha) | ~26B | 32k recomendado | Apache-2.0 | GGUF en HF | Optimizado para Metal; 20,3 t/s en M2 16 GB |
| Inkling-2-Mini (base, Thinking Machines) | ~26B | no disponible | Apache-2.0 | Pesos originales | Sin adaptación Metal; requiere hardware mayor |
| Cuantización UD-Q2_K_XL de unsloth | ~26B | no disponible | Apache-2.0 | GGUF en HF | Referencia de calidad; 12,9 t/s en M2 16 GB con llama.cpp estándar |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cuantización de 2 bits: la compresión UD-Q2_K_XL introduce pérdida de calidad medible (KL 0,0633 frente a Q8_0), con un 89,9 % de coincidencia en el token top-1; no es adecuada para tareas que exijan máxima fidelidad.
- Re-tipado NVFP4 → IQ4_NL: añade un 7,5 % de error RMS relativo en 11 tensores `ffn_down_exps`; es un compromiso específico para Metal y no aporta ventaja en CUDA.
- Dependencia de un build parcheado: alcanzar las velocidades anunciadas requiere el llama.cpp parcheado del repositorio del autor; con llama.cpp estándar el fichero funciona pero a velocidad estándar.
- Contexto limitado en hardware pequeño: 64k de contexto requiere elevar el límite de GPU wired y no se recomienda en 16 GB; en uso sostenido el rendimiento cae a 8-9 t/s por calor y coste de atención.
- `reasoning_effort: low` es una recomendación empírica del autor basada en uso diario, no en benchmarks; puede implicar un coste de calidad no medido en problemas difíciles.
- Idiomas soportados, sesgos y riesgo de alucinación del modelo base: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el fichero está modificado respecto al original (tipos de tensor cambiados); conviene conservar la atribución a Thinking Machines, unsloth y ggml-org.
- El modelo base es de noviembre de 2026; verificar la vigencia de la cuantización frente a versiones posteriores del modelo original.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/alexwkleung/Inkling-2-Mini-Metal-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor y la receta: https://github.com/alexwkleung/inkling-2-mini-metal
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ko-fi del autor: https://ko-fi.com/alexwkleung
- Reika (CLI de agente de código): https://reikacode.com
