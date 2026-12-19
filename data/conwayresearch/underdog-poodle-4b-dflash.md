# ConwayResearch/Underdog-Poodle-4B-DFlash

## Resumen

Underdog-Poodle-4B-DFlash es un modelo borrador (*draft model*) para decodificación especulativa, desarrollado por ConwayResearch (Loyal AI) como complemento de Underdog Poodle 4B. No es un modelo de lenguaje autónomo: se sirve junto a Poodle y propone hasta 15 tokens por paso, que el modelo principal verifica en una única pasada de *forward*. Como el modelo principal acepta o rechaza cada token propuesto, la distribución de salida se mantiene idéntica a la de Poodle sin borrador.

Arquitectónicamente es un transformer de seis capas decoder de estilo Qwen3, con tamaño oculto de 2560, cinco capas con ventana deslizante de 4096 tokens y una de atención completa. Tiene unos 634M de parámetros en bf16 y carece de tabla de embeddings y de cabeza de salida propias: reutiliza las de Poodle y lee sus estados ocultos en las capas 1, 5, 9, 13, 17, 21, 25 y 29, rellenando un bloque de 16 posiciones enmascaradas en una sola pasada.

Su relevancia radica en la ganancia de rendimiento: con una única petición en una H100 80GB y vLLM 0.31, acelera Poodle entre 1,8x y 4,2x según la carga de trabajo, con las mayores mejoras en llamadas a herramientas y turnos de agente. La licencia CC BY-NC 4.0 restringe el uso comercial sin acuerdo aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Qwen3, 6 capas (5 con ventana deslizante de 4096 tokens, 1 con atención completa), hidden size 2560 |
| Parametros totales | 634.425.856 (~634M) en bf16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; ventana deslizante de 4096 tokens en 5 de las 6 capas |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC 4.0 (uso comercial requiere licencia aparte) |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El borrador emplea seis capas decoder de estilo Qwen3 con tamaño oculto de 2560. Cinco capas usan atención con ventana deslizante de 4096 tokens y una usa atención completa. No dispone de tabla de embeddings ni de cabeza de salida propias: toma prestadas las de Underdog Poodle 4B. Lee los estados ocultos de Poodle en las capas 1, 5, 9, 13, 17, 21, 25 y 29, y rellena un bloque de 16 posiciones enmascaradas en una sola pasada (block size 16). El mecanismo se denomina DFlash y se integra en vLLM como método de decodificación especulativa.

El modelo se construye sobre z-lab/Qwen3.5-4B-DFlash y Qwen3.5-4B del equipo Qwen, ambos con licencia Apache 2.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo propone hasta 15 tokens por paso, que Poodle verifica en una única pasada de *forward*.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone hasta 15 tokens por paso que el modelo principal verifica.
- Preservación de la distribución de salida: Poodle acepta o rechaza cada token propuesto, por lo que las salidas mantienen la misma distribución que sin borrador.
- Aceleración de cargas de trabajo con herramientas y agentes: las mayores ganancias se observan en llamadas a herramientas (BFCL) y episodios multi-turno con herramientas.
- Integración con vLLM 0.31 o superior mediante `speculative-config` con método `dflash`.
- Compatibilidad con parsers de tool calling (`qwen3_coder`) y de razonamiento (`qwen3`) del modelo principal.
- No dispone de capacidades propias de generación, visión, audio ni multilingüismo: depende completamente de Poodle.

## Casos de uso

- Despliegue de agentes multi-turno con herramientas: el borrador acelera los episodios de agente con herramientas de 210 a 462 tokens/s en una H100, un 2,2x, lo que reduce la latencia percibida en flujos de agente con múltiples llamadas encadenadas.
- Servicio de llamadas a funciones (BFCL): con 621 tokens/s frente a 213 sin borrador (2,9x), es adecuado para aplicaciones que resuelven muchas llamadas a herramientas por segundo, como asistentes de automatización de tareas.
- Generación de código en producción: alcanza 925 tokens/s en HumanEval (4,2x), útil en pipelines de CI/CD donde se generan parches o tests de forma iterativa.
- Razonamiento matemático: con 677 tokens/s en GSM8K (3,0x), acelera asistentes de resolución de problemas paso a paso con modo de razonamiento activado.
- Evaluación y benchmarking de prompts: en IFEval logra 451 tokens/s (2,0x), lo que reduce el tiempo de ejecución de suites de evaluación de instrucciones.
- Chat conversacional de baja latencia: en MT-Bench alcanza 395 tokens/s (1,8x), adecuado para aplicaciones interactivas de un solo usuario donde prima el tiempo hasta el primer token y la velocidad de salida.
- Servicio de alta concurrencia: con 32 peticiones en vuelo y `num_speculative_tokens` fijado en 7, el borrador promedia 4,20 tokens aceptados por paso de verificación en episodios de agente, 6,01 en BFCL y 3,98 en IFEval, lo que mejora el throughput total frente a 15 tokens por paso.

