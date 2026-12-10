# Gydeai/vehicle-complaint-triage-us-nhtsa

## Resumen

Gyde Vehicle Complaint Triage `us-nhtsa` es un adaptador LoRA sobre el modelo base Qwen3-8B, desarrollado por Gydeai, que clasifica quejas de defectos de vehículos estadounidenses en uno de los 17 grupos de componentes que utiliza la NHTSA (National Highway Traffic Safety Administration) para su registro oficial. El adaptador resuelve un problema concreto de enrutamiento: dado un texto libre escrito por un propietario, el modelo devuelve el equipo responsable de ese componente, lo que equivale funcionalmente al enrutamiento de reclamaciones de garantía y tickets de servicio en el sector de fabricación.

La relevancia del adaptador es fundamentalmente económica y operativa: sustituye una llamada a un modelo propietario de gran tamaño por un adaptador de rango 16 servido sobre un modelo de 8.000 millones de parámetros en una única GPU de gama media, con una precisión declarada del 87,6% de accuracy y 0,846 de macro-F1, prácticamente idéntica a la de Claude Sonnet 5.5 (86,3% y 0,828) en el mismo conjunto de prueba, pero con un coste por cada 1.000 quejas de aproximadamente 0,004 a 0,007 dólares frente a 0,84-1,68 dólares del modelo propietario.

