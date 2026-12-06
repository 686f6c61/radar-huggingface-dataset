# cbc-528a/vietextract-0.5b

## Resumen

ViExtract-EC 0.5B v2.3b es un modelo pequeño (494 millones de parámetros) especializado en extracción de información estructurada a partir de conversaciones en vietnamita. Lo desarrolla el usuario cbc-528a y se construye como un adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct. Su función es muy concreta: recibe un esqueleto JSON (un *frame* con claves y valores `null`) y un registro de chat, y devuelve ese mismo JSON rellenado con valores literales extraídos del texto. No explica, no razona en lenguaje natural y no genera prosa: su salida es un único objeto JSON.

La propuesta diferencial es la extracción agnóstica al esquema. El mismo dato debe localizarse tanto si la clave se llama `customer_name` como `ten_khach_hang`, `tên_khách_hàng` o un alias de dominio como `thoi_gian_giao`. Esto lo convierte en middleware para agentes mayores: un orquestador define el esquema y este modelo se limita a rellenarlo. El contrato exige valores verbatim (subcadenas exactas del chat), `null` cuando falta información y `[]` para arrays vacíos, sin normalización ni coerción de tipos.

Es relevante ahora porque demuestra que un modelo de 0,5B, desplegable en una GPU de consumo, puede asumir una tarea de extracción estructurada con alta validez de JSON (99,9% en validación sintética) y una tasa de fabricación muy baja (0,1%). Está pensado como componente determinista dentro de pipelines, no como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | no disponible explícitamente; el repo usa safetensors y la guía de uso emplea float16 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only, y añade un adaptador LoRA entrenado para la tarea de rellenado de esquemas JSON. No emplea plantilla de chat: el formato de prompt es un bloque literal `### Instruction:` / `### Response:` en vietnamita, con el esquema serializado con `json.dumps(..., ensure_ascii=False, indent=2)` y el chat una línea por turno (`Khách: ...` / `Shop: ...`). La decodificación debe ser greedy.

Los datos de entrenamiento de la mezcla v2.3b suman 12.033 conversaciones en una época. De las 10.228 procedentes del corpus v2.1, 3.581 incorporan aumento determinista de claves de esquema (mismos valores con claves renombradas como `thoi_gian_giao`, `danh_sach_mon` o `gia_thue`) para evitar dependencia de nombres de campo concretos. Se añaden 1.805 conversaciones de refuerzo dirigidas (15%) que cubren casos como `total_absent` y `total_conflict`. El autor no detalla en la información disponible si hubo RLHF o DPO; el enfoque es de ajuste supervisado sobre la tarea de extracción.

Una innovación operativa destacable es el guard de verificación en servidor (`VIEXT_VERBATIM_GUARD=1`): cualquier valor devuelto que no sea subcadena del chat se sustituye por `null`, lo que hace la salida verificable por construcción.

## Capacidades

- Extracción de información guiada por esquema: rellena un frame JSON proporcionado por el llamante con valores del chat.
- Extracción agnóstica a nombres de clave: localiza el mismo hecho bajo alias en inglés, vietnamita con y sin diacríticos y alias de dominio.
- Soporte de JSON anidado: objetos anidados con hojas rellenadas de forma independiente y arrays de objetos con un elemento prototipo.
- Valores verbatim: copia subcadenas exactas del chat sin normalizar (`"50k"`, `"250k"`, erratas incluidas).
- Manejo de ausencias: devuelve `null` para escalares no encontrados y `[]` para arrays vacíos, nunca cadena vacía.
- Resolución de correcciones: ante un valor corregido a mitad de conversación, devuelve el último valor acordado.
- Preservación del orden en arrays: un elemento por ítem distinto, sin duplicados.
- Salida de un único objeto JSON, sin explicación ni razonamiento en lenguaje natural.
- No soporta tool calling, function calling genérico, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Extracción de pedidos en comercio electrónico: a partir de un chat comprador-vendedor, rellenar un frame con cliente, líneas de pedido (nombre, cantidad, precio) y notas de entrega; el modelo está entrenado en el dominio ecommerce (F1 estricto de hoja 0,868).
- Automatización de reservas en restauración (fnb): extraer platos, cantidades y hora de entrega de conversaciones, con F1 estricto de 0,875 en ese dominio.
- Gestión de solicitudes de reparación: poblar un esquema con equipo, avería y dirección de recogida, aprovechando el rendimiento en el dominio repair (0,852).
- Reservas de alquiler: rellenar campos como `gia_thue` y fechas desde chats, con F1 estricto de 0,832 en rental.
- Captación en reclutamiento: extraer candidato, puesto y disponibilidad de conversaciones, con F1 estricto de 0,797 en recruitment.
- Middleware en agentes mayores: el orquestador define el esquema y ViExtract actúa como paso determinista de estructuración antes de llamar a herramientas o bases de datos, con verificación verbatim en servidor para descartar valores inventados.
- Limpieza de registros de atención al cliente: convertir transcripciones en filas estructuradas para CRM, con el guard `VIEXT_VERBATIM_GUARD=1` para garantizar que ningún valor salga del texto original.

