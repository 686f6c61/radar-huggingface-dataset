# DhanasekarenBalasubramanian/InvenTalk-Qwen3.5-2B-LoRA

## Resumen

InvenTalk-Qwen3.5-2B-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por DhanasekarenBalasubramanian, especializado en la conversion de preguntas en lenguaje natural (ingles y hinglish) a consultas SQL de PostgreSQL sobre un esquema de base de datos de inventario, junto con una especificacion de grafico en formato JSON. El modelo resuelve un problema concreto: traducir preguntas de negocio sobre stock, proveedores, almacenes y ordenes de compra a una unica sentencia `SELECT` ejecutable, y devolver `{"sql": null, "chart": null}` cuando la pregunta no es respondible con el esquema disponible.

El adaptador se entreno mediante LoRA SFT con Adaption AutoScientist sobre 3.286 filas sinteticas que cubren 31 intenciones analiticas de inventario y 102 preguntas no respondibles. Su relevancia radica en que demuestra que un modelo de 2.000 millones de parametros, ajustado con LoRA (r=16, alpha=32), puede alcanzar un 63,0 % de exactitud de ejecucion en phrasings no vistos, frente al 13,4 % del modelo base sin ajustar, y ejecutarse en una GPU de portatil de 4 GB en cuantizacion 4-bit NF4.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y libreria PEFT, y esta pensado para integrarse en un runtime que valida el SQL, lo ejecuta en modo solo lectura y redacta la explicacion a partir de las filas devueltas, de modo que los numeros mostrados al usuario provienen siempre de la base de datos y no del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (usada en evaluacion); el adaptador se distribuye en safetensors |
| Idiomas soportados | en, hi (hinglish en los datos de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El ajuste es LoRA SFT con r=16, alpha=32, dropout=0, aplicado sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento se realizo con Adaption AutoScientist, con instruction tuning y perdida calculada solo sobre las completions. El optimizador uso learning rate 2e-4, schedule coseno, warmup del 3 %, weight decay 0,01 y 2 epocas (44 pasos), sobre 1x H100 80GB durante aproximadamente 23 minutos. La perdida de entrenamiento paso de 0,57 a 0,003 y la de validacion de 0,050 a 0,004. El win rate de AutoScientist frente al modelo base fue del 97,6 %, por encima del objetivo del 70 % tras 1 de 3 iteraciones.

Los datos de entrenamiento son 3.286 filas sinteticas: 31 intenciones analiticas de inventario mas 102 preguntas no respondibles, en ingles y hinglish. El esquema tiene 7 tablas (categories, products, warehouses, stock_levels, suppliers, purchase_orders, stock_movements) con datos sembrados realistas: 117 productos, 9 almacenes indios, 20 proveedores y unos 50.000 movimientos de stock. Cada consulta gold se ejecuto contra la base de datos antes de conservarse. Las etiquetas incorporan reglas de negocio: low stock es `quantity <= reorder_level`; dead stock es la ausencia de movimientos OUT en 180 dias; el ano fiscal va de abril a marzo; una PO tardia tiene estado `ordered` y fecha esperada superada; y el gasto excluye POs canceladas. El dataset fue evaluado con Adaption Adaptive Data con nota A (9/10); una ejecucion Expand obtuvo C (6,7/10) y se rechazo porque cada fila expandida usaba un esquema inventado, por lo que el entrenamiento final uso solo deduplicacion sin expansion.

## Capacidades

- Generacion de texto a SQL: convierte preguntas en lenguaje natural sobre inventario en una unica consulta PostgreSQL `SELECT`.
- Generacion de especificacion de grafico: devuelve en el mismo JSON un objeto `chart` con tipo, eje x, eje y y serie.
- Deteccion de preguntas no respondibles: devuelve `{"sql": null, "chart": null}` cuando el esquema no permite responder, en lugar de inventar columnas.
- Soporte bilingue ingles y hinglish, con datos de entrenamiento en ambos.
- Salida estructurada en JSON valido en el 99,2 % de los casos del conjunto held-out de 500 phrasings.
- Razonamiento multi-paso limitado: cubre 31 intenciones analiticas de inventario; preguntas de tipo "por que" o de forecasting son mas debiles.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido (el ejemplo de uso desactiva el thinking del tokenizador).

## Casos de uso

- Consulta de stock en lenguaje natural para operaciones: un responsable de almacen pregunta "que productos estan por debajo del nivel de reorden" y el modelo devuelve el `SELECT` sobre `stock_levels` y `products` con la condicion `quantity <= reorder_level`, que el runtime ejecuta en solo lectura.
- Analisis de proveedores y compras: preguntas sobre gasto total por proveedor o POs tardias se traducen a consultas que excluyen POs canceladas y aplican la regla de estado `ordered` con fecha esperada superada.
- Cuadros de mando automaticos: el campo `chart` del JSON permite renderizar graficos de barras o lineas sin intervencion manual, con el 89,4 % de acierto en tipo de grafico en el conjunto held-out.
- Atencion a usuarios en hinglish: el modelo acepta preguntas mezcladas hindi-ingles como "kaunse purchase orders late chal rahe hain?", adecuado para equipos de operaciones en India.
- Integracion en pipelines de analitica de inventario: el runtime valida el SQL, lo ejecuta y redacta la explicacion desde las filas devueltas, lo que reduce el riesgo de cifras alucinadas en informes.
- Prototipado de asistentes sobre bases de datos con esquema fijo: al estar entrenado sobre un unico esquema de 7 tablas, sirve como plantilla para generar datos sinteticos con el generador schema-driven del repositorio GitHub.
- Deteccion de preguntas fuera de alcance: aunque debil (2 de 14 en held-out), el comportamiento de devolver `null` evita que el sistema ejecute consultas sobre columnas inexistentes.

## Benchmarks y rendimiento

Exactitud de ejecucion: el SQL predicho se ejecuta sobre la base de datos y sus filas se comparan con las del SQL gold, ignorando nombres y orden de columnas, permitiendo columnas extra y redondeando a 1 decimal. Ambos conjuntos de test se congelaron y hashearon antes del entrenamiento.

| Modelo | Prompt | Held-out phrasings (500) | Hand-written (30) | Errores SQL (500 / 30) | JSON valido (500) | Tipo de grafico correcto (500) | "No respondible" correcto (500 / 30) |
|---|---|---|---|---|---|---|---|
| Qwen3.5-2B (sin ajustar) | plain | 13,4 % | 10,0 % | 42 % / 46 % | 89,4 % | 32,8 % | 0 / 0 |
| Qwen3.5-2B (sin ajustar) | + reglas de negocio + 3 ejemplos | 18,8 % | 13,3 % | 30 % / 23 % | 83,4 % | 38,2 % | 0 / 0 |
| InvenTalk (este adaptador) | plain | 63,0 % | 63,3 % | 12 % / 8 % | 99,2 % | 89,4 % | 2 de 14 / 1 de 4 |

- Held-out phrasings (500): los mismos 31 tipos de pregunta que en entrenamiento, con plantillas de phrasing nunca vistas.
- Hand-written (30): escritas a mano, no desde plantillas, incluyendo hinglish y 4 preguntas no respondibles.
- Evaluacion en 4-bit (NF4) sobre una GPU de portatil de 4 GB con decodificacion greedy.
- Win rate de AutoScientist frente al modelo base: 97,6 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se evaluo en 4-bit NF4 sobre una GPU de portatil de 4 GB; en bfloat16 el modelo base de 2B requiere aproximadamente 4-5 GB de VRAM mas el overhead del adaptador.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas en cuantizacion 4-bit (la evaluacion se hizo en una GPU de portatil de 4 GB); para bfloat16 se recomienda 8 GB o mas. El entrenamiento se realizo en 1x H100 80GB.
- Cabe en GPU consumer: si, en cuantizacion 4-bit NF4 sobre GPUs de 4 GB; en bfloat16 en GPUs de 8 GB o superiores.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), como muestra el codigo de la model card; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion uso decodificacion greedy con `max_new_tokens=300`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de ejecucion (held-out 500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InvenTalk-Qwen3.5-2B-LoRA | 2B + LoRA | no disponible | 63,0 % | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-2B sin ajustar (plain) | 2B | no disponible | 13,4 % | apache-2.0 | Hugging Face |
| Qwen3.5-2B sin ajustar (+ reglas + 3 ejemplos) | 2B | no disponible | 18,8 % | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un unico esquema de 7 tablas; otros esquemas requieren nuevos datos, aunque el generador del repositorio GitHub es schema-driven.
- Los datos son sinteticos; las bases de datos reales tienen nombres mas sucios, nulos y duplicados.
- Las preguntas fuera de las 31 intenciones, como preguntas multi-paso de tipo "por que" o forecasting, son mas debiles.
- El rechazo de preguntas no respondibles es debil: 2 de 14 en held-out y 1 de 4 en hand-written, frente a 0 del modelo base; solo el 3 % de las filas de entrenamiento eran no respondibles.
- Algunas intenciones puntuan bajo en phrasings held-out: dead stock 0 %, total PO spend 0 % (se menciona el limite de ano fiscal, texto cortado en la model card).
- El prompt debe contener el esquema y la instruccion con los que se entreno el modelo; ver `prompt_template.txt` en el repositorio.
- El modelo no debe usarse para ejecutar SQL sin validacion: el runtime del autor valida el SQL y lo ejecuta en modo solo lectura.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- Riesgo de alucinacion en columnas o cifras si se usa sin el runtime que redacta la explicacion desde las filas devueltas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano del repo 0.0 GB.

## Enlaces

- Hugging Face: https://huggingface.co/DhanasekarenBalasubramanian/InvenTalk-Qwen3.5-2B-LoRA
- Repositorio GitHub: https://github.com/dhanasekarenb/InvenTalk
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Challenge: HackCulture x Adaption Adaptive Intelligence Challenge (track: Build, Customize & Release Your Model)
- Herramientas mencionadas: Adaption Adaptive Data, Adaption Visualize, Adaption AutoScientist
