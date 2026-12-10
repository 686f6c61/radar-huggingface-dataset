# halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF

## Resumen

Este repositorio no contiene un modelo ejecutable de forma autonoma, sino la segunda mitad de un build GSQ-RCO de Qwen4-35B-A3B: la tabla n-gram que acompaña al fichero principal del modelo. El autor, halfbit, la publica cuantizada en IQ4_NL para reducir su huella de 40,96 GB (BF16) o 21,76 GB (Q8_0) a 11,52 GB, manteniendo una similitud coseno de 0,997 respecto a BF16 en las filas muestreadas. Es, por tanto, una pieza de infraestructura de cuantización, no un modelo que se pueda cargar por sí solo.

El modelo subyacente, Qwen4-35B-A3B, pertenece a la familia Qwen y emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token. Sobre él, IST Austria DASLab aplica sus técnicas GSQ y RCO, que separan la tabla n-gram del resto de pesos para permitir cuantizaciones agresivas del cuerpo principal sin degradar la recuperación de tokens raros. Este repositorio cubre precisamente esa tabla, el componente que más se resiente con cuantizaciones de 4 bits.

La relevancia práctica es acotada pero clara: permite ejecutar builds de Qwen4-35B-A3B en configuraciones de VRAM ajustada (por ejemplo, un cuerpo IQ3_XXS de ISTA-DASLab más esta tabla IQ4_NL) con una pérdida de calidad en HumanEval+ y MBPP+ dentro del ruido estadístico, y con velocidades de decodificación y prompt que varían menos del 2,2 % respecto a la tabla BF16. Está pensado para usuarios de llama.cpp con soporte de `--ple` y para pipelines domésticos de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B); este repositorio contiene únicamente la tabla n-gram del build GSQ-RCO |
| Parámetros totales | 20.480.458.752 (según safetensors del repo; corresponde a la tabla, no al modelo completo) |
| Parámetros activos | 3B (del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_NL (tabla n-gram); builds completos disponibles en IQ3_XXS, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. Sobre él, ISTA-DASLab aplica GSQ (cuantización con escalado por grupo) y RCO (una variante de cuantización con rotación o corrección, según el paper arXiv:2605.00649), técnicas que permiten comprimir el cuerpo del modelo a 3-4 bits preservando calidad. Un componente clave de estos builds es la tabla n-gram, que se mantiene en mayor precisión porque codifica asociaciones de tokens poco frecuentes y es especialmente sensible a la cuantización.

Este repositorio concreto toma la tabla BF16 de ISTA-DASLab y la recuantiza a IQ4_NL usando `ggml_quantize_chunk` mediante el script `ngram_quant.py`. El header conserva las mismas claves de split, nombre de tensor y forma; solo cambian el tipo y los bytes. Las filas de la tabla tienen 128 valores de ancho, demasiado cortas para K-quants, de ahí la elección de IQ4_NL. La reproducibilidad está documentada: ejecutado con `q8_0`, el mismo script reproduce byte a byte la tabla Q8_0 de ISTA-DASLab (header y primer millón de filas verificados). No se documentan en esta ficha detalles sobre el dataset de entrenamiento del modelo base, ni sobre RLHF/DPO, ni sobre innovaciones como decodificación especulativa, al no estar disponibles en la información proporcionada.

## Capacidades

- Generación de código: los benchmarks publicados (HumanEval+, MBPP+) confirman capacidad de síntesis y resolución de problemas de programación en el build completo.
- Razonamiento y matemáticas: herencia del modelo base Qwen4-35B-A3B; no se detallan métricas específicas en esta información.
- Recuperación de nombres raros y hechos poco frecuentes: es precisamente la función que la tabla n-gram preserva y la que el autor advierte que no midió; para ese caso recomienda Q8_0 o BF16.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad de despliegue: funciona en llama.cpp (builds b12977 y posteriores con `--ple`) y en aplicaciones que siguen enlaces simbólicos como LM Studio (requiere copia, no enlace).

## Casos de uso

- Inferencia local de Qwen4-35B-A3B en VRAM ajustada: combinar un cuerpo IQ3_XXS de ISTA-DASLab con esta tabla IQ4_NL reduce el espacio ocupado por la tabla de 40,96 GB a 11,52 GB, permitiendo ejecutar el modelo en equipos donde la tabla BF16 no cabría.
- Evaluación de código en local: el build completo con esta tabla mantiene HumanEval+ en 89,6 % y MBPP+ en 71,2 %, adecuado para pipelines de generación y revisión de código sin depender de APIs externas.
- Reproducción de experimentos de cuantización: el script `ngram_quant.py` y el hash SHA-256 documentado permiten verificar la recuantización y comparar IQ4_NL con Q8_0 y BF16 en condiciones controladas.
- Despliegue en llama.cpp con `--ple`: builds recientes permiten pasar la tabla como fichero separado sin renombrar ni enlazar, útil en entornos donde no se quieren enlaces simbólicos.
- Integración en LM Studio y apps de escritorio: copiando el fichero con el nombre `-00002-of-00002.gguf` correspondiente al build principal, se puede cargar en aplicaciones que no siguen enlaces simbólicos.
- Experimentación con variantes del modelo base: el autor publica builds `omp` y `abliterated + omp` que aceptan esta misma tabla, lo que facilita comparar el efecto de la cuantización de la tabla entre variantes sin cambiar el resto del pipeline.
- Benchmarking de velocidad: útil para medir el impacto de la cuantización de la tabla en throughput de prompt y decodificación (documentado en menos del 2,2 % de diferencia frente a BF16).

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con el cuerpo IQ3_XXS de ISTA-DASLab como primer fichero, sobre Splash 1.8.0:

| Tabla | Tamaño | HumanEval+ | MBPP+ | Tareas estrictas |
|---|---:|---:|---:|---:|
| BF16 (ISTA-DASLab) | 40,96 GB | 88,4 % | 70,9 % | 85/96 |
| Q8_0 (ISTA-DASLab) | 21,76 GB | 90,9 % | 70,1 % | 86/96 |
| IQ4_NL (este repo) | 11,52 GB | 89,6 % | 71,2 % | 83/96 |

El autor indica que todas las diferencias están dentro del ruido y que las velocidades de decodificación y prompt coinciden con una variación inferior al 2,2 %. Advierte que estas son pruebas de código y que la tabla importa sobre todo para recordar nombres y hechos raros, aspecto que no midió.

## Requisitos de hardware

- VRAM estimada: la tabla IQ4_NL ocupa 11,52 GB; el cuerpo IQ3_XXS de ISTA-DASLab se suma a esa cifra. El total del build completo no está desglosado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; con 11,52 GB solo para la tabla, un build completo requiere previsiblemente GPUs de gama alta o configuraciones con memoria unificada, pero el dato no se confirma.
- Opciones de despliegue: llama.cpp (builds b12977 y posteriores con `--ple`), LM Studio (requiere copia del fichero con el nombre `-00002-of-00002.gguf`), Splash 1.8.0 (usado para los benchmarks). vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: el autor reporta que decodificación y prompt varían menos del 2,2 % frente a la tabla BF16, sin cifras absolutas.

## Comparativa con modelos similares

| Tabla | Repositorio | Tamaño | HumanEval+ | MBPP+ | Licencia |
|---|---|---:|---:|---:|---|
| BF16 | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 40,96 GB | 88,4 % | 70,9 % | Apache-2.0 |
| Q8_0 | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 21,76 GB | 90,9 % | 70,1 % | Apache-2.0 |
| IQ4_NL | halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF | 11,52 GB | 89,6 % | 71,2 % | Apache-2.0 |

No se dispone de información sobre otras tablas n-gram cuantizadas de terceros para comparar más allá de las tres variantes del propio ecosistema GSQ-RCO.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el primer fichero del build correspondiente, no se puede cargar ni ejecutar.
- La cuantización IQ4_NL reduce la similitud coseno a 0,997 frente a BF16 (0,99999 en Q8_0); el autor no midió el impacto en recuperación de nombres raros y hechos poco frecuentes, que es precisamente donde la tabla importa.
- Los benchmarks publicados son solo de código (HumanEval+, MBPP+); no hay datos de MMLU, GSM8K ni otras tareas.
- Requiere builds de llama.cpp con soporte `--ple` o aplicaciones que sigan enlaces simbólicos; LM Studio necesita copia manual del fichero.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Restricciones de licencia: Apache-2.0, igual que la tabla original; se recomienda citar los papers GSQ y RCO de ISTA-DASLab si se usa en trabajo derivado.
- El panel de GGUF de Hugging Face muestra "4-bit" y "20B parámetros", lo que describe la tabla, no un modelo ejecutable; no confundir con las especificaciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF
- Modelo base (tabla BF16 y Q8_0): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Build omp de halfbit: https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF
- Build abliterated + omp de halfbit: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Repositorio de ISTA-DASLab: https://github.com/IST-DASLab
- Script de cuantización: `ngram_quant.py` (incluido en el repositorio)