## Benchmarks y rendimiento

Validación sintética en dominio (1.054 conversaciones reservadas), decodificación greedy y sin JSON guiado:

| Métrica | Valor |
|---|---|
| Validez de JSON | 99,9% |
| Validez de forma (estructura preservada) | 99,8% |
| Leaf F1 — estricto | 0,840 |
| Leaf F1 — tolerante a límites | 0,897 |
| Precisión / recall (tolerante) | 0,880 / 0,914 |
| Item F1 (arrays, insensible al orden) | 0,829 |
| Conteo exacto de ítems | 69,1% |
| Notes F1 | 0,681 |
| Fabricación (valor no presente en el chat) | 0,1% |

Por dificultad (Leaf F1 tolerante): D1 0,939 · D2 0,859 · D3 0,900 · D4 0,940. Por dominio (Leaf F1 estricto): ecommerce 0,868 · fnb 0,875 · events 0,858 · repair 0,852 · beauty 0,871 · rental 0,832 · cleaning 0,819 · motorbike 0,786 · recruitment 0,797.

Sonda adversarial sintética (150 filas, etiquetada por Claude, con 20% de dominios no vistos: travel y realestate_buy):

| Métrica | Valor |
|---|---|
| Validez de JSON | 100% |
| Validez de forma | 94,7% |
| Leaf F1 — estricto | 0,582 |
| Leaf F1 — tolerante a límites | 0,731 |
| Item F1 | 0,667 |
| Conteo exacto de ítems | 60,0% |
| Notes F1 | 0,325 |
| Fabricación | 0,0% |
| Registro completo correcto | 18/150 |

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, alrededor de 1 GB para los pesos (494M parámetros), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en GPU de 4-8 GB.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB (RTX 3060, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (referencia del autor, con `attn_implementation="sdpa"` y `device_map`), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViExtract-EC 0.5B v2.3b | 494M | no disponible | Extracción JSON guiada por esquema en vietnamita | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Instrucción general multilingüe | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Instrucción general multilingüe | apache-2.0 | Hugging Face |

La comparación relevante es frente al modelo base: ViExtract restringe el comportamiento a una única tarea (rellenado de frames) y añade garantías de verbatim y baja fabricación, a cambio de perder generalidad conversacional. No se dispone de benchmarks comparativos directos entre ViExtract y los modelos base en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo vietnamita; no está entrenado para otros idiomas.
- Notas largas multi-span: el modelo de 0,5B no las copia de forma fiable (Notes F1 de 0,325 en la sonda adversarial).
- Convenciones de array poco comunes: reservas de servicios, reembolsos y decisiones comprador-comprador degradan el rendimiento (Item F1 0,667 en la sonda).
- Cambio de dominio: en campos de dominios no vistos (travel, realestate_buy) el F1 estricto cae a 0,582 y solo 18 de 150 registros completos son correctos.
- Conteo exacto de ítems: 69,1% en validación y 60,0% en la sonda, por lo que los arrays pueden contener un número incorrecto de elementos.
- Riesgo de alucinación bajo pero no nulo: 0,1% de fabricación en validación; se recomienda activar `VIEXT_VERBATIM_GUARD=1` en producción.
- Formato rígido: exige el bloque literal `### Instruction:` / `### Response:` sin plantilla de chat y decodificación greedy; desviarse puede degradar la validez de la salida.
- Sin coerción de tipos ni resolución de fechas: valores como `"năm chục"` se devuelven tal cual; la normalización es responsabilidad del llamante.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen2.5-0.5B-Instruct (también apache-2.0 según la información disponible).
- Los benchmarks proceden de datos sintéticos y de una sonda etiquetada por modelo, no de tráfico real de usuarios; deben interpretarse como indicativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbc-528a/vietextract-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
