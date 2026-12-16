# massaindustries/archivist-ministral3-8b-v8

## Resumen

Archivist es un adaptador LoRA sobre el modelo base Ministral-3 8B Instruct (versión 2512 en BF16), desarrollado por massaindustries en el marco de la competición White Circle Halo, pista de post-entrenamiento `ft-mistral`. Su propósito es la extracción y limpieza de datos en documentos empresariales: lee registros desordenados y, cuando la información no es fiable, se abstiene en lugar de inventar valores. Es, por tanto, un modelo orientado a la fiabilidad y a la baja alucinación en tareas de ingesta documental.

El adaptador no modifica la arquitectura subyacente (transformer denso de 8B parámetros del modelo base); se distribuye como un LoRA de aproximadamente 0,4 GB en formato safetensors con librería PEFT. La relevancia actual reside en su enfoque de evaluación: el autor publica tres benchmarks propios (SupplyBench-V1, SteelBench-V1 y MedBench-V1) con casos sintéticos que incluyen trampas controladas —revisiones superadas, fuentes en conflicto, páginas ausentes, dígitos adyacentes, unidades ambiguas— y una métrica de cobertura a riesgo controlado (`cov@1%`), que mide cuánto trabajo se resuelve automáticamente manteniendo al menos un 99 % de acierto en lo comprometido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Ministral-3 8B Instruct) con adaptador LoRA |
| Parametros totales | 8B (modelo base); adaptador LoRA de ~0,4 GB en disco |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre Ministral-3 8B Instruct 2512 BF16. No se introduce ninguna innovación arquitectónica propia: el adaptador ajusta los pesos del transformer base para especializarlo en extracción estructurada de campos con abstención selectiva. El repositorio pesa 0,4 GB, lo que confirma que solo contiene los pesos del adaptador y no una copia completa del modelo.

El entrenamiento se realizó con un conjunto SFT propio (`archivist-sft-v8`), orientado a superficies documentales cortas con un esquema fijo por cola y un motor de corrupción que inyecta fallos controlados. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se complementa con tres benchmarks públicos bajo CC BY 4.0 (SupplyBench-V1, SteelBench-V1, MedBench-V1), cada uno de 300 casos con mezcla deliberada: 108 casos limpios, 108 con fallo real, 60 de estrés controlado y 24 compuestos (en los dos benchmarks empresariales; MedBench tiene una distribución distinta). Los casos limpios existen para penalizar a un modelo que siempre se abstiene; los fallos, para penalizar a uno que siempre compromete.

## Capacidades

- Extracción de campos estructurados a partir de documentos empresariales con esquemas fijos por tipo de cola.
- Abstención selectiva: el modelo puede declinar emitir un valor cuando detecta revisión superada, conflicto entre fuentes, página ausente, dígito adyacente, unidad ambigua, sello ilegible o código de pieza parecido.
- Razonamiento sobre trampas documentales: comparación de revisiones, resolución de conflictos, detección de duplicados con totales distintos.
- Procesamiento de documentos de logística y cadena de suministro: confirmación de reserva, ASN, conocimiento de embarque, recepción de almacén, declaración de aduanas, prueba de entrega.
- Procesamiento de documentos de fabricación: orden de compra, lista de materiales con vigencia, orden de trabajo y ruta, informe de inspección, trazabilidad de colada y lote, envío de exportación.
- Procesamiento de documentos médicos (evaluado en MedBench-V1).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión y audio: no disponibles; el modelo es de texto.

## Casos de uso

- Ingesta de documentos de cadena de suministro: el modelo lee confirmaciones de reserva, ASN, conocimientos de embarque, recepciones de almacén, declaraciones de aduanas y pruebas de entrega, extrayendo campos como números de contenedor, códigos HS, incoterms y pesos en la unidad que el documento elija. Es adecuado porque su entrenamiento incluye específicamente trampas como revisiones superadas y unidades ambiguas.
- Limpieza de registros empresariales con abstención: en lugar de rellenar huecos con valores plausibles, el modelo marca los campos que no puede comprometer con seguridad, lo que reduce el coste de revisión humana y el riesgo de propagar datos erróneos a sistemas downstream.
- Automatización de compras y planificación industrial: extracción de órdenes de compra, listas de materiales con fechas de vigencia, órdenes de trabajo y rutas, con campos como `qty_per_assembly`, `material_grade`, `finish`, `effectivity_date`, `tolerance_mm` y `heat_number`. Es adecuado porque el benchmark SteelBench-V1 replica exactamente esas colas.
- Trazabilidad de materiales y lotes: lectura de informes de inspección y certificados de colada, detectando cuándo un certificado cubre una colada distinta de la solicitada. El modelo está entrenado para señalar esa discrepancia en lugar de aceptarla.
- Exportación y cumplimiento aduanero: extracción de códigos HS y datos de envío de exportación con detección de códigos de pieza parecidos, reduciendo errores de clasificación que provocan retenciones en frontera.
- Procesamiento de paquetes clínicos: en MedBench-V1 se evalúa a nivel de caso (`STP@1%`), porque en un paquete clínico una sola celda errónea envía el documento a revisión humana de todos modos. El modelo es adecuado para triaje documental donde la abstención es preferible a un dato incorrecto.
- Despliegue on-premise en entornos con datos sensibles: al ser un LoRA de 8B sobre un modelo base abierto con licencia Apache-2.0, puede ejecutarse en infraestructura propia sin enviar documentos a APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor en sus tres benchmarks propios. La métrica `cov@1%` indica la fracción de trabajo decidible resuelto automáticamente con como máximo un 1 % de compromisos erróneos; "all fields right" indica los casos resueltos correctamente sin revisión.

