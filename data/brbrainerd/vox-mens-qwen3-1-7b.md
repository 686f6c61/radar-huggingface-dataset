# brbrainerd/vox-mens-qwen3-1.7b

## Resumen

vox-mens-qwen3-1.7b es un adaptador QLoRA publicado por brbrainerd sobre el modelo base Qwen/Qwen3-1.7B, orientado a la generación de código en Vox, un lenguaje de programación propio del ecosistema Vox Lang. Forma parte de la familia "Vox Mens", una línea de adaptadores de distintos tamaños (de 0,8B a 27B) entrenados para que modelos generalistas produzcan código Vox sintácticamente válido y semánticamente correcto. El adaptador se distribuye como un checkpoint PEFT compatible con la librería `vox`, con pesos en formato de adaptador (no safetensors completos) sobre el pin del modelo base `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.

El modelo resuelve un problema muy concreto: los LLM generalistas no conocen Vox y fallan al generar programas que parseen correctamente. Según la model card, el Qwen3-1.7B base no consigue parsear los ejemplos de referencia (`page_index` falla con 2 errores, `humaneval_vox_043_triangle_valid` con 6), mientras que el adaptador los resuelve. Está pensado para equipos que trabajan con el lenguaje Vox y necesitan asistencia de código en local, sobre portátiles y GPUs de consumo con presupuesto de memoria ajustado.

La relevancia actual del modelo es limitada: el propio autor lo marca como **superseded** (sustituido) por la línea Vox Mens Qwen3.5 / Qwen3.8, y lo conserva únicamente por compatibilidad hacia atrás y para *fallback pulls*. No obstante, sigue siendo útil como referencia de adaptación de bajo coste y como ejemplo de especialización de un modelo de 1,7B en un lenguaje de dominio específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) + adaptador QLoRA |
| Parámetros totales | 1,7B (modelo base); el adaptador añade un número no especificado de parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen3-1.7B) |
| Tipos de cuantización | no disponible (el adaptador se distribuye sin cuantizar; la cuantización depende del base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador PEFT/QLoRA (librería `vox`); no safetensors completos |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, mediante QLoRA (cuantización del base + adaptadores de bajo rango). El entrenamiento especializa el modelo en el "spoke" `vox-lang` dentro de la arquitectura hub-and-spoke de Vox Mens: el modelo base actúa como hub generalista y el adaptador como spoke especializado en el lenguaje Vox. La model card indica que el adaptador ha superado el *gate* de calidad (`gate-passed`) y que el pico de memoria medido durante el entrenamiento fue de 19.968 MiB (`peak_source: run_summary`), aunque no se ha medido una cifra de memoria de servicio.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El autor referencia un corpus verificado (`vox-foundation/vox-mens-data-vox-lang`) y un conjunto de evaluación (`vox-foundation/vox-mens-eval-vox-lang-bench`) como artefactos públicos del ecosistema. La innovación técnica principal es la especialización de un modelo pequeño en un DSL propietario, con evaluación mediante un banco held-out de 52 ítems y comprobaciones de regresión en modo *thinking*.

## Capacidades

- Generación de código en Vox: componentes, funciones, acciones y estructuras del lenguaje (`component`, `fn`, `view`, `heading`, etc.).
- Corrección de errores de compilación en una sola pasada (*one-pass fixes* para diagnósticos del compilador).
- Generación de archivos únicos (*single-file generation*), adecuada para tareas acotadas.
- Razonamiento en modo *thinking* (heredado de Qwen3), con comprobaciones de regresión en GSM8K, MATH500 y un benchmark propio `vox_think`.
- Generación de texto general en inglés (pipeline `text-generation`).
- No se documenta soporte de *tool calling*, *function calling*, agentes multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés (`language: en`).

## Casos de uso

- **Asistencia de código Vox en el editor**: el adaptador completa y corrige fragmentos de Vox en tiempo real sobre un portátil, gracias a que el modelo base de 1,7B cabe en GPUs de consumo y el adaptador es ligero (repo de 0,3 GB). Es adecuado para autocompletado de componentes y funciones.
- **Corrección automática de errores de compilación**: dado un diagnóstico del compilador Vox, el modelo propone un parche en una sola pasada. La model card documenta explícitamente esta capacidad como *one-pass fixes for compiler diagnostics*.
- **Generación de componentes de interfaz**: a partir de una descripción en lenguaje natural, el modelo produce componentes Vox con `view`, `heading`, `button`, etc. El ejemplo `page_index` de la model card muestra este flujo de extremo a extremo.
- **Traducción de ejercicios tipo HumanEval a Vox**: el adaptador resuelve problemas algorítmicos (p. ej. validación de triángulos) en sintaxis Vox, útil para generar material docente o tests de regresión del propio lenguaje.
- **Fallback en pipelines de CI**: al estar marcado como *superseded* pero preservado para *fallback pulls*, puede usarse como respaldo cuando los modelos más recientes de la línea Vox Mens no estén disponibles o fallen en entornos con poca memoria.
- **Prototipado local sin GPU dedicada**: con 1,7B de parámetros y un adaptador de 0,3 GB, es viable en estaciones de trabajo modestas para experimentar con el lenguaje Vox antes de escalar a modelos mayores de la familia.
- **Investigación sobre especialización de modelos pequeños**: sirve como caso de estudio reproducible de QLoRA sobre un DSL, con banco de evaluación y corpus publicados por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados externamente, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de código Vox | Vox held-out bench (52 ítems) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,2692 |
| Regresión de razonamiento (thinking) | gsm8k_think (128 ítems) | accuracy | 0,7578 |
| Regresión de razonamiento (thinking) | math500_think (128 ítems) | accuracy | 0,4531 |
| Regresión de razonamiento (thinking) | vox_think (128 ítems) | accuracy | 0,6328 |

La model card añade que, de los 52 ítems del banco held-out, el adaptador arregla 12 y rompe 1 respecto al modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma medida. El autor indica que el pico de entrenamiento fue de 19.968 MiB y que no se ha medido una cifra de servicio. Como referencia orientativa, un modelo de 1,7B en FP16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache.
- **GPU recomendadas**: el autor lo describe como "un escalón pequeño para portátiles y GPUs de escritorio con presupuesto de memoria modesto". No se listan modelos concretos.
- **¿Cabe en GPU de consumo?**: sí, según la propia model card; está diseñado para ese rango. No se especifican modelos exactos (RTX 3060, 4060, 4090, etc.).
- **Opciones de despliegue**: la librería declarada es `vox`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible. El adaptador requiere cargar el base Qwen3-1.7B en el pin `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Estado |
|---|---|---|---|---|---|
| vox-mens-qwen3-1.7b | 1,7B + adaptador | no disponible | Código Vox | apache-2.0 | Superseded |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Generalista | apache-2.0 | Activo |
| Vox Mens Qwen3.5 / Qwen3.8 (0,8B–27B) | 0,8B–27B | no disponible | Código Vox | no disponible | Activo (sucesor) |

