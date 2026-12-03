# AtomicChat/Qwen3.8-Flash-Next-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 176.943.899.520 parámetros totales, desarrollado por Qwen (Alibaba) y publicado como pesos abiertos. Según la model card del cuantizador, se trata de la primera release de pesos abiertos de la arquitectura que hay detrás de Qwen4, lo que lo convierte en una referencia relevante para investigadores que quieren estudiar y desplegar localmente arquitecturas de próxima generación sin depender de APIs propietarias.

El repositorio analizado, `AtomicChat/Qwen3.8-Flash-Next-GGUF`, no contiene el modelo original sino cuantizaciones GGUF generadas por AtomicChat a partir de los pesos oficiales de Qwen, empleando una importance matrix propia y un corpus de calibración público. La innovación más destacable que documenta el autor es la presencia de una tabla de lookup n-gram de aproximadamente 51B parámetros (de los 177B totales) que se lee desde SSD en lugar de residir en memoria, lo que permite ejecutar el modelo en una máquina con 64 GB de RAM unificada.

El modelo es multimodal (texto e imagen), está etiquetado como compatible con endpoints, y su licencia es `qwen-community-1.0`. Con más de 700.000 descargas y un tamaño de repositorio de 242,7 GB, se posiciona como una opción para despliegue local de alta capacidad en hardware de gama alta, no en equipos de consumo convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tabla de lookup n-gram; multimodal |
| Parámetros totales | 176.943.899.520 (176,9B) |
| Parámetros activos | no disponible (la model card indica ~6B de parámetros de expertos tocados por token, dato no confirmado como cifra oficial de activos) |
| Longitud de contexto | no disponible (las mediciones del autor usan 4096 tokens de contexto) |
| Tipos de cuantización | GGUF: `AD-3.84bpw-IQ4_XS-M64`, `AD-4.27bpw-Q4_K_M-M64`, `AD-5.00bpw-Q5_K_M-M64` |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y ruso) |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (tres shards por build; safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) al que se añade un componente poco habitual: una tabla de lookup n-gram de aproximadamente 51B parámetros. El modelo aplica un hash sobre los últimos tres tokens y ese hash apunta a 16 filas de 160 valores cada una, lo que supone unos 2,7 KB por token leídos una vez por forward pass desde una tabla de 39 GB. Los expertos convencionales tocan alrededor de 6B parámetros por token, con un tráfico de gigabytes por token, mientras que la tabla n-gram genera lecturas aleatorias deterministas de aproximadamente 3 MB/s a 36 tok/s, compatibles con NVMe (menos de 100 µs de latencia frente a un presupuesto de 28 ms por token).

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se documenta que las cuantizaciones se generaron con una importance matrix propia sobre un corpus de calibración público, y que las mediciones de calidad se hicieron contra las logits del modelo BF16 de referencia sobre un conjunto neutral reservado de 87 chunks a 4096 de contexto, con una perplejidad BF16 de 4,0445 ± 0,0216. También se menciona un preset de inferencia "Adaptive v2" que ajusta parámetros de decodificación y que, según el autor, mejora la precisión en problemas de aritmética multi-paso a costa de mayor latencia en peticiones cortas.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Razonamiento aritmético multi-paso: el preset Adaptive v2 resuelve problemas GSM8K con cuatro a ocho cálculos en la solución de referencia.
- Procesamiento multimodal: la model card indica explícitamente ejecución "with vision" en el build de 85 GB.
- Capacidad de ejecución local offline mediante llama.cpp y la aplicación Atomic Chat.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración tras una API compatible con OpenAI.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso genérico: no disponible en la información proporcionada (solo se documenta el razonamiento aritmético).
- Capacidades multilingües: no disponible; las pruebas documentadas cubren inglés y ruso en peticiones cortas mixtas.
- Existe una variante sin rechazos (`Qwen3.8-Flash-Next-Uncensored-GGUF`) con builds y un adaptador LoRA sobre estas mismas cuantizaciones.

