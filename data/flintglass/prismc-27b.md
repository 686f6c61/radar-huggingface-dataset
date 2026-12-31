# flintglass/PrismC-27B

## Resumen

`flintglass/PrismC-27B` (Wave 57) es un adaptador LoRA de tipo PEFT en 100 % Apache-2.0 especializado en programación de sistemas en ISO C17, obtenido mediante ajuste fino de `Qwen/Qwen3.8-27B` sobre el corpus sintético `flintglass/PrismC-Hard-Corpus`. No es un modelo completo: el repositorio ocupa 0,7 GB y contiene únicamente los pesos del adaptador (safetensors) para aplicar sobre la base de 27B parámetros.

El problema que aborda es la fiabilidad de compilación y la corrección bajo condiciones estrictas de C17: todas las soluciones del corpus se compilan y ejecutan con GCC usando `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm`, evaluadas contra tests visibles y conjuntos ocultos adversariales. Su relevancia práctica radica en que reduce errores de compilación con `-Werror` y fallos de comportamiento indefinido (UBSan), problemas que penalizan la generación de código C en producción.

En la tabla `hard_test` publicada (n=313) el adaptador eleva el Pass@1 con todas las condiciones activas del 27,80 % al 39,30 % (+11,50 puntos) respecto a la base idéntica, con una tasa de compilación sin avisos del 78,6 % y una reducción del 16,3 % en tokens de salida promedio. La longitud de contexto, los parámetros activos y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `Qwen/Qwen3.8-27B`) + adaptador LoRA PEFT |
| Parametros totales | 27B en el modelo base; el adaptador ocupa 0,7 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; existe GGUF `Q4_K_M` (15,59 GB) publicado aparte en `flintglass/PrismC-27B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |
| Modelo base | `Qwen/Qwen3.8-27B` |
| Dataset de entrenamiento | `flintglass/PrismC-Hard-Corpus` (sintético) |
| Libreria | peft |
| Region | US |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso `Qwen/Qwen3.8-27B` sobre el que se aplica un adaptador LoRA. El ajuste fino se realizó exclusivamente sobre `flintglass/PrismC-Hard-Corpus`, un corpus sintético generado con `google/gemma-4-26b-a4b-it` (licencia Apache-2.0) cuyas soluciones fueron verificadas en vivo con GCC en modo C17 con `-Werror`, `-Wshadow` y UBSan. La selección de checkpoint fue estricta sobre `validation`, con `best_epoch=1`.

La peculiaridad técnica es el criterio de verificación: las soluciones no se aceptan por similitud textual, sino por compilación limpia y ejecución frente a tests unitarios visibles y un conjunto oculto adversarial. No se menciona el uso de RLHF ni de DPO, ni la composición detallada del dataset, ni el número total de tokens de entrenamiento. La documentación advierte explícitamente que el corpus cubre cabeceras de biblioteca estándar y algoritmos autocontenidos en C17 puro, quedando fuera de la distribución evaluada los sistemas de build multiarchivo, los sockets POSIX y las bibliotecas de terceros.

## Capacidades

- Generación de código ISO C17 con foco en escribir código que compile sin avisos bajo `-Werror`, `-Wall`, `-Wextra` y `-Wshadow`.
- Reducción de comportamiento indefinido detectable por UBSan (aritmética con signo, desplazamientos, índices fuera de rango en estructuras de control).
- Generación de estructuras y algoritmos autocontenidos con cabeceras de la biblioteca estándar C17 y enlazado con `libm`.
- Mayor concisión en las soluciones: 902,8 tokens de salida promedio frente a 1078,3 de la base (−16,3 %).
- Mejora de la tasa de compilación sin avisos: del 59,1 % al 78,6 % en el conjunto evaluado.
- Razonamiento y capacidades generales heredadas del modelo base, aunque no cuantificadas en la información disponible.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües o de visión: no disponible en la información proporcionada.

## Casos de uso

- Generación de código C17 para revisión humana en pipelines de integración continua: el adaptador prioriza salidas que compilan con `-Werror`, por lo que se puede integrar en un paso de generación seguido de compilación automática y descarte de candidatos con avisos, reduciendo el coste de revisión manual.
- Migración y endurecimiento de código existente: dado su entrenamiento con UBSan y `-fno-sanitize-recover=all`, es adecuado para proponer reescrituras de funciones con aritmética sospechosa o índices no comprobados en módulos autocontenidos.
- Datos sintéticos de entrenamiento y evaluación para C: con un Pass@1 del 39,3 % en condiciones estrictas, puede utilizarse como generador de candidatos y, tras filtrado con GCC y tests, como fuente de ejemplos positivos para otros modelos.
- Implementación de estructuras de datos y algoritmos en C puro: el corpus cubre biblioteca estándar y algoritmos autocontenidos, por lo que encaja en tareas como tablas hash, árboles, ordenación y parsers simples sin dependencias externas.
- Evaluación comparativa de modelos en tareas de programación de sistemas: la tabla `hard_test` (n=313) con Pass@1 visible/oculto y tasa de compilación sin avisos permite usar el adaptador como referencia reproducible frente a modelos de 27B–120B.
- Asistencia a desarrolladores de firmware y sistemas embebidos en entornos donde se exige C17 estricto: la compilación sin avisos y la ausencia de comportamiento indefinido son requisitos habituales y verificables mediante el mismo pipeline de GCC.
- Redacción de código en un contexto donde el coste por token importa: la reducción del 16,3 % en tokens de salida acelera la generación y abarata la inferencia frente a la base sin ajuste.

## Benchmarks y rendimiento

Resultados publicados en `hard_test` (n=313), comparando el modelo base idéntico y otros modelos con todas las condiciones de compilación activas:

| Modelo | All-C17 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| `flintglass/PrismC-27B` (27B denso) | 39,30 % | 78,6 % | 71,9 % | 39,3 % | 902,8 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| Base idéntica (`Qwen/Qwen3.8-27B`) | 27,80 % | 59,1 % | 49,5 % | 27,8 % | 1078,3 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |

Mejora del adaptador frente a la base idéntica: +11,50 puntos en All-C17 Pass@1, +19,5 puntos en tasa de compilación sin avisos, +22,4 puntos en Pass visible y +11,5 puntos en Pass oculto. El autor señala que los benchmarks son autocontenidos en C17 estándar y no cubren sistemas de build multiarchivo, sockets POSIX ni bibliotecas de terceros. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio es un adaptador LoRA de 0,7 GB, por lo que exige cargar además la base `Qwen/Qwen3.8-27B` (27B parámetros densos).
- Estimación para inferencia en precisión completa (BF16/FP16): del orden de 54 GB de pesos, más caché KV; no disponible en la información del autor y calculada a partir del tamaño del modelo. Hace falta una GPU de 80 GB (A100 80GB, H100) o reparto multi-GPU para pesos sin cuantizar.
- Cuantizado a 4 bits (por ejemplo `Q4_K_M`), el GGUF publicado ocupa 15,59 GB: cabe en una RTX 4090 (24 GB) con margen para contexto moderado y en RTX 3090/4080, y de forma ajustada en GPUs de 16–24 GB según longitud de contexto.
- Opciones de despliegue: `llama.cpp` y Ollama con el GGUF `Q4_K_M` de `flintglass/PrismC-27B-GGUF`; vLLM o TGI con soporte de adaptadores PEFT para el adaptador sobre la base en precisiones altas; también es posible fusionar el adaptador en los pesos base para simplificar el despliegue.
- Latencia y throughput: no disponible en la información proporcionada. El único dato de coste indirecto es la reducción del 16,3 % en tokens de salida promedio (902,8 frente a 1078,3), que se traduce en un ahorro proporcional en tiempo y memoria de cómputo durante la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-C17 Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `flintglass/PrismC-27B` | 27B denso + LoRA | no disponible | 39,30 % | Apache-2.0 | HF (adaptador PEFT) y GGUF `Q4_K_M` |
| `google/gemma-4-31b-it` | 31B | no disponible | 43,13 % | no disponible en la información | HF |
| `deepseek/deepseek-v3.2` | MoE (tamaño no disponible) | no disponible | 37,06 % | no disponible en la información | HF |
| `Qwen/Qwen3.8-27B` (base idéntica) | 27B denso | no disponible | 27,80 % | no disponible en la información | HF |
| `openai/gpt-oss-120b` | 120B | no disponible | 17,57 % | no disponible en la información | HF |
| `qwen/qwen3.5-35b-a3b` | 35B-A3B (MoE) | no disponible | 14,06 % | no disponible en la información | HF |

El adaptador queda 3,83 puntos por debajo de Gemma-4-31B-IT en Pass@1, pero es el mejor de la tabla en tasa de compilación sin avisos (78,6 %) y en concisión (902,8 tokens promedio), y supera a modelos de tamaño muy superior como GPT-OSS-120B en la misma distribución de evaluación.

## Limitaciones y advertencias

- Distribución restringida: los benchmarks y el entrenamiento cubren C17 autocontenido con biblioteca estándar y `libm`; no hay cobertura declarada de sistemas de build multiarchivo, sockets POSIX ni bibliotecas de terceros, por lo que el rendimiento fuera de ese dominio no está respaldado.
- Es un adaptador, no un modelo completo: requiere descargar y cargar `Qwen/Qwen3.8-27B`, con los requisitos de memoria y los términos de licencia de la base (no detallados en la información disponible).
- Corpus sintético generado con `google/gemma-4-26b-a4b-it`: puede heredar sesgos y estilos del generador, y la verificación por compilación y tests no garantiza corrección semántica ni ausencia total de errores lógicos.
- Riesgo de alucinación en APIs poco comunes: la garantía de compilación solo aplica al subconjunto de la biblioteca estándar presente en el corpus; fuera de él debe validarse siempre con compilación y sanitizers.
- Contexto, idiomas y parámetros activos no disponibles: no se puede planificar el uso en conversaciones largas o en producción multilingüe sin consultar la documentación del modelo base.
- Licencia Apache-2.0 en el adaptador: permite uso comercial, pero conviene verificar la licencia del modelo base, no incluida en la información proporcionada.
- Repositorio recién creado (0 descargas, 0 likes) y sin pipeline declarado: no hay evidencia comunitaria de estabilidad ni de comportamiento en producción.
- La comparación con otros modelos se basa en la tabla del propio autor y en el conjunto `flintglass/PrismC-Hard-Corpus`; no hay evaluación independiente.
- La etiqueta de idiomática y la versión de la base aparecen con inconsistencias en la tabla publicada (`qwen/qwen3.5-27b` como etiqueta de Qwen3.8-27B), lo que limita la trazabilidad de las cifras comparadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismC-27B
- GGUF cuantizado `Q4_K_M` para llama.cpp / Ollama: https://huggingface.co/flintglass/PrismC-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo generador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
