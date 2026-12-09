# massaindustries/archivist-ministral3-8b

## Resumen

Archivist es un adaptador LoRA entrenado sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por massaindustries para la competición White Circle Halo (pista `ft-mistral`). Su propósito no es responder preguntas generales, sino procesar registros empresariales sucios (facturas escaneadas u ocluidas, líneas de log sin estructura, filas CSV corruptas, resolución de nombres de proveedor) devolviendo, para cada campo, un valor canónico con una confianza calibrada o `null` para abstenerse. El objetivo es minimizar el fallo `false-success`: un valor incorrecto pero confiado que llega al ERP sin revisión humana.

El modelo se apoya en un transformer denso de 8B parámetros con una ventana de contexto no especificada en la información disponible. La innovación no reside en la arquitectura, sino en la política de entrenamiento: se enseña al modelo a abstenerse cuando no puede garantizar el valor, algo que los modelos frontera de propósito general no hacen de forma fiable en modo zero-shot.

La relevancia actual del artefacto es metodológica: demuestra que un modelo pequeño post-entrenado para una tarea acotada puede superar ampliamente a modelos de 120B+ en cobertura a un presupuesto fijo de error silencioso (1%), lo que abarata el despliegue on-premise en hardware de gama alta pero accesible (una H200 para el entrenamiento, Halo en producción).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Ministral-3-8B-Instruct-2512-BF16) + adaptador LoRA |
| Parametros totales | 8B (modelo base); el adaptador LoRA añade un número de parámetros no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repositorio ocupa 0,2 GB, compatible con adaptador LoRA) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA sobre el base BF16) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8B parámetros. El adaptador se entrenó con Halo (SFT-VLM estándar, sin modificaciones) sobre el dataset `massaindustries/custode-mixed-sft`, revisión `37d14699`, durante una época completa (479/479 pasos), con una pérdida de entrenamiento final de 0,09311, empleando una GPU H200 (job `6b1871516c85904311529695`).

La política enseñada proviene de un motor de corrupción determinista, no de muestras de un ERP real. El entrenamiento busca calibrar la confianza declarada por el modelo de modo que separe los campos resueltos correctamente de los inventados, permitiendo fijar un umbral de abstención a un presupuesto de error silencioso del 1%. La evaluación se realizó con el protocolo de un solo comando de la competición sobre `massaindustries/custode-mixed-eval`, con 3 semillas (0/1/2, job `6b1875086c85904311529da1`).

## Capacidades

- Extracción y normalización de campos en registros empresariales: facturas escaneadas u ocluidas, líneas de log crudas, filas CSV sucias.
- Resolución de nombres de proveedor (vendor-name resolution) y triaje entre campos (cross-field triage).
- Salida por campo con valor canónico más confianza calibrada, o `null` para abstenerse.
- Calibración de confianza orientada a un presupuesto de error silencioso (1% en la evaluación publicada).
- Procesamiento de entradas multimodales (imágenes de facturas) heredado del SFT-VLM del pipeline Halo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Limpieza de facturas en un pipeline contable: el modelo lee imágenes de facturas escaneadas u ocluidas y devuelve por campo (importe, fecha, proveedor, CIF) un valor canónico o `null`; los campos con `null` o confianza baja se enrutan a revisión humana, reduciendo el riesgo de asientos erróneos en el ERP.
- Resolución de proveedores duplicados: ante variantes de nombre de un mismo proveedor en maestros de terceros, el modelo propone el nombre canónico con confianza calibrada, y el pipeline aplica la fusión solo por encima del umbral configurado.
- Normalización de logs para observabilidad: parseo de líneas de log sin estructura a campos tipados (timestamp, nivel, servicio, código de error), abstrayéndose en las líneas ambiguas en lugar de inventar valores.
- Saneamiento de CSV antes de ingesta en almacén de datos: detección y corrección de filas corruptas campo a campo, con abstención explícita para las celdas que no superan el umbral de confianza.
- Triaje previo a validadores deterministas: el modelo actúa como primera pasada que resuelve la mayoría de campos y marca el resto, y un motor de reparación determinista cierra el circuito; encaja en arquitecturas donde el coste del falso positivo supera al del trabajo manual.
- Despliegue on-premise en entornos regulados: al ser un modelo de 8B con adaptador, puede ejecutarse en infraestructura propia (el autor cita Halo en producción) sin enviar datos empresariales a APIs externas, con el presupuesto de error silencioso como parámetro de aceptación.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación zero-shot, mismas 540 celdas de texto, presupuesto de error silencioso del 1%):

