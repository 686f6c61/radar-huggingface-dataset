# flintglass/PrismC-35B-A3B

## Resumen

PrismC-35B-A3B es un adaptador LoRA PEFT de la familia Flintglass, especializado en programación de sistemas en ISO C17. Se construye sobre el modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, y se entrena únicamente con el corpus sintético flintglass/PrismC-Hard-Corpus, generado con Gemma-4-26B-A4B-IT y verificado mediante compilación real con GCC.

A diferencia de otros ajustes en código, el ciclo de entrenamiento valida cada solución compilándola y ejecutándola con `gcc -std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm` frente a pruebas unitarias visibles y ocultas adversariales. El resultado es un modelo que genera C17 correcto de forma comprobada y con menos tokens de salida (928,8 de media frente a 1357,0 del base).

La relevancia para desarrolladores radica en su resultado en `hard_test` (n=313): eleva Pass@1 bajo `-Werror` y UBSan del 21,73% al 42,49% respecto al modelo idéntico sin ajustar, alcanzando un 83,7% de compilación sin advertencias. El repositorio publica el adaptador (2,2 GB, safetensors) bajo Apache 2.0, y existe un GGUF cuantizado Q4_K_M independiente de 20,25 GB para llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen3.6-35B-A3B) |
| Parámetros totales | 35B (aproximadamente 35.000 millones) |
| Parámetros activos | A3B: aproximadamente 3.000 millones activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Adaptador en safetensors; GGUF Q4_K_M (20,25 GB) publicado en repositorio separado |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en flintglass/PrismC-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT montado sobre Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos. El adaptador se entrena exclusivamente con el dataset flintglass/PrismC-Hard-Corpus, un corpus sintético generado con Gemma-4-26B-A4B-IT (Apache 2.0) y filtrado mediante ejecución real: cada solución candidata se compila y pasa pruebas unitarias visibles y ocultas adversariales antes de aceptarse.

La innovación destacable es el bucle de verificación por compilador: la corrección se define operacionalmente con GCC en C17 estricto (`-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`). La selección de checkpoint se hizo únicamente sobre el conjunto de validación (`best_epoch=2`). No se informa de técnicas de RLHF, DPO ni longitud de contexto en la documentación disponible.

## Capacidades

