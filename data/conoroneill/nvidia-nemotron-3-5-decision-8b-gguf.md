# conoroneill/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA Nemotron 3.5 Decision 8B GGUF es una cuantización comunitaria, publicada por el usuario conoroneill, del checkpoint BF16 original de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`). Se trata de un modelo especializado en toma de decisiones y clasificación: en lugar de generar texto libre, evalúa un estado o contexto y elige entre un conjunto de opciones predefinidas, devolviendo la opción seleccionada, sus probabilidades y un nivel de confianza. Esta funcionalidad se expone mediante la denominada System One API, un endpoint `/v1/systemone` servido por builds de llama.cpp con soporte `NemotronForDecision`.

El modelo tiene 8.489.553.920 parámetros (aproximadamente 8,5 mil millones) y se distribuye en dos cuantizaciones GGUF, Q6_K (6,97 GB) y Q8_0 (9,03 GB), generadas de forma independiente desde el GGUF BF16 con llama.cpp. Su relevancia radica en que permite ejecutar un modelo de decisión de 8B en una GPU de consumo (el autor lo probó en una RTX 3060 de 12 GB) con latencias de entre 97 y 110 ms por petición, lo que lo hace apto para enrutado y clasificación de baja latencia en local.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del Hub; no se han publicado detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona soporte `NemotronForDecision` en llama.cpp, sin detallar la arquitectura interna) |
| Parametros totales | 8.489.553.920 (aprox. 8,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | Q6_K y Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp); checkpoint base en BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card únicamente indica que el modelo está diseñado para tareas de decisión y clasificación, y que llama.cpp incorpora un soporte específico denominado `NemotronForDecision` para ejecutarlo, lo que sugiere una cabeza o modo de inferencia orientado a seleccionar entre opciones en lugar de generar texto libre.

Las cuantizaciones Q6_K y Q8_0 se generaron de forma independiente desde el GGUF BF16 con la versión de llama.cpp identificada por el commit `96ffc68`. El autor reporta que ambas cuantizaciones coincidieron con el BF16 en 12 tickets de soporte sintéticos, aunque advierte explícitamente que esta prueba reducida no establece precisión general ni requisitos de memoria pico.

## Capacidades

- Toma de decisiones y clasificación: dado un estado y un conjunto de preguntas con opciones y criterios, el modelo devuelve una elección, probabilidades y confianza.
- Enrutado de peticiones: el ejemplo de la model card muestra cómo asignar un ticket ("I was billed twice.") al equipo adecuado (`billing` o `technical`) según criterios definidos.
- Soporte de la System One API mediante el endpoint `/v1/systemone` de llama-server.
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Generación de texto libre, razonamiento, código, matemáticas, visión, tool calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket como `state` y un objeto `questions` con las categorías posibles y sus criterios, y devuelve el equipo o categoría asignada con su probabilidad. Es adecuado porque la latencia medida (97-110 ms) permite clasificar en tiempo real dentro de un flujo de atención al cliente.
- Clasificación de correos o formularios entrantes: se define una pregunta de tipo `choice` con las categorías de destino (por ejemplo, ventas, facturación, incidencias) y el modelo devuelve la opción más probable junto con la confianza para decidir si se requiere revisión humana.
- Priorización de incidencias: usar el campo de confianza devuelto para enrutar automáticamente las decisiones con alta confianza y escalar a un humano las de baja confianza.
- Moderación o etiquetado de contenido: definir opciones como `permitido`, `revisar` o `bloquear` con criterios explícitos y usar las probabilidades como señal de umbral.
- Clasificación de intenciones en asistentes conversacionales: determinar la intención del usuario entre un conjunto cerrado de acciones antes de invocar el flujo correspondiente.
- Despliegue local en estaciones de trabajo con GPU de consumo: al caber en una RTX 3060 de 12 GB con Q6_K (7.858 MiB residentes) o Q8_0 (9.694 MiB residentes), es viable para prototipos y entornos con requisitos de privacidad donde los datos no deben salir de la máquina.
- Evaluación de opciones con probabilidades: en lugar de una etiqueta única, el modelo proporciona distribución de probabilidad, útil para sistemas que combinan varias señales o aplican umbrales configurables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una prueba cualitativa en 12 tickets de soporte sintéticos, en la que ambas cuantizaciones coincidieron con el BF16, y mediciones de latencia y memoria en una RTX 3060 de 12 GB:

| Cuantizacion | Tamano de fichero | VRAM residente | Latencia mediana |
|---|---:|---:|---:|
| Q6_K | 6,97 GB | 7.858 MiB | 110 ms |
| Q8_0 | 9,03 GB | 9.694 MiB | 97 ms |

La latencia corresponde a tres pasadas tras el calentamiento y la memoria se midió después de la inferencia. El propio autor advierte que esta prueba no establece precisión general ni requisitos de memoria pico.

## Requisitos de hardware

- VRAM estimada para inferencia: 7.858 MiB (Q6_K) y 9.694 MiB (Q8_0) en régimen residente, medidos tras la inferencia en una RTX 3060 de 12 GB.
- GPU recomendadas: no se especifican más allá de la RTX 3060 de 12 GB usada en las pruebas; por tamaño, caben en GPUs consumer con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs de centro de datos (A100, H100, etc.).
- Cabe en GPU consumer: sí, al menos en una RTX 3060 de 12 GB con ambas cuantizaciones según las mediciones del autor.
- Opciones de despliegue: llama.cpp con soporte `NemotronForDecision` mediante `llama-server`; el ejemplo usa `-ngl 999 -c 4096 -b 4096 -ub 4096 -np 1`.
- Latencia y throughput estimados: latencia mediana de 110 ms (Q6_K) y 97 ms (Q8_0) para tres pasadas tras calentamiento en RTX 3060 12 GB; throughput no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del propio ecosistema, el único punto de comparación documentado es el checkpoint BF16 original de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`), del que estas cuantizaciones derivan:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B GGUF (Q6_K / Q8_0) | 8,49B | no disponible | GGUF | openmdw-1.1 | Hugging Face (repo comunitario) |
| NVIDIA Nemotron 3.5 Decision 8B BF16 | 8,49B | no disponible | BF16 | openmdw-1.1 | Hugging Face (repo oficial de NVIDIA) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no se evalúa en la información disponible; al tratarse de un modelo de decisión entre opciones predefinidas, el riesgo se traslada a elecciones incorrectas o mal calibradas, no a texto inventado.
- Limitaciones de contexto o idioma: no disponible; el ejemplo de despliegue configura 4096 tokens de contexto, pero no se confirma el máximo soportado.
- Restricciones de licencia: licencia openmdw-1.1; deben consultarse LICENSE y NOTICE del repositorio para los términos originales y la atribución. No se detallan en la información disponible las condiciones para uso comercial.
- La validación reportada por el autor se limita a 12 tickets sintéticos; no hay evidencia publicada de precisión general.
- Las mediciones de memoria son residentes tras la inferencia, no pico; el autor advierte explícitamente de esta limitación.
- Requiere una build de llama.cpp con soporte `NemotronForDecision`; no funciona con builds estándar sin ese soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026; se trata de una publicación reciente y sin validación comunitaria.
- Al ser una cuantización comunitaria, no está respaldada oficialmente por NVIDIA; para producción conviene contrastar con el checkpoint BF16 oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/conoroneill/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Checkpoint base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e
- Commit de llama.cpp usado para cuantizar: https://github.com/ggml-org/llama.cpp/commit/96ffc6887ffc1661383339799b5ec9133230cc09
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
