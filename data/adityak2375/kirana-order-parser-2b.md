# adityak2375/kirana-order-parser-2b

## Resumen

Kirana Order Parser 2B es un adaptador LoRA entrenado sobre el modelo base togethercomputer/Qwen3.5-2B, desarrollado por el usuario adityak2375. Su funcion es convertir mensajes de pedido de una tienda de barrio india (kirana) en un objeto JSON estructurado con los articulos, cantidades, unidades, forma de pago y horario de entrega. Resuelve un problema concreto de extraccion de informacion semiestructurada en texto code-mixed hindi-ingles, con nombres de producto en devanagari y numerales hindi.

El modelo esta pensado para ejecutarse cuantizado a 4 bits dentro de una aplicacion de facturacion en el telefono de un tendero, no detras de una API. Por eso se eligio un tamano de 2B: el Qwen3.5-0.8B, mas pequeno, estaba deprecado en la plataforma de entrenamiento y ya no se podia ajustar alli. El adaptador tiene un tamano de repositorio de 0,1 GB y se distribuye bajo licencia MIT.

La relevancia actual del modelo es de nicho: demuestra un flujo completo de generacion de datos sinteticos verificables, regeneracion supervisada con auditoria por coincidencia exacta y despliegue en el borde. No obstante, los propios resultados publicados muestran que el adaptador liberado se entreno sobre etiquetas regeneradas que solo alcanzan un 38,6% de coincidencia exacta en todos los campos, lo que limita seriamente su uso en produccion sin una reevaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA |
| Parametros totales | 2B (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se menciona despliegue a 4 bits como forma prevista |
| Idiomas soportados | hindi (hi) e ingles (en), incluido texto code-mixed y devanagari |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en su formato original |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer decoder-only Qwen3.5-2B. La configuracion del adaptador es r=16, alpha=32, dropout 0, aplicado a todas las proyecciones lineales (q, k, v, o, up, gate, down). El entrenamiento fue de tipo supervisado (SFT), con 1 epoca, 21 pasos, tamano de lote 1, tasa de aprendizaje 5e-5, schedule coseno y warmup del 3%. Se realizo en la plataforma Adaption con la herramienta AutoScientist, mapeando columnas al prompt y completion verificados originales.

Los datos proceden del dataset adityak2375/kirana-orders-code-mixed: 1.200 filas de entrenamiento y 200 filas de validacion generadas a partir de un catalogo de 60 SKU. Cada fila se construye eligiendo primero articulo, cantidad, unidad, pago y entrega, y renderizando despues el mensaje, de modo que la etiqueta es exacta y comprobable por codigo. Los mensajes cubren hinglish romanizado, devanagari y escritura mixta, con numerales hindi (aadha, dedh, paav, dhai) y digitos devanagari. Las filas pasaron por una regeneracion supervisada con esquema fijado y deduplicacion; la auditoria posterior mostro 98,6% de validez de esquema pero solo 38,6% de coincidencia exacta global, por lo que los objetivos de entrenamiento usados fueron las etiquetas originales verificadas, no el texto regenerado.

## Capacidades

- Extraccion de entidades y generacion de JSON estructurado a partir de mensajes de pedido en hindi, ingles o mezcla de ambos.
- Normalizacion de nombres de producto a un nombre canonico en ingles dentro de un catalogo de 60 SKU.
- Interpretacion de numerales hindi y digitos devanagari en cantidades.
- Deteccion de forma de pago (cash, credit, upi) y horario de entrega (now, tomorrow_morning, tomorrow_evening, today_evening), devolviendo null cuando el mensaje no lo especifica.
- Salida restringida a un esquema JSON fijo, sin prosa adicional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Facturacion en aplicacion movil de tendero: el modelo convierte el mensaje de pedido recibido por WhatsApp en una linea de factura JSON que la app puede volcar directamente en el sistema de caja, gracias a su tamano de 2B y su despliegue previsto a 4 bits en el dispositivo.
- Digitalizacion de pedidos por voz o texto en comercio de barrio: integrado en un flujo donde el tendero dicta o reenvia el pedido, el modelo extrae articulos y cantidades sin necesidad de conexion a una API externa.
- Preprocesamiento para sistemas de inventario: la salida JSON con nombres canonicos de producto permite mapear el pedido contra el catalogo del comercio y descontar stock de forma automatica.
- Clasificacion de condiciones de pago y entrega: el campo payment y delivery permite enrutar pedidos a credito o a entrega inmediata en flujos logisticos sencillos.
- Prototipo de extraccion de informacion code-mixed: util como referencia para investigadores que quieran replicar el pipeline de generacion de datos verificables y ajuste LoRA en dominios de bajo recurso.
- Filtro previo en sistemas de atencion al cliente de tiendas: el modelo puede clasificar y estructurar el mensaje entrante antes de pasarlo a un sistema mayor, siempre que el pedido se mantenga dentro del catalogo y del limite de cuatro articulos.

## Benchmarks y rendimiento

Los unicos datos publicados son internos y no comparan con benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual los reporta el autor.

| Metrica | Valor |
|---|---|
| Filas regeneradas auditadas | 1.200 |
| Validez de esquema | 98,6% |
| Coincidencia exacta (todos los campos) | 38,6% |
| Coincidencia exacta en items | 44,0% |
| Coincidencia exacta en payment | 98,0% |
| Coincidencia exacta en delivery | 86,0% |
| Win rate frente al modelo base (evaluacion de plataforma) | 0,865 |
| Evaluacion de dataset adaptado (plataforma) | 7,0 -> 7,4 (grado B -> B, +5,7%) |

No se han publicado resultados de benchmarks estandar en la informacion disponible. La coincidencia exacta por campo sobre las 200 filas de validacion no se ha ejecutado en el momento de la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 2B en 4 bits requiere del orden de 1,5-2 GB de memoria, pero la cifra no la aporta la model card.
- GPU recomendadas: no disponible. El autor indica que el destino es un telefono de tendero, no un servidor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2B y la cuantizacion a 4 bits prevista, aunque no se detallan modelos concretos.
- Opciones de despliegue: la model card solo documenta el uso via transformers y peft (PeftModel sobre el modelo base). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirana Order Parser 2B | 2B (base) + LoRA | no disponible | Extraccion JSON en dominio kirana code-mixed | MIT | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B (base) | 2B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | Modelo generalista mas pequeno | no disponible | Deprecado en la plataforma de entrenamiento segun el autor |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a tamano, licencia y disponibilidad; no hay benchmarks cruzados.

## Limitaciones y advertencias

- El catalogo es de solo 60 SKU; un producto fuera del catalogo se mapea al nombre conocido mas cercano o se emite literalmente, sin conocimiento del inventario real de la tienda.
- Las cantidades se copian tal cual se enuncian, sin normalizacion (500 g permanece 500 g), lo que puede complicar la agregacion en facturas.
- Los mensajes de entrenamiento son generados, no recogidos de tiendas reales; la precision sobre trafico real no esta medida.
- Solo admite hindi e ingles.
- El limite practico de articulos por mensaje es de cuatro.
- El adaptador liberado se entreno sobre etiquetas regeneradas que solo alcanzan un 38,6% de coincidencia exacta global; el autor anuncia una segunda ejecucion con etiquetas verificadas cuyo resultado aun no se ha publicado.
- La evaluacion por campo sobre las 200 filas de validacion no se ha ejecutado; el win rate de 0,865 procede de la evaluacion de la plataforma y no de una metrica de exactitud.
- Riesgo de alucinacion en nombres de producto y en la interpretacion de numerales hindi no vistos durante el entrenamiento.
- Licencia MIT permite uso comercial, pero la ausencia de validacion sobre datos reales desaconseja su despliegue en produccion sin una evaluacion propia con check.py y eval.jsonl del repositorio del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityak2375/kirana-order-parser-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/adityak2375/kirana-orders-code-mixed
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Repositorio del dataset con check.py y eval.jsonl: incluido en el enlace del dataset
