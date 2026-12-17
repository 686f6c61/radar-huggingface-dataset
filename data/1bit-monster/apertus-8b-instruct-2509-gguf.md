# 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF

## Resumen

Este repositorio es un re-host del GGUF cuantizado en Q4_K_M de Apertus-8B-Instruct-2509, un modelo de lenguaje de 8.053.338.176 parámetros desarrollado por Swiss AI (swiss-ai) y publicado originalmente con licencia Apache 2.0. El autor del repositorio, 1bit-MONSTER, no ha realizado la cuantización: redistribuye sin modificar los bytes generados por Unsloth en la revisión `61c32783` de `unsloth/Apertus-8B-Instruct-2509-GGUF`, orientados a su motor de inferencia (1bit engine) sobre hardware Strix Halo.

El interés de esta ficha radica en que el propio autor advierte de que la cuantización Q4_K_M queda por debajo de su umbral de calidad: mide un 84,3 % de coincidencia top-1 (KLD medio de 0,1964) frente al BF16 de referencia, cuando su criterio para una cuantización publicitada es del 95 %. Para uso en producción con requisitos de calidad, el autor recomienda explícitamente recurrir a un Q8_0 o superior del mismo modelo.

Apertus se presenta en la model card como un modelo de Swiss AI con datos de entrenamiento completamente abiertos. Los metadatos del Hub no indican longitud de contexto ni idiomas soportados, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 8B; detalles no incluidos en la información proporcionada) |
| Parametros totales | 8.053.338.176 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, imatrix); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo `Apertus-8B-Instruct-2509-Q4_K_M.gguf`) |

Datos adicionales del repositorio: tamaño del repo de 5,1 GB, 257 descargas, 0 likes, pipeline no disponible, etiquetas `gguf`, `imatrix`, `conversational` y `endpoints_compatible`. Modelo base: `swiss-ai/Apertus-8B-Instruct-2509`.

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, innovaciones como decodificación especulativa o atención lineal) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card del re-host únicamente describe Apertus como el modelo de Swiss AI con datos de entrenamiento completamente abiertos y confirma que la cuantización procede de Unsloth, sin conversión ni modificación posterior por parte de 1bit-MONSTER.

El único dato técnico de entrenamiento o proceso disponible es el de la cuantización: se trata de un Q4_K_M con calibración imatrix, evaluado por el autor frente al BF16 de referencia mediante `llama-perplexity --kl-divergence` (fork `345dbad3c`) con 8 ventanas de 512 tokens sobre wikitext-2 en CPU el 2026-12-16. El resultado, 84,3 % de coincidencia top-1 y KLD medio de 0,1964, se sitúa por debajo del umbral de calidad del 95 % que el propio autor exige.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub y variante Instruct del modelo base).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución mediante llama.cpp y el motor 1bit sobre GPU HRX (Strix Halo).
- Razonamiento, código, matemáticas, tool calling, capacidades de agente, multilingüismo, visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con AMD Ryzen AI Max+ 395 (Radeon 8060S): el autor publica mediciones reales sobre este hardware (28 tok/s de generación con Q4_K_M), lo que lo hace adecuado para asistentes conversacionales locales sin GPU dedicada de datacenter.
- Prototipado rápido de aplicaciones conversacionales con llama.cpp: el formato GGUF permite cargar el modelo con `llama-server` o el motor 1bit (`1bit serve -m ... --device hrx`) sin infraestructura adicional.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas reproducibles (top-1 y KLD frente a BF16) que sirven para decidir entre Q4_K_M y Q8_0 según los requisitos de calidad del proyecto.
- Despliegue en entornos con memoria limitada: con 8,05B de parámetros y un archivo de ~5 GB, cabe en equipos de consumo con 8-16 GB de memoria unificada o VRAM.
- Integración en pipelines de endpoints compatibles: la etiqueta `endpoints_compatible` permite servirlo detrás de APIs compatibles con OpenAI para aplicaciones de chat.
- Base para fine-tuning o destilación posterior: al ser Apache 2.0 y derivar de un modelo de datos de entrenamiento abiertos, es apto para experimentación académica y comercial, aunque para calidad conviene partir del BF16 o de un Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 84,3 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio vs BF16 | 0,1964 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral de calidad del autor | 95 % (no alcanzado) | Criterio propio de 1bit-MONSTER |
| pp512 (prompt processing) | 888 ± 201 tok/s | Ryzen AI Max+ 395, Radeon 8060S, llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| tg128 (generación) | 28 ± 0,4 tok/s | Mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan, retirado) | 1152 tok/s | Medición de 2026-09 |
| tg128 (backend Vulkan, retirado) | 39,7 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- VRAM/memoria estimada: ~5,1 GB para el archivo Q4_K_M; el autor no publica cifras de VRAM pico, pero el tamaño del repo permite inferir que cabe en 8 GB de memoria unificada o VRAM con margen para contexto.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (medido por el autor con `--device HRX0 -ngl 99`). No hay datos publicados para A100, H100 ni RTX 4090 en la información disponible.
- GPU de consumo: sí cabe en GPUs de consumo con 8 GB o más, aunque no se han publicado mediciones específicas para RTX 4090 u otras.
- Opciones de despliegue: llama.cpp (build `5776842df` verificado), motor 1bit (`1bit serve -m Apertus-8B-Instruct-2509-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.) según el formato, aunque no están verificados en la información proporcionada.
- Latencia y throughput: pp512 de 888 ± 201 tok/s y tg128 de 28 ± 0,4 tok/s en Strix Halo con el backend HRX; con el backend Vulkan retirado se midieron 1152 tok/s y 39,7 tok/s respectivamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia directa es el propio modelo base y su versión BF16:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF (Q4_K_M) | 8,05B | no disponible | Apache 2.0 | GGUF | 84,3 % top-1 vs BF16; 28 tok/s tg en Strix Halo |
| unsloth/Apertus-8B-Instruct-2509-GGUF (BF16) | 8,05B | no disponible | Apache 2.0 | GGUF | Referencia de calidad para la medición KLD |
| swiss-ai/Apertus-8B-Instruct-2509 | 8,05B | no disponible | Apache 2.0 | no disponible | Modelo base original |

## Limitaciones y advertencias

- Calidad de cuantización por debajo del umbral del autor: 84,3 % de coincidencia top-1 frente al 95 % exigido; el propio README recomienda usar Q8_0 o superior para calidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo inherente a modelos de 8B sin datos de evaluación publicados.
- Limitaciones de contexto e idioma: no disponibles; los metadatos del Hub no listan idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; no se indican restricciones adicionales.
- Caveats para producción: el repositorio es un re-host sin modificación de bytes; las métricas de rendimiento se midieron en una sola ventana sobre una máquina compartida y con un build concreto de llama.cpp, por lo que pueden no ser reproducibles en otros entornos. El backend Vulkan que dio mejores cifras fue retirado.
- El modelo base no incluye información sobre tool calling, agentes o modo de razonamiento en esta ficha; conviene verificar la model card original de swiss-ai antes de asumir esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/1bit-MONSTER/Apertus-8B-Instruct-2509-GGUF
- Modelo base: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- Cuantización original de Unsloth: https://huggingface.co/unsloth/Apertus-8B-Instruct-2509-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
