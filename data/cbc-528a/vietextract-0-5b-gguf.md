# cbc-528a/vietextract-0.5b-gguf

## Resumen

ViExtract-EC 0.5B es un modelo de extraccion de informacion estructurada especializado en conversaciones en vietnamita, publicado por el usuario cbc-528a. Se trata de un ajuste fino de Qwen2.5-0.5B-Instruct (494 millones de parametros) orientado a una tarea muy concreta: rellenar un esquema JSON a partir de un chat de atencion al cliente, devolviendo valores literales del texto original o `null` cuando el dato no aparece. La version aqui descrita es la build GGUF (v2.3b) pensada para ejecucion en CPU y maquinas con poca VRAM mediante llama.cpp.

El modelo resuelve el problema de la extraccion schema-guided: el usuario declara la forma del JSON (escalares, objetos o arrays de objetos) y el modelo rellena los valores sin normalizar, sin coercion de tipos y sin resolver fechas. Es relevante porque demuestra que un modelo de 0.5B puede alcanzar una validez de JSON del 99,9% en datos sinteticos del dominio, con una tasa de fabricacion del 0,1%, lo que lo hace viable para pipelines de extraccion de bajo coste en produccion.

La build incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) entre 380 y 507 MiB, lo que permite desplegarlo en portatiles y servidores pequenos. No se publica GGUF en fp16; para precision de referencia hay que acudir al repositorio de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado a <=1536 tokens; en los ejemplos se usa `-c 2560` |
| Tipos de cuantizacion | Q4_K_M (380 MiB), Q5_K_M (401 MiB), Q8_0 (507 MiB) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en transformers en el repo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494 millones de parametros. El ajuste fino se ha realizado sobre datos sinteticos de conversaciones transaccionales en vietnamita, cubriendo nueve dominios segun la model card. El entrenamiento se hizo con una plantilla literal de `### Instruction:` / `### Response:`, no con la plantilla de chat de Qwen; la model card advierte explicitamente que aplicar los tokens `<|im_start|>` degrada gravemente la salida.

La innovacion principal no esta en la arquitectura sino en el contrato de salida: el esquema JSON declara la forma (`null` para escalar, `{...}` para objeto, `[{...}]` para array de items) y el modelo devuelve subcadenas literales del chat, con `null` para valores ausentes y `[]` para arrays ausentes. No hay normalizacion, coercion de tipos ni resolucion de fechas. La model card menciona una red de seguridad opcional: anular cualquier valor devuelto que no sea subcadena del chat. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de informacion estructurada: rellena esquemas JSON a partir de conversaciones, respetando la forma declarada (escalares, objetos, arrays).
- Extraccion schema-agnostica: las mismas claves pueden aparecer con nombres distintos (`thoi_gian`, `thoi_gian_giao`, `customerName`, `buyer_info`) y el modelo las maneja.
- Generacion de texto basica heredada de Qwen2.5-0.5B-Instruct, aunque el ajuste esta orientado a la tarea de extraccion.
- Modo conversacional declarado en los tags, pero sin plantilla de chat: la interaccion es mediante el bloque `### Instruction:` / `### Response:`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo vietnamita.
- Capacidades especiales: no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Extraccion de pedidos en e-commerce: dado un chat entre cliente y tienda, rellenar un JSON con `customer.name`, `items[].name`, `items[].qty` y `items[].price`. El modelo devuelve valores literales del chat, lo que facilita la trazabilidad y la validacion posterior.
- Procesamiento de reservas de servicios: extraer fecha, servicio y datos del cliente de conversaciones de reserva. La model card advierte que las reservas de servicios concentran parte de la infraextraccion, por lo que conviene revisar el conteo de items.
- Gestion de devoluciones y reembolsos: estructurar la solicitud (motivo, importe, pedido) en un JSON para el sistema de back-office. Es uno de los dominios donde la infraextraccion es mas frecuente segun la model card.
- Despliegue en CPU de bajo coste: con Q4_K_M y llama.cpp, un portatil o servidor pequeno procesa una extraccion tipica en 2-5 s (200+ tok/s de prompt y 40-50 tok/s de generacion en un i7-6700 sin GPU).
- Preprocesado para pipelines de analitica: convertir conversaciones crudas en registros estructurados antes de cargarlos en un almacen de datos, usando la validez de JSON del 99,9% como garantia de parseabilidad.
- Enrutamiento y triaje: extraer campos clave (producto, intencion, datos de contacto) para clasificar y derivar conversaciones a otros sistemas, aprovechando la baja tasa de fabricacion (0,1%).
- Prototipado rapido en local: validar un esquema JSON nuevo con `llama-cli` o `llama-server` antes de invertir en un modelo mayor (la model card sugiere el 1.5B cuando las notas son criticas).

