# flintglass/PrismCpp-27B

## Resumen
PrismCpp-27B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.8-27B, especializado en programación de sistemas en C++20. El adaptador se ha entrenado sobre el corpus sintético flintglass/PrismCpp-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test oculto) y cada solución se verificó en vivo con GCC `g++` aplicando `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`.

El modelo resuelve el problema de la baja fiabilidad del código C++ generado por LLMs en condiciones estrictas de compilación (cero avisos, UBSan activo, `_GLIBCXX_DEBUG`). Según la model card, mejora la tasa Pass@1 en el conjunto `hard_test` del 41,00% al 74,80% (+33,80 puntos) respecto al modelo base idéntico, con una tasa de compilación sin avisos del 90,4% y una reducción del 21,8% en tokens de salida medios.

Es relevante ahora porque demuestra que un adaptador LoRA compacto (0,9 GB en el repositorio) puede convertir un modelo generalista de 27B parámetros en un especialista de dominio con verificación formal de compilador, sin necesidad de reentrenar el modelo completo. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.8-27B) con adaptador LoRA PEFT |
| Parametros totales | 27B (modelo base); el adaptador LoRA ocupa 0,9 GB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe GGUF Q4_K_M (15,84 GB) en el repositorio hermano PrismCpp-27B-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); GGUF Q4_K_M disponible en repositorio separado |

## Arquitectura y entrenamiento
El adaptador se aplica mediante PEFT sobre el modelo base Qwen/Qwen3.8-27B, que es un transformer decoder-only denso de 27B parámetros. El entrenamiento se realizó exclusivamente sobre el dataset sintético flintglass/PrismCpp-Hard-Corpus, generado con profesores Apache-2.0 y verificado en vivo con GCC `g++` en modo C++20 con UBSan y `_GLIBCXX_DEBUG`. La selección de checkpoint fue estricta, basada únicamente en validación (`best_epoch=1`).

La innovación técnica destacable es el pipeline de verificación por compilador: cada solución del corpus pasa por compilación con `-Werror` y sanitizadores de comportamiento indefinido, además de pruebas unitarias ocultas adversariales. Esto produce un corpus de alta calidad que el adaptador aprende a imitar. No se especifican en la información disponible datos sobre número total de tokens de entrenamiento, composición detallada del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Generación de código C++20 con foco en programación de sistemas (headers STL puros, biblioteca estándar).
- Compilación limpia sin avisos bajo `-Wall -Wextra -Werror`.
- Código compatible con UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`) y `_GLIBCXX_DEBUG`.
- Resolución de problemas de programación con pruebas unitarias visibles y ocultas.
- Reducción de verbosidad: 905,8 tokens medios frente a 1158,1 del base.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo, visión, audio ni modo thinking en la información disponible.

## Casos de uso
- Generación de headers C++20 en producción: el modelo produce código STL puro que compila sin avisos bajo `-Werror`, adecuado para integrarse en pipelines de CI que exigen compilación limpia con UBSan.
- Revisión y corrección de código C++ con comportamiento indefinido: el adaptador se entrenó con UBSan activo, por lo que puede sugerir correcciones que eliminan UB detectable en tiempo de ejecución.
- Automatización de tareas de programación de sistemas: generación de utilidades de bajo nivel (contenedores, algoritmos, parsers) en C++20 con verificación de compilador.
- Educación y evaluación de código C++: el modelo sirve como referencia para comparar soluciones generadas frente a criterios estrictos de compilación y sanitizadores.
- Integración en pipelines de CI/CD: el adaptador puede invocarse para generar o reparar código antes de la fase de compilación estricta, reduciendo iteraciones de corrección.
- Prototipado rápido de bibliotecas header-only: el modelo genera headers autocontenidos de STL puro, útiles para componentes ligeros sin dependencias externas.
- Benchmarking interno de calidad de código: el conjunto `hard_test` (500 casos) permite evaluar de forma reproducible la tasa Pass@1 y la tasa de compilación sin avisos de cualquier modelo candidato.

## Benchmarks y rendimiento

Resultados en `hard_test` (n=500), comparando el adaptador con el modelo base idéntico y otros modelos:

| Modelo | All-Cpp20 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismCpp-27B (27B Dense) | 74,80% | 90,4% | 88,6% | 74,8% | 905,8 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 61,40% | 73,8% | 73,6% | 61,4% | 1323,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 57,60% | 79,4% | 76,8% | 57,6% | 2090,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 45,80% | 73,4% | 66,2% | 45,8% | 1200,9 |
| Identical Base (Qwen/Qwen3.8-27B) | 41,00% | 62,6% | 55,8% | 41,0% | 1158,1 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 29,40% | 50,6% | 46,4% | 29,4% | 1621,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 25,20% | 49,6% | 42,8% | 25,2% | 1432,6 |

Mejoras del adaptador frente al base idéntico: +33,80 puntos en Pass@1, +27,8 puntos en compilación sin avisos y -21,8% en tokens de salida medios.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada para el adaptador; el GGUF Q4_K_M del repositorio hermano ocupa 15,84 GB, lo que sugiere requisitos en torno a 16-20 GB de VRAM para ese formato.
- GPU recomendadas: no disponibles explícitamente; por tamaño del modelo base (27B denso) son razonables A100 40/80 GB, H100 y GPUs con al menos 24 GB en cuantización agresiva.
- Cabe en consumer GPU: no confirmado en la información disponible; el GGUF Q4_K_M de 15,84 GB podría caber en GPUs de 24 GB (RTX 3090/4090) según el margen de contexto.
- Opciones de despliegue: PEFT + transformers para el adaptador; llama.cpp y Ollama para el GGUF Q4_K_M del repositorio hermano PrismCpp-27B-GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismCpp-27B | 27B (base) + LoRA | No disponible | 74,80% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Gemma-4-31B-IT | 31B | No disponible | 61,40% | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 57,60% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 45,80% | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 41,00% | No disponible | Hugging Face |

La comparativa se limita al benchmark `hard_test` de C++20 publicado por el autor; no se dispone de datos de otros benchmarks (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo está especializado en C++20 y puede degradarse fuera de ese dominio.
- Limitaciones de contexto o idioma: longitud de contexto e idiomas soportados no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- Caveat importante: los benchmarks se limitan a headers C++20 de STL puro; proyectos CMake multi-unidad de traducción y bibliotecas C++ de terceros quedan fuera de la distribución evaluada, según la propia model card.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.8-27B (27B parámetros) para inferencia; no es un modelo autónomo por sí mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria independiente.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismCpp-27B
- Hugging Face (GGUF Q4_K_M): https://huggingface.co/flintglass/PrismCpp-27B-GGUF
- Dataset: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
