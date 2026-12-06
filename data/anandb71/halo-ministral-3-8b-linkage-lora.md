# Anandb71/halo-ministral-3-8b-linkage-lora

## Resumen

Halo Ministral 3 8B Linkage es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario Anandb71 en el marco de la competición White Circle Halo, en la pista ft-mistral, y su proposito es muy concreto: enlazar una factura (invoice) con su pedido de compra (purchase order) y su albaran de recepcion (goods receipt) en registros sinteticos en ingles y frances, devolviendo identificadores, cantidades y precios unitarios enteros en centimos de forma literal.

No se trata de un modelo de proposito general, sino de un ajuste fino orientado a una tarea de emparejamiento documental con salida JSON estricta. El adaptador se entreno sobre 384 conversaciones generadas durante 64 pasos en una unica GPU H100 alquilada en Modal, con una semilla de optimizador fija (42) y evidencia replicada en tres semillas. El modelo base aporta la arquitectura y el conocimiento linguistico; el adaptador anade la logica de vinculacion y el formato de respuesta.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso de automatizacion de cuentas a pagar con validacion de esquema y tipos; por otro, es un ejemplo de adaptador pequeno (0,1 GB de repositorio) que transforma radicalmente el comportamiento del modelo base en una tarea acotada, pasando de 0/288 respuestas correctas en modo estricto a 274/288 en las mismas condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral 3 8B Instruct |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 16 y alpha 32 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se evalua en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | ingles (en) y frances (fr) |
| Licencia | Apache 2.0 (el adaptador sigue la licencia del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors) con configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Ministral 3 8B Instruct en revision fija fb3313d27dd71163eb24636a1845883489b542f2. El entrenamiento lo realizo Halo Hopper 1.3.0 sobre 384 conversaciones generadas de forma sintetica, durante 64 pasos, en una unica GPU H100 de Modal. La semilla del optimizador fue 42 y la evidencia se replica en tres semillas (73121, 73127 y 73139), ademas de una semilla piloto historica 73111. La generacion en frio y el entrenamiento consumieron 342,070 segundos; la evaluacion emparejada fresca, 684,296 segundos.

La innovacion tecnica no esta en la arquitectura, sino en el diseno de la tarea y en la evaluacion. La salida debe ser JSON desnudo, con tipos y campos correctos, y se evalua con dos criterios: coincidencia exacta conjunta estricta (strict joint exact match) y una rescore exploratoria que acepta un unico bloque de codigo JSON cerrado aplicando las mismas comprobaciones de tipo y valor. La evaluacion medida usa decodificacion greedy en BF16 con SDPA, cuatro prompts por lote y un limite de 192 tokens. El adaptador se carga mediante PEFT con la clase Mistral3ForConditionalGeneration.

## Capacidades

- Vinculacion documental: empareja una factura con su pedido de compra y su albaran de recepcion a partir de referencias de pedido e item.
- Extraccion literal: devuelve identificadores, cantidades y precios unitarios enteros en centimos tal como aparecen en el registro fuente.
- Manejo de casos especiales: un albaran con cantidad cero documentado conserva su identificador; si no existe albaran coincidente, devuelve null en JSON.
- Salida JSON estricta: el adaptador produce JSON desnudo con tipos y campos correctos, sin bloques de codigo ni texto adicional en la evaluacion estricta.
- Bilinguismo limitado: entrenado y evaluado en ingles y frances.
- Generacion de texto: hereda la capacidad generativa del modelo base Ministral 3 8B Instruct, aunque el adaptador no se evalua en tareas generales.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Automatizacion de cuentas a pagar: el adaptador recibe un registro de factura y devuelve el pedido y el albaran vinculados con cantidades y precios en centimos, lo que permite conciliar facturas contra recepciones sin intervencion manual en el tramo de vinculacion.
- Validacion de tres vias (three-way match): en un ERP, se usa para comprobar que factura, pedido y recepcion coinciden en referencias e importes antes de aprobar el pago, con salida JSON lista para consumir por el sistema contable.
- Procesamiento de documentacion bilingue: en entornos con proveedores en ingles y frances, el adaptador mantiene el mismo comportamiento de vinculacion en ambos idiomas, lo que simplifica el pipeline al no requerir reglas por idioma.
- Deteccion de recepciones faltantes: cuando no existe albaran coincidente, el modelo devuelve null, lo que permite marcar automaticamente facturas sin recepcion y encolarlas para revision.
- Generacion de datos sinteticos de entrenamiento y evaluacion: el mismo esquema de 384 conversaciones y las semillas documentadas sirven para reproducir el experimento y generar conjuntos de prueba controlados en tareas de vinculacion documental.
- Integracion en pipelines de extraccion estructurada: al devolver JSON con tipos verificados, el adaptador se puede encadenar tras un OCR o un extractor de campos para producir registros normalizados en centimos enteros.
- Evaluacion de adaptadores LoRA en competiciones: sirve como referencia reproducible (revision, semillas y hashes documentados) para medir el salto de rendimiento de un ajuste fino pequeno sobre un modelo base de 8B.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y corresponden a evaluacion emparejada sobre registros sinteticos.

