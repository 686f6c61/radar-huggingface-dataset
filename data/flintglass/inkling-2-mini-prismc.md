# flintglass/Inkling-2-Mini-PrismC

## Resumen

Inkling-2-Mini-PrismC es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini (26B parámetros totales, 3B activos, arquitectura MoE), especializado en programación de sistemas en ISO C17. El adaptador se entrenó exclusivamente sobre el corpus sintético flintglass/PrismC-Hard-Corpus, donde cada solución se compila y ejecuta con GCC 17 usando `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow` junto con UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`), lo que convierte la compilación limpia sin avisos y sin comportamiento indefinido en un criterio verificable del entrenamiento.

El problema que aborda es la baja fiabilidad del C generado por modelos generalistas: el modelo base solo consigue un 0,64 % de Pass@1 en la batería hard_test (n=313) bajo esas banderas estrictas, mientras que el adaptador alcanza el 45,05 %, con una tasa de compilación sin avisos del 84,4 %. Además, reduce la longitud media de salida de 1798,3 a 1093,3 tokens (+39,2 % de reducción), lo que se traduce en respuestas más concisas y menor coste de inferencia.

Su relevancia ahora radica en que es un ejemplo reproducible de ajuste fino verificado por compilador con licencia Apache-2.0 íntegra y tamaño de repositorio manejable (1,5 GB para el adaptador), además de contar con una versión GGUF Q4_K_M autónoma de 16,28 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Inkling-2-Mini; adaptador PEFT LoRA |
| Parametros totales | 26B (heredados del modelo base; tamano del adaptador no disponible) |
| Parametros activos | 3B (26B-A3B, segun la propia model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio hermano; precisiones adicionales no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT); GGUF en flintglass/Inkling-2-Mini-PrismC-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo MoE de 26B parámetros totales con 3B activos por token, del que no se detallan más características internas. El ajuste fino usa LoRA (PEFT) y los pesos se distribuyen como `adapter_model.safetensors`; la librería indicada es peft y el tamaño del repositorio es de 1,5 GB. No se especifican el rango LoRA, los módulos objetivo ni el número de pasos.

El entrenamiento se realizó de forma exclusiva sobre flintglass/PrismC-Hard-Corpus, un conjunto sintético generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con GCC en modo C17 con `-Werror` y UBSan. La selección de checkpoint se hizo exclusivamente sobre validación (`best_epoch=2`). No se indica uso de RLHF ni DPO, ni el número de tokens de entrenamiento. Una innovación destacable es el bucle de verificación por compilador y sanitizador que actúa como filtro de calidad de las soluciones: porcentaje de compilación sin avisos y porcentaje de ejecución sin UB.

## Capacidades

- Generación de código C puro ISO C17, con énfasis en soluciones que compilan sin avisos bajo `-Wall -Wextra -Werror -Wshadow`.
- Razonamiento orientado a corrección de memoria y ausencia de comportamiento indefinido (UBSan).
- Algoritmos y estructuras de datos autocontenidos, incluidas cabeceras de biblioteca estándar implementadas en C puro.
- Reducción de verbosidad: longitud media de respuesta de 1093,3 tokens frente a 1798,3 del modelo base.
- Soporte de tool calling, agentes, visión, audio u otras modalidades: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada; todas las tareas evaluadas son de C.

## Casos de uso

- Revisión y corrección de código C en integración continua: el adaptador produce C que compila sin avisos bajo `-Werror` en el 84,4 % de los casos (frente al 1,0 % del base), lo que permite usarlo como generador de parches que pasan un job de compilación estricto antes de revisión humana.
- Generación de funciones autocontenidas de herramientas de línea de comandos o bibliotecas pequeñas en C17, donde el modelo ha demostrado 45,05 % de Pass@1 en pruebas ocultas.
- Auditoría de comportamiento indefinido: el entrenamiento con UBSan hace que el modelo proponga código orientado a evitar UB explícito, útil en pipelines que ya ejecutan sanitizadores.
- Docencia y tutoriales de C de bajo nivel: las respuestas más cortas (1093,3 tokens de media) encajan en formatos de ejemplo compactos y verificables.
- Generación de tests unitarios y cabeceras C puro sin dependencias externas, dentro de la distribución sintética declarada por el autor.
- Integración en entornos locales con Ollama o llama.cpp en equipos con GPU de consumo, gracias a la variante GGUF Q4_K_M de 16,28 GB del repositorio hermano.
- Sustitución del modelo base en herramientas ya integradas con PEFT: la carga requiere dos líneas con `PeftModel.from_pretrained` sobre `thinkingmachines/Inkling-2-Mini`, sin cambios de infraestructura.

## Benchmarks y rendimiento

Resultados del conjunto hard_test (n=313) bajo banderas C17 estrictas con `-Werror` y UBSan:

| Modelo | All-C17 Pass@1 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismC (26B-A3B MoE) | 45,05 % | 84,4 % | 76,4 % | 45,1 % | 1093,3 |
| google/gemma-4-31b-it | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| deepseek/deepseek-v3.2 | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| qwen/qwen3.5-27b | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| openai/gpt-oss-120b | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| qwen/qwen3.5-35b-a3b | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |
| thinkingmachines/Inkling-2-Mini (base identico) | 0,64 % | 1,0 % | 1,0 % | 0,6 % | 1798,3 |

Mejora respecto al base: +44,41 puntos en Pass@1, +83,4 puntos en compilación sin avisos y +39,2 % de reducción de tokens. Nota del autor: los benchmarks cubren cabeceras y algoritmos C17 puros autocontenidos; no evalúan sistemas de build multi-fichero, sockets POSIX ni bibliotecas C de terceros.

## Requisitos de hardware

- Peso del adaptador: 1,5 GB en disco; requiere mantener el modelo base de 26B-A3B descargado.
- Variante GGUF Q4_K_M autónoma: 16,28 GB, adecuada para llama.cpp y Ollama.
- VRAM estimada para inferencia: no disponible en la model card; con Q4_K_M y 16,28 GB de pesos, es preciso reservar adicionalmente memoria para KV-cache y buffers, por lo que una GPU de 24 GB es el mínimo razonable para la variante GGUF.
- GPU recomendadas (A100, H100, RTX 4090): no indicadas por el autor; inferencia en FP16/BF16 del modelo base de 26B no cabe en GPUs de consumo.
- Opciones de despliegue documentadas: llama.cpp y Ollama mediante el repositorio GGUF; PEFT + Transformers para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 C17 verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismC | 26B-A3B MoE (base) + LoRA | no disponible | 45,05 % | Apache-2.0 | HF (adaptador + GGUF) |
| Gemma-4-31B-IT | 31B | no disponible | 43,13 % | no disponible en la informacion | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 37,06 % | no disponible en la informacion | HF |
| Qwen3.5-27B | 27B | no disponible | 24,28 % | no disponible en la informacion | HF |
| GPT-OSS-120B | 120B | no disponible | 17,57 % | no disponible en la informacion | HF |
| Inkling-2-Mini base | 26B-A3B MoE | no disponible | 0,64 % | no disponible en la informacion | HF |

Los resultados comparados provienen de la propia model card del autor y miden solo la tarea C17 estricta, no capacidades generales.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; el entrenamiento sintético con una única familia generadora (gemma-4-26b-a4b-it) puede concentrar estilos de código.
- Alucinación: 54,95 % de fallo en las pruebas ocultas del conjunto hard_test; 15,6 % de compilaciones con avisos bajo `-Werror`. No debe usarse sin validación por compilación.
- Alcance restringido: la distribución evaluada no cubre build multi-fichero, sockets POSIX ni bibliotecas de terceros, ámbitos habituales de programación de sistemas reales.
- Idiomas y contexto: no disponibles; la especialización es exclusivamente en C17.
- Licencia: Apache-2.0 permite uso comercial, sujeta a la licencia del modelo base (no detallada aquí) y a las obligaciones de atribución.
- Metodología: los benchmarks son autoinformados por el autor, sin revisión independiente, y el checkpoint se eligió sobre validación (best_epoch=2), sin selección sobre test.
- Fecha: el repositorio se creó el 2026-12-29 y tiene 0 descargas y 0 likes; no existen evaluaciones de terceros.

## Enlaces

- Repositorio principal (adaptador LoRA): https://huggingface.co/flintglass/Inkling-2-Mini-PrismC
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/Inkling-2-Mini-PrismC-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