| Modelo | cov@1% | Error silencioso |
|---|---|---|
| Archivist (8B, entrenado) | 0,998452 | 0,004633 |
| Ministral-3-8B (base) | 0,011610 | 0,099831 |
| GLM 5.3 | 0,290248 | 0,007958 |
| Mistral Medium 3.5 | 0,080495 | 0,072374 |
| Mistral Large 4 | 0,001548 | 0,039263 |
| Qwen 3.5 122B | 0,000774 | 0,000000 |

Evaluación oficial de cinco fuentes: 0,669470 frente a 0,000164 del modelo base. Conjunto held-out disjunto: 0,694818 (cota inferior conservadora 0,683598), sin fuga entre evaluación y entrenamiento.

## Requisitos de hardware

- Entrenamiento del adaptador: 1 GPU H200 (según la model card).
- Inferencia: al ser un adaptador LoRA sobre un base de 8B, la VRAM depende del base y de la cuantización elegida; no se publican cifras concretas de VRAM para este artefacto.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del base, un 8B en BF16 requiere del orden de 16 GB de pesos, por lo que cabe en GPUs de consumo con 24 GB (por ejemplo RTX 4090) en BF16, y en GPUs menores con cuantización del base (estimación por tamaño, no publicada por el autor).
- Despliegue: el autor cita Halo en producción; el adaptador es compatible con el ecosistema de pesos safetensors del base. Opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | cov@1% (misma eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archivist | 8B + LoRA | no disponible | 0,998452 | no disponible | Hugging Face (massaindustries) |
| Ministral-3-8B base | 8B | no disponible | 0,011610 | no disponible | Hugging Face (mistralai) |
| GLM 5.3 | no disponible | no disponible | 0,290248 | no disponible | no disponible |
| Qwen 3.5 122B | 122B | no disponible | 0,000774 | no disponible | no disponible |

La comparación es válida únicamente para la tarea y el protocolo de evaluación de la competición; no implica superioridad en capacidades generales de lenguaje.

## Limitaciones y advertencias

- La política enseñada procede de un motor de corrupción determinista, no de muestras de un ERP real; un despliegue debe validarla contra sus propios validadores antes de confiar en ella.
- Es un artefacto de investigación para una competición, no un producto listo para producción.
- La licencia no está indicada en la información disponible; no puede asumirse uso comercial sin verificar los términos del modelo base y del adaptador.
- Riesgo de alucinación mitigado por la abstención, pero no eliminado: la calibración se midió en un conjunto concreto y puede degradarse con distribuciones de datos distintas.
- Idiomas soportados y longitud de contexto no documentados; el rendimiento en castellano u otros idiomas no está avalado por la evaluación publicada.
- Los benchmarks comparan modelos en modo zero-shot frente a un modelo entrenado específicamente para la tarea; no son extrapolables a otras tareas.
- El repositorio ocupa 0,2 GB, coherente con un adaptador LoRA; requiere descargar el modelo base por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/massaindustries/archivist-ministral3-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/massaindustries/custode-mixed-sft
- Dataset de evaluación: https://huggingface.co/datasets/massaindustries/custode-mixed-eval
- Adaptador evaluado en la model card: https://huggingface.co/massaindustries/custode-mixed-ministral3-8b-lora-cal3
