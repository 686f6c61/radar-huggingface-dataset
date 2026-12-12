# msime/pinyin-ime-keystroke-reranker-25M

## Resumen

`pinyin-ime-keystroke-reranker-25M` es un modelo de lenguaje a nivel de carácter desarrollado por el autor `msime` dentro del proyecto `chinese-ime-lm`, orientado a la reordenación de candidatos en un motor de entrada de pinyin chino. No es un modelo generativo ni un decodificador de pinyin: recibe la lista de candidatos ya construida por el motor y decide cuál de ellos está respaldado por el contexto previo, asignando a cada candidato una puntuación de log-probabilidad media por carácter. Con 24,9 millones de parámetros y un contexto de 64 caracteres, está diseñado para ejecutarse en el dispositivo en cada pulsación de tecla.

La relevancia del modelo reside en su enfoque de despliegue: se publica como un grafo de ONNX Runtime (`lm_step.ort`, 30,8 MB) con pesos cuantizados dinámicamente a uint8, pensado para integrarse en un motor de entrada nativo. La elección de uint8 frente a int8 es deliberada: según el autor, con int8 los kernels seleccionados por ONNX Runtime según las capacidades de la CPU (I8MM) producían 42 discrepancias en 6.317 casos entre dos Mac, mientras que con uint8 las puntuaciones son idénticas bit a bit.

Esta es la segunda versión (`rerank-v2`) de la familia, entrenada específicamente para el contexto de conversaciones de chat, donde el contexto previo son varios mensajes consecutivos del mismo usuario separados por saltos de línea. La versión 1 no había visto ese formato. El modelo forma parte de una familia de tres artefactos: este `8x448` para escritorio y móviles recientes, un `6x256` de 7,96M parámetros para móviles antiguos, y un modelo de frase completo de 4,25M parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje a nivel de carácter con caché de atención (grafo ONNX Runtime `lm_step`); detalles de capas y cabezas no disponibles |
| Parametros totales | 24,9M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres (`context_chars`) |
| Tipos de cuantizacion | Pesos dinámicos uint8 (30,8 MB); no se publican otras variantes |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX Runtime (`.ort`), más `model.json`, `vocab.json` y `required_operators_and_types.config` |

## Arquitectura y entrenamiento

El modelo es un transformer a nivel de carácter con atención sobre una caché explícita. La inferencia se organiza en dos modos: al confirmar texto, el contexto (secuencia de ids de carácter que empieza con BOS, hasta 64 caracteres) se procesa sobre una caché vacía; en cada pulsación de tecla solo se procesan los prefijos de candidato que aún no están en caché, compartiendo prefijos comunes y omitiendo el último carácter de cada candidato, de modo que el último nodo del contexto predice el primer carácter de cada candidato. La salida son puntuaciones `[B]` de log-probabilidad media por carácter, junto con la caché extendida (`next_k`, `next_v`, `next_h`, `next_z`) que se reinyecta en la siguiente pulsación.

El entrenamiento se documenta en el repositorio `metasequoiaime/chinese-ime-lm`. La versión 2 parte de la versión 1 y se entrena con 1.352 segmentos sintéticos de chat de un solo hablante generados con `deepseek-v4-pro`, con 39.410 grupos de candidatos puntuados por un profesor de 9B. Como el entrenamiento exclusivo en chat degradaba las evaluaciones generales, el modelo final es una interpolación de pesos con la versión 1, tomando el 70% de los pesos nuevos. Los corpus declarados son `allenai/c4`, `HuggingFaceFW/fineweb-2` y `silver/lccc`. El vocabulario (`vocab.json`) y el fichero de operadores son idénticos byte a byte a los de la versión 1, por lo que la sustitución es directa. Los dos modelos de la familia usan conjuntamente solo 27 operadores, lo que permite una compilación reducida de ONNX Runtime de aproximadamente 1,5 MB enlazada estáticamente.

## Capacidades

- Reordenación de candidatos de entrada de pinyin a nivel de carácter: puntúa cada candidato con la log-probabilidad media por carácter dado el contexto.
- Modelado de contexto conversacional: la versión 2 está entrenada para contextos formados por mensajes previos del mismo usuario separados por saltos de línea.
- Manejo de contexto largo de conversación dentro de la ventana de 64 caracteres.
- Inferencia incremental por pulsación de tecla con caché de atención reutilizable y compartición de prefijos entre candidatos.
- Tratamiento de caracteres fuera de vocabulario mediante el token `unk`.
- No realiza decodificación de pinyin: no convierte una cadena de pinyin en texto chino.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al chino.

