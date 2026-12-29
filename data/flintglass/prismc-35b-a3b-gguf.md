# flintglass/PrismC-35B-A3B-GGUF

## Resumen

PrismC-35B-A3B-GGUF es una distribucion en formato GGUF de `flintglass/PrismC-35B-A3B` (Wave 57), un ajuste fino especializado en programacion de sistemas en ISO C17. Lo desarrolla el usuario flintglass y parte del modelo base `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos (MoE) con 35.505.251.456 parametros totales.

El modelo resuelve un problema concreto: mejorar la generacion de codigo C17 que compila sin avisos y pasa pruebas unitarias bajo GNU GCC con un conjunto estricto de flags (`-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`). Segun la model card, el ajuste se realizo sobre `flintglass/PrismC-Hard-Corpus`, formado por tareas verificadas en compilacion y ejecucion con GCC y UBSan, lo que eleva el Pass@1 de compilacion limpia de 21,73 % a 42,49 % frente al modelo base.

Es relevante ahora porque su licencia Apache-2.0 y su disponibilidad en cuantizacion Q4_K_M (20,25 GB) lo hacen desplegable en servidores de gama alta y en configuraciones con GPU de memoria amplia, con integracion directa en llama.cpp y Ollama, y sin necesidad de ejecutar el modelo en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la guia de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo principal `PrismC-35B-A3B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; tambien existe adaptador PEFT LoRA en `flintglass/PrismC-35B-A3B` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `Qwen/Qwen3.6-35B-A3B`: un transformer contemporaneo con atencion estandar y mezcla de expertos, con 35.505.251.456 parametros totales según los metadatos del Hub. El adaptador se publica como LoRA PEFT (`flintglass/PrismC-35B-A3B`), y esta ficha distribuye su conversion a GGUF cuantizado en Q4_K_M para llama.cpp y Ollama.

El ajuste se realizo exclusivamente sobre `flintglass/PrismC-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` (licencia Apache-2.0) y validado en vivo con GCC bajo C17 con `-Werror` y UBSan. Segun la model card, cada solucion se compilo y ejecuto contra pruebas unitarias ocultas adversariales. El proceso de seleccion de checkpoint fue estricto sobre `validation` (`best_epoch=2`). No consta informacion sobre numero total de tokens de entrenamiento ni sobre uso de RLHF/DPO.

## Capacidades

- Generacion de codigo en ISO C17 centrada en bibliotecas estandar y algoritmos autocontenidos.
- Compilacion limpia bajo un conjunto estricto de flags de GCC (`-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`), con reduccion de avisos y mejoras de seguridad frente a comportamiento indefinido.
- Pasa pruebas unitarias visibles y ocultas adversariales, segun la model card.
- Genera soluciones mas concisas que el modelo base: 928,8 tokens de salida frente a 1357,0 de media en `hard_test` (reduccion del 31,6 %).
- Conversacional: la etiqueta `conversational` aparece en los metadatos del Hub.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Uso con llama.cpp y Ollama mediante GGUF.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Revision de codigo C17 en pipelines de integracion continua: el modelo puede emplearse para corregir avisos `-Werror` y problemas detectados por `-fsanitize=undefined` antes de fusionar cambios.
- Generacion de bibliotecas C autocontenidas: cadenas, listas enlazadas, tablas hash, parsers, matematicas de enteros, etc., tal como cubre el corpus de entrenamiento.
- Asistencia a desarrolladores de sistemas en editores y entornos de desarrollo: por su salida mas concisa (928,8 tokens de media) reduce el coste de sugerencia frente al modelo base.
- Pruebas unitarias y fuzzing rudimentario de funciones C: puede generar implementaciones que despues se compilan y validan con GCC y UBSan en local.
- Migracion y portabilidad de codigo heredado hacia C17 con advertistiche estrictas: reescritura de fragmentos para eliminar avisos de `-Wshadow`, comparaciones con signo o comportamiento indefinido.
- Entrenamiento de modelos especializados derivados: el adaptador LoRA publicado permite aplicar ajustes adicionales y contrastar con la distribucion GGUF para despliegue.
- Despliegue local con Ollama: la linea `ollama run hf.co/flintglass/PrismC-35B-A3B-GGUF:Q4_K_M` permite tener el asistente C17 en un servidor propio sin servicios externos.

## Benchmarks y rendimiento

La model card reporta resultados en `hard_test` (`n=313`) con el mismo procedimiento de base y modelo ajustado. Destaca que la comparacion se hace con modelos de tamanos y familias distintas, y que el conjunto de evaluacion esta formado por codigo C17 autocontenido.

