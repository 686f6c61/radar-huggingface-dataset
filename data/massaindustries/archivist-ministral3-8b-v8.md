# massaindustries/archivist-ministral3-8b-v8

## Resumen

Archivist v8 es un adaptador LoRA entrenado sobre la torre de lenguaje de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por massaindustries para la competicion White Circle Halo (pista de post-entrenamiento `ft-mistral`). Su proposito no es la generacion de texto general, sino la extraccion estructurada de documentos empresariales: intake de documentos de logistica, fabricacion y farmaceutica, con un esquema fijo y una politica de abstencion calibrada.

El modelo resuelve un problema concreto: convertir documentos heterogeneos (reservas de transporte, listas de materiales, registros medicos) en campos estructurados con un presupuesto de error silencioso del 1 %, priorizando la abstencion frente a la prediccion incorrecta. Frente al modelo base, mejora la cobertura al 1 % de error silencioso de 0,1610 a 0,4207 en la media de sus tres benchmarks, y la tasa de todos los campos correctos de 0,644 a 0,752.

Tecnicamente es un LoRA de rango 32 sobre un transformer denso de 8 000 millones de parametros, con 5 893 filas de entrenamiento supervisado y una sola epoca (737 pasos, 42 minutos en una H100). El repositorio pesa 0,4 GB porque solo contiene los pesos del adaptador en safetensors, no el modelo completo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Ministral-3-8B-Instruct) con adaptador LoRA sobre la torre de lenguaje |
| Parametros totales | 8 000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en BF16 |
| Rango LoRA | 32 |
| Tamano del repositorio | 0,4 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8 000 millones de parametros de Mistral AI. El LoRA tiene rango 32 y se entrena exclusivamente sobre la torre de lenguaje, con la misma receta que las versiones v6 y v7 del autor. No se modifican los pesos base: la inferencia requiere cargar el modelo completo en BF16 y superponer el adaptador.

El conjunto de entrenamiento es `massaindustries/archivist-sft-v8`: 5 893 filas compuestas por el corpus de proveedores de v6 mas casos empresariales curados de logistica, fabricacion y farmaceutica. Cada caso curado paso por validacion de compuerta y deduplicacion, y el prompt de entrenamiento es identico al system prompt y al bloque de esquema que usan los benchmarks, lo que reduce la discrepancia entre entrenamiento y evaluacion. El entrenamiento consistio en 737 pasos, una epoca, 42 minutos en una H100, con una perdida final de entrenamiento de 0,07378. No se menciona RLHF ni DPO; es SFT supervisado puro.

## Capacidades

- Extraccion estructurada de documentos con esquema fijo: reservas, ASN, BOL, documentos de almacen, aduanas, POD, ordenes de compra, BOM, rutas, calidad, trazabilidad, envios, intake medico, registros medicos, laboratorio, ICSR, ensayos y autorizaciones previas.
- Abstencion calibrada: el modelo puede declinar predecir un campo cuando la confianza es baja, lo que permite operar con un presupuesto de error silencioso del 1 %.
- Relleno de multiples campos por documento con validacion de esquema.
- Procesamiento por colas o queues: la evaluacion se organiza en 6 colas de 50 casos por benchmark, lo que sugiere un diseno orientado a pipelines de intake por tipo documental.
- Capacidades generales heredadas del modelo base Ministral-3-8B-Instruct (generacion de texto, instrucciones), aunque el adaptador no esta optimizado para ellas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Intake de documentos logisticos: procesar reservas de transporte, conocimientos de embarque y pruebas de entrega en un pipeline que extrae campos estructurados con abstención cuando el documento es ambiguo, gracias a la cobertura del 61 % al 1 % de error silencioso en SupplyBench-V1.
- Digitalizacion de ordenes de compra y listas de materiales en fabricacion: el adaptador alcanza 0,5909 de cobertura al 1 % en SteelBench-V1 frente a 0,1441 del base, lo que lo hace adecuado para sustituir revision manual en la extraccion de BOM y rutas.
- Gestion de aduanas y trazabilidad: extraer campos de declaraciones y documentos de trazabilidad con validacion de esquema, derivando a revision humana los casos en que el modelo se abstiene.
- Procesamiento de registros medicos y documentacion de laboratorio: con la cautela de que en MedBench-V1 la mejora es marginal (0,0611 frente a 0,0578), es util solo como primera pasada con revision humana obligatoria en las colas de laboratorio, ensayos y autorizacion previa.
- Clasificacion y enrutado documental por cola: el diseno de 6 colas por dominio permite usar el modelo como clasificador-extractor en un sistema de intake que dirige cada documento al flujo correspondiente.
- Auditoria de extraccion con presupuesto de error: en entornos donde un error silencioso es costoso, la politica de abstención permite fijar un umbral operativo y medir la cobertura resultante con el harness del autor.
- Evaluacion comparativa de adaptadores: los tres benchmarks publicos (SupplyBench-V1, SteelBench-V1, MedBench-V1) permiten reproducir la evaluacion y comparar recetas de post-entrenamiento sobre el mismo base.

## Benchmarks y rendimiento

Evaluacion sobre tres benchmarks retenidos, 900 casos en total (6 colas x 50 casos por benchmark), 3 semillas con decodificacion greedy. `cov@1%` es la cobertura al 1 % de presupuesto de error silencioso; "all-right" es la tasa de todos los campos correctos.

| Metrica | Base 8B | Archivist v8 | Delta |
|---|---|---|---|
| `cov@1%` (general) | 0,1610 | 0,4207 | +26,0 pts |
| all-fields-right (general) | 0,644 | 0,752 | +10,8 pts |

| Benchmark | Base `cov@1%` | v8 `cov@1%` | Base all-right | v8 all-right |
|---|---|---|---|---|
| SupplyBench-V1 | 0,2810 | 0,6100 | 0,653 | 0,770 |
| SteelBench-V1 | 0,1441 | 0,5909 | 0,680 | 0,807 |
| MedBench-V1 (case-level `stp@1%`) | 0,0578 | 0,0611 | 0,599 | 0,679 |

La ganancia es grande en logistica y fabricacion, los dominios que cubre el corpus, y marginal en MedBench-V1, donde la abstención del adaptador penaliza la cobertura en las colas de laboratorio, ensayos y autorizacion previa.

## Requisitos de hardware

- VRAM para inferencia: el adaptador requiere cargar el modelo base Ministral-3-8B-Instruct en BF16, aproximadamente 16 GB de pesos, mas el adaptador (0,4 GB) y el overhead de activaciones y cache KV; en la practica se recomienda una GPU con 24 GB o mas para contexto moderado.
- GPU recomendadas: H100 (la usada para entrenar, 42 minutos para 737 pasos), A100 40/80 GB, y en el limite una RTX 4090 de 24 GB con cuantizacion del base.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base (GGUF o AWQ/GPTQ de 4-8 bits), aunque el adaptador se distribuye en BF16 y requiere conversion o fusion previa.
- Opciones de despliegue: vLLM o TGI tras fusionar el adaptador con el base; llama.cpp/Ollama solo si se fusiona y convierte a GGUF. La libreria declarada es PEFT, por lo que la carga directa se hace con `peft` sobre transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archivist v8 (este) | 8 000 M + LoRA r=32 | no disponible | Extraccion documental con abstencion | Apache 2.0 | Hugging Face, 0 descargas |
| Ministral-3-8B-Instruct (base) | 8 000 M | no disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Adaptadores v6/v7 del mismo autor | 8 000 M + LoRA | no disponible | Misma tarea, receta anterior | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la informacion proporcionada para una comparacion cuantitativa; la unica comparacion medida es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- La mejora en el dominio medico es marginal: `cov@1%` de 0,0611 frente a 0,0578 del base. No es adecuado como extractor autonomo en laboratorio, ensayos clinicos ni autorizacion previa sin revision humana.
- El entrenamiento uso 548 de 588 filas de fabricacion: 40 filas llegaron despues del push del dataset (0,7 % del corpus), por lo que la receta no es exactamente reproducible con el dataset publicado.
- MedBench-V1 se reporta con metrica a nivel de caso (`stp@1%`), no con la metrica a nivel de celda anterior; ambas no son comparables fila a fila.
- El script de evaluacion `report.py` convierte predicciones literales `"null"`, `""` y `"n/a"` en abstención; ambos modelos se puntuan igual, pero el numero depende de esa coercion.
- La decodificacion es greedy, de modo que las tres semillas son identicas por construccion; no hay medida de varianza real entre semillas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de campos inventados fuera del presupuesto de error silencioso; la abstención mitiga pero no elimina el riesgo.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el corpus de entrenamiento parece orientado a documentos en ingles, sin confirmacion.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Ministral-3-8B-Instruct, cuya licencia debe verificarse por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/massaindustries/archivist-ministral3-8b-v8
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/massaindustries/archivist-sft-v8
- Benchmark SupplyBench-V1: https://huggingface.co/datasets/massaindustries/SupplyBench-V1
- Benchmark SteelBench-V1: https://huggingface.co/datasets/massaindustries/SteelBench-V1
- Benchmark MedBench-V1: https://huggingface.co/datasets/massaindustries/MedBench-V1
