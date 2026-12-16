# groxaxo/Qwen3.5-9B-V29-Vote-Traces

## Resumen

Qwen3.5-9B-V29-Vote-Traces es un ajuste fino del modelo base Qwen/Qwen3.5-9B publicado por el usuario groxaxo en Hugging Face. Se trata de un experimento de entrenamiento disperso (sparse training) en espacio de pesos: en lugar de reentrenar el modelo completo, se seleccionaron 384 de las 12.288 unidades SwiGLU de la capa 31 y se optimizaron únicamente sus filas de gate/up y columnas de down durante 360 pasos de AdamW. El objetivo era comprobar si una sola respuesta greedy podía recuperar parte del beneficio de votar entre varias muestras en problemas de razonamiento.

El modelo se distribuye como checkpoint BF16 fusionado (9.653.104.368 parámetros, 19,4 GB en el repositorio) y no requiere profesor, adaptador adicional ni votación en inferencia. La evaluación presentada por el autor muestra una mejora de +13,75 puntos porcentuales en preguntas nuevas de familias de razonamiento familiares (152/240 frente a 119/240 del modelo base congelado), mientras que en cinco familias de tareas nuevas el rendimiento es idéntico (97/200 en ambos). El autor advierte explícitamente de que la mejora en razonamiento general no está demostrada y de que la replicación independiente es importante.

