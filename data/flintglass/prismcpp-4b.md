# flintglass/PrismCpp-4B

## Resumen

PrismCpp-4B es un adaptador LoRA PEFT (Wave 50) desarrollado por flintglass que convierte el modelo base Qwen/Qwen3.5-4B en un especialista en programación de sistemas en C++20 moderno. El adaptador se ha entrenado exclusivamente sobre el corpus sintético flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido), donde cada solución se verifica en vivo con GCC `g++` usando `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, además de tests unitarios adversarios ocultos.

El resultado es un salto notable en la tasa de compilación sin avisos y en la tasa de aprobación Pass@1 bajo el conjunto de banderas estricto: del 0,60% del base idéntico al 52,00% del adaptador entrenado, con una reducción del 5,5% en tokens de salida medios. Con solo 4B de parámetros, el modelo se sitúa por encima de DeepSeek-V3.2 y Qwen3.8-27B en esta tarea concreta, lo que lo hace relevante para pipelines de generación de código C++ con verificación de compilador en entornos con recursos limitados.

El repositorio principal aloja únicamente el adaptador LoRA (0,2 GB, `adapter_model.safetensors`); para inferencia local autónoma con llama.cpp u Ollama existe una versión GGUF Q4_K_M de 2,55 GB publicada aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) + adaptador LoRA PEFT |
| Parametros totales | 4B (heredados del base; el adaptador LoRA añade un subconjunto reducido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GB) en el repo hermano PrismCpp-4B-GGUF; adaptador en safetensors sin cuantizar |
| Idiomas soportados | no disponible (el corpus de entrenamiento es C++20; el base Qwen3.5-4B es multilingüe pero no se documenta el alcance tras el fine-tuning) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (`adapter_model.safetensors`); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros. El adaptador se entrenó sobre el dataset flintglass/PrismCpp-Hard-Corpus, compuesto por 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido (`hard_test`). La selección de checkpoint se hizo estrictamente sobre validación (`best_epoch=2`), sin usar el conjunto de test para elegir el modelo.

La particularidad del entrenamiento es la verificación por compilador: cada solución se compila y ejecuta en vivo con GCC `g++` bajo C++20 con `-Werror`, UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`) y `_GLIBCXX_DEBUG`, y se evalúa contra tests unitarios visibles y tests adversarios ocultos. El corpus se sintetizó con profesores Apache-2.0, de modo que toda la cadena de datos y pesos es Apache-2.0. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de código C++20 moderno: soluciones compilables sin avisos bajo `-Wall -Wextra -Werror`.
- Cumplimiento de UBSan y `_GLIBCXX_DEBUG`: el modelo aprende a evitar comportamiento indefinido y errores de contenedores STL.
- Razonamiento de sistemas: gestión de memoria, plantillas, contenedores STL, algoritmos y utilidades de cabecera.
- Generación de cabeceras C++20 puras con STL estándar (el dominio evaluado).
- Capacidades heredadas del base Qwen3.5-4B (generación de texto, razonamiento general, multilingüismo) no se documentan tras el fine-tuning.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo thinking o capacidades de visión/audio: no disponible.

## Casos de uso

- Generación de utilidades C++20 en CI/CD: el modelo produce cabeceras STL compilables con `-Werror` y UBSan, lo que permite integrarlo en un pipeline que compile y ejecute tests unitarios antes de aceptar el código generado.
- Autocompletado de funciones de sistemas en editores: gracias a su ventana de contexto (no documentada pero heredada del base) y a su entrenamiento en C++20, puede sugerir implementaciones de algoritmos, contenedores y plantillas en el IDE.
- Reparación de código que falla bajo UBSan: el modelo se entrenó con ejemplos verificados por sanitizers, por lo que es adecuado para reescribir fragmentos que disparan comportamiento indefinido.
- Generación de tests unitarios C++: puede producir casos de prueba para funciones de sistemas, aprovechando el patrón de verificación visible/oculta del corpus.
- Migración de código C++ a C++20: reescritura de construcciones antiguas a características modernas (concepts, ranges, constexpr) con verificación de compilador.
- Educación y formación en C++ de sistemas: el modelo puede explicar y generar ejemplos que compilan limpiamente, útil en entornos docentes con requisitos estrictos de compilación.
- Prototipado local en máquinas sin GPU de gama alta: la versión GGUF Q4_K_M de 2,55 GB cabe en portátiles y estaciones con 4-8 GB de VRAM o incluso CPU, permitiendo generación de C++ offline.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500), con el mismo conjunto de banderas estrictas para todos los modelos:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| PrismCpp-4B (4B) | 52,00% | 75,2% | 66,6% | 52,0% | 895,5 |
| DeepSeek-V3.2 | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Qwen3.8-27B | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |
| Base idéntico (Qwen/Qwen3.5-4B) | 0,60% | 8,4% | 2,2% | 0,6% | 947,5 |

Métricas agregadas del adaptador frente al base: Pass@1 de 0,60% a 52,00% (+51,40 puntos), tasa de compilación sin avisos de 8,4% a 75,2% y reducción del 5,5% en tokens de salida medios (947,5 a 895,5). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-4B en FP16 ocupa aproximadamente 8-9 GB; en cuantización Q4_K_M (GGUF de 2,55 GB) cabe en torno a 3-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o más para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4); para Q4_K_M basta una GPU con 4 GB (GTX 1650, RTX 3050) o incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer actuales con la versión GGUF Q4_K_M; en FP16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp y Ollama con el repo hermano PrismCpp-4B-GGUF; transformers + peft para cargar el adaptador sobre el base; vLLM y TGI son compatibles con el base pero no se documenta el soporte del adaptador LoRA en esas plataformas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Cpp20 Pass@1 | Zero-Warn | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismCpp-4B | 4B | no disponible | 52,00% | 75,2% | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0,60% | 8,4% | Apache-2.0 | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 45,80% | 73,4% | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 29,40% | 50,6% | no disponible | HF |
| Gemma-4-31B-IT | 31B | no disponible | 61,40% | 73,8% | no disponible | HF |

Frente al base idéntico, el adaptador multiplica por más de 80 la tasa de aprobación Pass@1. Frente a modelos mucho mayores (DeepSeek-V3.2, Qwen3.8-27B, Gemma-4-31B-IT), PrismCpp-4B supera a dos de ellos en Pass@1 y se queda a 9,4 puntos de Gemma-4-31B-IT, con un coste de inferencia muy inferior. No se dispone de comparativas con otros especialistas C++ de 4B.

## Limitaciones y advertencias

- Dominio restringido: los benchmarks se basan en cabeceras C++20 puras con STL estándar; proyectos con múltiples unidades de traducción, CMake o bibliotecas de terceros quedan fuera de la distribución evaluada.
- Corpus sintético: el entrenamiento se hizo con datos generados por profesores Apache-2.0, lo que puede introducir sesgos de estilo y no cubre necesariamente convenciones de código real de producción.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar APIs o construcciones inexistentes; la verificación por compilador es imprescindible en producción.
- Idiomas y contexto: no se documenta el alcance multilingüe tras el fine-tuning ni la longitud de contexto efectiva del adaptador.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe respetarse al redistribuir.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de los resultados.
- El adaptador PEFT no es directamente desplegable en llama.cpp u Ollama; es necesario usar el repo hermano PrismCpp-4B-GGUF o fusionar el adaptador con el base.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/PrismCpp-4B
- Repositorio GGUF para llama.cpp / Ollama: https://huggingface.co/flintglass/PrismCpp-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
