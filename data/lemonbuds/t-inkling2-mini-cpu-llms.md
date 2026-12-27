# Lemonbuds/T-Inkling2-Mini-CPU-LLMs

## Resumen

T-Inkling2-Mini-CPU-LLMs es un paquete de pesos derivado de Inkling 2 Mini (Thinking Machines), redistribuido por Lemonbuds en formato ternario y cuantizado para ejecutarse en CPU sin tarjeta gráfica mediante el motor propio CPU-LLMs. No es un modelo entrenado desde cero: los pesos de expertos, atención, matriz de salida y embeddings provienen del archivo GGUF de TernaryNet (T-Inkling2-Mini-GGUF), con reordenaciones en memoria y cuantizaciones adicionales para acelerar la inferencia.

La arquitectura es de tipo mixture of experts (MoE) con soporte para contexto largo, decodificación especulativa mediante un drafter (Inkling-2-Mini-DFlash2 de inco.ai) y cuantización ternaria. El repositorio ocupa 8,1 GB y se distribuye con el código de un motor C++ con backend AVX2/AVX-512/AMX.

Su relevancia inmediata es práctica: permite inferencia de un MoE de alta capacidad en servidores x86 o Mac con 9,2 GB de memoria para 16K de contexto, alcanzando 28-29 tokens/s en prosa y 46-48 tokens/s en código con cuatro hilos virtuales. Solo es compatible con el motor CPU-LLMs, no con llama.cpp ni transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) estilo transformer, cuantización ternaria |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (128K); 16.384 en configuración de 9,2 GB |
| Tipos de cuantización | Ternaria (3 y 5 valores) en expertos/atención/embeddings; matrices auxiliares (distancias, sinks, bucles) a 8 bits con escala por cada 32 pesos; drafter a 5 y 8 bits |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del motor CPU-LLMs (directorio descargable con tokenizer.json, SHA256SUMS y frequent.bin); base derivada de GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión y optimización del GGUF de TernaryNet (T-Inkling2-Mini-GGUF), que a su vez cuantiza en valores ternarios el modelo original Inkling 2 Mini de Thinking Machines. No se ha realizado ningún entrenamiento nuevo. Los cambios aplicados son de diseño de memoria y precisión: reordenación de pesos para acceso rápido sin GPU, redondeo a 8 bits de 51 millones de valores auxiliares (distancias, sinks y bucles) con escala cada 32 pesos, y cuantización del drafter especulativo de 16 a 5 y 8 bits.

El motor emplea decodificación especulativa verificada: el drafter propone tokens y el modelo principal valida, por lo que el redondeo del drafter afecta a la velocidad, no a las palabras generadas. Para contexto de 128K, las claves y valores antiguos se leen primero a 4 bits, con una pérdida adicional en código de 0,0073 ± 0,0010 y sin pérdida medible en prosa. La divergencia KL frente a un cálculo de referencia en 32 bits se sitúa entre 0,0002 y 0,0014.

## Capacidades

- Generación de texto en inglés con buena calidad de fraseo.
- Razonamiento y resolución de problemas matemáticos (AIME 2026 reportado en el modelo base).
- Programación competitiva y generación de código (LiveCodeBench v6, HumanEval+, MBPP+).
- Modo de pensamiento largo con esfuerzo configurable (`--effort 0.9`, hasta 28.000 tokens de razonamiento).
- Contexto largo de hasta 131.072 tokens para lectura de documentos extensos.
- Decodificación especulativa mediante drafter verificado.
- Técnica LoopCD (`--contrast 0.3`) para mejorar la calidad, usada en las mediciones de los creadores.
- Procesamiento exclusivamente textual: la parte de visión del modelo original no está incluida.
- Soporte de CPU x86 con AVX2 (procesadores desde 2013), AVX-512 y AMX (Sapphire Rapids o posterior); también Apple Silicon.

## Casos de uso

- Atención al cliente en CPU: conversaciones multi-turno con hasta 128K de contexto sin necesidad de GPU, con 28-29 tokens/s en prosa para respuestas interactivas.
- Asistente de código en equipos sin tarjeta gráfica: genera código a 46-48 tokens/s con cuatro hilos, adecuado para autocompletado básico o borradores.
- Análisis de documentos largos: 24 de 24 preguntas acertadas tras un documento de 131.977 tokens, útil para resumen y extracción sobre contratos o informes.
- Programación competitiva y depuración: con modo de pensamiento (`--effort 0.9`) resuelve 31 de 40 problemas de LiveCodeBench v6 (77,5%), adecuado para tareas complejas con tiempo de cómputo disponible.
- Despliegue en servidores legacy: funciona en procesadores x86 desde 2013 con AVX2, permitiendo inferencia en infraestructura sin GPU.
- Inferencia en Mac: 32-33 tokens/s en prosa y 43-45 en código en M1 Max con ocho hilos, apto para estaciones de trabajo personales.
- Clasificación y respuestas rápidas en pipelines: sin thinking mode ofrece respuestas simples a bajo coste (81,7% en HumanEval+ sin pensar).

