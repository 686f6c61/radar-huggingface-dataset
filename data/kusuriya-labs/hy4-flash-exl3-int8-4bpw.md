# kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw

## Resumen

Hy4-flash-EXL3-INT8-4bpw es una cuantización derivada del modelo Tencent Hy4-flash, publicada por kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales a un esquema EXL3-INT8 con decodificador de 4 bits (4,0207 bpw almacenados) y cabeza `lm_head` de 6 bits, manteniendo routers y normas en su precisión original. El objetivo es reducir el peso en disco y la huella de memoria del modelo base (103.527 millones de parámetros) para hacer viable su despliegue en hardware con memoria limitada, en particular GPUs AMD Radeon.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco habitual (EXL3 con multiplicación INT8, calibración mixta y conversión de los embeddings Engram a FP8 E4M3). Por otro, advierte de una dependencia crítica: los pesos no se pueden cargar con Transformers estándar, sino que requieren una implementación específica publicada en un PR aún sin fusionar del repositorio `shelf`. El repositorio original está además programado para su eliminación tras el 31 de diciembre de 2026, habiéndose consolidado en un repositorio unificado con revisión `4bpw`.

El modelo base pertenece a la familia Hy4 de Tencent y su licencia es la Tencent Hy License 1.0, que no equivale a Apache 2.0 y establece condiciones específicas para servicios MaaS de gran escala. Esta ficha se centra en la versión cuantizada y en las mediciones publicadas por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Tencent Hy4-flash (detalles del base no disponibles en la informacion proporcionada) |
| Parametros totales | 103.527.017.765 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 mul24, decodificador de 4 bits (4,0207 bpw almacenados; 4,0228 bpw incluyendo lineales sin cuantizar), `lm_head` de 6 bits, embeddings Engram en FP8 E4M3 con escalas BF16 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (identificador `tencent-hy-license`, etiquetada como `other`) |
| Formato de pesos | safetensors (143.688.903.720 bytes, aproximadamente 133,82 GiB de datos de tensores) |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: es una conversión de pesos del modelo base `tencent/Hy4-flash` (revisión `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959`). La arquitectura subyacente corresponde a la del modelo original de Tencent, cuyos detalles completos (número de capas, dimensión oculta, mecanismo de atención, composición del corpus de entrenamiento y fases de alineación como RLHF o DPO) no se recogen en la información disponible. Lo que sí se documenta es el proceso de cuantización.

La conversión aplica EXL3-INT8 con multiplicación de 24 bits sobre el decodificador, dejando routers, normas y otros tensores excluidos en su precisión original. Los cuatro embeddings Engram se transforman a FP8 E4M3 en bloques con escalas BF16. La calibración empleó 128 filas de 1024 tokens extraídas del corpus mixto estándar incluido en EXL3 (c4, código, multilingüe, técnico, wiki, tiny y tokens aleatorios), procesado con el tokenizador de Hy4; el SHA-256 de los tokens de calibración es `c939c8be8c405580208b9ba6178a31a6fda4030691d31ec25da93d34df7a6f24`. La herramienta usada fue `tools/hy4_flash` de `rocm_exl3_forme`. La visión y el módulo DFly no se incluyen en este repositorio; el drafter DFly se distribuye por separado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Hy4-flash; las capacidades específicas del base no se detallan en la información disponible.
- Cuantización orientada a inferencia en GPUs AMD mediante ROCm, con soporte de ejecución multi-GPU (EP y TP documentados).
- Decodificación especulativa mediante el drafter DFly2 separado (`Hy4-flash-DFly-EXL3-INT8-4bpw`), con tasas de aceptación medidas de 1,98 y 1,78 borradores aceptados de media en las pruebas BetterBench de código y chat.
- Evaluación de conocimiento factual de respuesta corta mediante PopQA (300 preguntas), con 119/300 por coincidencia de subcadena y 112/300 por coincidencia exacta.
- No incluye capacidades de visión en este repositorio (excluidas explícitamente de la conversión).
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada para esta variante cuantizada.

## Casos de uso