## Benchmarks y rendimiento

Evaluacion sobre validacion sintetica in-domain con 1.054 conversaciones retenidas (modelo de referencia fp16; el GGUF es una recodificacion):

| Metrica | Valor |
|---|---|
| Validez de JSON | 99,9% |
| Validez de forma | 99,8% |
| Leaf F1 estricto / tolerante | 0,840 / 0,897 |
| Item F1 (arrays) | 0,829 |
| Conteo exacto de items | 69,1% |
| Notes F1 | 0,681 |
| Fabricacion (no presente en el chat) | 0,1% |

Sonda adversarial sintetica (150 filas, no datos reales, 20% de cambio de dominio):

| Metrica | Valor |
|---|---|
| Leaf tolerante | 0,731 |
| Item F1 | 0,667 |
| Conteo exacto | 60,0% |
| Notes F1 | 0,325 |
| Fabricacion | 0,0% |
| Registro completo correcto | 18/150 |

Rendimiento en i7-6700 con Q4_K_M sin GPU: aproximadamente 200+ tok/s de prompt y 40-50 tok/s de generacion, con una extraccion tipica en 2-5 s.

## Requisitos de hardware

- VRAM estimada: practicamente nula en CPU; en GPU, los pesos Q4_K_M (380 MiB) caben en cualquier GPU consumer con 2 GB o mas, aunque el modelo esta pensado para CPU.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU y maquinas de poca VRAM. Cualquier GPU consumer moderna puede alojar el modelo completo con `n_gpu_layers=-1`.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre segun cuantizacion.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), `llama-cpp-python`; los tags indican compatibilidad con endpoints.
- Latencia y throughput: en i7-6700 con Q4_K_M, 200+ tok/s de prompt y 40-50 tok/s de generacion; extraccion tipica en 2-5 s.
- Contexto de ejecucion: los ejemplos usan `-c 2560` y `n_ctx=2560`, aunque el entrenamiento fue a <=1536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViExtract-EC 0.5B (este) | 494 M | entrenado <=1536; ejemplos a 2560 | Extraccion JSON schema-guided en vietnamita | Apache-2.0 | GGUF en HF |
| Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en la informacion | Chat general multilingue | Apache-2.0 | HF |
| ViExtract-EC 1.5B (mencionado en la model card) | no disponible | no disponible | Misma tarea, recomendado cuando las notas son criticas | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no se puede comparar rendimiento numerico.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos y in-domain (nueve dominios de transacciones en vietnamita); sin garantia para dominios medico, legal, financiero ni fuera de dominio. La evaluacion en conversaciones reales esta pendiente segun la model card.
- Las notas son el punto debil del 0.5B: spans largos con multiples instrucciones suelen salir parciales (Notes F1 0,325 en la sonda adversarial). Se recomienda el 1.5B cuando las notas son criticas.
- Los arrays son dificiles: conteo exacto de items del 69,1% en validacion sintetica y 60,0% en la sonda. La infraextraccion se concentra en reservas de servicios, reembolsos, decisiones comprador-comprador y compromisos aplazados.
- Los dominios `travel` y `realestate_buy` no estan en el entrenamiento pero si en la sonda adversarial.
- Entrenado a <=1536 tokens: las conversaciones largas deben ventanearse en los limites de turno y fusionarse (union para items, mencion mas reciente para campos mutables).
- No usar plantilla de chat: aplicar los tokens `<|im_start|>` degrada gravemente la salida; hay que usar el bloque literal `### Instruction:` / `### Response:`.
- Solo vietnamita; sin capacidades multilingues.
- Riesgo de alucinacion bajo pero no nulo (0,1% de fabricacion en validacion sintetica); se recomienda la red de seguridad de anular valores que no sean subcadena del chat.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial; el modelo base tambien es Apache-2.0.
- No se publica GGUF en fp16; para precision de referencia hay que usar el repositorio de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbc-528a/vietextract-0.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio transformers de referencia (enlace de la model card, sin resolver): https://huggingface.co/YOUR_ORG/vietextract-0.5b
