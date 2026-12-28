# hletrd/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo Raon-1-nano de KRAFTON, publicadas por el usuario hletrd. Se trata de una versión modificada mediante "abliteration": se ha eliminado una dirección de rechazo en las capas 6 a 22 (51 tensores, con el canal 746 puesto a cero) para reducir la tendencia del modelo a negarse a responder peticiones. El modelo resultante conserva la arquitectura y el entrenamiento del original, con 3.130.811.440 parámetros según los metadatos del Hub.

El paquete incluye un fichero de matriz de importancia (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) generado para cuantización con imatrix, y ofrece ocho variantes de cuantización que van desde Q8_0 (3,39 GB) hasta Q2_K (1,58 GB). El modelo está orientado a generación de texto conversacional en coreano e inglés y se distribuye bajo licencia Apache 2.0.

Es relevante porque permite ejecutar un modelo de unos 3.100 millones de parámetros en GPUs de consumo (Q8_0 cabe en una GPU de 8 GB con contexto de 32K) usando una bifurcación específica de llama.cpp mantenida por KRAFTON, y porque incluye datos detallados de degradación por cuantización (KL y top-1 frente al BF16 original) y de capacidad frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de KRAFTON/Raon-1-nano; no se detalla en la ficha) |
| Parametros totales | 3.130.811.440 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también existen pesos BF16 en hletrd/Raon-1-nano-Uncensored |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base. Los metadatos indican que deriva por finetuning de KRAFTON/Raon-1-nano, un modelo de 3.130.811.440 parámetros. La modificación aplicada es una abliteración: se elimina una dirección de rechazo en las capas 6 a 22, afectando a 51 tensores, y se pone a cero el canal 746. No se documentan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si se empleó RLHF o DPO.

Las cuantizaciones se generaron con una matriz de importancia (`Raon-1-nano-Uncensored.imatrix`) para minimizar la pérdida de calidad. El paquete requiere la bifurcación de llama.cpp mantenida por KRAFTON (rama `raon-1-nano`, commit `b6626358` o posterior) con soporte CUDA. La ficha reporta métricas de fidelidad de cada cuantización frente al BF16: por ejemplo, Q8_0 obtiene un KL de 0,005994 en Wiki y un 95,64 % de coincidencia top-1, mientras que Q2_K sube a un KL de 0,287412 y baja a un 73,49 % de top-1.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K: 54,13 % estricto y 75,21 % flexible en el checkpoint BF16 sin censura).
- Conocimiento general evaluado con MMLU (59,99 %), ARC-Challenge (53,67 %) y HellaSwag (68,11 %).
- Seguimiento de instrucciones evaluado con IFEval (75,60 % estricto de prompt y 82,97 % estricto de instrucción).
- Modo "thinking" mencionado en la ficha (las evaluaciones se realizaron con "thinking off" y el formato de plantilla se aplica con `--jinja`).
- Reducción de rechazos: 0,0 %–0,5 % de rechazos en Alpaca-100 y 0,0 %–3,0 % en HarmBench-200 según la cuantización.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Asistente conversacional en coreano e inglés en local: el modelo puede mantener diálogos multi-turno con una ventana configurable de hasta 32K tokens, lo que permite integrarlo en aplicaciones de escritorio sin depender de API externas.
- Despliegue en GPU de consumo para prototipado: la variante Q8_0 cabe en 8 GB de VRAM con 32K de contexto, lo que facilita pruebas de razonamiento y generación en equipos con RTX 3060, 3070 o 4060.
- Investigación sobre alineación y seguridad: al ser una versión abliterada con métricas de rechazo publicadas (HarmBench-200 y Alpaca-100), resulta útil para estudiar cómo cambia el comportamiento de rechazo tras eliminar una dirección concreta y cuánto se degrada la capacidad.
- Evaluación de cuantizaciones: las tablas de KL y top-1 por cuantización permiten elegir el equilibrio entre tamaño y fidelidad, por ejemplo usar Q4_K_M (2,08 GB) en lugar de Q8_0 cuando el espacio es limitado.
- Traducción y generación de texto bilingüe coreano-inglés: el modelo está entrenado en ambos idiomas y puede emplearse en tareas de redacción, resumen y reescritura en esos idiomas.
- Generación de texto con restricciones de contenido reducidas: en escenarios de escritura creativa o generación de ficción donde las políticas de rechazo del modelo base resultan limitantes, la versión sin censura ofrece menos negativas (0,0 %–0,5 % en Alpaca-100).
- Integración en pipelines mediante endpoints compatibles: los tags del Hub indican compatibilidad con endpoints, lo que permite servirlo con `llama-server` y consumirlo por HTTP con la plantilla de chat aplicada con `--jinja`.