El modelo base Qwen3-1.7B es la referencia directa: el adaptador mejora la generación de código Vox a costa de un pequeño riesgo de regresión (rompe 1 de 52 ítems). La línea sucesora Vox Mens Qwen3.5 / Qwen3.8 es la alternativa recomendada por el propio autor para nuevos despliegues. No se dispone de datos de benchmarks comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Modelo superseded**: el autor lo marca explícitamente como sustituido por la línea Vox Mens Qwen3.5 / Qwen3.8; se conserva solo por compatibilidad y *fallback*.
- **Idioma**: solo inglés (`language: en`); no se garantiza calidad en castellano ni en otros idiomas.
- **Especialización estrecha**: entrenado para el lenguaje Vox; su utilidad fuera de ese DSL es limitada y puede degradar el rendimiento generalista respecto al base.
- **Riesgo de regresión**: el adaptador rompe 1 de los 52 ítems del banco held-out, por lo que no es una mejora estrictamente monótona.
- **Benchmarks no verificados**: todos los resultados del `model-index` tienen `verified: false`; provienen del propio autor y no de una evaluación independiente.
- **Formato de pesos**: se distribuye como adaptador, no como safetensors completos; requiere cargar el base Qwen3-1.7B en el pin exacto indicado, lo que añade complejidad operativa.
- **Licencia**: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B, que también es apache-2.0.
- **Sesgos y alucinación**: no se documentan análisis específicos de sesgo ni tasas de alucinación en la información disponible; al ser un modelo pequeño y especializado, se recomienda validación humana en producción.

## Enlaces

- Hugging Face: https://huggingface.co/brbrainerd/vox-mens-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Índice Vox Mens: https://huggingface.co/vox-foundation/vox-mens-index
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground
- Suite de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Corpus de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Referencia de modelos Mens: https://voxlang.org/reference/mens-models/
