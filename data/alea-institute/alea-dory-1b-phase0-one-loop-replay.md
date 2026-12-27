# alea-institute/alea-dory-1b-phase0-one-loop-replay

## Resumen

ALEA Dory 1.16B es un modelo de lenguaje recurrente en fase de *research preview*, desarrollado por Alea Institute y publicado en Hugging Face con el identificador `alea-institute/alea-dory-1b-phase0-one-loop-replay`. Utiliza el tokenizador SW64K y una arquitectura que ejecuta una única pasada por los bloques intermedios compartidos en cada *forward pass*, lo que lo aparta de un transformer denso convencional. El checkpoint corresponde al paso 17.202, tras procesar 8.999.999.934 posiciones de entrada.

El modelo se inicializó a partir del paso 21.000 de la ejecución original de dos bucles (*two-loop Dory*) y se reentrenó sobre el currículo inicial de 9B posiciones de esa misma ejecución. La mezcla de datos incluye material fundacional, texto natural y ejemplos de tareas, con enmascarado de respuestas (*response masking*) en los casos especificados. Con 1.158.184.960 parámetros según los metadatos del Hub y un repositorio de 88,0 GB, su relevancia radica en ser una ventana pública al entrenamiento recurrente de Dory y en servir como referencia reproducible para investigar arquitecturas no estándar.

La información pública disponible es escasa: no se declaran licencia, idiomas ni resultados de benchmarks, y los resultados de búsqueda web no contienen fuentes relacionadas con el modelo (los enlaces devueltos corresponden a entidades homónimas sin relación). Esta ficha refleja únicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente tipo Dory (una pasada por los bloques intermedios compartidos por forward pass) |
| Parametros totales | 1.158.184.960 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura recurrente denominada Dory, en la que los bloques intermedios se comparten y se ejecuta un único bucle por *forward pass* en esta variante *one-loop*. El checkpoint derivado se inicializó desde el paso 21.000 de la ejecución original de dos bucles y se reentrenó sobre el currículo de apertura de 9B posiciones de esa ejecución, alcanzando el paso 17.202 con 8.999.999.934 posiciones de entrada procesadas.

La mezcla de entrenamiento combina material fundacional, texto natural y ejemplos de tareas, aplicando *response masking* donde se especifica. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. El tokenizador es SW64K. La carga debe realizarse con el soporte estándar de Transformers para Dory y con `trust_remote_code=False`, y el manifiesto de datos y los ajustes de entrenamiento se encuentran en el archivo `training_progress.json` del repositorio.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Entrenamiento con ejemplos de tareas y enmascarado de respuestas, orientado a seguir instrucciones en formato de conversación.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas recurrentes: el checkpoint permite reproducir y analizar el comportamiento de una variante *one-loop* de Dory frente a la ejecución original de dos bucles, comparando curvas de entrenamiento a partir de `training_progress.json`.
- Experimentos de *scaling* y currículos de entrenamiento: al haberse reentrenado sobre un currículo de apertura de 9B posiciones, sirve como punto de partida controlado para estudiar el efecto de la inicialización desde el paso 21.000.
- Evaluación de tokenizadores: el uso del tokenizador SW64K lo convierte en una referencia para medir eficiencia de tokenización y su impacto en tareas de generación.
- Prototipado de asistentes conversacionales en entornos de laboratorio: su formato conversacional y su tamaño de 1,16B permiten desplegar demos internas con requisitos de hardware moderados.
- Generación de texto con enmascarado de respuestas: útil en pipelines de ajuste supervisado donde se necesita un modelo base ya expuesto a ejemplos de tareas con máscara.
- Análisis de eficiencia computacional: al ejecutar una sola pasada por los bloques compartidos, es un candidato para medir latencia y consumo de memoria frente a transformers densos de tamaño comparable.
- Reproducibilidad académica: el repositorio incluye manifiesto de datos, lo que facilita auditorías de entrenamiento en publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 2,3 GB solo para pesos, más memoria de activaciones y caché KV; el valor exacto depende de la longitud de contexto, que no está documentada.
- En cuantización de 8 bits: del orden de 1,2 GB de pesos; en 4 bits: en torno a 0,6 GB, sin contar activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con contextos cortos; GPU de datacenter (A100, H100) solo necesarias si se amplía el contexto o el *batch*.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que el contexto no sea muy largo.
- Opciones de despliegue: Transformers con soporte Dory (`trust_remote_code=False`); vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponible. El repositorio ocupa 88,0 GB, lo que sugiere la presencia de múltiples artefactos además de los pesos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto que permitan una comparación cuantitativa fiable. Como referencia estructural, se contrasta únicamente con modelos de tamaño similar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA Dory 1.16B (one-loop replay) | 1.158.184.960 | no disponible | no disponible | Hugging Face, 398 descargas |
| Llama 3.2 1B | 1.240.000.000 (aprox.) | 128K | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B | 1.540.000.000 (aprox.) | 32K | Apache 2.0 (variantes) | Hugging Face |
| SmolLM2 1.7B | 1.710.000.000 (aprox.) | 8K | Apache 2.0 | Hugging Face |

La comparación de rendimiento no está disponible porque el modelo no publica benchmarks; los datos de los modelos alternativos se incluyen solo como referencia de categoría y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Es una *research preview*: no hay garantía de estabilidad, soporte ni mantenimiento.
- Licencia no disponible: no puede asumirse uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin medirla empíricamente.
- Riesgo de alucinación: al no haber benchmarks públicos ni evaluación de seguridad, el comportamiento en dominios sensibles es desconocido.
- Sesgos: no hay información sobre la composición del dataset ni evaluaciones de sesgo.
- Dependencia de soporte específico de Transformers para Dory: herramientas de inferencia habituales (vLLM, llama.cpp, Ollama) pueden no ser compatibles.
- El tamaño del repositorio (88,0 GB) implica costes de descarga y almacenamiento muy superiores a los de los pesos del modelo.
- Los resultados de búsqueda web no aportan información sobre el modelo; los enlaces encontrados corresponden a entidades homónimas sin relación.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-phase0-one-loop-replay
- Archivo de manifiesto de entrenamiento: `training_progress.json` dentro del repositorio de Hugging Face
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada
