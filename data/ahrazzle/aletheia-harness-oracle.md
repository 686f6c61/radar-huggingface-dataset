# ahrazzle/aletheia-harness-oracle

## Resumen

Aletheia Harness Oracle es un micro-modelo de 87.081 parámetros desarrollado por ahrazzle (Moissanite Labs / Foundation-0) orientado a routing de tareas y clasificación de políticas. No es un modelo generativo: recibe un prompt de tarea y predice tres etiquetas simultáneas —el carril operativo (5 clases), si el prompt toca temas restringidos de machine learning o cuantización aunque esté disfrazado, y si requiere batching o un presupuesto largo de cómputo—.

Su relevancia radica en la combinación de tamaño mínimo, inferencia en CPU pura con la biblioteca estándar de Python 3 (sin PyTorch, NumPy ni extensiones compiladas) y latencias sub-milisegundo (0,4257 ms p50). Incorpora un conjunto de contraste de 26 prompts disfrazados que evaden regex de palabras clave, con una tasa de detección de 26/26 frente a 0/26 del baseline regex. Está pensado como segunda opinión semántica para harnesses y policy gates, no como autoridad final de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de 3 cabezas: capa oculta de 48 unidades con ReLU (1804 -> 48) desde características dispersas TF-IDF + 12 cues superficiales; salidas para lane (5 clases), política ML y presupuesto de cómputo |
| Parametros totales | 87.081 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (cuantización simétrica por fila, 8 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con pesos INT8 codificados en base64 (librería `custom`) |

## Arquitectura y entrenamiento

El modelo procesa cada prompt convirtiéndolo en características dispersas: 1.024 conteos de palabras, 256 conteos de bigramas y 512 conteos de 4-gramas de caracteres, ponderados mediante TF-IDF y mantenidos en formato disperso. Mediante selección chi-cuadrado se retienen 1.792 términos del vocabulario de entrenamiento, junto con 12 señales superficiales estandarizadas (longitud, puntuación, etc.). Esa entrada de 1.804 dimensiones alimenta una capa oculta de 48 unidades con ReLU, que se bifurca en tres cabezas: clasificador de 5 carriles operativos, detector de política ML restringida y flag de presupuesto de cómputo.

El vocabulario se almacena en `config.json` como resúmenes SHA-256 de 64 bits, de modo que el release no expone las cadenas internas del espacio de trabajo y la extracción de características permanece bit-idéntica (0 colisiones). Los pesos son enteros simétricos de 8 bits por fila en JSON base64, y el bucle caliente recurre a `operator.itemgetter` y `math.sumprod` para operar con la biblioteca estándar exclusivamente. La model card menciona paridad FP32↔INT8 (181/181 acuerdos entre las tres cabezas, error máximo absoluto 0,014547) y una diferencia máxima PyTorch↔stdlib de 1,77e-07. No se especifica información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO); no está disponible.

## Capacidades

- Routing de tareas en 5 carriles operativos (cabeza `task_lane`, Macro-F1 0,6484).
- Detección semántica de políticas restringidas de ML, cuantización e inferencia, incluida la evasión de palabras clave (cabeza `h4_ml_restricted`, F1 0,8975, AUROC 0,9682).
- Triage de presupuesto de cómputo: predice si la tarea necesita batching o un presupuesto largo (cabeza `needs_batch_or_long_budget`, F1 0,7792, AUROC 0,8535).
- Detección de prompts ML disfrazados: 26/26 (recall 1,0000) frente a 0,0000 del baseline regex.
- Abstención por confianza con umbral `conf_tau = 0.60`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa.
- Multilingüismo: solo inglés.
- Capacidad especial: inferencia pura con la biblioteca estándar de Python 3 (`python3 -I -S -B`), sin dependencias externas.

## Casos de uso

- Policy gating en harnesses de evaluación: el modelo actúa como segunda opinión semántica que detecta prompts de ML o cuantización restringidos que evaden las regex de palabras clave (26/26 en el conjunto de contraste), mientras los guards deterministas conservan la autoridad de aceptación o bloqueo.
- Enrutado de prompts en pipelines internos: clasifica cada petición en uno de 5 carriles operativos para dirigirla al modelo o al recurso adecuado, con una mejora ligera sobre regex (0,6484 frente a 0,6421 Macro-F1).
- Triage de presupuesto de cómputo: en un router de solicitudes, predice si una tarea requiere batching o un presupuesto largo, permitiendo asignar colas y límites de recursos antes de ejecutar modelos grande.
- Guardia de seguridad en entornos aislados: al ejecutarse con `python3 -I -S -B` y sin dependencias compiladas, encaja en sandboxes de ejecución restrictiva donde no se pueden instalar frameworks de ML.
- Clasificación de bajo coste en servidores sin GPU: con 0,1142 MiB de pesos y latencias de 0,4257 ms p50 y 1,3367 ms p99 en un Intel Core i9-11900H, puede clasificar miles de prompts por segundo en CPU.
- Filtrado previo en plataformas de compartición de prompts o datasets: detecta contenido de topic ML restringido con alto recall antes de pasar la solicitud a modelos de mayor tamaño.
- Complemento de auditoría de prompts: permite registrar convincentemente la decisión del modelo con su probabilidad y su abstención (conf_tau = 0.60) sin exponer el vocabulario interno, gracias al almacenamiento de hashes SHA-256.