## Benchmarks y rendimiento

| Test | T-Inkling2-Mini (TernaryNet) | Inkling 2 Mini (original) | Medido aquí |
|---|---:|---:|---:|
| HumanEval+ | 90,85 | 94,66 | 81,7 sin thinking |
| MBPP+ | 73,08 | 76,39 | 70,9 sin thinking; 69,6 sin LoopCD |
| LiveCodeBench v6 | 80,00 | 81,14 | 77,5 sin LoopCD (con effort 0,9) |
| GPQA Diamond | 85,23 | 87,12 | no disponible |
| AIME 2026 | 96,46 | 97,92 | no disponible |
| IFBench | 70,33 | 73,33 | no disponible |
| MMLU-Pro (con LoopCD) | no disponible | no disponible | 77,1 (54/70) |
| Media de 17 tests | 82,92 | 84,68 | no disponible |

Rendimiento de velocidad medido:

| Escenario | Prosa (tok/s) | Código (tok/s) | Lectura (tok/s) |
|---|---:|---:|---:|
| 4 hilos virtuales, 1 usuario | 28-29 | 46-48 | 226-236 |
| AVX-512 sin AMX | 30,7 | 42,3 | 105 |
| Solo AVX2 | 20,0 | 28,2 | 50 |
| Apple M1 Max, 8 hilos | 32-33 | 43-45 | 176-186 |
| Tras 131.072 tokens de contexto | 23,7 | 42,4 | no disponible |
| llama.cpp con archivo ordinario (referencia) | 5,2 | 5,5 | 20 |

Tras un documento de 131.977 tokens: 24/24 preguntas correctas y 26/26 en una ejecución posterior. Con thinking largo (`--effort 0.9`): 31/40 en LiveCodeBench v6 (77,5%, rango 63-88), con respuesta media de 13.963 tokens y 11 minutos por problema.

## Requisitos de hardware

- Memoria en RAM: 9,2 GB con contexto de 16.384 tokens; 12 GB con 128K.
- Descarga: 8,1 GB.
- CPU x86 con AVX2 (desde 2013); rendimiento máximo con AMX (Sapphire Rapids o posterior).
- CPU Apple Silicon (medido en M1 Max con 8 hilos).
- No requiere GPU; el motor está diseñado para CPU.
- Compilación con g++ 13 o posterior, `-O3 -march=native -std=c++17 -pthread`.
- Hilos: configuración por defecto para 4; `-DTHREADS=8` para 8 hilos.
- Otras opciones de despliegue: no disponibles; no funciona con vLLM, TGI, llama.cpp, Ollama ni transformers.
- Latencia y throughput: ver tabla de benchmarks (28-48 tok/s según tarea y hardware; 11 minutos para respuestas de thinking largo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-CPU-LLMs (este) | no disponible (MoE ternario) | 131.072 tokens | Media 17 tests: 82,92 (TernaryNet); LiveCodeBench v6: 77,5 medido aquí | Apache 2.0 | Hugging Face (requiere motor CPU-LLMs) |
| Inkling 2 Mini (Thinking Machines) | no disponible | no disponible | Media 17 tests: 84,68 | no disponible | Hugging Face (original) |
| Lemon Drop 30B 3bit | 30B | no disponible | LiveCodeBench v6: 33/40 (82,5%) | no disponible | Hugging Face (Lemonbuds) |
| T-Inkling2-Mini-GGUF (TernaryNet) | no disponible | no disponible | HumanEval+ 90,85; MBPP+ 73,08; LiveCodeBench v6 80,00 | Apache 2.0 (base) | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Solo lo lee el motor CPU-LLMs; no es compatible con llama.cpp, transformers, vLLM ni otras herramientas estándar.
- Conversión no oficial: ni TernaryNet ni Thinking Machines la han hecho ni aprobado.
- Solo inglés como idioma soportado.
- Sin visión: la parte de imagen del modelo original no está incluida.
- Rendimiento degradado respecto al original: HumanEval+ baja de 94,66 a 81,7 sin thinking; LiveCodeBench v6 de 81,14 a 77,5.
- En historias largas pierde el hilo argumental; apto para respuestas simples sin thinking.
- Thinking largo requiere mucho tiempo: 13.963 tokens de media y 11 minutos por problema.
- Las pruebas de calidad se realizaron solo en un servidor compartido, no en Mac; en Mac los redondeos difieren.
- Licencia Apache 2.0 declarada para la conversión, pero conviene verificar los términos del modelo base original (Inkling 2 Mini) cuyo estado no aparece.
- Riesgo de alucinación no cuantificado en la documentación; comportamiento esperable en modelo de 8 GB sin benchmarks de fidelidad factual.
- Contexto de 128K implica cuantización a 4 bits de claves y valores antiguos con pérdida adicional en código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/T-Inkling2-Mini-CPU-LLMs
- Modelo base GGUF: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Documentación del motor ternario: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Resultados comparados: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Dataset de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Drop 30B 3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Archivo ordinario GGUF (referencia): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