- Despliegue de inferencia en clústeres AMD con ROCm: el formato EXL3-INT8 y las mediciones sobre cuatro R9700 (32 GiB) permiten servir el modelo en configuraciones EP=1/TP=4 o EP=4/TP=1, reduciendo la memoria por GPU frente a los pesos originales.
- Generación de texto a gran escala con decodificación especulativa: combinando este repositorio con el drafter DFly2 se alcanzan 126,3 tok/s de decodificación con entradas de 2048 tokens en la configuración TP=4, adecuado para cargas de chat interactivo.
- Servicio por lotes de baja latencia: en la configuración EP=4/TP=1 se midieron 149,3 tok/s agregados con 4 peticiones concurrentes de 64 tokens, útil para APIs internas con concurrencia moderada.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible para validar herramientas EXL3 sobre arquitecturas con embeddings Engram, dado que el autor publica el informe de conversión y el hash de calibración.
- Investigación sobre fidelidad numérica de cuantizaciones: la comparación de logits finales frente a CPU (L2 relativo de 0,133 frente a un control de 0,139 por orden de acumulación) y la coincidencia greedy de 256 tokens permiten estudiar el impacto de la cuantización en la estabilidad de la generación.
- Pruebas de integración de implementaciones no estándar: útil para equipos que desarrollan o validan el soporte de Hy4-flash en `shelf` (PR #39, #50 y #51), ya que Transformers por sí solo no carga estos pesos.
- Evaluación de conocimiento factual: el conjunto PopQA con 300 preguntas proporciona una referencia rápida para comparar variantes de cuantización sobre la misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante. Las únicas métricas publicadas son de velocidad y de evaluación factual:

| Prueba | Configuración | Resultado |
|---|---|---|
| Prefill, entrada fija de 2048 tokens en inglés, temperatura 0 | Build inicial EP=3 (1 R9700 + 2 V620) | 676,6 tok/s |
| Decodificación con DFly2, misma entrada | Build inicial EP=3 | 50,65 tok/s |
| BetterBench code / chat | Build inicial EP=3 | 14,22 / 12,31 tok/s; 1,98 / 1,78 borradores aceptados |
| Fidelidad de logits finales frente a CPU (L2 relativo) | Build inicial EP=3 | 0,133 (control de orden de acumulación en CPU: 0,139) |
| Coincidencia greedy de 256 tokens | Build inicial EP=3 | Coincidente |
| Decodificación, entrada 128 tokens, normal / DFly2 | 4×R9700, ROCm 10.1, EP=1, TP=4, greedy 127 tokens | 48,1 / 77,1 tok/s |
| Decodificación, entrada 2048 tokens, normal / DFly2 | 4×R9700, ROCm 10.1, EP=1, TP=4 | 39,0 / 126,3 tok/s |
| Entrada 128 tokens, generación 256 tokens, normal / adaptativo | 4×R9700, EP=4, TP=1, K=4 | 50,4 / 49,3 tok/s |
| 4 peticiones × 64 tokens, agregado | 4×R9700, EP=4, TP=1 | 149,3 / 152,6 tok/s |
| PopQA 300 preguntas, respuesta corta | Build de evaluación no fusionado, objetivo 4 bpw con Engram FP8 | 119/300 por subcadena; 112/300 exacta |

Las mediciones de velocidad proceden de implementaciones no fusionadas y dependen del hardware y de la carga; el propio autor advierte que no se evaluaron perplejidad ni benchmarks de calidad en las pruebas iniciales, y que la evaluación PopQA no se comparó contra el objetivo BF16.

## Requisitos de hardware

- El repositorio ocupa 144,4 GB y los datos de tensores suman 133,82 GiB, por lo que la inferencia requiere agregar memoria entre varias GPU; no cabe en una única GPU de consumo de 24 GB ni en una de 32 GB.
- GPU validadas por el autor: AMD Radeon R9700 de 32 GiB (hasta cuatro unidades) y AMD V620, todas con ROCm 10.1.
- Configuraciones medidas: EP=3 (1 R9700 + 2 V620), EP=1/TP=4 y EP=4/TP=1 sobre cuatro R9700.
- No se documentan requisitos ni pruebas en GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: exclusivamente la implementación de `shelf` (PR #39 y posteriores, sin fusionar a fecha de 25 de noviembre de 2026); Transformers por sí solo no puede cargar estos pesos. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 676,6 tok/s de prefill y hasta 126,3 tok/s de decodificación con DFly2 en TP=4; 149,3 tok/s agregados con 4 peticiones concurrentes en EP=4/TP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-INT8-4bpw (esta ficha) | 103.527.017.765 | no disponible | EXL3-INT8 4 bpw, Engram FP8 | Tencent Hy License 1.0 | Requiere implementación `shelf` no fusionada |
| tencent/Hy4-flash (base) | no disponible | no disponible | BF16 (presumiblemente) | Tencent Hy License 1.0 | Pesos originales en Hugging Face |
| Hy4-flash-DFly-EXL3-INT8-4bpw | no disponible | no disponible | EXL3-INT8 4 bpw | no disponible | Drafter complementario del mismo autor |

No se dispone de datos de benchmarks comparativos frente al modelo base ni frente a otras cuantizaciones del mismo modelo en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento cualitativo.

## Limitaciones y advertencias

- No es cargable con Transformers estándar: requiere la implementación de `shelf` publicada en PRs sin fusionar, lo que supone un riesgo de mantenimiento y de reproducibilidad en producción.
- El repositorio original se eliminará después del 31 de diciembre de 2026; las descargas nuevas deben usar `kusuriya-labs/Hy4-flash-EXL3-INT8` con `--revision 4bpw`.
- No se han publicado evaluaciones de perplejidad ni benchmarks de calidad estándar; la única evaluación de conocimiento (PopQA) no se comparó contra el modelo BF16, por lo que no se puede cuantificar la pérdida de calidad respecto al original.
- La licencia Tencent Hy License 1.0 no equivale a Apache 2.0: exige incluir la licencia en redistribuciones, indicar modificaciones y mantener avisos; el artículo 10 requiere licencia escrita adicional para servicios MaaS con ingresos globales superiores a 50 millones de USD en 12 meses o más de 100 millones de usuarios mensuales, con excepción de uso interno según el artículo 10.3.
- La visión y el módulo DFly no están incluidos; cualquier caso de uso multimodal requiere artefactos adicionales.
- Los idiomas soportados no se documentan, y la calibración se realizó con un corpus mixto que incluye textos multilingües, pero sin evaluación por idioma.
- Las métricas de velocidad provienen de builds no fusionados y de hardware AMD concreto; no deben extrapolarse a otras GPUs o versiones de software.
- No se documentan sesgos, tasas de alucinación ni comportamientos de seguridad específicos de esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw
- Repositorio unificado: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8/tree/4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Drafter DFly: https://huggingface.co/kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw
- Implementación shelf PR #39: https://github.com/kusuriya-labs/shelf/pull/39
- Implementación shelf PR #50: https://github.com/kusuriya-labs/shelf/pull/50
- Implementación shelf PR #51: https://github.com/kusuriya-labs/shelf/pull/51
- Informe de evaluación PopQA: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261121/ngram_q_step3_popqa_gen.md