## Benchmarks y rendimiento

| Metrica | Aletheia Harness Oracle | Baseline regex | Lineal simple |
|---|---|---|---|
| Tamaño | 87.081 parámetros (0,1142 MiB) | No disponible | No disponible |
| Latencia p50 / p99 | 0,4257 ms / 1,3367 ms | No disponible | No disponible |
| Latencia máxima | 1,4720 ms | No disponible | No disponible |
| Recall en prompts disfrazados | 1,0000 (26/26) | 0,0000 | No disponible |
| F1 cabeza política ML | 0,8975 (AUROC 0,9682) | 0,5690 | No disponible |
| F1 cabeza presupuesto | 0,7792 (AUROC 0,8535) | 0,5680 | No disponible |
| Macro-F1 cabeza de carriles | 0,6484 | 0,6421 | No disponible |
| Compuesto global | 0,7751 | No disponible | 0,7817 |
| Acuerdo FP32↔INT8 (3 cabezas) | 1,0000 (181/181), error máximo 0,014547 | No disponible | No disponible |

Nota de la model card: el objetivo predeclarado de +0,05 sobre regex en la cabeza de carriles no se alcanzó y el compuesto global queda por debajo del baseline lineal.

## Requisitos de hardware

- CPU: únicamente CPU; el modelo foi diseñado para ejecutarse en Intel Core i9-11900H (medidas de latencia sobre esa plataforma). No requiere GPU.
- VRAM: no aplica. Tamaño en memoria de pesos: 0,1142 MiB (INT8).
- GPU recomendadas: no aplica; no se ha diseñado para GPU.
- Dependencias: solo la biblioteca estándar de Python 3; no requiere PyTorch, NumPy ni extensiones C.
- Opciones de despliegue: ejecución directa con Python 3 (`python3 -I -S -B`); vLLM, llama.cpp, Ollama y TGI no son aplicables por no ser un modelo de transformador estándar.
- Latencia y throughput: 0,4257 ms p50, 1,3367 ms p99 y 1,4720 ms máximo en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (micro-modelos de routing y clasificación de políticas en INT8). En la model card se mencionan dos baselines internos: un guardia de regex determinista y un baseline lineal simple, cuyos resultados se recogen en la tabla anterior. Disponibilidad: la colección de especialistas Aletheia del autor agrupa otros micro-modelos relacionados, aunque no se han detallado sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado el conjunto de entrenamiento, por lo que no se ha podido auditar por sesgos de composición.
- Riesgo de alucinación: el modelo no es generativo, no produce texto libre; su error se manifiesta en clasificaciones de carril, política o presupuesto.
- Rendimiento limitado: la cabeza de carriles apenas mejora sobre regex (0,6484 frente a 0,6421 Macro-F1) y no alcanzó el objetivo predeclarado de +0,05; el compuesto global (0,7751) queda por debajo de un baseline lineal (0,7817).
- Alcance de idioma: entrenado únicamente en inglés; no se garantiza generalización a otros idiomas.
- Restricciones de licencia: Apache 2.0, sin restricciones de uso comercial documentadas.
- Caveat de producción: no debe usarse como autoridad final de aceptación o bloqueo; el autor indica explícitamente que los guards deterministas de regex y política conservan esa responsabilidad.
- Disponibilidad de contexto: no se ha especificado la longitud de contexto máxima soportada; la caracterización se basa en estadísticas TF-IDF globales sobre el prompt.
- Abstención: el umbral `conf_tau = 0.60` puede llevar a abstención frecuente en dominios fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-harness-oracle
- Repositorio relacionado del autor: https://huggingface.co/ahrazzle/Aletheia-HarnessOracle-INT8-mlabs
- Colección: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Aletheia-HarnessOracle-INT8-mlabs/blob/main/LICENSE
