# adityak2375/kirana-order-parser-2b

## Resumen

Kirana Order Parser es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario adityak2375. Su proposito es convertir mensajes de pedido de una tienda de barrio india (kirana) escritos en hindi-ingles mezclado (Hinglish, Devanagari y script mixto) en un objeto JSON estructurado con articulos, cantidades, unidades, forma de pago y horario de entrega. El modelo resuelve un problema de extraccion de informacion en un dominio muy concreto: el lenguaje natural informal de un tendero, con palabras numericas en hindi y nombres de producto en Devanagari, debe transformarse en datos verificables por codigo.

El adaptador se entrena con 1.200 filas supervisadas procedentes del dataset adityak2375/kirana-orders-code-mixed, generado a partir de un catalogo de 60 SKU. La eleccion de un modelo de 2B responde a la necesidad de ejecutarse cuantizado a 4 bits dentro de una aplicacion de facturacion en el movil de un tendero, no detras de una API. El repositorio ocupa 0,1 GB, tiene licencia MIT y esta etiquetado para los idiomas hindi e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | 2B (modelo base); el adaptador LoRA es una fraccion de estos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el autor indica que el despliegue previsto es 4-bit |
| Idiomas soportados | hi, en (Hinglish, Devanagari y script mixto) |
| Licencia | MIT (adaptador); base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento es un ajuste supervisado (SFT) con LoRA de rango 16, alpha 32, dropout 0, aplicado a todas las proyecciones lineales (q, k, v, o, up, gate, down). Se realizo 1 epoca, 21 pasos, batch size 1, tasa de aprendizaje 5e-5 con schedule coseno y warmup del 3 %, sobre la plataforma AutoScientist de Adaption.

Los datos de entrenamiento provienen de 1.200 filas de entrenamiento y 200 filas de validacion generadas de forma sintetica a partir de un catalogo de 60 SKU: primero se eligen articulo, cantidad, unidad, pago y entrega, y despues se renderiza el mensaje, de modo que cada etiqueta es exacta y comprobable por codigo. Las filas pasaron por un proceso de regeneracion con un Blueprint que fija el esquema JSON y deduplicacion; el auditor reporto 98,6 % de validez de esquema pero solo 38,6 % de coincidencia exacta en todos los campos, por lo que los objetivos supervisados finales fueron las etiquetas originales verificadas, no el texto regenerado. La evaluacion del dataset en la plataforma paso de 7,0 a 7,4 (grado B a B, +5,7 %).

## Capacidades

- Extraccion de informacion estructurada: convierte texto libre en JSON con un esquema fijo (items, qty, unit, payment, delivery).
- Comprension de codigo mezclado hindi-ingles: romanizacion Hinglish, Devanagari y script mixto en el mismo mensaje.
- Interpretacion de palabras numericas en hindi (aadha, dedh, paav, dhai) y digitos en Devanagari.
- Normalizacion de nombres de producto a nombres canonicos en ingles del catalogo.
- Clasificacion de forma de pago (cash, credit, upi) y horario de entrega (now, tomorrow_morning, tomorrow_evening, today_evening), con valor null cuando el mensaje no lo indica.
- Salida restringida a JSON sin prosa, guiada por prompt de sistema.
- No se reportan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Facturacion automatica en aplicaciones de tienda de barrio: el modelo recibe el mensaje de pedido del cliente por WhatsApp o SMS y devuelve el JSON que la app usa para generar la factura, aprovechando su entrenamiento especifico en Hinglish y nombres de producto en Devanagari.
- Gestion de pedidos por voz transcrita: tras la transcripcion de una llamada o nota de voz, el modelo extrae articulos, cantidades y unidades para crear el pedido en el sistema de inventario.
- Clasificacion de credito y pago: la extraccion del campo payment (cash, credit, upi) permite enrutar el pedido a contabilidad o a la libreta de deudas del tendero sin intervencion manual.
- Planificacion de entregas: el campo delivery (now, tomorrow_morning, tomorrow_evening, today_evening) alimenta la cola de reparto y prioriza pedidos urgentes.
- Normalizacion de catalogo en la ingesta: el modelo mapea variantes coloquiales (por ejemplo, suji a sooji) a nombres canonicos del catalogo, lo que facilita la conciliacion con el inventario.
- Procesamiento por lotes de pedidos historicos: al ser un modelo de 2B cuantizable a 4 bits, puede ejecutarse en local para reprocesar miles de mensajes antiguos y reconstruir el historial de ventas.
- Integracion en el movil del tendero: el despliegue previsto es un modelo 2B cuantizado a 4 bits dentro de la propia app, sin depender de una API externa, lo que reduce coste y latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Win rate frente al modelo base | 0,851 |
| Iteraciones | 1 de un maximo de 2 |
| Loss de entrenamiento (primer a ultimo paso) | 2,063 -> 0,308 |
| Loss de evaluacion en validacion (primer a ultimo checkpoint) | 1,148 -> 0,320 |
| Validez de esquema en filas regeneradas | 98,6 % |
| Coincidencia exacta en filas regeneradas (todos los campos) | 38,6 % |
| Coincidencia exacta en items (regeneradas) | 44,0 % |
| Coincidencia exacta en payment (regeneradas) | 98,0 % |
| Coincidencia exacta en delivery (regeneradas) | 86,0 % |

No se reporta coincidencia exacta por campo sobre las 200 filas de validacion; el autor indica que requiere una pasada forward del modelo de 2B y que el script check.py del repositorio del dataset la calcula.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4-5 GB en cuantizacion 4-bit para el modelo base de 2B; en fp16 unos 4-5 GB solo de pesos mas overhead.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en 4-bit; en fp16 se recomienda RTX 4090 o superior; para lotes grandes, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador y se convierte a GGUF; vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kirana Order Parser 2B (este) | 2B (LoRA) | no disponible | MIT (base Apache-2.0) | Extraccion JSON de pedidos Hinglish |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | Modelo generalista sin ajuste de dominio |
| Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Base mas pequena, deprecada en la plataforma de entrenamiento |

No se dispone de datos de benchmarks comparativos frente a otros modelos de extraccion estructurada en el dominio kirana.

## Limitaciones y advertencias

- El catalogo de entrenamiento es de 60 SKU: un producto fuera de ese catalogo se mapea al nombre conocido mas cercano o se emite tal cual; el modelo no conoce el inventario real de la tienda.
- Las cantidades se copian tal como se indican, sin normalizacion (por ejemplo, 500 g no se convierte a 0,5 kg).
- La coincidencia exacta por campo en las 200 filas de validacion no esta reportada; solo se conoce el win rate de 0,851 frente al modelo base.
- El campo adapter_config.json registra un identificador interno de la plataforma de entrenamiento (togethercomputer/Qwen3.5-2B) que no es un repositorio publico; debe cargarse el base desde Qwen/Qwen3.5-2B.
- Al ser un adaptador LoRA, requiere cargar primero el modelo base; no es un modelo autonomo.
- Riesgo de alucinacion en nombres de producto y en campos payment o delivery cuando el mensaje es ambiguo; el esquema admite null para esos casos.
- El entrenamiento se detuvo en 1 iteracion de un maximo de 2 al alcanzar el objetivo de 0,85 de win rate; no hay evidencia de mejora adicional.
- Uso comercial permitido por la licencia MIT del adaptador y Apache-2.0 del base, pero el dominio de aplicacion es estrecho y no debe usarse fuera de la extraccion de pedidos de tienda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityak2375/kirana-order-parser-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/adityak2375/kirana-orders-code-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
