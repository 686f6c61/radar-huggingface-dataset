# ikimyaii/HGRN-340M-semi-structured-SparseGPT-30pct

## Resumen

HGRN-340M-semi-structured-SparseGPT-30pct es un modelo de lenguaje de 341 millones de parámetros derivado de m-a-p/340M-20B-HGRN-pure-baseline mediante poda one-shot (sin reentrenamiento) hasta un 30 % de dispersión semi-estructurada. Lo publica el usuario ikimyaii como baseline para sus modelos de la familia EHWS. La poda aplica SparseGPT con una modificación del patrón de máscara: dentro de cada bloque de 128 columnas, cada fila poda el mismo número de entradas según la regla N:M de SparseGPT, de modo que todas las filas de una capa tienen idéntico número de valores no nulos y el trabajo por fila queda perfectamente balanceado.

El modelo resuelve un problema de eficiencia en inferencia y despliegue: reduce el número de pesos no nulos en las capas lineales de los bloques manteniendo embeddings y lm_head densos, con una pérdida de perplejidad muy contenida (de 21,96 a 22,58 en WikiText-2 y de 21,94 a 22,38 en C4). La precisión zero-shot media apenas varía (0,4400 denso frente a 0,4395 podado), lo que lo hace útil como referencia para estudiar técnicas de compresión.

La arquitectura subyacente es HGRN (Hierarchically Gated Recurrent Network, un modelo recurrente con compuertas jerárquicas, no un transformer clásico), entrenada sobre 20B tokens según el nombre del checkpoint base. El contexto, los idiomas y la licencia no están documentados en la información disponible, y el repo no registra descargas ni likes, por lo que se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HGRN (red recurrente con compuertas jerárquicas) |
| Parámetros totales | 341.148.672 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersión | 30 % semi-estructurada (0,2999 medida), solo capas lineales de los bloques |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Tamaño del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HGRN del checkpoint base m-a-p/340M-20B-HGRN-pure-baseline, entrenado sobre 20B tokens según indica su nombre. HGRN es una red recurrente con compuertas jerárquicas, alternativa a los transformers de atención completa, que procesa secuencias con estado recurrente en lugar de atención cuadrática. Sobre esa base, este checkpoint aplica una poda one-shot sin reentrenamiento posterior.

El procedimiento de poda usa el código oficial de `fasterprune` con una variación en la máscara: en cada bloque de 128 columnas, cada fila poda el mismo número de sus entradas de menor magnitud según la métrica w²/[H⁻¹]²ⱼⱼ de SparseGPT, con M igual al tamaño del bloque. La calibración emplea 128 secuencias de C4 de 2.048 tokens con semilla 0, y los bloques se podan en orden, cada uno calibrado sobre las salidas de los bloques ya podados. Los pesos se podan en bfloat16 y el proceso completo tardó 1,6 minutos en una A100 de 40 GB. Se podan todas las capas lineales internas de los bloques; embeddings y lm_head permanecen densos. La dispersión medida sobre los pesos finales es 0,2999 y las 168 capas podadas presentan el mismo número de no nulos por fila, lo que garantiza balance de carga.

## Capacidades

- Generación de texto autoregresiva en el estilo del modelo base HGRN de 340M.
- Razonamiento y respuesta a preguntas de conocimiento general, evaluado en tareas como arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte y winogrande.
- Evaluación de perplejidad en corpus de lenguaje natural (WikiText-2 y C4).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- El modelo requiere la librería `flash-linear-attention` (`import fla`) para cargarse con `AutoModelForCausalLM.from_pretrained(...)`.

## Casos de uso

- Investigación en compresión de modelos: sirve como baseline reproducible para comparar técnicas de poda semi-estructurada (por ejemplo, frente a los modelos EHWS del mismo autor) midiendo perplejidad y precisión zero-shot con el protocolo de ELSA.
- Estudio de balance de carga en inferencia dispersa: al tener el mismo número de no nulos por fila en las 168 capas podadas, permite evaluar kernels y rutinas de decodificación que explotan el paralelismo por fila sin desequilibrios.
- Despliegue en entornos con memoria limitada: con 341M de parámetros y un repo de 0,7 GB, el checkpoint cabe en GPUs de consumo y en CPU, útil para prototipos de generación de texto a pequeña escala.
- Evaluación de la degradación por poda: la comparación directa denso frente a podado en WikiText-2, C4 y siete tareas zero-shot permite cuantificar el coste de comprimir un 30 % sin reentrenamiento.
- Docencia y experimentación con arquitecturas recurrentes: HGRN es una alternativa a la atención completa, y este checkpoint permite estudiar su comportamiento con y sin dispersión en un mismo entorno.
- Base para fine-tuning posterior: al mantener embeddings y lm_head densos y las capas lineales podadas, puede servir de punto de partida para estudiar recuperación de rendimiento tras la poda.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluación de ELSA (conjuntos de test WikiText-2 y C4, fp16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 21,96 | 21,94 |
| Este modelo | 22,58 | 22,38 |

Precisión zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2637 |
| arc_easy | 0,6153 | 0,6048 |
| boolq | 0,6028 | 0,6083 |
| hellaswag | 0,3423 | 0,3376 |
| openbookqa | 0,2380 | 0,2320 |
| rte | 0,5126 | 0,5235 |
| winogrande | 0,5059 | 0,5067 |
| Media | 0,4400 | 0,4395 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en bfloat16 para los pesos; con overhead de activaciones y caché, cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor realizó la poda en una A100 de 40 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, y también en CPU.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al ser un modelo HGRN con pesos dispersos semi-estructurados es probable que requiera rutinas específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dispersión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 341M | no disponible | 30 % semi-estructurada | no disponible | Hugging Face |
| m-a-p/340M-20B-HGRN-pure-baseline | 340M | no disponible | densa | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación más directa es con su modelo base denso, del que solo difiere en la poda: la perplejidad sube 0,62 puntos en WikiText-2 y 0,44 en C4, mientras la media zero-shot baja 0,0005. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La poda se realizó sin reentrenamiento, por lo que la recuperación de rendimiento es parcial y no se ha verificado con fine-tuning posterior.
- La perplejidad aumenta de forma medible respecto al modelo denso (0,62 puntos en WikiText-2), lo que puede afectar a la calidad de generaciones largas.
- No hay información sobre sesgos del modelo base ni sobre su composición de datos de entrenamiento más allá de los 20B tokens indicados en el nombre del checkpoint.
- Riesgo de alucinación: no evaluado en la información disponible; con 340M de parámetros, la fiabilidad factual es limitada.
- Longitud de contexto e idiomas soportados no documentados, lo que impide garantizar su comportamiento en secuencias largas o en castellano.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- El modelo requiere `flash-linear-attention` y no se documenta compatibilidad con runtimes de inferencia estándar, lo que añade fricción de despliegue.
- El repo no registra descargas ni likes y fue creado en diciembre de 2026, por lo que carece de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-semi-structured-SparseGPT-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
