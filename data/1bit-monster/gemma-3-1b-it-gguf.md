# 1bit-MONSTER/gemma-3-1b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-3-1b-it-GGUF` es un espejo (re-host) del fichero GGUF cuantizado en Q4_K_M de `google/gemma-3-1b-it`, publicado originalmente por el proyecto ggml-org en su repositorio `ggml-org/gemma-3-1b-it-GGUF` (revisión `f9c28bcd85737ffc5aef028638d3341d49869c27`). El autor, 1bit-MONSTER, no ha recuantizado ni reconvertido los pesos: redistribuye los bytes sin modificar y anade mediciones de rendimiento para su propio motor de inferencia ("1bit engine") sobre hardware Strix Halo (AMD Ryzen AI Max+ 395 con Radeon 8060S).

El modelo base es Gemma 3 1B en su variante instruction-tuned (IT), un transformer decoder-only de ~1.000 millones de parametros (999.885.952 segun los metadatos del Hub) desarrollado por Google DeepMind. El interes practico de esta ficha es que incluye una evaluacion honesta de la calidad de la cuantizacion: el propio autor advierte de que el Q4_K_M queda por debajo de su umbral de calidad (88,5 % de coincidencia top-1 y KLD medio de 0,0664 frente al f16 de referencia), y recomienda usar Q8_0 o superior si se busca maxima fidelidad.

El repositorio ocupa 0,8 GB y contiene un unico fichero, `gemma-3-1b-it-Q4_K_M.gguf`. Es relevante para desarrolladores que despliegan modelos pequenos en CPU, GPU integrada o equipos de gama consumer, y para quienes necesitan cifras de throughput reales en lugar de estimaciones teoricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 1B IT de Google DeepMind; detalles finos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en el repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 0,8 GB |
| Modelo base | google/gemma-3-1b-it |
| Revision de origen del GGUF | ggml-org/gemma-3-1b-it-GGUF @ f9c28bcd85737ffc5aef028638d3341d49869c27 |
| Descargas / likes (Hub) | 792 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Gemma 3 1B IT, un transformer decoder-only de Google DeepMind. La informacion proporcionada no detalla el numero de capas, dimensiones de atencion, tipo de atencion (global/sliding window) ni la composicion del dataset de entrenamiento, por lo que esos datos se consideran no disponibles. Tampoco se documenta en la model card si hubo fases de RLHF, DPO u otra alineacion posterior al preentrenamiento.

Lo que si documenta esta ficha es el proceso de cuantizacion: los pesos provienen del fichero Q4_K_M generado por el proyecto llama.cpp (ggml-org) y se re-alojan sin modificacion. El autor publica una evaluacion cuantitativa de la perdida de calidad: 88,5 % de coincidencia top-1 y KLD medio de 0,0664 frente al fichero f16 de `ggml-org/gemma-3-1b-it-GGUF` (referencia sha256 `05bd381a5f45611c...`), medida con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU (fecha 2026-12-16, fork `345dbad3c`). El propio autor fija su umbral de calidad en el 95 %, por lo que clasifica este Q4_K_M como "por debajo del umbral": aceptable para su tamano, pero no recomendado si se prioriza fidelidad.

## Capacidades

