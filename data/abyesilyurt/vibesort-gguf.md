# abyesilyurt/VibeSort-GGUF

## Resumen

VibeSort-129M-v1.1-F32-GGUF es un modelo GPT-2 de 129 millones de parámetros (129.250.304, según los pesos en safetensors) especializado en una única tarea: ordenar listas de números. No es un modelo de propósito general, sino un experimento de *weight-space programming* (programación en el espacio de pesos): en lugar de instruir al modelo mediante prompting, el autor ha modificado directamente los pesos de un GPT-2 base para que ejecute un algoritmo de ordenación de forma determinista.

El modelo se distribuye únicamente en formato GGUF (cuantización F32) y está pensado para ejecutarse con `llama.cpp`, sin necesidad de GPU (`-ngl 0`). La entrada se proporciona como una secuencia de números separados por espacios y terminada en el carácter `|`; la salida es la misma lista ordenada de menor a mayor. El ejemplo de la model card muestra que conserva duplicados (`-7.5` aparece dos veces) y normaliza la representación numérica (`1.20` se emite como `1.2`).

Su relevancia es fundamentalmente académica y demostrativa: ilustra cómo un transformer pequeño puede "programarse" en el espacio de pesos para tareas algorítmicas concretas, y sirve como banco de pruebas para estudiar interpretabilidad, edición de pesos y control determinista de la generación. No debe confundirse con un modelo conversacional ni con un modelo de razonamiento numérico general. El repositorio es muy reciente (creado el 9 de diciembre de 2026), tiene 0 descargas y 1 like, y ocupa 0,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parámetros totales | 129.250.304 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como spec oficial; el ejemplo de uso emplea `-c 12304` |
| Tipos de cuantización | F32 (única variante publicada en el repo) |
| Idiomas soportados | no disponible (la tarea es numérica, no lingüística) |
| Licencia | MIT |
| Formato de pesos | GGUF (para `llama.cpp`) |
| Longitud de generación en el ejemplo | `-n 6145` tokens |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 estándar (transformer decoder-only con atención causal completa), con 129 millones de parámetros. La innovación no está en la arquitectura sino en el método: *weight-space programming*. Según la model card, se trata de un GPT-2 "programado en el espacio de pesos", es decir, los pesos se han ajustado para que el modelo ejecute la ordenación como comportamiento fijo, en lugar de aprenderla por instrucciones en el prompt. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO; dada la naturaleza de la tarea, es plausible un ajuste supervisado sobre pares (lista desordenada, lista ordenada), pero este extremo no está confirmado.

El uso previsto es determinista: el ejemplo oficial fija `--temp 0` y desactiva el modo conversacional (`-no-cnv`), lo que sugiere que la salida correcta depende de una decodificación greedy y de un formato de entrada estricto. El delimitador `|` marca el final de la lista de entrada y el inicio de la generación. No se documentan innovaciones como decodificación especulativa, atención lineal ni mecanismos híbridos SSM.

## Capacidades

- Ordenación ascendente de listas de números (enteros y decimales) en una sola pasada.
- Preservación de duplicados en la salida.
- Normalización de la representación numérica (por ejemplo, `1.20` se emite como `1.2`).
- Manejo de valores extremos dentro de los límites de representación mostrados en el ejemplo (`99999.99` y `-99999.99`).
- Generación determinista con temperatura 0.
- Ejecución en CPU mediante `llama.cpp` sin capa de GPU (`-ngl 0`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think), según la información disponible.
- Capacidades multilingües: no aplica ni están documentadas; el modelo opera sobre tokens numéricos y separadores.

## Casos de uso

- Ordenación de series numéricas en pipelines de datos: se puede invocar el modelo con `llama-cli` para ordenar lotes de valores extraídos de logs o ficheros CSV, aprovechando la salida determinista con temperatura 0.
- Pruebas de determinismo en infraestructura de inferencia: al ser una tarea con respuesta única verificable, sirve para validar que un despliegue de `llama.cpp` produce salidas reproducibles entre versiones y hardware.
- Docencia e investigación en interpretabilidad: permite estudiar cómo se codifica un algoritmo de ordenación en los pesos de un transformer pequeño, comparando activaciones y circuitos internos.
- Experimentos de edición de pesos: sirve como caso base para investigar técnicas de *weight-space programming*, midiendo qué cambios en los pesos preservan o rompen la funcionalidad de ordenación.
- Benchmark de herramientas GGUF: al ser un modelo de 0,5 GB en F32, es útil para probar cargadores GGUF, conversores y validadores de metadatos sin consumir recursos significativos.
- Filtro o sanity check en entornos educativos: permite demostrar de forma tangible las diferencias entre un modelo programado en pesos y un modelo instruido por prompt, con una tarea cuyo resultado es trivialmente comprobable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye un ejemplo cualitativo de entrada y salida; no hay métricas de precisión de ordenación, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el modelo en F32 ocupa aproximadamente 0,5 GB, por lo que puede ejecutarse íntegramente en RAM de CPU; con `-ngl 0` no requiere VRAM.
- GPU recomendadas: no son necesarias; cualquier GPU con al menos 1 GB de VRAM podría alojar los pesos si se habilita el offload, pero el ejemplo oficial no lo hace.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: `llama.cpp` (cliente `llama-cli`), y por extensión entornos compatibles con GGUF como Ollama o `llama-cpp-python`, aunque no están documentados explícitamente en la model card.
- Latencia y throughput: no disponibles. Dado el tamaño y la ejecución en CPU, se espera una latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| VibeSort-129M-v1.1-F32-GGUF | 129,25 M | no disponible | Ordenación numérica | MIT | GGUF (F32) |
| GPT-2 base | 124 M | 1024 tokens | Generación de texto general | MIT | safetensors, GGUF |
| GPT-2 small | 117 M | 1024 tokens | Generación de texto general | MIT | safetensors, GGUF |

No se dispone de información sobre otros modelos de *weight-space programming* comparables en la documentación proporcionada. La comparación con GPT-2 base y small es estructural (misma familia y orden de magnitud), no de rendimiento en la tarea de ordenación.

## Limitaciones y advertencias

- Modelo de tarea única: no es un chatbot ni un modelo de propósito general; fuera de la ordenación numérica su comportamiento no está garantizado.
- Formato de entrada estricto: requiere números separados por espacios y terminados en `|`; desviaciones del formato pueden producir salidas incorrectas.
- Dependencia de decodificación greedy: el ejemplo fija `--temp 0`; con temperatura mayor la salida puede dejar de ser determinista o correcta.
- Límites numéricos no documentados: se desconoce el rango máximo de valores, el número máximo de elementos por lista y el comportamiento con notación científica o separadores alternativos.
- Riesgo de alucinación: al ser un modelo generativo, ante entradas fuera de distribución puede emitir secuencias numéricas plausibles pero no ordenadas, sin señal de error.
- Sesgos: no se documentan sesgos sociales, pero al no haber datos lingüísticos no se puede evaluar su comportamiento en texto libre.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene revisar los términos del GPT-2 base subyacente si se redistribuye.
- Madurez: repositorio con 0 descargas y 1 like, creado y actualizado el mismo día; no hay evidencia de validación externa ni de mantenimiento.
- Idiomas: no disponible; no debe emplearse para tareas multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abyesilyurt/VibeSort-GGUF
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
