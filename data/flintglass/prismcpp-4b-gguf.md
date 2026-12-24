# flintglass/PrismCpp-4B-GGUF

## Resumen

PrismCpp-4B-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) del modelo PrismCpp-4B, un ajuste fino (LoRA) del base Qwen/Qwen3.5-4B desarrollado por el usuario flintglass. Está especializado en generación de código C++20 moderno con verificación de compilación estricta: cada solución del corpus de entrenamiento se validó con GCC `g++` usando `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -D_GLIBCXX_DEBUG`.

El modelo resuelve el problema de que los LLM generalistas producen código C++ que no compila sin warnings o falla en tiempo de ejecución bajo sanitizadores. Según la model card, el ajuste eleva el Pass@1 en su conjunto de test duro (n=500) del 0,60% del base al 52,00%, con una tasa de compilación sin warnings del 8,4% al 75,2%. Con 4.205.751.296 parámetros y cuantización Q4_K_M de 2,55 GB, es desplegable en hardware de consumo mediante llama.cpp u Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajuste LoRA) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador PEFT LoRA sobre el corpus sintético flintglass/PrismCpp-Hard-Corpus (3.200 muestras de entrenamiento, 300 de validación y 500 de test duro reservado). La selección de checkpoint se realizó exclusivamente sobre validación (`best_epoch=2`). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el pipeline de verificación: cada solución se compila y ejecuta en vivo con GCC `g++` en modo C++20 con `-Werror`, UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`) y `_GLIBCXX_DEBUG`, tanto frente a tests visibles como a tests ocultos adversariales. El corpus se sintetizó mediante profesores Apache-2.0 y el resultado se distribuye íntegramente bajo Apache-2.0.

## Capacidades

- Generación de código C++20 moderno orientado a headers pure-STL.
- Producción de código que compila sin warnings bajo `-Wall -Wextra -Werror`.
- Código robusto frente a UBSan y `_GLIBCXX_DEBUG` en los tests evaluados.
- Razonamiento de sistemas: estructuras lock-free, ring buffers, utilidades de bajo nivel.
- Reducción de verbosidad: el modelo genera de media 895,5 tokens frente a los 947,5 del base en el test duro.
- Conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de headers C++20 en producción: el modelo está entrenado específicamente para emitir código que supera `-Werror` y UBSan, lo que reduce el ciclo de revisión en pipelines de CI con compilación estricta.
- Asistente de refactorización de utilidades de bajo nivel: ring buffers, colas lock-free o contenedores STL personalizados, aprovechando que el corpus cubre ese tipo de componentes.
- Generación de tests unitarios con sanitizadores: el modelo puede producir casos que se ejecutan bajo UBSan y `_GLIBCXX_DEBUG`, alineado con el pipeline de verificación usado en entrenamiento.
- Autocompletado en IDE para proyectos C++20: con 2,55 GB en Q4_K_M puede correr localmente con llama.cpp u Ollama en un portátil con GPU de consumo.
- Revisión automática de código C++: detección de patrones que provocarían warnings o comportamiento indefinido en compilación estricta.
- Docencia y formación en C++ moderno: generación de ejemplos verificables que compilan sin warnings, útil para material didáctico.
- Prototipado rápido de librerías header-only: el modelo produce código pure-STL autocontenido, adecuado para esbozar componentes antes de integrarlos en un proyecto CMake.

## Benchmarks y rendimiento

Resultados del `hard_test` (n=500) reportados en la model card del adaptador base (PrismCpp-4B). La cuantización GGUF Q4_K_M no publica métricas propias; se asume comportamiento cercano al adaptador original.

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| PrismCpp-4B (4B) | 52,00% | 75,2% | 66,6% | 52,0% | 895,5 |
| DeepSeek-V3.2 | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Qwen/Qwen3.5-4B (base) | 0,60% | 8,4% | 2,2% | 0,6% | 947,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB de pesos en Q4_K_M más overhead de contexto (estimación típica de 3 a 4 GB en total para contextos moderados).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema (el modelo es pequeño).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismCpp-4B-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/PrismCpp-4B-GGUF:Q4_K_M`). vLLM y TGI no están confirmados para este repo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Cpp20 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCpp-4B-GGUF | 4,2B | no disponible | 52,00% (adaptador) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 0,60% | Apache-2.0 | HF |
| Qwen3.8-27B | 27B | no disponible | 29,40% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 45,80% | no disponible | no disponible |

PrismCpp-4B supera en el test duro a modelos mucho mayores (27B y 35B-A3B) en la tarea específica de C++20 verificado, a costa de estar especializado en un dominio estrecho.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para C++20 pure-STL header-only; proyectos multi-TU con CMake y librerías C++ de terceros quedan fuera de la distribución evaluada.
- La evaluación se hizo sobre corpus sintético; el rendimiento en código real de producción puede diferir.
- Los benchmarks provienen del adaptador LoRA original, no de la cuantización Q4_K_M; la cuantización puede degradar ligeramente los resultados.
- Riesgo de alucinación en APIs de terceros o bibliotecas no cubiertas por el corpus.
- Idiomas soportados no documentados; el uso fuera de inglés/código no está garantizado.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-4B.
- El repo no reporta descargas ni likes; es un modelo recién publicado sin validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCpp-4B-GGUF
- Adaptador LoRA fuente: https://huggingface.co/flintglass/PrismCpp-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