| Modelo | All-C17 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| PrismC-35B-A3B (35B-A3B MoE) | 42,49 % | 83,7 % | 73,8 % | 42,5 % | 928,8 |
| DeepSeek-V3.2 | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| Qwen3.8-27B | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| Base identico (Qwen/Qwen3.6-35B-A3B) | 21,73 % | 51,8 % | 39,9 % | 21,7 % | 1357,0 |
| GPT-OSS-120B | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas fuera de este conjunto (HumanEval, MMLU, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: 20,25 GB en la cuantizacion Q4_K_M publicada; en precision bf16 los pesos completos (35.505.251.456 parametros) ocuparian unos 71 GB, por lo que no caben en una unica GPU consumer.
- GPU recomendadas para Q4_K_M: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB, RTX A6000 48 GB, RTX 5090 32 GB. En una RTX 4090 (24 GB) la cuantizacion Q4_K_M cabe justo en pesos, pero el margen para KV cache sera muy reducido con contexto de 8192, por lo que se recomienda `-c` menor o mayor cuantizacion.
- Consumer GPU: posible en RTX 5090 (32 GB) con holgura; en RTX 4090 (24 GB) solo con contextos cortos y overlado parcial; en tarjetas de 16 GB o menos habria que descender a cuantizaciones inferiores, no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama, y cualquier servidor basado en llama.cpp con soporte GGUF. No consta soporte nativo en vLLM o TGI para esta distribucion GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 (hard_test) | Zero-Warn | Licencia | Disponibilidad GGUF |
|---|---:|---|---:|---:|---|---|
| PrismC-35B-A3B | 35,5 B (MoE) | no disponible | 42,49 % | 83,7 % | Apache-2.0 | Si (Q4_K_M) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5 B (MoE) | no disponible | 21,73 % | 51,8 % | Apache-2.0 | Si, en el Hub |
| Gemma-4-31B-IT | 31 B | no disponible | 43,13 % | 78,0 % | no disponible en el material | no informado |
| DeepSeek-V3.2 | no disponible | no disponible | 37,06 % | 73,2 % | no disponible en el material | no informado |
| GPT-OSS-120B | 120 B | no disponible | 17,57 % | 26,2 % | no disponible en el material | no informado |

La ventaja comparativa mas clara frente al modelo base identico es el salto de +20,76 puntos en Pass@1 con compilacion limpia y la reduccion del 31,6 % en tokens de salida. Frente a Gemma-4-31B-IT el Pass@1 es ligeramente inferior (42,49 % frente a 43,13 %), pero el modelo de PrismC tiene mejor tasa de compilacion sin avisos (83,7 % frente a 78,0 %) y respuestas mas cortas.

## Limitaciones y advertencias

- Sesgo hacia codigo C17 autocontenido: el propio autor declara que el entrenamiento y la evaluacion cubren bibliotecas estandar y algoritmos con cabeceras estandar de C17; sistemas de compilacion multiproceso, sockets POSIX y bibliotecas de terceros quedan fuera de la distribucion evaluada, por lo que el rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir llamadas a funciones inexistentes, APIs no estandar o codigo que compile pero falle en pruebas. En entornos de produccion es obligatorio compilar y pasar UBSan y pruebas unitarias antes de usar la salida.
- Distribucion sintetica: el corpus se genero con `google/gemma-4-26b-a4b-it`; los sesgos del generador pueden trasladarse al modelo ajustado.
- Longitud de contexto: no consta en la informacion disponible. Las guias de ejemplo usan `-c 8192`; no asumir ventanas mas largas sin verificacion directa con el modelo base.
- Idiomas: no disponibles. El modelo base es multilingue, pero el ajuste no declara cobertura por idiomas; la salida de codigo y explicaciones puede degradarse fuera del ingles.
- Licencia: Apache-2.0 para el modelo y el adaptador, lo que permite uso comercial sin restricciones adicionales distintas de la propia licencia. Conviene verificar que el modelo base `Qwen/Qwen3.6-35B-A3B` mantiene la misma licencia antes de distribuir derivados.
- Repositorio recien publicado (0 descargas, 1 me gusta al crear la ficha): no hay evidencia comunitaria de uso, estabilidad en produccion ni soporte de mantenimiento.
- Tamanos de repo: 21,7 GB en el Hub, lo que exige planificacion de almacenamiento y ancho de banda para descargas.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismC-35B-A3B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismC-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Generador del corpus sintetico: https://huggingface.co/google/gemma-4-26b-a4b-it
- Otros modelos de la comparativa: https://huggingface.co/google/gemma-4-31b-it , https://huggingface.co/deepseek/deepseek-v3.2 , https://huggingface.co/qwen/qwen3.5-27b , https://huggingface.co/openai/gpt-oss-120b , https://huggingface.co/qwen/qwen3.5-35b-a3b
