# bosss1212/orderbolo-english-4b-lora

## Resumen

OrderBolo English 4B LoRA es un adaptador LoRA publicado por el usuario bosss1212 sobre el modelo base Qwen/Qwen3-4B-Base (Apache-2.0). Su proposito es convertir un catalogo de tienda y una conversacion de cliente en ingles en un borrador de pedido estructurado en JSON, con los campos `lines`, `removed_lines`, `clarification_questions`, `delivery_request` y `notes`. Los precios y totales se dejan deliberadamente al codigo de la aplicacion, de modo que el modelo solo se ocupa de la extraccion y estructura de la intencion de compra.

El adaptador se entrenó con 1.200 ejemplos validados en ingles durante una epoca (21 pasos de optimizacion) y se evaluo sobre un conjunto privado de 120 casos. El autor lo presenta explicitamente como un prototipo de hackathon y no como un parser listo para produccion: consigue un 100 % de JSON valido y conforme al esquema, pero solo un 28,33 % de coincidencia exacta de pedido completo y un 45 % de coincidencia exacta de lineas activas. Es relevante ahora porque ilustra un caso de uso muy concreto (parsing de pedidos en retail) con metricas honestas y reproducibles, y porque muestra como un LoRA pequeno sobre un modelo de 4B puede especializarse en salida estructurada sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (modelo base Qwen3-4B; el adaptador LoRA tiene r=16, lora_alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | El adaptador se exporta en F16; la evaluacion se hizo con el modelo base en 4-bit NF4 en CUDA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 16, `lora_alpha=32` y `lora_dropout=0.0`, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen/Qwen3-4B-Base (revision fijada `906bfd4b4dc7f14ee4320094d8b41684abff8539`). Se exporto de F32 a F16. El modelo base es un transformer decoder-only de la familia Qwen3 con 4.000 millones de parametros, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

El entrenamiento uso el conjunto `orderbolo_english_train_v2.jsonl`, con 1.200 ejemplos validados de pedidos de tienda en ingles (dataset de Adaption `a83dc06a-f481-4b4e-8beb-8be92071e7ce`), sin aumento sintetico, durante 1 epoca y 21 pasos de optimizacion (run de Adaption `89fdf508-54d6-4b17-9265-37d1932e618b`, `best_win_rate=0.6552`). No se menciona RLHF ni DPO. La evaluacion se realizo con `chat_template.jinja` y `enable_thinking=False`, y el autor advierte de que los prompts sin plantilla produjeron un 0 % de JSON valido tanto en el base como en el adaptador.

## Capacidades

- Generacion de texto y salida estructurada en JSON de una sola linea, conforme a un esquema con `lines`, `removed_lines`, `clarification_questions`, `delivery_request` y `notes`.
- Parsing de pedidos a partir de un catalogo de tienda y una conversacion de cliente en ingles.
- Deteccion de lineas eliminadas o editadas por el cliente (coincidencia exacta del 99,17 % en el holdout).
- Generacion de preguntas de aclaracion ante items ambiguos (coincidencia exacta del 81,67 %).
- Extraccion de peticiones de entrega (coincidencia exacta del 80,83 %).
- Soporte conversacional de un solo turno efectivo con plantilla de chat; no se documenta tool calling ni function calling.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento extendido; de hecho, se recomienda `enable_thinking=False`.

## Casos de uso

- Borrador de pedidos para comercio electronico conversacional: el modelo recibe el catalogo y el chat del cliente y devuelve un JSON con las lineas propuestas, que un humano revisa antes de confirmar. Es adecuado porque garantiza JSON valido y conforme al esquema en el 100 % de los casos evaluados.
- Asistente interno para dependientes de tienda: integrado en un panel de gestion, sugiere que productos y cantidades ha pedido el cliente a partir de la conversacion, dejando la confirmacion final al dependiente.
- Deteccion de ediciones y cancelaciones en el carrito: el campo `removed_lines` permite identificar que items el cliente ha retirado o modificado, con un 99,17 % de coincidencia exacta en el holdout.
- Generacion de preguntas de aclaracion: cuando el cliente menciona un producto ambiguo, el modelo propone preguntas concretas para resolver la ambiguedad antes de cerrar el pedido.
- Extraccion de datos de entrega: el campo `delivery_request` captura franjas horarias o instrucciones de envio mencionadas en el chat, utiles para precargar el formulario de envio.
- Prototipado rapido de pipelines de parsing de pedidos: al ser un LoRA pequeno sobre un modelo de 4B, se puede desplegar en una GPU de consumo para validar la viabilidad de un flujo de extraccion estructurada antes de invertir en un modelo mayor.
- Investigacion sobre salida estructurada: sirve como referencia reproducible de como un adaptador LoRA de bajo rango mejora drasticamente la conformidad de esquema (de 0 % a 100 % en JSON valido) frente al modelo base.

## Benchmarks y rendimiento

Evaluacion sobre 120 casos privados de holdout, en 4-bit NF4 CUDA, con `chat_template.jinja` y `enable_thinking=False`:

| Metrica (120 casos) | Base (JSON estricto) | Base (con extraccion de fences) | LoRA adaptado |
| --- | ---: | ---: | ---: |
| JSON valido | 0,0 % | 28,33 % | 100,0 % (120/120) |
| Esquema valido | 0,0 % | 27,50 % | 100,0 % (120/120) |
| Pedido completo exacto | 0,0 % | 0,0 % | 28,33 % (34/120) |
| Lineas activas exactas | 0,0 % | 0,0 % | 45,00 % (54/120) |
| Lineas eliminadas exactas | 0,0 % | 25,83 % | 99,17 % (119/120) |
| Aclaraciones exactas | 0,0 % | 24,17 % | 81,67 % (98/120) |
| Peticion de entrega exacta | 0,0 % | 19,17 % | 80,83 % (97/120) |

Modos de fallo observados por el autor: subconteo en pedidos multi-item (51 de 66 fallos de lineas activas), aclaraciones omitidas o parafraseadas (22/120 fallos) y fugas de la lista de items en `delivery_request` o diferencias de redaccion (23/120 fallos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 4.000 millones de parametros, por lo que en F16 ronda los 8-9 GB y en 4-bit NF4 aproximadamente 3-4 GB, mas el pequeno adaptador LoRA (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para F16 (RTX 3070/4060 Ti o superior); con cuantizacion 4-bit cabe en GPUs de 6 GB. El autor evaluo en CUDA con 4-bit NF4.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores segun cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), y previsiblemente llama.cpp, Ollama o vLLM tras fusionar el adaptador con el modelo base y convertir a GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| OrderBolo English 4B LoRA | 4B (base) + LoRA r=16 | No disponible | Parsing de pedidos en JSON | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Base | 4B | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Modelos de salida estructurada genericos (p. ej. familias Qwen3 con prompt de esquema) | 4B o superior | No disponible | Extraccion JSON generica | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar directamente; la unica comparacion publicada es la del propio autor frente al modelo base sin adaptar.

## Limitaciones y advertencias

- Es un prototipo de hackathon: el 28,33 % de coincidencia exacta de pedido completo y el 45 % de lineas activas exactas lo hacen inadecuado para uso autonomo.
- Subconteo frecuente en pedidos multi-item: mas de la mitad de los pedidos de prueba con varios items pierden algun producto o una edicion de cantidad.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion en aclaraciones: en ocasiones adivina ante items ambiguos en lugar de preguntar.
- Fugas de contexto: puede incluir la lista de items dentro de `delivery_request`.
- Requiere usar la plantilla `chat_template.jinja` con `enable_thinking=False` y detener la generacion en el primer salto de linea; sin plantilla, el modelo base y el adaptador producen un 0 % de JSON valido.
- Uso previsto estrictamente como asistente de borrador con revision humana: no debe usarse para realizar pedidos automaticamente, cobrar pagos ni actualizar inventario.
- La licencia Apache-2.0 del adaptador y del modelo base permite uso comercial, pero el estado de prototipo y las metricas de exactitud desaconsejan produccion sin validacion adicional.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bosss1212/orderbolo-english-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento (Adaption): `a83dc06a-f481-4b4e-8beb-8be92071e7ce`
- Run de entrenamiento (Adaption): `89fdf508-54d6-4b17-9265-37d1932e618b`