| Evaluacion emparejada | Base estricto | Adaptador estricto | Base exploratorio | Adaptador exploratorio |
|---|---:|---:|---:|---:|
| Semillas frescas agrupadas | 0/288 | 274/288 | 68/288 | 274/288 |
| Semilla generada 73121 | 0/96 | 90/96 | 22/96 | 90/96 |
| Semilla generada 73127 | 0/96 | 90/96 | 25/96 | 90/96 |
| Semilla generada 73139 | 0/96 | 94/96 | 21/96 | 94/96 |
| Semilla piloto historica 73111 | 0/96 | 87/96 | 20/96 | 87/96 |
| Prompts independientes sin esquema | 0/24 | 0/24 | 0/24 | 0/24 |
| Mismos registros con esquema explicito | 0/24 | 24/24 | 5/24 | 24/24 |

Datos adicionales: en las tres particiones frescas, el modelo base produjo 288 respuestas malformadas y el adaptador cero. El adaptador enlazo falsamente 10 de 96 recepciones faltantes frescas; el piloto historico registro 8 enlaces falsos sobre 32 recepciones faltantes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 8B parametros y se evalua en BF16, lo que situa el peso en torno a 16 GB, mas el adaptador LoRA (repositorio de 0,1 GB).
- GPU recomendadas: H100 para el entrenamiento y la evaluacion medidas; para inferencia, cualquier GPU con memoria suficiente para el base en BF16, como A100 40 GB o H100.
- GPU de consumo: no se documenta su uso en GPU de consumo; un base de 8B en BF16 no cabe en tarjetas de 8-12 GB sin cuantizacion, y no se proporcionan datos de cuantizacion del adaptador.
- Opciones de despliegue: PEFT con Mistral3ForConditionalGeneration y la revision exacta del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: la evaluacion medida tardo 684,296 segundos para el conjunto emparejado fresco con decodificacion greedy, cuatro prompts por lote y limite de 192 tokens; no se publica throughput por token ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo Ministral 3 8B Linkage (este adaptador) | 8B base + LoRA r16 | no disponible | Vinculacion documental JSON en en/fr | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Instruccion general | Licencia Mistral (segun documentacion) | Hugging Face |
| Adaptadores LoRA genericos sobre Ministral 3 8B | 8B base + LoRA | no disponible | Variable segun tarea | Segun autor | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada: no se dispone de datos publicos de otros adaptadores de vinculacion documental sobre Ministral 3 8B en la informacion proporcionada. Frente al modelo base, la diferencia medida es de 0/288 a 274/288 en modo estricto sobre semillas frescas, lo que cuantifica el efecto del ajuste fino en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en documentos reales de facturacion, con ruido de OCR, formatos heterogeneos o referencias ambiguas, no esta validado.
- Enlaces falsos: el adaptador enlazo erroneamente 10 de 96 recepciones faltantes frescas y 8 de 32 en el piloto historico, por lo que la salida requiere validacion posterior en produccion.
- Dependencia del esquema: con prompts independientes y sin esquema explicito, el adaptador obtiene 0/24 tanto en estricto como en exploratorio; solo alcanza 24/24 cuando el esquema se explicita. El formato de entrada es critico.
- Cobertura linguistica reducida a ingles y frances; no se documenta comportamiento en castellano ni en otros idiomas.
- Ambito funcional muy estrecho: no es un modelo de proposito general y no se evalua en razonamiento, codigo, matematicas ni tool calling.
- Longitud de contexto y cuantizaciones no documentadas: cualquier despliegue fuera de BF16 con la revision fija del base queda sin validar.
- Licencia Apache 2.0 para el adaptador, con la salvedad de que sigue la licencia del modelo base; conviene revisar la documentacion de licencia de Mistral antes de un uso comercial.
- Revision y hashes fijados: el comportamiento medido depende de la revision fb3313d27dd71163eb24636a1845883489b542f2 del base y de los ficheros con SHA-256 documentados; otras revisiones pueden alterar los resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Anandb71/halo-ministral-3-8b-linkage-lora
- Checkpoint fijado de Ministral 3 8B Instruct: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Documentacion de licencia de Mistral: https://docs.mistral.ai/models/model-cards/ministral-3-8b-25-12
- Terminos de la competicion Halo: https://whitecircle.com/halo/competition/terms
