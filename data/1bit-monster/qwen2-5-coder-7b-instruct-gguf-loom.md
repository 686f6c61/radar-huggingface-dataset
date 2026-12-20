# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom

## Resumen

Esta ficha corresponde a un paquete de despliegue denominado Loom para el modelo Qwen2.5-Coder-7B-Instruct en su cuantización Q5_K_M, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo entrenado desde cero, sino de una tarjeta (`.loom` programs más `model.json`) que empaqueta los pesos GGUF originales de Qwen/Qwen2.5-Coder-7B-Instruct-GGUF para ejecutarse en la ruta Loom sobre GPUs AMD HRX, en concreto en el SoC Ryzen AI Max+ 395 (nombre en clave Strix Halo, arquitectura gfx1151). Los pesos no residen en este repositorio: `loom-fetch` los descarga del repositorio upstream en una revisión fijada y verifica su hash SHA-256.

El interés de esta publicación es metodológico: el autor documenta un criterio de selección de cuantización basado en la tasa de coincidencia del token top-1 frente a la referencia FP16 medida con `llama-perplexity --kl-divergence`. Según esos datos, Q5_K_M alcanza un 96,912 ± 0,271 % de coincidencia top-1 (por encima del umbral del 95 %), mientras que Q4_K_M se queda en un 94,53 ± 0,36 % y Q8_0 sube a un 98,85 ± 0,17 %. Se ofrecen además mediciones de rendimiento en el dispositivo objetivo (prefill y decodificación en tokens por segundo).

