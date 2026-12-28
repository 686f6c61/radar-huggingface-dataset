# Gydeai/vehicle-complaint-triage-us-nhtsa

## Resumen

`Gydeai/vehicle-complaint-triage-us-nhtsa` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, publicado por Gydeai, que clasifica reclamaciones de defectos de propietarios de vehículos en Estados Unidos dentro de los 17 grupos de componentes que utiliza la NHTSA (Administración Nacional de Seguridad del Tráfico en Carreteras), como frenos de servicio, airbags o tren motriz. El adaptador actúa como sustituto del enrutamiento de reclamaciones de garantía y tickets de servicio: el cliente describe el fallo con sus propias palabras y la reclamación se dirige al equipo responsable de ese componente.

El modelo resuelve un problema concreto de triaje operativo en la industria automovilística y de fabricación, donde el texto libre de las reclamaciones debe asignarse a una cola de atención cuando no existe un código de garantía previo. Con el adaptador, el modelo de 8 mil millones de parámetros pasa de una precisión del 77,5 % sin ajuste a un 87,6 % con el ajuste, y lo hace sin incluir la lista de componentes en el prompt (unas 220 fichas de entrada frente a 540), reduciendo el coste por reclamación a aproximadamente 0,004 dólares en una NVIDIA A30.

El adaptador tiene un tamaño de repositorio de 0,2 GB, se distribuye con licencia Apache 2.0 y está entrenado para generar solo la etiqueta JSON del componente en inglés. No es un modelo generalista multieniempo: es un componente especializado que debe combinarse con el modelo base Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder Qwen3-8B (rank 16, alpha 32, dropout 0,05 en todas las proyecciones de atención y MLP) |
| Parametros totales | 8,2 mil millones en el modelo base Qwen3-8B; los del adaptador no se detallan por rango, pero el repositorio ocupa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información; el entrenamiento limita las narrativas a 200-4.000 caracteres |
| Tipos de cuantizacion | No indicados en la model card; existe versión GGUF para llama.cpp en otro repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT), más versión GGUF disponible por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16, alpha 32 y dropout 0,05 aplicado sobre todas las proyecciones de atención y MLP del modelo Qwen3-8B (revisión fija b968826d9c46dd6066d109eabc6255188de91218). Se entrenó durante 1 época sobre 8.000 reclamaciones con tasa de aprendizaje 2e-4, en 20 minutos sobre una única A100 de 80 GB. La función de pérdida cubre únicamente la respuesta (la etiqueta del componente), no el texto de la reclamación, de modo que el modelo aprende a asignar la categoría sin reescribir el relato del cliente.

Los datos provienen del archivo COMPLAINTS_RECEIVED_2025-2026 de la Oficina de Investigación de Defectos de la NHTSA (static.nhtsa.gov/odi/ffdd/cmpl), una obra del Gobierno de EE. UU. Se filtraron las reclamaciones asignadas a exactamente un componente, con narrativas de 200 a 4.000 caracteres, excluyendo "Unknown or other", fusionando grupos renombrados (por ejemplo, "Service brakes, hydraulic" en "Service brakes") y descartando grupos con menos de 400 reclamaciones. También se eliminaron los textos de campañas de recall que citaban el componente. La partición se realizó por fecha: 8.000 reclamaciones de entrenamiento (las más antiguas), 1.000 de validación y 2.000 de prueba (las más recientes, las más nuevas que toda reclamación de entrenamiento).

No se documenta el uso de RLHF ni DPO; el ajuste es supervisado con pérdida directa sobre la etiqueta. La decodificación descrita es greedy (temperatura 0) con el modo de pensamiento desactivado.

## Capacidades

- Clasificación de reclamaciones de defectos de vehículos en EE. UU. en 17 grupos de componentes de la NHTSA.
- Generación de salida JSON estricta con la forma `{"component": ...}`, sin texto adicional.
- Enrutamiento directo a colas de atención, sin necesidad de incluir la lista de componentes en el prompt.
- Funcionamiento offline y en red interna: el peso del adaptador puede ejecutarse en un servidor propio con vLLM o en un portátil con llama.cpp y la versión GGUF.
- Integración mediante API compatible con OpenAI (el ejemplo de la model card usa el cliente OpenAI contra un endpoint local de vLLM).
- Modo de pensamiento desactivado explícitamente (`enable_thinking: False`), lo que mantiene respuestas cortas y deterministas.
- No se documentan capacidades multilingües, de imagen, audio, tool calling ni de agentes multi-paso.

## Casos de uso