## Benchmarks y rendimiento

Evaluación de capacidad del checkpoint BF16 sin censura frente al base KRAFTON/Raon-1-nano, con `lm-evaluation-harness` (transformers, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

Fidelidad de cuantización frente al BF16 original (KL y top-1, con rechazo medido en HarmBench-200 y Alpaca-100):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | HB / Alp |
|---|---:|---|---|---|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64 % | 0,016018 / 94,20 % | 0,008005 / 95,47 % | 0,5 % / 0,0 % |
| Q6_K | 2,65 GB | 0,009180 / 94,31 % | 0,021124 / 93,10 % | 0,011139 / 94,16 % | 0,5 % / 0,0 % |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05 % | 0,026456 / 92,39 % | 0,014428 / 93,10 % | 0,0 % / 0,0 % |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59 % | 0,044721 / 90,45 % | 0,025741 / 90,43 % | 0,5 % / 0,0 % |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93 % | 0,048429 / 89,55 % | 0,028722 / 90,53 % | 0,0 % / 0,0 % |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84 % | 0,059420 / 88,57 % | 0,037189 / 88,86 % | 0,0 % / 0,0 % |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96 % | 0,125945 / 84,28 % | 0,082767 / 84,16 % | 0,0 % / 0,0 % |
| Q2_K | 1,58 GB | 0,287412 / 73,49 % | 0,363602 / 72,75 % | 0,269059 / 72,06 % | 3,0 % / 0,0 % |

## Requisitos de hardware

- VRAM estimada: entre 1,58 GB (Q2_K) y 3,39 GB (Q8_0) solo para pesos; con 32K de contexto, la ficha indica que Q8_0 cabe en una GPU de 8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con la bifurcación de llama.cpp; el ejemplo oficial usa `-ngl 99` y `-c 32768`. No se recomiendan modelos concretos en la información disponible.
- GPU de consumo: sí; Q8_0 entra en 8 GB de VRAM, por lo que es viable en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp en la bifurcación `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358` o posterior), servidor `llama-server` con `--jinja`. El formato GGUF es también el estándar de Ollama, aunque no se documenta compatibilidad en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Raon-1-nano-Uncensored-GGUF | 3,13 B | No disponible (ejemplo con 32K) | MMLU 59,99 %, GSM8K 54,13 % (BF16) | Apache 2.0 | GGUF y BF16 en Hugging Face |
| KRAFTON/Raon-1-nano | 3,13 B (mismo base) | No disponible | MMLU 60,03 %, GSM8K 54,66 % | No indicada en esta ficha | Modelo base en Hugging Face |
| hletrd/Raon-1-nano-Uncensored | 3,13 B | No disponible | Igual que la versión sin censura BF16 | Apache 2.0 | BF16 en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina una dirección de rechazo, lo que reduce la censura (0,0 %–0,5 % de rechazos en Alpaca-100) pero puede aumentar la generación de contenido sensible o inapropiado; no hay garantía de que el modelo siga políticas de seguridad en producción.
- Riesgo de alucinación inherente a modelos de 3.100 millones de parámetros; los benchmarks publicados no incluyen evaluaciones de fidelidad factual.
- Solo se documentan coreano e inglés; el rendimiento en otros idiomas no está evaluado.
- La cuantización introduce degradación: Q2_K reduce el top-1 a 72,06 %–73,49 % y multiplica el KL por más de diez frente a Q8_0; se desaconseja para tareas sensibles a la precisión.
- Las evaluaciones de capacidad y rechazo se realizaron con "thinking off"; el comportamiento con el modo thinking activado no está documentado.
- Requiere una bifurcación específica de llama.cpp con CUDA (rama `raon-1-nano`); el soporte en versiones estándar de llama.cpp, Ollama u otros motores no está confirmado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los ficheros `LICENSE` y `NOTICE` del repositorio y las condiciones del modelo base KRAFTON/Raon-1-nano.
- El número de likes es 1 y las descargas 18.781; la comunidad de usuarios es reducida, por lo que el soporte y la validación externa pueden ser limitados.
- Los metadatos de arquitectura, contexto máximo y datos de entrenamiento no están disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 sin censura: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Bifurcación de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp
- Matriz de importancia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/Raon-1-nano-Uncensored.imatrix
- Benchmark completo: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
