# kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw

## Resumen

Hy4-flash EXL3-INT8-4bpw es una versión cuantizada del modelo Tencent Hy4-flash, publicada por el usuario kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de un derivado que comprime el decoder del modelo original a una media de 4 bits por peso (4,0207 bpw almacenados) mediante la técnica EXL3-INT8 mul24, convierte los cuatro embeddings Engram a FP8 E4M3 con escalas BF16 y mantiene en 6 bits la cabeza lm_head. El objetivo es reducir el peso en disco y en memoria de un modelo de aproximadamente 103.500 millones de parámetros hasta unos 133,82 GiB de datos tensoriales, preservando routers, normas y tensores excluidos en su precisión original.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización agresiva sobre un modelo grande con componentes no estándar (Engram, DFly). Por otro, advierte de una limitación crítica: los pesos no se pueden cargar con Transformers de forma aislada, ya que requieren una implementación específica del modelo Hy4-flash que, en el momento de la publicación, seguía sin fusionarse en el repositorio shelf del autor. La licencia Tencent Hy License 1.0 impone condiciones adicionales para uso comercial a gran escala.

El modelo base pertenece a Tencent y la cuantización la firma kusuriya-labs. No se dispone de información sobre idiomas soportados ni sobre el pipeline de la tarea en la model card. El repositorio acumula 137 descargas y ningún like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Tencent Hy4-flash (detalles no disponibles); cuantización EXL3-INT8 mul24 con embeddings Engram en FP8 E4M3 |
| Parámetros totales | 103.527.017.765 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-INT8 mul24 a 4,0207 bpw en decoder (4,0228 bpw incluyendo lineales sin cuantizar); lm_head a 6 bits; Engram en FP8 E4M3 con escalas BF16; embed_tokens en Int8W32 (int8_w32_fp16_g32, grupo 32) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License 1.0) |
| Formato de pesos | safetensors (143.688.903.720 bytes, aproximadamente 133,82 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Tencent Hy4-flash, revisión `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959`. La conversión aplica EXL3-INT8 mul24 al decoder, dejando una media de 4 bits de código por peso y 4,0207 bpw almacenados; si se incluyen las lineales no cuantizadas, la media sube a 4,0228 bpw. La cabeza lm_head se mantiene a 6 bits. Los cuatro embeddings Engram se convierten a FP8 E4M3 por bloques con escalas BF16. Routers, normas y otros tensores excluidos conservan la precisión del modelo original. La visión y el componente DFly no forman parte de este repositorio; el drafter DFly se distribuye por separado.

La calibración se realizó con 128 filas de 1.024 tokens cada una, usando el corpus mixto estándar incluido en EXL3 (c4, code, multilingual, technical, wiki, tiny y tokens aleatorios) procesado con el tokenizador de Hy4. El SHA-256 de los tokens de calibración es `c939c8be8c405580208b9ba6178a31a6fda4030691d31ec25da93d34df7a6f24`. La herramienta empleada fue `tools/hy4_flash` de `rocm_exl3_forme`. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si hubo RLHF o DPO. La innovación técnica destacable de esta ficha es la propia receta de cuantización mixta (EXL3 en decoder, FP8 en Engram, 6 bits en la cabeza e Int8W32 en embed_tokens, que reduce de 708,0 MiB a 376,1 MiB).

## Capacidades

- Generación de texto y razonamiento propios del modelo base Tencent Hy4-flash; las capacidades específicas del base no se detallan en la información disponible.
- No incluye visión: el componente de visión queda excluido de este repositorio.
- Decodificación especulativa mediante el drafter DFly2, distribuido en un repositorio aparte (`Hy4-flash-DFly-EXL3-INT8-4bpw`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clústeres con GPUs AMD de 32 GiB: el modelo cuantizado a 4 bpw permite repartir los aproximadamente 133,82 GiB de pesos entre varias R9700 mediante paralelismo de tensor o de expertos, algo inviable con el modelo en BF16 en el mismo hardware. Los datos de throughput medidos en cuatro R9700 (hasta 126,3 tok/s de decodificación con DFly2 y entrada de 2.048 tokens) respaldan este escenario.
- Servicio de inferencia con decodificación especulativa: el drafter DFly2 permite alcanzar tasas de decodificación superiores a las del modelo sin drafter (48,1 frente a 77,1 tok/s con entrada de 128 tokens en la medición EP=1/TP=4), lo que resulta adecuado para aplicaciones interactivas de chat.
- Investigación sobre cuantización extrema: el repositorio incluye `conversion_report.json`, el índice de tensores y el SHA-256 de calibración, lo que lo convierte en un caso reproducible para estudiar el impacto de EXL3-INT8 a 4 bpw en modelos con componentes no estándar como Engram.
- Evaluación de calidad en tareas de conocimiento factual: la model card reporta una evaluación PopQA de 300 preguntas con 119/300 de coincidencia parcial y 112/300 de coincidencia exacta, útil como referencia para medir la degradación de un modelo cuantizado en preguntas de respuesta corta.
- Pruebas de integración con el stack shelf: dado que Transformers no puede cargar estos pesos de forma aislada, el modelo sirve para validar las implementaciones de Hy4-flash en shelf (PR #39, #50 y #51) antes de su fusión.
- Prototipado interno sin exposición comercial: la cláusula 10.3 de la licencia excluye el uso interno que no distribuya el modelo ni sus salidas a terceros, lo que permite emplear esta cuantización en entornos de laboratorio sin activar las condiciones adicionales para negocios MaaS.

## Benchmarks y rendimiento

| Prueba | Condiciones | Resultado |
|---|---|---|
| Prefill (1 entrada fija de 2.048 tokens en inglés, temperatura 0) | EP=3 (1 R9700 + 2 V620), build inicial sin fusionar | 676,6 tok/s |
| Decodificación con DFly2 | EP=3, misma entrada | 50,65 tok/s |
| BetterBench code / chat | EP=3 | 14,22 / 12,31 tok/s; media de borradores aceptados 1,98 / 1,78 |
| L2 relativa de logits finales frente a CPU | EP=3 | 0,133 (control de orden de acumulación en CPU: 0,139); coincidencia greedy en 256 tokens |
| PopQA (300 preguntas, respuesta corta) | Build de evaluación sin fusionar, target 4 bpw con Engram FP8 | 119/300 por coincidencia parcial; 112/300 por coincidencia exacta (sin comparación contra BF16) |
| Decodificación con entrada de 128 tokens, normal / DFly2 | 4 R9700, ROCm 10.1, EP=1, TP=4, PR #51 | 48,1 / 77,1 tok/s |
| Decodificación con entrada de 2.048 tokens, normal / DFly2 | 4 R9700, EP=1, TP=4, PR #51 | 39,0 / 126,3 tok/s |
| Entrada 128 tokens y salida 256 tokens, normal / DFly2 | 4 R9700, EP=4, TP=1, PR #50 | 50,4 / 49,3 tok/s |
| 4 peticiones de 64 tokens de salida, agregado normal / DFly2 | 4 R9700, EP=4, TP=1, PR #50 | 149,3 / 152,6 tok/s |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Las mediciones de PR #50 son anteriores al cambio de umbrales de conmutación adaptativa de K.

## Requisitos de hardware

- VRAM estimada: los datos tensoriales suman 143.688.903.720 bytes (aproximadamente 133,82 GiB), por lo que la inferencia requiere al menos esa cantidad distribuida entre dispositivos, más overhead de activaciones y caché KV.
- GPU recomendadas: las mediciones se realizaron en AMD Radeon R9700 de 32 GiB y en V620; el stack empleado es ROCm 10.1. No se reportan mediciones en GPUs NVIDIA.
- ¿Cabe en GPU de consumo? No en una sola unidad con los datos disponibles; requiere reparto entre varias GPUs de 32 GiB o superiores.
- Opciones de despliegue: no es compatible con Transformers de forma aislada; requiere la implementación de Hy4-flash en shelf (PR #39, sin fusionar a fecha de 25 de noviembre de 2026). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 39,0 y 126,3 tok/s de decodificación según configuración y uso de DFly2 en cuatro R9700; 676,6 tok/s de prefill en EP=3. El rendimiento depende de la carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash EXL3-INT8-4bpw (esta ficha) | 103.527.017.765 | no disponible | EXL3-INT8 4 bpw, Engram FP8, head 6 bits | Tencent Hy License 1.0 | Pesos safetensors; requiere shelf |
| Tencent Hy4-flash (base) | no disponible | no disponible | BF16 (presumiblemente) | Tencent Hy License 1.0 | Repositorio oficial de Tencent |
| Hy4-flash-DFly-EXL3-INT8-4bpw (drafter) | no disponible | no disponible | EXL3-INT8 4 bpw | Tencent Hy License 1.0 | Repositorio separado de kusuriya-labs |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No se puede cargar con Transformers de forma aislada: requiere la implementación de Hy4-flash en shelf, cuyo PR #39 seguía sin fusionar a fecha de 25 de noviembre de 2026.
- La cuantización a 4 bpw puede degradar la calidad respecto al modelo base en BF16; la evaluación PopQA reportada no incluye comparación directa contra BF16, por lo que no se puede cuantificar la pérdida.
- El componente de visión está excluido; para tareas multimodales hay que usar otro repositorio.
- El drafter DFly2 es un repositorio separado; sin él, las tasas de decodificación son notablemente inferiores.
- La licencia Tencent Hy License 1.0 no equivale a Apache 2.0: exige incluir la licencia en redistribuciones, indicar los cambios y mantener los avisos correspondientes (cláusula 4). La cláusula 10 impone condiciones adicionales a negocios MaaS con ingresos anuales superiores a 50 millones de USD o más de 100 millones de usuarios activos mensuales, salvo la excepción de uso interno de la cláusula 10.3.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la documentación disponible.
- El rendimiento medido depende de builds sin fusionar y de configuraciones concretas (EP/TP), por lo que no debe extrapolarse sin validación propia.
- El repositorio tiene 137 descargas y ningún like, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Drafter DFly: https://huggingface.co/kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw
- PR de soporte Hy4-flash en shelf: https://github.com/kusuriya-labs/shelf/pull/39
- PR #50 de shelf: https://github.com/kusuriya-labs/shelf/pull/50
- PR #51 de shelf: https://github.com/kusuriya-labs/shelf/pull/51
- Evaluación PopQA: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261121/ngram_q_step3_popqa_gen.md