## Casos de uso

- Motor de entrada de pinyin en escritorio: el modelo se integra en el host del IME y reordena la lista de candidatos en cada pulsación, con una latencia p95 de unos 4 ms en Apple M1 Max y M4 Pro con 2 hilos, lo que lo hace viable en el bucle de tecleo.
- Teclado de pinyin en móviles recientes: en iPhone 17 con 2 hilos la latencia p95 medida es de 3,8–4,1 ms, adecuada para reordenar candidatos sin introducir retardo perceptible.
- Corrección de elección en conversaciones de chat: al modelar los mensajes previos del mismo usuario, evita errores típicos de contexto conversacional (el ejemplo documentado es elegir «喝吧» en lugar de «你和爸» cuando el contexto es «妈»).
- Selección adaptativa por hardware: el host carga primero este modelo y mide una página de carga pesada; si supera los 10 ms, conmuta al modelo `6x256` de 7,96M parámetros, lo que permite un mismo motor con dos niveles de calidad y coste.
- Sustitución directa sobre la versión 1: al mantener `vocab.json` y `required_operators_and_types.config` idénticos, se puede desplegar como reemplazo sin cambios en el código de integración.
- Validación de motores de entrada: el script `export_step.py --golden` genera `golden.jsonl` con candidatos y puntuaciones por pulsación, útil para pruebas de regresión del runtime.
- Distribución en aplicaciones de escritorio con binarios reducidos: al necesitar solo 27 operadores, permite enlazar estáticamente una compilación mínima de ONNX Runtime de unos 1,5 MB.

## Benchmarks y rendimiento

Evaluación sobre `eval/sentences-ctx-v1/` (6.317 casos extraídos de textos fuera del corpus de entrenamiento, con grupos de candidatos grabados de un IME real):

| Modelo | Con contexto (5.468) | Sin contexto (849) |
|---|---|---|
| **Este modelo (`8x448`)** | **91,4%** (4.997) | 82,7% (702) |
| Versión 1 (`rerank-v1`) | 91,9% | 82,7% |
| `pinyin-ime-keystroke-reranker-8M` (`6x256`) | 90,1% (4.929) | **83,0%** (705) |
| `pinyin-ime-reranker-4M` (`model-v1`) | 79,5% | 76,1% |

Evaluación en el motor MSIME real (con corrección de pinyin, grupo de frases de 32 candidatos, acierto en la primera pulsación de espacio):

| Conjunto | Versión 1 | Versión 2 (este modelo) |
|---|---|---|
| Chat de un solo hablante con contexto (330 segmentos) | 80,6% | **83,3%** |
| Chat sin contexto (330 segmentos) | 80,0% | **82,7%** |
| MSIME sentences, cuatro conjuntos (1.580 frases) | 87,8% | 87,8% |
| ctx-v1 con contexto (5.468) | **91,9%** | 91,4% |
| ctx-v1 sin contexto (849) | 82,7% | 82,7% |

En la comparación por pares con la versión 1 en chat con contexto, la versión 2 acierta 11 segmentos más y 2 menos (p = 0,02). La caída de 0,5 puntos en ctx-v1 con contexto es el coste documentado de la especialización en chat.

Latencia p95 por pulsación medida en el runtime real de MSIME (643 casos, unas 8.100 pulsaciones, dos rondas):

| Dispositivo | Modelo usado | p95 por pulsación | `model-v1` 4,25M en el mismo dispositivo |
|---|---|---|---|
| Apple M1 Max / M4 Pro (2 hilos) | 8x448 | ~4 ms | ~6 ms |
| iPhone 17 (2 hilos) | 8x448 | 3,8–4,1 ms | 4,8–5,4 ms |
| iPhone XR (2 hilos) | 6x256 | 4,4–4,9 ms | 11,1–11,9 ms |
| Pixel 3 XL (4 hilos) | 6x256 | 9,3 ms | 38–40 ms |

## Requisitos de hardware