## Casos de uso

- Despliegue local de un modelo de 177B en estaciones de trabajo Apple Silicon: con el build `AD-4.27bpw` (56,1 GB en memoria y 38,4 GB en SSD) se puede ejecutar el modelo completo en un equipo con 64 GB de memoria unificada, manteniendo la tabla n-gram en disco y aprovechando que los n-gramas frecuentes permanecen en page cache.
- Asistente conversacional con visión en entornos sin conectividad: al ejecutarse íntegramente offline mediante llama.cpp y Atomic Chat, encaja en escenarios con requisitos de confidencialidad donde no se puede enviar datos a una API externa.
- Razonamiento aritmético y resolución de problemas verificables: con el preset Adaptive v2 el autor reporta 192/200 aciertos en GSM8K con soluciones de cuatro a ocho pasos, adecuado para pipelines de validación de cálculos donde la precisión prima sobre la latencia.
- Evaluación e investigación de arquitecturas MoE de próxima generación: al ser la primera release abierta de la arquitectura subyacente a Qwen4, sirve para estudiar el comportamiento de la tabla n-gram y comparar con MoE convencionales.
- Servicio backend con API compatible: la etiqueta `endpoints_compatible` permite exponerlo tras un endpoint estilo OpenAI para aplicaciones existentes, siempre que el hardware soporte el peso en memoria.
- Experimentación con cuantizaciones de bajo bit: los tres builds (3,84, 4,27 y 5,00 bpw) permiten estudiar la degradación de calidad medida como KLD, top-1 coincidente y ratio de perplejidad frente al BF16, útil para calibrar metodologías de cuantización.
- Ajuste fino ligero sobre cuantizaciones: la existencia de un adaptador LoRA en la variante Uncensored demuestra la viabilidad de aplicar LoRA sobre estos GGUF para modificar el comportamiento del modelo sin reentrenar.

## Benchmarks y rendimiento

| Métrica | AD-3.84bpw-IQ4_XS | AD-4.27bpw-Q4_K_M | AD-5.00bpw-Q5_K_M |
|---|---|---|---|
| Memoria en GPU | 45,8 GB | 56,1 GB | 56,1 GB |
| Tamaño en SSD | 39,1 GB | 38,4 GB | 54,4 GB |
| Total | 84,9 GB | 94,5 GB | 110,5 GB |
| KLD medio | 0,2277 | 0,0842 | 0,0837 |
| Coincidencia top-1 | 82,68% | 89,49% | 89,55% |
| Ratio de perplejidad | 1,102 | 1,026 | 1,026 |

Referencia de comparación: logits del modelo BF16 sobre un conjunto neutral reservado de 87 chunks a 4096 de contexto, con perplejidad BF16 de 4,0445 ± 0,0216.

Resultados del preset Adaptive v2 (build AD-4.27bpw):

| Prueba | Configuración stock (1024 tokens) | Preset v2 |
|---|---|---|
| GSM8K, 200 problemas en inglés (4-8 cálculos) | 185/200 en 632,2 s | 192/200 en 448,5 s |
| 200 peticiones cortas mixtas inglés/ruso | 41,1 s | 56,9 s |