El modelo subyacente, Qwen2.5-Coder-7B-Instruct, es un transformer denso de 7.000 millones de parámetros orientado a generación de código e instrucciones, con licencia Apache 2.0. La tarjeta está pensada para desarrolladores que despliegan modelos locales en hardware AMD Strix Halo mediante la pila HRX/Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-7B-Instruct); el paquete es una tarjeta Loom con programas `.loom` y `model.json` |
| Parametros totales | 7.000 millones (7B, según el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF; esta tarjeta usa Q5_K_M (5,07 GB). El autor compara también Q8_0 (8,10 GB), Q4_K_M (4,68 GB) y FP16 (15,24 GB) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos no incluidos en el repositorio; se descargan del repo upstream `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF`, revisión `13fb94bf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.000 millones de parámetros de la familia Qwen2.5-Coder, afinado para instrucciones. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen y no aparecen en esta ficha.

Lo específico de esta publicación es el empaquetado Loom: los programas `.loom` derivan de `loom-fun/bartowski-Qwen2.5-7B-Instruct-loom@7a755e3f` con el checkpoint re-apuntado al modelo Coder. La selección de cuantización se justifica con una medición de divergencia KL frente a FP16 sobre 16 ventanas de 512 tokens de `wikitext-2-raw`, usando `llama-perplexity --kl-divergence` en CPU (`-ngl 0 -t 4`). El autor fija como criterio el uso de la cuantización más pequeña que supere el 95 % de coincidencia top-1 con margen de al menos un error estándar; Q5_K_M lo cumple con 96,912 ± 0,271 % (7,0 errores estándar por encima del umbral).

## Capacidades

- Generación de texto y de código, con el modelo base afinado para instrucciones.
- Razonamiento y matemáticas según las capacidades del modelo base Qwen2.5-Coder-7B-Instruct (no se detallan en la información proporcionada).
- Ejecución en la ruta Loom sobre GPU AMD HRX (Strix Halo, gfx1151) mediante `loom-serve`, con preset `chat`.
- Compatibilidad con el flujo de trabajo GGUF y con la ruta de referencia llama.cpp-HRX, que el autor usa como comparación.
- Modo "thinking" mencionado en la puerta de calidad (se evalúa con thinking off y on en la representación de prompts), aunque no se describe en detalle.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Despliegue local de asistencia de código en un equipo con AMD Ryzen AI Max+ 395: `loom-serve` con el preset `chat` permite servir el modelo en la GPU integrada con una tasa de decodificación de 41,55 tok/s (greedy, 300 tokens) y prefill de 1.911,6 tok/s, suficiente para autocompletado y chat interactivo en local.
- Evaluación comparativa de cuantizaciones: el paquete sirve de referencia reproducible para medir el impacto de Q5_K_M frente a Q8_0 y Q4_K_M en coincidencia top-1 y KLD, útil en equipos que deciden qué cuantización desplegar.
- Integración en pipelines de CI con verificación de integridad: `loom-fetch` descarga los pesos de la revisión fijada y comprueba el SHA-256, lo que permite reproducibilidad en entornos de pruebas automatizadas.
- Servicio de chat con contexto de hasta 2k tokens: las mediciones muestran decodificación estable (39,39 tok/s tras un prompt de ~2k) y prefill de 1.901,7 tok/s, adecuado para conversaciones multi-turno moderadas.
- Comparación de rutas de ejecución (Loom frente a llama.cpp-HRX): el autor documenta TTFT de 43,74 ms en Loom frente a 64,14 ms en la ruta de referencia, útil para seleccionar la ruta de despliegue en hardware AMD.
- Experimentación con la pila HRX/Loom: desarrolladores que quieran validar `hrx-loom` 0.3.0 y el formato de tarjetas Loom disponen de un ejemplo completo con mediciones y puerta de calidad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se incluyen mediciones de calidad de cuantización y de rendimiento en el dispositivo objetivo:

| Paquete | Tamano | KLD medio vs FP16 | Coincidencia top-1 |
|---|---|---|---|
| FP16 (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| Q5_K_M (esta tarjeta) | 5,07 GB | 0,004532 | 96,912 ± 0,271 % |
| Q8_0 | 8,10 GB | 0,0004 | 98,85 ± 0,17 % |
| Q4_K_M | 4,68 GB | 0,0133 | 94,53 ± 0,36 % |

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q5_K_M (esta tarjeta) | greedy, sin drafter | 41,55 | 39,39 | 1.911,6 | 1.901,7 |
| Q8_0 | greedy, sin drafter | 27,84 | 27,00 | 1.813,5 | 1.935,0 |

Medido en AMD Ryzen AI Max+ 395 (gfx1151) con `loom-benchmark perf.py` y hrx-loom 0.3.0, preset `chat`, el 16-12-2026.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta; la tarjeta de la que deriva también lista dispositivos gfx1201, no re-medidos aquí.
- VRAM estimada: el archivo Q5_K_M ocupa 5,07 GB en disco; se requiere memoria unificada suficiente para pesos y contexto (no se especifica la VRAM mínima exacta).
- GPU recomendadas: la ruta Loom está pensada para GPUs AMD HRX; no se documenta compatibilidad con NVIDIA A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en el SoC Strix Halo objetivo; no se confirma en otras GPU de consumo.
- Opciones de despliegue: `hrx-loom` 0.3.0 (`loom-fetch` y `loom-serve`), con ruta de referencia llama.cpp-HRX; los pesos GGUF son compatibles con llama.cpp.
- Latencia y throughput: TTFT de 43,74 ms (43,2-45,7) en Loom frente a 64,14 ms (43,8-85,6) en llama.cpp-HRX; pp512 de 1.515,4 tok/s frente a 1.754,26 tok/s; tg128 de 46,9 tok/s frente a 46,26 tok/s; tg a 4k de 43,34 tok/s frente a 34,87 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (esta tarjeta, Q5_K_M Loom) | 7B | No disponible | Apache 2.0 | Hugging Face, requiere hardware AMD HRX para la ruta Loom |
| Qwen2.5-Coder-7B-Instruct (GGUF upstream) | 7B | No disponible | Apache 2.0 | Hugging Face, ejecutable con llama.cpp en múltiples plataformas |
| Qwen2.5-7B-Instruct (base de la que derivan los programas Loom) | 7B | No disponible | Apache 2.0 | Hugging Face |

La diferencia principal entre esta tarjeta y el GGUF upstream no está en el modelo, sino en el empaquetado y las mediciones de la ruta Loom. No se dispone de datos comparativos con otros modelos de código de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están en este repositorio: `loom-fetch` los descarga del repositorio upstream en la revisión `13fb94bf` y verifica el SHA-256; sin ese paso el paquete no es funcional.
- La tarjeta está limitada a AMD Ryzen AI Max+ 395 (gfx1151); no se ha re-medido en gfx1201 ni en otras GPU.
- Q5_K_M no es la cuantización de mayor fidelidad: la coincidencia top-1 es del 96,912 %, inferior al 98,85 % de Q8_0; para tareas sensibles a la precisión puede preferirse Q8_0 a costa de mayor tamaño (8,10 GB) y menor velocidad (27,84 tok/s frente a 41,55 tok/s).
- La ruta Loom no devuelve logprobs, por lo que la KLD no se mide en esa ruta; la puerta de calidad se basa en coincidencia de texto con un árbitro en CPU.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- Riesgo de alucinación y limitaciones de contexto no se detallan en la información proporcionada; aplíquense las advertencias generales del modelo base Qwen2.5-Coder-7B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio HRX/Loom: https://github.com/ROCm/hrx-system
- Tarjeta de la que derivan los programas: https://huggingface.co/loom-fun/bartowski-Qwen2.5-7B-Instruct-loom
- Perfil del autor de las tarjetas Loom: https://huggingface.co/loom-fun
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