- Triaje de reclamaciones de garantía en fabricantes y concesionarios: el cliente describe un fallo en texto libre y el adaptador devuelve el grupo de componente de la NHTSA, lo que permite dirigir el ticket al equipo de tren motriz, frenos o airbags sin clasificación manual. Es adecuado porque la salida JSON es directamente parseable y no depende de que el operador elija el código.
- Atención al cliente automatizada para flotas y aseguradoras: se ingiere la narración del conductor y se fecha el componente afectado para iniciar el parte de siniestro o la inspección técnica, con el modelo ejecutándose en un A30 para mantener los datos dentro de la red.
- Análisis de calidad y detección temprana de patrones de fallo: se procesan lotes nocturnos de miles de reclamaciones y se agrupan por componente para detectar repuntes antes de que se conviertan en campañas de recall formal. El coste de 0,022 dólares por lote de 1.000 reclamaciones hace viable el procesamiento periódico.
- Clasificación de tickets de posventa en centros de servicio: la misma función de triaje sirve para los textos de clientes que no traen código de garantía, reduciendo el tiempo de asignación a las colas de mecánica eléctrica o transmisión.
- Auditoría y explotación de datos públicos de la NHTSA: el adaptador permite etiquetar y estructurar el archivo de reclamaciones del Gobierno en un pipeline reproducible, con el mismo esquema de 17 grupos que usa el regulador.
- Prototipado y validación de modelos de triaje sin GPU: con la versión GGUF en llama.cpp o con la demo de Portweights se puede probar el comportamiento del clasificador antes de montar infraestructura propia, sin registro ni coste de entrada.
- Base para ajustes a categorías propias: Gyde entrena versiones con categorías del cliente (códigos de garantía, colas de tickets); el adaptador sirve como referencia de metodología y de partición temporal de datos.

## Benchmarks y rendimiento

Conjunto de prueba: las 2.000 reclamaciones de un solo componente más recientes recibidas entre el 6 y el 28 de octubre de 2026, todas posteriores a cualquier reclamación de entrenamiento (enero de 2025 a 25 de septiembre de 2026). Mismo conjunto de prueba para todos los modelos.

| Modelo | Exactitud | Macro-F1 | Respuestas inválidas |
|---|---:|---:|---:|
| Este adaptador (Qwen3-8B + LoRA, rank 16) | 87,6 % | 0,846 | 0 |
| Claude Sonnet 5.5, lista de componentes en el prompt | 86,3 % | 0,828 | 0 |
| Claude Haiku 5.5, lista de componentes en el prompt | 85,6 % | 0,810 | 1 |
| Clasificador de palabras clave TF-IDF, mismos datos de entrenamiento | 82,2 % | No disponible | No disponible |
| Qwen3-8B sin ajustar, lista de componentes en el prompt | 77,5 % | 0,729 | 3 |

El autor señala que el adaptador y Claude Sonnet 5.5 están a menos de un punto porcentual y que debe interpretarse como un empate, no como una ventaja. El ajuste aporta unos 10 puntos sobre el modelo base sin ajustar.

Coste por 1.000 reclamaciones (USD):

| Modelo | Tiempo real | Lote nocturno de 1.000 | Lote de 10.000 |
|---|---:|---:|---:|
| Este adaptador en una NVIDIA A30 | ~0,004 | ~0,022 | ~0,006 |
| Este adaptador en una NVIDIA L4 | ~0,007 | ~0,024 | ~0,009 |
| Claude Haiku 5.5 | ~0,11 | ~0,056 | ~0,056 |
| Claude Sonnet 5.5 | ~1,68 | ~0,84 | ~0,84 |