Throughput medido: 36 tok/s en un Apple M5 Max con 64 GB de memoria, con visión activada, usando el build de 85 GB.

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks estándar del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 45,8 GB (build 3,84 bpw), 56,1 GB (builds 4,27 y 5,00 bpw) solo para los pesos en memoria; hay que sumar contexto y buffers de cómputo (en la medición del M5 Max, 256 MiB de contexto y 148 MiB de cómputo).
- Almacenamiento: entre 84,9 GB y 110,5 GB totales en SSD según el build, incluyendo la tabla n-gram.
- GPU recomendadas: el autor valida Apple M5 Max con 64 GB de memoria unificada. Para GPUs discretas no hay datos publicados; por capacidad de memoria, un build de 56 GB en memoria requeriría GPUs de 80 GB (A100/H100) o múltiples GPUs de menor tamaño, pero esto no está confirmado en la información disponible.
- ¿Cabe en GPU de consumo? No para el modelo completo: los builds requieren entre 45,8 y 56,1 GB de memoria, por encima de los 24 GB de una RTX 4090. El autor no documenta configuraciones con offloading parcial a GPU de consumo.
- Opciones de despliegue: llama.cpp con soporte para Qwen3.8-Flash-Next (imprescindible una build actualizada), la aplicación Atomic Chat, y cualquier runtime compatible con GGUF que soporte la arquitectura. vLLM, TGI y Ollama no están mencionados en la información disponible.
- Requisito crítico en Apple Silicon: la tabla n-gram debe residir en su propio shard GGUF (`-00003-of-00003.gguf`); si se intercala con tensores de GPU, Metal mapea toda la región y el primer decode falla con `kIOGPUCommandBufferCallbackErrorOutOfMemory`.
- Latencia y throughput: 36 tok/s en M5 Max de 64 GB con el build de 85 GB; lecturas aleatorias de aproximadamente 3 MB/s a ese ritmo, con latencias NVMe inferiores a 100 µs por lectura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | 176,9B | no disponible | qwen-community-1.0 | safetensors | Pesos originales de Qwen |
| Qwen3.8-Flash-Next-GGUF (esta ficha) | 176,9B | no disponible | qwen-community-1.0 | GGUF (3 shards) | Cuantizado por AtomicChat con imatrix propia; 3 builds |
| Qwen3.8-Flash-Next-Uncensored-GGUF | 176,9B | no disponible | no disponible | GGUF + LoRA | Variante sin rechazos del mismo autor |

No se dispone en la información proporcionada de datos de benchmarks estándar ni de especificaciones de contexto que permitan una comparación cuantitativa con modelos de otros desarrolladores de tamaño o categoría similar.

## Limitaciones y advertencias

- Requiere una build de llama.cpp con soporte específico para Qwen3.8-Flash-Next; versiones anteriores no cargarán el modelo.
- En Apple Silicon, el sharding incorrecto de la tabla n-gram provoca fallo de memoria en el primer decode; es obligatorio usar los ficheros tal como se distribuyen.
- El build de 3,84 bpw degrada notablemente la calidad (KLD 0,2277 y solo 82,68% de coincidencia top-1 frente al BF16), por lo que no es recomendable para tareas sensibles a la fidelidad.
- El preset Adaptive v2 mejora la precisión aritmética pero penaliza la latencia en peticiones cortas (56,9 s frente a 41,1 s en el conjunto de prueba), lo que exige elegir configuración según la carga.
- Los datos de calidad solo son comparables entre sí: fueron medidos contra un único corpus neutral de 87 chunks a 4096 de contexto; cifras obtenidas con otra referencia o longitud de contexto no son equiparables.
- No hay información publicada sobre sesgos, tasas de alucinación ni cobertura idiomática oficial; las pruebas documentadas se limitan a inglés y ruso.
- La licencia `qwen-community-1.0` es una licencia comunitaria con condiciones específicas; debe revisarse el texto completo antes de uso comercial.
- El tamaño del repositorio (242,7 GB) y de cada build (hasta 110,5 GB) imponen requisitos de almacenamiento y tiempos de descarga considerables.
- Existe una variante "Uncensored" del mismo autor; su uso en producción conlleva riesgos adicionales de contenido no filtrado y su licencia no está detallada en la información disponible.
- El rendimiento en GPUs discretas no está documentado; las cifras de 36 tok/s corresponden exclusivamente a un Apple M5 Max.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante sin rechazos: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-Uncensored-GGUF
- Corpus de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Aplicación Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_qwen3_8_flash_next&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
