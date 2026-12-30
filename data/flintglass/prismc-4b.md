# flintglass/PrismC-4B

## Resumen

PrismC-4B es un adaptador LoRA PEFT (Wave 57) especializado en programación de sistemas en ISO C17, desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es resolver un cuello de botella concreto: la generación de código C que compila sin avisos bajo `-Werror` y pasa UBSan en pruebas unitarias adversariales ocultas, un requisito típico de código de producción que los modelos generalistas cumplen con baja tasa de éxito.

El adaptador se entrenó exclusivamente con el corpus sintético flintglass/PrismC-Hard-Corpus, generado con Gemma-4-26B-A4B-IT y verificado en vivo con GCC aplicando `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all`. La mejora frente al modelo base idéntico es sustancial: el pass@1 en All-C17 pasa del 4,79 % al 26,20 %, la tasa de compilación sin avisos del 32,3 % al 69,0 % y la longitud media de salida baja un 21,9 %.

Es relevante ahora porque demuestra que un adaptador LoRA entrenado con un pipeline de verificación por compilador (compiler-verified) puede elevar un modelo de 4B por encima de modelos mucho mayores en una tarea estrecha y exigente. No es un modelo de propósito general: es un especialista desplegable en 2,55 GB en GGUF Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base; los parámetros del adaptador no se detallan, repo de 0,2 GB) |
| Parametros activos | no aplica (arquitectura densa, no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en flintglass/PrismC-4B-GGUF; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (el entrenamiento es específico de C17; se asume generación de texto en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, librería PEFT); GGUF Q4_K_M en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.000 millones de parámetros. El entrenamiento se realizó sobre el dataset flintglass/PrismC-Hard-Corpus, un corpus sintético generado con google/gemma-4-26b-a4b-it y filtrado mediante compilación y ejecución real con GCC bajo `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`. Cada solución se evalúa contra pruebas unitarias visibles y contra pruebas adversariales ocultas.

La innovación técnica principal es el pipeline de verificación por compilador durante la generación de datos: solo se conservan soluciones que compilan sin avisos y pasan UBSan, de modo que el adaptador aprende patrones que GCC acepta en modo estricto. La selección de checkpoint se hizo exclusivamente sobre validación (best_epoch=2) para evitar fuga de las pruebas ocultas. La información disponible no detalla el número de tokens de entrenamiento, la composición interna del corpus ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de código C estándar ISO C17 autocontenido, usando únicamente la biblioteca estándar y cabeceras puras.
- Compilación limpiada frente a avisos: el modelo produce código que compila con `-Werror` en el 69,0 % de los casos.
- Cumplimiento de UBSan y `-Wall -Wextra -Wshadow` en las soluciones generadas.
- Resolución de algoritmos y estructuras de datos en C (el corpus cubre algoritmos y cabeceras de biblioteca estándar).
- Reducción de verbosidad: 927 tokens de salida de media frente a 1187 del modelo base.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el entrenamiento se orienta a código C.

## Casos de uso

- Generación de funciones C autocontenidas para librerías embebidas: el adaptador produce código que compila sin avisos y pasa UBSan, lo que reduce la revisión manual en módulos con política de `-Werror`.
- Automatización de ejercicios y tests de algoritmos en C17: el modelo resuelve problemas del estilo de un juez automatizado y el output puede compilarse y ejecutarse directamente en un pipeline de verificación.
- Asistente de depuración de avisos de GCC en CI: dado un fragmento con errores de `-Wshadow` o de UBSan, el modelo tiende a reescribirlo conforme al estándar estricto, lo que lo hace útil en un paso de auto-corrección de CI.
- Generación de esqueletos de código C para módulos nuevos: el modelo parte de la biblioteca estándar y evita dependencias externas, lo cual es útil para prototipos portables.
- Benchmark interno de modelos de código: la combinación de una evaluación por compilador y pruebas ocultas permite usarlo como referencia reproducible frente a modelos grandes (Gemma-4-31B, DeepSeek-V3.2) en tareas C estrictas.
- Despliegue en entornos con poca VRAM: al ser un adaptador sobre una base de 4B con versión GGUF de 2,55 GB, puede correr en portátiles y máquinas sin GPU dedicada para asistencia de código C en local.

## Benchmarks y rendimiento

Resultados de hard_test (n=313) publicados en la model card, con el mismo harness para todos los modelos:

| Modelo | All-C17 Pass@1 | Compilación sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| DeepSeek-V3.2 | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| PrismC-4B (4B denso) | 26,20 % | 69,0 % | 46,7 % | 26,2 % | 927,0 |
| Qwen3.8-27B | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |
| Qwen/Qwen3.5-4B (base idéntico) | 4,79 % | 32,3 % | 12,5 % | 4,8 % | 1187,0 |

Mejora del adaptador sobre su base: +21,41 puntos en All-C17 Pass@1, +36,7 puntos en compilación sin avisos y -21,9 % en tokens de salida.

## Requisitos de hardware

- VRAM estimada para el adaptador LoRA sobre Qwen/Qwen3.5-4B en fp16: aproximadamente 8-10 GB.
- VRAM estimada para la versión GGUF Q4_K_M (2,55 GB de pesos): entre 4 y 6 GB, cómoda en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores.
- GPU recomendadas para fp16/high throughput: A100, H100, L40S, RTX 4090.
- Cabe en GPU de consumo: sí, en formato Q4_K_M; en fp16 con cuantización de base, también en RTX 4090 y RTX 3090.
- Opciones de despliegue: llama.cpp y Ollama con la versión GGUF; transformers + PEFT para el adaptador; vLLM o TGI no se detallan en la información disponible. También se puede usar `PeftModel` sobre `AutoModelForCausalLM` con `device_map="auto"`.
- Latencia y throughput: no disponibles; la reducción de tokens de 1187 a 927 implica un ahorro directo del 21,9 % en tiempo de generación con el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento C17 (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismC-4B | 4B (dense) | no disponible | 26,20 % | Apache-2.0 | Hugging Face (PEFT) y GGUF Q4_K_M |
| Gemma-4-31B-IT | 31B | no disponible | 43,13 % | no disponible | google/gemma-4-31b-it |
| DeepSeek-V3.2 | no disponible | no disponible | 37,06 % | no disponible | deepseek/deepseek-v3.2 |
| Qwen3.8-27B | 27B | no disponible | 24,28 % | no disponible | qwen/qwen3.5-27b |
| Qwen/Qwen3.5-4B | 4B | no disponible | 4,79 % | no disponible | base del adaptador |

La tabla refleja el harness de la model card; los modelos comparados son de mayor tamaño, y PrismC-4B se coloca por encima de Qwen3.8-27B y de modelos de 120B en este benchmark concreto.

## Limitaciones y advertencias

- Alcance estrecho: los benchmarks cubren únicamente cabeceras puras de la biblioteca estándar C17 y algoritmos autocontenidos; sistemas de build multi-archivo, sockets POSIX y librerías C de terceros quedan fuera de la distribución evaluada.
- Aún falla el 73,8 % de los tests ocultos: la tasa de aprobación de 26,2 % es un avance frente al base, pero no es fiable para generar código C en producción sin revisión humana o CI.
- Corpus sintético: el entrenamiento proviene de un dataset sintético generado por un modelo, con el sesgo y la cobertura limitada que ello implica.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede inventar funciones inexistentes de la biblioteca estándar o firmas incorrectas; la mitigación es compilar y ejecutar en todo caso.
- Licencia: Apache-2.0 en el adaptador y en el dataset, compatible con uso comercial; conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B fuera de la información disponible.
- Idiomas y contexto no documentados en la información proporcionada: no hay garantías sobre calidad multilingüe ni sobre ventanas de contexto largas.
- Sin datos de deployment ni benchmarks adicionales (MMLU, HumanEval, GSM8K no se publican).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismC-4B
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/PrismC-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo sintetizador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