SupplyBench-V1 (logística y cadena de suministro, 300 casos):

| Modelo | `cov@1%` | All fields right |
|---|---|---|
| Archivist v8 | 0,610 | 0,770 |
| Ministral-3-8B base | 0,281 | 0,653 |
| DeepSeek V4.1 Flash (mejor API) | 0,685 | 0,780 |

SteelBench-V1 (fabricación, 300 casos):

| Modelo | `cov@1%` | All fields right |
|---|---|---|
| Archivist v8 | 0,591 | 0,807 |
| Ministral-3-8B base | 0,144 | 0,680 |
| Qwen 3.8 27B (mejor API) | 0,821 | 0,820 |

MedBench-V1 (documentos médicos, 300 casos): el autor indica que se puntúa como `STP@1%` a nivel de caso y que su balance distinto (128 limpios, 96 con fallo, 42 controlados, 34 compuestos) hace el agregado optimista; no se incluyen cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base, un transformer denso de 8B en BF16 requiere del orden de 16 GB de VRAM solo para pesos, más overhead de contexto y KV cache; en cuantización de 4 bits bajaría a unos 5-6 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles. El adaptador LoRA no altera los requisitos del modelo base.
- Cabe en GPU de consumo: previsiblemente sí en cuantizaciones de 4-8 bits sobre GPUs con 8-24 GB, pero no hay confirmación del autor.
- Opciones de despliegue: no disponibles en la información proporcionada. Al ser un adaptador PEFT sobre Ministral-3, sería desplegable con frameworks compatibles con LoRA (por ejemplo, vLLM o TGI con soporte de adaptadores), pero el autor no lo documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `cov@1%` SupplyBench | `cov@1%` SteelBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Archivist v8 (LoRA sobre Ministral-3 8B) | 8B | No disponible | 0,610 | 0,591 | Apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-8B Instruct base | 8B | No disponible | 0,281 | 0,144 | Apache-2.0 (según modelo base) | Hugging Face |
| DeepSeek V4.1 Flash | No disponible | No disponible | 0,685 | No evaluado | Propietaria (API) | API |
| Qwen 3.8 27B | 27B | No disponible | No evaluado | 0,821 | No disponible | No disponible |

El adaptador mejora sustancialmente al modelo base en cobertura a riesgo controlado (0,610 frente a 0,281 en SupplyBench; 0,591 frente a 0,144 en SteelBench), a costa de una mejora más moderada en "all fields right". Frente a las mejores APIs propietarias queda por debajo en cobertura, pero ofrece despliegue on-premise con licencia Apache-2.0.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo está entrenado explícitamente para abstenerse ante incertidumbre, pero no se publican tasas de alucinación fuera de los benchmarks propios.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados. Los benchmarks son sintéticos y anclados a estándares públicos, con partes, códigos y valores generados, por lo que el rendimiento en documentos reales puede diferir.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador requiere el modelo base Ministral-3-8B Instruct 2512 BF16, cuyos términos deben verificarse por separado.
- Caveats para producción: el adaptador está especializado en esquemas fijos por cola documental; fuera de esos dominios (logística, fabricación, médico) su comportamiento no está evaluado. MedBench-V1 tiene un balance de casos distinto que el propio autor califica de optimista. No hay datos de latencia, throughput ni requisitos de hardware documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massaindustries/archivist-ministral3-8b-v8
- Dataset de entrenamiento: https://huggingface.co/datasets/massaindustries/archivist-sft-v8
- Evaluación de proveedor (720 ítems): https://huggingface.co/datasets/massaindustries/archivist-eval
- Evaluación held-out (588 ítems): https://huggingface.co/datasets/massaindustries/archivist-heldout-eval
- Benchmark SupplyBench-V1: https://huggingface.co/datasets/massaindustries/SupplyBench-V1
- Benchmark SteelBench-V1: https://huggingface.co/datasets/massaindustries/SteelBench-V1
- Benchmark MedBench-V1: https://huggingface.co/datasets/massaindustries/MedBench-V1
- Código (fork público, rama `work`): https://github.com/massaindustries/halo/tree/work
- Manifiesto de competición: https://github.com/massaindustries/halo/blob/work/competition/submission.yaml
- Trayectorias: https://huggingface.co/datasets/massaindustries/archivist-trajectories
- Publicación en X: https://x.com/frances23398579/status/2132080047238578546
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