El adaptador se distribuye con licencia Apache 2.0, está entrenado únicamente en inglés y su ámbito se limita a vehículos de EE. UU. y a las categorías de componente de la NHTSA; no está pensado para decisiones de seguridad ni para determinar la existencia de un defecto. El repositorio ocupa 0,2 GB, lo que corresponde solo a los pesos del adaptador, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0,05) sobre transformer decoder Qwen3-8B |
| Parametros totales | Adaptador LoRA sobre un modelo base de 8.000 millones de parametros (el adaptador en si es un subconjunto de bajo rango; el numero exacto de parametros del adaptador no esta disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador PEFT se sirve junto al modelo base, que admite las cuantizaciones habituales de Qwen3-8B |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-8B en revision b968826d9c46dd6066d109eabc6255188de91218 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atención y MLP del modelo Qwen3-8B. El entrenamiento consistió en una única época sobre 8.000 quejas, con tasa de aprendizaje 2e-4, y se completó en 20 minutos en una A100 de 80 GB. La función de pérdida se calculó únicamente sobre la respuesta (la etiqueta de componente), no sobre el texto de la queja, lo que concentra el ajuste en la generación del JSON de salida.

Los datos proceden del fichero `COMPLAINTS_RECEIVED_2025-2026` de la Office of Defects Investigation de la NHTSA (obra del gobierno de EE. UU., con sha256 registrado en `labels.json`). El filtrado conservó quejas registradas bajo exactamente un componente, con narrativas de entre 200 y 4.000 caracteres, descartó la categoría "Unknown or other", fusionó grupos renombrados (por ejemplo, "Service brakes, hydraulic" dentro de "Service brakes") y eliminó grupos con menos de 400 quejas, así como textos de campañas de retirada que citaban el componente. La partición se hizo por fecha: 8.000 ejemplos de entrenamiento (los más antiguos), 1.000 de validación y 2.000 de prueba (los más recientes, recibidos entre el 6 y el 28 de octubre de 2026, posteriores a todas las quejas de entrenamiento). El adaptador se entrenó con un prompt fijo de sistema y usuario, decodificación greedy (temperatura 0) y modo de razonamiento desactivado mediante las etiquetas think del modelo base.

## Capacidades

- Clasificación de texto libre en 17 grupos de componente de la NHTSA, con salida en JSON (`{"component": ...}`).
- Generación de una única etiqueta por queja, sin listas de componentes en el prompt (unas 220 fichas de entrada frente a unas 540 de los modelos propietarios comparados).
- Enrutamiento automatizado de reclamaciones de garantía y tickets de servicio al equipo responsable.
- Ejecución con decodificación determinista (temperatura 0) y razonamiento desactivado, lo que reduce latencia y variabilidad.
- Integración como módulo LoRA servido mediante vLLM con `--enable-lora` y `--max-lora-rank 16`.
- No soporta tool calling, agentes multi-paso, visión, audio ni otras capacidades del modelo base: el adaptador está especializado exclusivamente en la tarea de clasificación.
- Capacidad multilingüe limitada al inglés, tal como lo escriben los propietarios de vehículos.

## Casos de uso

- Enrutamiento de reclamaciones de garantía en fabricación: el adaptador recibe el texto libre del cliente y devuelve el grupo de componente, de modo que la reclamación llega directamente al equipo de frenos, airbags o tren motriz sin triaje manual. Es adecuado porque su entrenamiento replica exactamente ese flujo sobre datos reales de la NHTSA.
- Triaje de tickets de servicio en concesionarios y talleres: cada ticket se clasifica en el grupo de componente correspondiente para asignarlo a la cola de trabajo adecuada, con un coste por ticket de milisegundos en una GPU L4 o A30.
- Analítica de defectos a escala: procesar lotes de decenas de miles de quejas en modo batch (coste estimado de 0,006 a 0,009 dólares por 1.000 quejas en A30 y L4) para agregar tendencias por componente y detectar concentraciones anómalas.
- Sustitución de clasificadores por palabras clave: el adaptador supera al clasificador TF-IDF entrenado con los mismos datos (87,6% frente a 82,2% de accuracy), por lo que puede reemplazar reglas léxicas frágiles en pipelines existentes.
- Despliegue en infraestructura propia con requisitos de privacidad: al ejecutarse sobre vLLM en una GPU propia, los textos de los clientes no salen de la infraestructura de la organización, a diferencia de las APIs propietarias.
- Clasificación previa a revisión humana: enviar a una persona únicamente las respuestas de baja confianza o los casos ambiguos, manteniendo el volumen de revisión manual bajo control.
- Adaptación a categorías propias: Gyde ofrece entrenamiento de versiones sobre códigos de garantía o colas de tickets específicos de cada fabricante, lo que permite reutilizar el mismo esquema de despliegue con etiquetas propias.

## Benchmarks y rendimiento

Conjunto de prueba: las 2.000 quejas de un solo componente más recientes, recibidas entre el 6 y el 28 de octubre de 2026, todas posteriores a las quejas de entrenamiento. Mismo conjunto para todos los modelos.

| Modelo | Accuracy | Macro-F1 | Respuestas invalidas |
|---|---:|---:|---:|
| Este adaptador (Qwen3-8B + LoRA, rank 16) | 87,6% | 0,846 | 0 |
| Claude Sonnet 5.5, con lista de componentes en el prompt | 86,3% | 0,828 | 0 |
| Claude Haiku 5.5, con lista de componentes en el prompt | 85,6% | 0,810 | 1 |
| Clasificador TF-IDF por palabras clave, mismos datos de entrenamiento | 82,2% | No disponible | No disponible |
| Qwen3-8B sin ajustar, con lista de componentes en el prompt | 77,5% | 0,729 | 3 |

El autor indica que la diferencia entre el adaptador y Claude Sonnet 5.5 es de aproximadamente un punto porcentual y debe leerse como empate, no como ventaja. El ajuste fino aporta unos 10 puntos sobre el modelo base sin entrenar.

Coste por cada 1.000 quejas (dólares estadounidenses):

| Modelo | Tiempo real | Lote nocturno de 1.000 | Lote de 10.000 |
|---|---:|---:|---:|
| Este adaptador en una NVIDIA A30 | ~0,004 | ~0,022 | ~0,006 |
| Este adaptador en una NVIDIA L4 | ~0,007 | ~0,024 | ~0,009 |
| Claude Haiku 5.5 | ~0,11 | ~0,056 | ~0,056 |
| Claude Sonnet 5.5 | ~1,68 | ~0,84 | ~0,84 |

Mediciones del adaptador con 64 peticiones en paralelo y la misma accuracy (87,5% a 87,6%): A30 (JarvisLabs, 0,41 dólares por hora): 2.000 quejas en 72 segundos; L4 (CloudPe, 0,37 dólares por hora): 2.000 quejas en 135 segundos. Los lotes incluyen 160 segundos de arranque de la GPU. Los precios de Claude corresponden a tarifas de lista comprobadas el 22 de octubre de 2026 (Haiku 0,10/0,50 y Sonnet 2/10 dólares por millón de fichas de entrada/salida), con descuento de lote del 50%.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,2 GB; el modelo base Qwen3-8B requiere aproximadamente 16 GB en precisión BF16/FP16, o menos si se cuantiza (las cifras exactas de cuantización no están disponibles en la información proporcionada).
- GPU recomendadas: NVIDIA A30 y NVIDIA L4 son las medidas por el autor para el despliegue en producción; una A100 de 80 GB se usó para el entrenamiento (20 minutos). Cualquier GPU con al menos 16 GB de VRAM puede servir el modelo base en BF16.
- GPU de consumo: el modelo base de 8.000 millones de parámetros cabe en GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) en BF16, y en GPUs con menos VRAM si se cuantiza; el autor no publica mediciones específicas en GPUs de consumo.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules us-nhtsa=Gydeai/vehicle-complaint-triage-us-nhtsa`; servicio gestionado Portweights (compatible con la API de OpenAI); despliegue propio con `uvx portweights deploy`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 2.000 quejas en 72 segundos en A30 y en 135 segundos en L4 con 64 peticiones en paralelo, lo que equivale a aproximadamente 27,8 y 14,8 quejas por segundo respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (conjunto de prueba) | Macro-F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este adaptador (Qwen3-8B + LoRA) | 8.000 M (base) + LoRA r16 | No disponible | 87,6% | 0,846 | Apache 2.0 | Hugging Face, pesos abiertos |
| Claude Sonnet 5.5 | No disponible | No disponible | 86,3% | 0,828 | Propietaria | API de Anthropic |
| Claude Haiku 5.5 | No disponible | No disponible | 85,6% | 0,810 | Propietaria | API de Anthropic |
| Qwen3-8B sin ajustar | 8.000 M | No disponible | 77,5% | 0,729 | Apache 2.0 | Hugging Face |
| Clasificador TF-IDF | No aplica | No aplica | 82,2% | No disponible | No aplica | Entrenamiento local |

La comparación relevante es de coste y control: el adaptador iguala en precisión a los modelos propietarios de Anthropic con un coste entre dos y tres órdenes de magnitud menor por queja, y supera en unos 5 puntos a un clasificador léxico clásico. Los datos de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ámbito geográfico y taxonómico restringido: solo vehículos de EE. UU. y los 17 grupos de componente de la NHTSA. Los códigos de garantía propios de un fabricante requieren un entrenamiento específico.
- Solo inglés, y en el registro informal con el que escriben los propietarios; el rendimiento en otros idiomas o en textos muy formales no está evaluado.
- No debe usarse para decisiones de seguridad ni para determinar la existencia de un defecto; el autor recomienda enviar las respuestas de baja confianza a una persona.
- Riesgo de alucinación: aunque el adaptador fue entrenado solo para emitir una etiqueta de componente y no produjo respuestas inválidas en el conjunto de prueba, no se documenta el comportamiento ante entradas fuera de distribución (textos no relacionados con vehículos, quejas en varios componentes o narrativas muy cortas).
- Sesgos potenciales derivados de los datos de la NHTSA: la distribución de quejas reales puede sobrerrepresentar ciertos componentes o tipos de vehículo, y el adaptador hereda los sesgos del modelo base Qwen3-8B.
- Los datos de entrenamiento no se distribuyen con el adaptador; algunas narrativas de la NHTSA contienen teléfonos o VIN, lo que exige precaución si se reutilizan datos para reentrenar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los datos de origen gubernamental.
- Dependencia de una revisión concreta del modelo base (`b968826d9c46dd6066d109eabc6255188de91218`) y de un prompt exacto de sistema y usuario; desviarse de ese formato puede degradar la precisión.
- El adaptador no aporta tool calling, agentes ni multimodalidad; es un clasificador especializado, no un asistente general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gydeai/vehicle-complaint-triage-us-nhtsa
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Datos de quejas de la NHTSA (Office of Defects Investigation): https://static.nhtsa.gov/odi/ffdd/cmpl/
- Prueba del adaptador sin GPU en Portweights: https://portweights.com/try?hf=Gydeai/vehicle-complaint-triage-us-nhtsa&ref=hf
- Servicio de despliegue Portweights: https://portweights.com/?ref=hf
- Entrenamiento de versiones personalizadas (Gyde): https://gyde.ai