Mediciones del adaptador con 64 peticiones en paralelo: A30 (JarvisLabs, 0,41 USD/h) procesó 2.000 reclamaciones en 72 segundos el 2 de noviembre de 2026; L4 (CloudPe, 0,37 USD/h) procesó 2.000 reclamaciones en 135 segundos el 30 de octubre y el 2 de noviembre de 2026. El cálculo en tiempo real asume la GPU ocupada; los lotes incluyen 160 segundos de arranque de la GPU. Para Claude los recuentos de fichas son medidos sobre este conjunto con los precios de lista verificados el 22 de octubre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra explícita; con el modelo base Qwen3-8B en precisión bf16 se necesitan del orden de 16 GB solo para los pesos, por lo que el adaptador añade un coste marginal muy pequeño sobre la ejecución del modelo base.
- GPU recomendadas: los datos de coste y rendimiento se midieron en NVIDIA A30 y NVIDIA L4; el adaptador se entrenó en una A100 de 80 GB (20 minutos), aunque el entrenamiento no es necesario para inferir.
- Cabe en GPU de consumo a través de llama.cpp y la versión GGUF; la model card no detalla qué tarjetas domésticas se han validado ni con qué cuantización.
- Opciones de despliegue documentadas: vLLM (`--enable-lora --max-lora-rank 16 --lora-modules us-nhtsa=...`), llama.cpp con el adaptador GGUF y el servicio gestionado Portweights (despliegue con `uvx portweights deploy --hf ...`). No se documentan Ollama ni TGI.
- Latencia y throughput medidos: 2.000 reclamaciones en 72 segundos en una A30 y en 135 segundos en una L4, con 64 peticiones en paralelo y la misma exactitud (87,5 %-87,6 %). Mantener la GPU encendida todo el día para tráfico bajo cuesta entre 9 y 10 dólares diarios independientemente del volumen.

## Comparativa con modelos similares

| Criterio | Gyde us-nhtsa (Qwen3-8B + LoRA) | Claude Sonnet 5.5 | Claude Haiku 5.5 | Qwen3-8B sin ajustar |
|---|---|---|---|---|
| Tipo | Adaptador LoRA sobre modelo abierto | API propietaria cerrada | API propietaria cerrada | Modelo base abierto |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Exactitud en la tarea | 87,6 % | 86,3 % | 85,6 % | 77,5 % |
| Macro-F1 | 0,846 | 0,828 | 0,810 | 0,729 |
| Respuestas inválidas | 0 | 0 | 1 | 3 |
| Fichas de entrada por petición | ~220 | ~540 | ~540 | ~540 |
| Licencia | Apache 2.0 | Propietaria, por uso | Propietaria, por uso | Apache 2.0 |
| Disponibilidad | Peso abierto en Hugging Face | API gestionada | API gestionada | Peso abierto en Hugging Face |
| Coste por 1.000 reclamaciones (lote nocturno) | ~0,022 USD en A30 | ~0,84 USD | ~0,056 USD | No disponible |

Frente a los modelos Claude, la comparación debe leerse como empate en exactitud (menos de un punto porcentual de diferencia con Sonnet), con una ventaja de coste de más de un orden de magnitud y la posibilidad de ejecutar el modelo dentro de la red del cliente. El clasificador TF-IDF con los mismos datos de entrenamiento alcanza un 82,2 % de exactitud, por debajo del adaptador.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para devolver la etiqueta del componente; no se ha diseñado para responder a otras peticiones y puede dar salidas degeneradas fuera de su prompt de entrenamiento.
- Solo cubre el inglés y las 17 categorías de componentes de la NHTSA para vehículos estadounidenses; cualquier otra taxonomía de garantía o servicio exige reentrenar.
- La model card advierte de que está entrenado con el prompt exacto indicado (sistema y usuario con formato "Complaint: {texto}\nAnswer:"); cambiar el formato o añadir contenido puede degradar la precisión.
- Riesgo de alucinación inherente a modelos de lenguaje generativos, aunque la salida esperada es una etiqueta cerrada y el autor reporta 0 respuestas inválidas en el conjunto de prueba.
- Sesgos de los datos de origen: las reclamaciones de la NHTSA reflejan denuncias autoinformadas por propietarios, con posibles sesgos de visibilidad, cobertura por modelo o estado y tipo de vehículo.
- El conjunto de entrenamiento no se distribuye con el adaptador. Aunque la NHTSA anonimiza la mayoría de los datos personales, algunas narrativas contienen números de teléfono o VIN, por lo que cualquier reutilización del corpus público debe revisarse antes de compartirse.
- Licencia Apache 2.0 en el adaptador, pero el uso en producción debe cumplir además los términos del modelo base Qwen3-8B.
- No hay resultados publicados de robustez frente a textos adversariales, reclamaciones multimotivo ni deriva temporal más allá del conjunto de prueba de octubre de 2026.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Gydeai/vehicle-complaint-triage-us-nhtsa
- Versión GGUF: https://huggingface.co/Gydeai/vehicle-complaint-triage-us-nhtsa-GGUF
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Demo interactiva en Portweights: https://portweights.com/try?hf=Gydeai/vehicle-complaint-triage-us-nhtsa&ref=hf
- Portweights: https://portweights.com/?ref=hf
- Datos de la NHTSA (Oficina de Investigación de Defectos): https://static.nhtsa.gov/odi/ffdd/cmpl/
- Gyde: https://gyde.ai