## Benchmarks y rendimiento

Rendimiento medido en una H100 80GB con vLLM 0.31, una única petición, modo de razonamiento activado, temperatura 0.6, top_p 0.95, top_k 20, hasta 2048 tokens de salida y 12 prompts por carga de trabajo. Valores en tokens de salida por segundo.

| Carga de trabajo | Sin borrador | Cabeza MTP integrada (3 tokens) | Qwen3.5-4B-DFlash (15 tokens) | Este borrador (15 tokens) |
|---|---|---|---|---|
| Episodios de agente multi-turno con herramientas | 210 | 386 | 350 | 462 (2,2x) |
| Llamadas a herramientas BFCL | 213 | 455 | 456 | 621 (2,9x) |
| IFEval | 222 | 404 | 376 | 451 (2,0x) |
| GSM8K | 222 | 460 | 655 | 677 (3,0x) |
| HumanEval | 222 | 499 | 950 | 925 (4,2x) |
| MT-Bench | 222 | 380 | 401 | 395 (1,8x) |

Con 32 peticiones en vuelo, tokens aceptados por paso de verificación: 4,20 en episodios de agente, 6,01 en BFCL y 3,98 en IFEval, frente a 3,33, 4,22 y 3,84 de Qwen3.5-4B-DFlash. Con esa carga, proponer 7 tokens por paso da más throughput total que 15.

## Requisitos de hardware

- VRAM estimada: unos 1,6 GB para los pesos del borrador en bf16 (tamaño del repo), más la memoria del modelo principal Underdog Poodle 4B y el overhead de vLLM.
- GPU recomendadas: H100 80GB para los datos de rendimiento publicados. No se especifican requisitos para otras GPU.
- GPU de consumo: no disponible; el borrador es ligero (~634M de parámetros), pero depende del modelo principal de 4B y de vLLM.
- Despliegue: vLLM 0.31 o superior con `speculative-config` y método `dflash`. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,8x a 4,2x de aceleración con una petición en H100; con 32 peticiones en vuelo se recomienda `num_speculative_tokens` de 7 para maximizar throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tokens/s, H100, 1 petición) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underdog-Poodle-4B-DFlash | ~634M | Ventana deslizante 4096 en 5 de 6 capas | 395-925 según carga | CC BY-NC 4.0 | Hugging Face |
| z-lab/Qwen3.5-4B-DFlash | No disponible | No disponible | 350-950 según carga | Apache 2.0 | Hugging Face |
| Cabeza MTP integrada en Poodle | No disponible | No disponible | 380-499 según carga | No disponible | Integrada en Poodle |

Frente a Qwen3.5-4B-DFlash, este borrador es entre un 32% y un 36% más rápido en llamadas a herramientas y turnos de agente, aunque ligeramente inferior en HumanEval (925 frente a 950 tokens/s) y MT-Bench (395 frente a 401). Frente a la cabeza MTP integrada de 3 tokens, la mejora es mayor en todas las cargas de trabajo.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere servir Underdog Poodle 4B junto a él; no puede usarse solo.
- Licencia CC BY-NC 4.0: el uso comercial está prohibido sin licencia separada (contacto: license@conway.tech).
- Idiomas soportados no disponibles; las capacidades lingüísticas dependen íntegramente de Poodle.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto propias.
- El rendimiento publicado se limita a una H100 80GB con vLLM 0.31; no hay datos para otras GPU ni para otros motores de inferencia.
- Con alta concurrencia, usar 15 tokens por paso puede reducir el throughput frente a 7 tokens por paso.
- Requiere vLLM 0.31 o superior y `custom_code`; no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Depende de las capas y estados ocultos de Poodle: cambios en el modelo principal pueden invalidar el borrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Poodle-4B-DFlash
- Modelo principal Underdog Poodle 4B: https://huggingface.co/ConwayResearch/Underdog-Poodle-4B
- Modelo base z-lab/Qwen3.5-4B-DFlash: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Sitio de Loyal AI: https://loyal.ai/
- Contacto de licencia comercial: license@conway.tech