- Huella en disco: 30,8 MB para el grafo `.ort` con pesos uint8, más los ficheros JSON auxiliares.
- VRAM/RAM estimada para inferencia: no se publica un dato explícito; el tamaño de los pesos (30,8 MB) y las cachés float32 indican un consumo de memoria muy reducido, apto para ejecución en CPU.
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo y en CPU de escritorio y móvil; no requiere acelerador dedicado.
- Despliegue: ONNX Runtime con compilación reducida a los 27 operadores declarados en `required_operators_and_types.config` (aproximadamente 1,5 MB enlazado estáticamente). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: p95 de 3,8–4,1 ms en iPhone 17 y ~4 ms en M1 Max/M4 Pro con 2 hilos; 9,3 ms en Pixel 3 XL con 4 hilos usando el modelo pequeño de la familia.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Fichero (uint8) | Contexto | ctx-v1 con contexto | ctx-v1 sin contexto | Licencia |
|---|---|---|---|---|---|---|
| **Este modelo (`8x448`)** | 24,9M | 30,8 MB | 64 caracteres | **91,4%** | 82,7% | Apache-2.0 |
| `pinyin-ime-keystroke-reranker-8M` (`6x256`) | 7,96M | 8,2 MB | no disponible | 90,1% | **83,0%** | Apache-2.0 |
| `pinyin-ime-reranker-4M` (`model-v1`) | 4,25M | no disponible | no disponible | 79,5% | 76,1% | Apache-2.0 |

El modelo `6x256` lee los candidatos mediante un único producto escalar (autonormalizado en entrenamiento), mientras que este `8x448` aplica softmax sobre todo el conjunto de caracteres. La elección entre ambos es una cuestión de rendimiento del dispositivo, no de calidad: el host carga primero el `8x448` y conmuta al `6x256` si una página de carga pesada supera los 10 ms.

## Limitaciones y advertencias

- No decodifica pinyin: alimentarlo con una cadena de pinyin no produce texto chino; requiere que el motor aporte la lista de candidatos.
- No sustituye a `sentence-model.safetensors`, el fichero safetensors autodescriptivo del crate `chinese-ime-lm`; el formato y la forma de invocación son distintos.
- Ventana de contexto limitada a 64 caracteres, truncando el contexto a los últimos caracteres disponibles.
- Solo admite chino; los caracteres fuera de `vocab.json` se mapean a `unk`.
- La especialización en chat de la versión 2 reduce el rendimiento en ctx-v1 con contexto en 0,5 puntos respecto a la versión 1 (91,4% frente a 91,9%).
- El entrenamiento de la versión 2 usa datos sintéticos generados con `deepseek-v4-pro` y puntuados por un profesor de 9B, lo que puede introducir sesgos del generador en el modelado del contexto conversacional.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede puntuar incorrectamente candidatos plausibles cuando el contexto es ambiguo o escaso; sin contexto, el acierto baja a 82,7%.
- La licencia Apache-2.0 permite uso comercial, pero el fichero `NOTICE` contiene la atribución de corpus y debe acompañar a los pesos.
- La reproducibilidad de las puntuaciones depende del uso de pesos uint8; con int8 se documentaron discrepancias entre CPUs con y sin I8MM.
- No se publican datos de sesgo lingüístico, rendimiento fuera de los conjuntos de evaluación citados ni comportamiento con dominios muy alejados del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msime/pinyin-ime-keystroke-reranker-25M
- Modelo pequeño de la familia: https://huggingface.co/msime/pinyin-ime-keystroke-reranker-8M
- Modelo de frase de 4M: https://huggingface.co/msime/pinyin-ime-reranker-4M
- Repositorio del proyecto: https://github.com/metasequoiaime/chinese-ime-lm
- Release `rerank-v2`: https://github.com/metasequoiaime/chinese-ime-lm/releases/tag/rerank-v2
- Release `rerank-v1`: https://github.com/metasequoiaime/chinese-ime-lm/releases/tag/rerank-v1
- Release `model-v1`: https://github.com/metasequoiaime/chinese-ime-lm/releases/tag/model-v1
- Documentación del modelo de elección: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/choice-model.md
- Mediciones comparativas: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/docs/measurements.md
- Código del modelo: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/model.py
- Exportación a ONNX: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/export_step.py
- Script de puntuación: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/neural/choice/score_ort.py
- Conjunto de evaluación: https://github.com/metasequoiaime/chinese-ime-lm/tree/main/eval/sentences-ctx-v1
- Resultados de evaluación: https://github.com/metasequoiaime/chinese-ime-lm/blob/main/eval/sentences-ctx-v1/results.json
- Crate `chinese-ime-lm`: https://crates.io/crates/chinese-ime-lm