- Generación de código ISO C17 orientado a programación de sistemas, con énfasis en la compilación sin advertencias bajo `-Werror -Wall -Wextra -Wshadow`.
- Corrección verificada frente a UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`), lo que cubre comportamientos indefinidos comunes en C.
- Generación sobre cabeceras puras de la biblioteca estándar C17 y algoritmos autocontenidos (según la revelación de distribución sintética del autor).
- Reducción notable de verbosidad: 928,8 tokens de salida medios frente a 1357,0 del modelo base (-31,6%).
- Razonamiento y generación de texto generales heredados del modelo base Qwen3.6-35B-A3B (no evaluados en la ficha).
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades de agente multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Generación de funciones de C17 para bibliotecas internas: el modelo produce código que habitualmente compila sin advertencias (83,7% en el benchmark), lo que reduce el coste de revisión en pipelines de integración. Se utilizaría en un paso de código a PR o como autocompletado con validación posterior.
- Reparación de código con errores de UBSan: gracias al entrenamiento con sanitizadores activados, es adecuado para tareas de reescritura que eliminen comportamientos indefinidos detectados por `-fsanitize=undefined` en una base de código existente.
- Aplicaciones educativas o de referencia en C estándar: sirve para generar ejercicios y soluciones autoverificables con cabeceras de la biblioteca estándar, donde el autor indica que se concentra la evaluación.
- Generación de algoritmos y estructuras de datos puros: el modelo está optimizado para soluciones autocontenidas que se compilan y ejecutan contra pruebas unitarias ocultas, encajando en bancos de problemas de programación.
- Integración en flujos de revisión de código C: dadas sus métricas de compilación sin advertencias, puede usarse como pre-revisor que propone parches antes de la revisión humana, con menor coste de tokens que el modelo base.
- Asistente local para desarrollo en sistemas con llama.cpp u Ollama: al existir un GGUF Q4_K_M de 20,25 GB, puede desplegarse en una estación de trabajo con 24 GB de VRAM para tareas individuales de generación de código C sin conexión a servicios en nube.
- Filtrado y mejora de corpus para futuros ajustes: el propio modelo puede actuar como generador candidato en un bucle de verificación con GCC similar al usado en su entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=313, comparativa con modelos base y de referencia):

| Modelo | All-C17 Pass@1 | Compilación sin advertencias | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 43,13% | 78,0% | 73,8% | 43,1% | 1310,6 |
| flintglass/PrismC-35B-A3B (35B-A3B MoE) | 42,49% | 83,7% | 73,8% | 42,5% | 928,8 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 37,06% | 73,2% | 60,4% | 37,1% | 1117,7 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 24,28% | 50,2% | 43,5% | 24,3% | 1600,4 |
| Base idéntico (Qwen/Qwen3.6-35B-A3B) | 21,73% | 51,8% | 39,9% | 21,7% | 1357,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 17,57% | 26,2% | 26,8% | 17,6% | 1952,5 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 14,06% | 34,8% | 26,5% | 14,1% | 1586,9 |

Todas las cifras corresponden al mismo conjunto `hard_test` (n=313) bajo compilación con `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Adaptador LoRA: 2,2 GB en disco; en inferencia hay que cargar además el modelo base Qwen/Qwen3.6-35B-A3B completo.
- Inferencia del modelo base (35B totales, 3B activos) en FP16/BF16: aproximadamente 70 GB de VRAM (sin cuantizar). No se especifica en la documentación, estimación habitual para un MoE de 35B.
- GGUF Q4_K_M: 20,25 GB en disco; se carga íntegro en memoria (VRAM o RAM mapeada). Cabe en GPUs con 24 GB (por ejemplo, RTX 4090, RTX A5000) en cuantización Q4_K_M.
- GPUs recomendadas para cuantizaciones reducidas: RTX 3090/4090, RTX A6000, L40S; para BF16 de referencia, A100 80 GB o H100.
- Consumer GPU: sí, con cuantización Q4_K_M cabe en tarjetas de 24 GB; en configuraciones con offloading parcial puede funcionar en GPUs de 16 GB con latencia mayor.
- Opciones de despliegue: llama.cpp y Ollama con el GGUF Q4_K_M; transformers y PEFT con PyTorch para el adaptador (requiere base en BF16 y por tanto GPUs con VRAM amplia); vLLM y TGI (no verificados en la documentación para arquitectura MoE de Qwen3.6).
- Latencia y throughput: no disponibles. Solo se conoce la media de tokens de salida (928,8 por respuesta) en la tarea del benchmark, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | All-C17 Pass@1 | Compilación sin advertencias | Licencia |
|---|---|---|---:|---:|---:|---|
| PrismC-35B-A3B | Adaptador LoRA sobre Qwen3.6-35B-A3B (MoE) | 35B totales / 3B activos | no disponible | 42,49% | 83,7% | Apache 2.0 |
| Qwen/Qwen3.6-35B-A3B (base idéntico) | MoE | 35B totales / 3B activos | no disponible | 21,73% | 51,8% | no disponible en esta ficha |
| Gemma-4-31B-IT | no especificado | 31B | no disponible | 43,13% | 78,0% | no disponible en esta ficha |
| DeepSeek-V3.2 | MoE (no especificado) | no disponible | no disponible | 37,06% | 73,2% | no disponible en esta ficha |
| GPT-OSS-120B | MoE | 120B | no disponible | 17,57% | 26,2% | no disponible en esta ficha |

La comparativa exhaustiva de contexto y licencia de los modelos de referencia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Distribución sintética limitada: los benchmarks del autor cubren C17 con cabeceras puras de la biblioteca estándar y algoritmos autocontenidos; sistemas de construcción multiarchivo, sockets POSIX y bibliotecas C de terceros quedan fuera de la distribución evaluada.
- Riesgo de alucinación en código C: incluso modelos validados pueden producir código compilable con lógica incorrecta; el propio autor informa de 42,49% de Pass@1 en `hard_test`, por lo que la verificación con compilador y pruebas sigue siendo imprescindible.
- Sesgo hacia un estilo concreto de C: el ajuste premia código que pase GCC C17 `-Werror -Wall -Wextra -Wshadow` y UBSan; puede no reflejar las convenciones de otros compiladores (Clang) o estilos de proyecto que usen extensiones GNU.
- Idiomas: la información no especifica idiomas soportados, por lo que no se garantiza un comportamiento multilingüe más allá del heredado del modelo base.
- Contexto: la longitud de contexto efectiva no se documenta; el adaptador no la cambia respecto al base.
- Requisitos de licencia del modelo base: el adaptador se distribuye Apache 2.0, pero el uso en producción depende de la licencia del modelo base Qwen/Qwen3.6-35B-A3B, no detallada aquí.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: modelo recién publicado (2026-12-29), sin validación comunitaria ni evaluación independiente del benchmark.
- Uso en producción: el paso de integración debe incluir compilación con `-Werror` y ejecución de pruebas unitarias; las métricas del autor no sustituyen la verificación en el proyecto concreto.
- Repositorio de adaptador, no de pesos completos: la inferencia directa necesita cargar el modelo base; el GGUF Q4_K_M está en un repositorio separado.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/PrismC-35B-A3B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismC-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