- Generacion de texto conversacional en modo instruction-tuned (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 1B.
- Generacion de codigo y matematicas basicas: capacidad esperable en un 1B IT, aunque no hay benchmarks publicados en la informacion disponible que la cuantifiquen.
- Soporte multilingue: no confirmado en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para este fichero GGUF.
- Ejecucion via llama.cpp con backend HRX del motor 1bit; tambien compatible con el ecosistema GGUF estandar.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: el fichero Q4_K_M ocupa ~0,8 GB y puede ejecutarse en CPU con llama.cpp, lo que permite tener un chatbot instruction-tuned en portatiles o mini-PC sin acelerador.
- Prototipado rapido de aplicaciones de IA en portatiles con GPU integrada: con 6.646 tok/s de prefill y 139 tok/s de generacion en Strix Halo (HRX), es adecuado para ciclos de desarrollo interactivos donde la latencia percibida importa mas que la calidad maxima.
- Clasificacion y extraccion de informacion en pipelines ligeros: el modelo puede usarse para tareas de etiquetado, resumen corto o extraccion estructurada en entornos con presupuesto de memoria muy ajustado (menos de 1 GB de pesos).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KLD y coincidencia top-1 frente a f16, lo que lo convierte en un caso de estudio util para equipos que calibran el impacto de Q4_K_M en modelos de ~1B.
- Despliegue en entornos edge o embebidos: el bajo consumo de memoria y el soporte GGUF facilitan integraciones en dispositivos con CPU ARM o x86 de gama baja mediante llama.cpp u Ollama.
- Generacion de texto en tareas de baja criticidad (borradores, autocompletado, reformulacion): adecuado cuando el coste por inferencia debe ser minimo y se acepta una tasa de error mayor derivada de la cuantizacion Q4_K_M.
- Base para fine-tuning ligero o LoRA sobre el modelo original: aunque este repo solo distribuye GGUF, el modelo base `google/gemma-3-1b-it` puede servir de punto de partida para adaptaciones especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de rendimiento del motor de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Prefill pp512 | 6.646 ± 58 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), 1bit engine HRX, llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| Generacion tg128 | 139 ± 4,0 tok/s | Mismo entorno |
| Prefill pp512 (Vulkan, backend retirado) | 5.791 tok/s | Mismo hardware, 2026-09 |
| Generacion tg128 (Vulkan, backend retirado) | 83,3 tok/s | Mismo hardware, 2026-09 |
| Coincidencia top-1 vs f16 | 88,5 % | 8 x 512 tokens wikitext-2, CPU, 2026-12-16 |
| KLD medio vs f16 | 0,0664 | Mismo experimento, `llama-perplexity --kl-divergence`, fork 345dbad3c |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB para el fichero Q4_K_M (tamano del repo); con overhead de contexto y buffers de llama.cpp, el consumo real ronda 1-1,5 GB.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM puede ejecutarlo; el autor reporta mediciones en Radeon 8060S (GPU integrada de Strix Halo). En GPUs dedicadas, RTX 3060, RTX 4060 o superiores lo ejecutan con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluidas GTX 1650 o RTX 2050 con 4 GB) y en iGPU recientes.
- Tambien cabe en CPU: el autor midio el KLD en CPU; con llama.cpp es viable en CPU de escritorio sin GPU.
- Opciones de despliegue: llama.cpp (ruta principal documentada), motor 1bit (comando `1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx`), y por compatibilidad GGUF estandar, Ollama, llama-cpp-python o TGI con backend GGUF.
- Latencia y throughput estimados: 6.646 tok/s de prefill y 139 tok/s de generacion en Strix Halo con backend HRX; 5.791 / 83,3 tok/s con el backend Vulkan retirado. En CPU el rendimiento dependera del nucleo y no esta medido en la informacion disponible.
- Nota: las mediciones se tomaron en una maquina compartida ("one window on a shared box"), por lo que pueden variar con carga concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-3-1b-it-GGUF (esta ficha) | ~1B | No disponible | 6.646 pp / 139 tg tok/s en Strix Halo (HRX); 88,5 % top-1 vs f16 | Gemma Terms of Use | GGUF en HF |
| google/gemma-3-1b-it (base) | ~1B | No disponible | No disponible | Gemma Terms of Use | Pesos originales en HF |
| ggml-org/gemma-3-1b-it-GGUF | ~1B | No disponible | No disponible (incluye f16 como referencia de calidad) | Gemma Terms of Use | Multiples cuantizaciones GGUF en HF |
| Llama 3.2 1B Instruct (referencia de categoria) | ~1,2B | No disponible en esta ficha | No disponible | Llama Community License | Pesos y GGUF en HF |

La comparativa con modelos de la misma categoria (1B instruction-tuned) se limita a los datos disponibles: no se han publicado en la informacion proporcionada benchmarks comparativos entre Gemma 3 1B y alternativas como Llama 3.2 1B o Qwen2.5 0.5B/1.5B. La ventaja diferencial de este repo frente al original de ggml-org es la publicacion de mediciones de throughput en Strix Halo y de metricas de degradacion por cuantizacion; su desventaja es que solo ofrece Q4_K_M (por debajo del umbral de calidad del propio autor) y no otras cuantizaciones.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 88,5 % de coincidencia top-1 y KLD 0,0664 frente a f16; el propio autor recomienda Q8_0 o superior para uso donde la fidelidad importe.
- Modelo de 1B parametros: capacidad limitada de razonamiento, conocimiento factual y seguimiento de instrucciones complejas en comparacion con modelos de 7B o superiores; riesgo de alucinacion notable en tareas abiertas.
- Sesgos conocidos: no documentados en la informacion proporcionada; como modelo base de Google, hereda los sesgos de su dataset de entrenamiento, no detallado aqui.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; conviene verificar la model card de `google/gemma-3-1b-it` antes de asumir ventanas largas o cobertura multilingue.
- Restricciones de licencia: Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero existen restricciones de uso prohibido que deben revisarse. Los textos `LICENSE` y `NOTICE` se incluyen sin modificar en el repo.
- Caveat de produccion: el repo es un espejo sin cambios de los bytes de ggml-org; la trazabilidad depende de la revision `f9c28bcd85737ffc5aef028638d3341d49869c27` y del sha256 de referencia.
- Mediciones en maquina compartida: las cifras de throughput pueden no reproducirse en entornos con carga concurrente.
- Backend Vulkan retirado: las cifras antiguas de 5.791 / 83,3 tok/s corresponden a un backend ya eliminado del motor 1bit; no usarlas como referencia actual.
- No se documentan capacidades de tool calling, agentes ni multimodalidad para este fichero; no asumirlas en produccion sin validacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-1b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio de cuantizacion original: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