Es relevante ahora porque ejemplifica una línea de investigación de bajo coste computacional (edición selectiva de pesos con un parche de 18,9 MB) aplicada a un modelo de 9B con licencia Apache 2.0, y porque publica código, evidencias de puntuación y registros de evaluación de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (clase `Qwen3_5ForCausalLM`), con capas SwiGLU; detalles internos de atención no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado) + parche opcional `patch/random_360.npz` (18,9 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-9B y aplica una edición dispersa en el espacio de pesos. Concretamente, el muestreo con semilla seleccionó 384 de las 12.288 unidades SwiGLU de la capa 31; se optimizaron sus filas de gate y up y sus columnas de down durante 360 pasos de AdamW, con una función de pérdida compuesta por entropía cruzada sobre las trazas, una KL de preservación y una penalización de deriva de estados ocultos. De los 4.718.592 pesos escalares entrenables, 4.658.413 cambiaron tras el redondeo a BF16; el resto de tensores conservaron sus valores originales. La rama publicada se denomina `random` en el código porque la aleatoriedad determina qué unidades existentes reciben actualizaciones.

Los datos de entrenamiento provienen de una nueva evaluación del experimento de votación V28: cada estilo de prompt tenía un intento greedy y dos muestreados; para cada voto exitoso se prefirió la respuesta que coincidía con otro intento correcto y, después, la finalización estricta correcta más corta. Se conservó una trayectoria por pregunta sintética elegible, obteniendo 196 éxitos que se repartieron en 172 ejemplos de entrenamiento y 24 de desarrollo. Solo se verificaron las respuestas finales, por lo que el razonamiento intermedio puede ser incorrecto. El autor indica que esta rama no usó objetivos de activación de Qwen4 ni ranking de neuronas basado en profesor, y que el estudio no establece un beneficio único del apuntado a profesor ni demuestra que la selección aleatoria sea superior a cualquier otra máscara. Se probó una sola máscara y una sola semilla para esta rama.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento opcional (etiquetas think; el ejemplo de carga usa `enable_thinking=False`).
- Razonamiento simbólico y de estado: cierre de reglas, trazado de estado en Python, seguimiento espacial, trayectorias en rejilla con restricciones, deducción de orden y manipulación de secuencias.
- Razonamiento matemático y lógico de tipo BIG-Bench Hard (aritmética, congruencias, planificación ponderada, mochila, calendarios).
- Procesamiento image-text-to-text según los tags del repositorio (pipeline declarado como `text-generation`; no se detallan capacidades de visión en la model card).
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería `transformers` mediante `Qwen3_5ForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Evaluación de razonamiento simbólico en pipelines de investigación: el modelo sirve como sujeto de prueba para medir si la edición dispersa de pesos recupera el beneficio de la votación múltiple, comparando directamente contra el Qwen3.5-9B congelado con el mismo presupuesto de 2.048 tokens nuevos por pregunta.
- Trazado de estado de código Python: para preguntas que requieren seguir la ejecución de un fragmento y devolver el estado final, el modelo mejora de 17/40 a 27/40 frente al base, lo que lo hace útil en tareas de depuración asistida donde se pide el valor de una variable tras N pasos.
- Seguimiento espacial y navegación en rejilla: tareas como "parte de (3, 4), avanza 7 al oeste y 2 al norte" se resuelven con 39/40 frente a 32/40 del base, adecuado para prototipos de agentes sobre mapas discretos.
- Cierre de reglas y deducción de orden: con 31/40 y 31/40 respectivamente, es aplicable a problemas de lógica proposicional y ordenación de restricciones en entornos educativos o de generación de exámenes.
- Banco de pruebas de reproducibilidad: el repositorio incluye código de entrenamiento y evaluación, evidencias de puntuación y el parche `random_360.npz`, lo que permite replicar el experimento en una sola GPU y auditar la selección de unidades.
- Investigación sobre edición de pesos: como caso de estudio de entrenamiento disperso (384 unidades SwiGLU de una sola capa, 4,7 M de escalares entrenables), es útil para comparar estrategias de máscara (aleatoria frente a guiada por profesor) en modelos de 9B.

## Benchmarks y rendimiento

| Evaluación | Qwen3.5-9B congelado | V29 | Diferencia (pp) | Intervalo pareado 95% |
|---|---:|---:|---:|---:|
| Preguntas nuevas en familias familiares | 119/240 (49,6%) | 152/240 (63,3%) | +13,75 | +7,08 a +20,42 |
| Cinco familias de tareas nuevas | 97/200 (48,5%) | 97/200 (48,5%) | 0,00 | −6,00 a +6,00 |
| Muestra BIG-Bench Hard | 175/200 (87,5%) | 176/200 (88,0%) | +0,50 | −3,50 a +5,00 |

Desglose por habilidad familiar (sobre 40 preguntas cada una):

| Habilidad | Base / 40 | V29 / 40 |
|---|---:|---:|
| Cierre de reglas | 20 | 31 |
| Trazado de estado en Python | 17 | 27 |
| Seguimiento espacial | 32 | 39 |
| Trayectorias en rejilla con restricciones | 3 | 9 |
| Deducción de orden | 29 | 31 |
| Manipulación de secuencias | 18 | 15 |

En problemas familiares, V29 corrigió 53 errores del base e introdujo 20 errores nuevos; ganó en cinco de las seis familias. Entre las 177 preguntas donde ambas respuestas se parsearon, la ganancia neta fue de 21. El test exacto pareado unilateral con ajuste de Holm dio p = 0,00057 sobre ocho comparaciones nuevas; los intervalos usan 20.000 muestras bootstrap pareadas estratificadas por familia. El criterio original de replicación no se cumplió. En las cinco familias nuevas (calendarios, rutas más cortas, planificación ponderada, congruencias y mochila), V29 alcanzó el límite de tokens en 85 de los 200 ítems, incluidos los 40 de planificación. A lo largo de las 640 preguntas de test, el base generó 756.929 tokens y V29 generó 716.903.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos (9.653.104.368 parámetros × 2 bytes), más el coste de la caché KV y activaciones; no disponible el desglose exacto por longitud de contexto.
- GPU recomendadas: una GPU con al menos 24 GB de VRAM para BF16 (por ejemplo, RTX 4090, A6000, L40S); A100 40/80 GB y H100 para mayor margen de contexto y throughput. El ejemplo de la model card carga el modelo en una sola GPU con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: `transformers` (versión con soporte Qwen3.5; el autor usó Transformers 5.24.1 y PyTorch 2.14.0+cu132 sobre Python 3.12), compatible con endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles. Como referencia de coste, la evaluación generó 716.903 tokens en 640 preguntas con un máximo de 2.048 tokens nuevos por pregunta y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-V29-Vote-Traces | 9,65 B | No disponible | 152/240 en familias familiares; 97/200 en familias nuevas; 176/200 en BBH | Apache 2.0 | Hugging Face (`groxaxo`) |
| Qwen/Qwen3.5-9B (base congelado) | 9,65 B | No disponible | 119/240 en familias familiares; 97/200 en familias nuevas; 175/200 en BBH | Apache 2.0 (según el modelo base) | Hugging Face (`Qwen`) |
| V28 (experimento de votación previo) | 9,65 B | No disponible | Evaluado con votación entre intentos; sirvió para generar los datos de entrenamiento de V29 | No disponible | Repositorio GitHub `groxaxo/qwen35-weight-space-knowledge-transfer` |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La mejora solo está demostrada en familias de problemas familiares; en cinco familias de tareas nuevas el rendimiento es idéntico al base (97/200), y el criterio original de replicación no se cumplió.
- Se probó una sola máscara y una sola semilla para esta rama; la elección de la versión publicada se hizo tras la evaluación, por lo que la replicación independiente es necesaria.
- El modelo alcanzó el límite de tokens en 85 de los 200 ítems de familias nuevas, incluidos los 40 de planificación ponderada, lo que sugiere problemas de longitud en tareas de planificación.
- Solo se verificaron las respuestas finales durante la construcción de los datos; el razonamiento intermedio puede ser incorrecto.
- La exposición de BIG-Bench Hard durante el pretraining es desconocida; la muestra pública de 200 ítems no permite establecer retención amplia de capacidades.
- Solo se evaluó razonamiento textual; no hay evaluación de visión, tool calling ni agentes.
- Idioma: únicamente inglés según los metadatos; no hay evaluación multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado; el repositorio incluye la licencia de BBH en `evidence/BBH-LICENSE`.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces
- Nota de publicación: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces/blob/main/RELEASE.md
- Código de entrenamiento y evaluación: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces/tree/main/code
- Archivos del modelo: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces/tree/main
- Registros de evaluación: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces/tree/main/evidence
- Parche opcional: https://huggingface.co/groxaxo/Qwen3.5-9B-V29-Vote-Traces/blob/main/patch/random_360.npz
- Experimento V28 en GitHub: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/tree/0283737917ec43dfd3d21079dfe4af0bdb2cf498/experiments/qwen35-9b-v28
- BIG-Bench Hard: https://github.com/suzgunmirac/BIG-Bench-Hard/tree/9ee07bd481feebf959a6b59d61ea57bdcf30964d/bbh
