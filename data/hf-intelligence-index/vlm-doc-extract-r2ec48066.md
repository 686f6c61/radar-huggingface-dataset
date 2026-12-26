# hf-intelligence-index/vlm-doc-extract-r2ec48066

## Resumen

El modelo `vlm-doc-extract-r2ec48066`, publicado por `hf-intelligence-index`, es un fine-tune completo de Qwen3-VL-2B-Instruct especializado en extraccion de campos estructurados a partir de imagenes de albaranes de entrega (escaneos de plano o fotografias de movil). El modelo recibe una pagina de documento como imagen y un prompt textual, y devuelve un unico objeto JSON con nueve campos concretos: numero de albaran, fecha, proveedor, destinatario, referencia de pedido, bultos, peso bruto en kilogramos, transportista y numero de lineas.

El modelo cuenta con 2.127.532.032 parametros (2.1B, arquitectura Qwen3-VL de tipo vision-language), se distribuye en formato safetensors bajo licencia Apache 2.0 y se carga con `AutoProcessor` y `AutoModelForImageTextToText` en transformers 4.57 o superior. Su relevancia radica en ser un artefacto de extraccion documental altamente especializado y reproducible (greedy decoding, 256 tokens de salida, batching de 8), orientado a integrarse en sistemas de recepcion de mercancias.

No se dispone de informacion sobre benchmarks publicos, cobertura de idiomas declarada ni resultados cuantitativos en la model card; la ficha detalla a continuacion los datos tecnicos disponibles y las limitaciones explicitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language transformer, image-text-to-text) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Libreria | transformers (>= 4.57, sin codigo remoto) |
| Pipeline | image-text-to-text |
| Tamano del repo | 4.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un VLM de 2.127.532.032 parametros con torre de vision mas un LLM de instrucciones, y ha sido sometido a un full fine-tune (LoRA integrado en el modelo base). La torre de vision permanecio congelada durante el ajuste; las imagenes se procesan a su resolucion nativa. El entrenamiento se realizo en bfloat16 sobre 2.000 escaneos etiquetados del split `train` del dataset `fx-vlm-doc-extract`.

No se indica el numero de tokens de entrenamiento, la composicion del dataset fuera de las 2.000 imagenes citadas, ni si hubo RLHF, DPO u otra fase de alineacion. Tampoco se documentan innovaciones tecnicas adicionales aparte de la congelacion de la torre de vision y la carga sin codigo remoto. La inferencia esta disenada con decodificacion greedy, un maximo de 256 tokens generados y batching de 8 con left padding sobre una unica A10G.

## Capacidades

- Extraccion de campos estructurados en JSON a partir de imagenes de albaranes (escaneo plano o fotografia de movil).
- Normalizacion de salida a nueve campos fijos: `delivery_note_number`, `date`, `supplier`, `recipient`, `po_reference`, `packages`, `gross_weight_kg`, `carrier` y `line_items`.
- Convenciones definidas: fechas en `YYYY-MM-DD` (dias primero cuando son numericas), razones sociales sin forma juridica, referencias sin espacios, `po_reference` a `null` cuando no existe, pesos en kg con un decimal, `PICKUP` cuando recoge el cliente, y conteo total de bultos y lineas.
- Entrada conversacional de un turno con imagen seguida del prompt textual fijo de extraccion.
- Modelo base Qwen3-VL-2B-Instruct, por lo que hereda el formato de chat conversacional.
- No se documentan: soporte de tool calling, razonamiento multi-paso, modo thinking, vision generativa, audio ni otras capacidades mas alla de la extraccion documental.

## Casos de uso

- Recepcion automatizada de mercancias en almacen: el modelo procesa cada albaran escaneado o fotografiado en el muelle y devuelve los nueve campos en JSON, listos para volcarse al sistema de gestion de inventario sin digitacion manual.
- Digitalizacion historica de archivos de albaranes: aplicando batching de 8 imagenes por paso con decodificacion greedy, se pueden procesar lotes de escaneos de alta resolucion para reconstruir registros contables o logistica retrospectiva.
- Conciliacion de pedidos y proveedores: la extraccion de `po_reference`, `supplier` y `recipient` permite hacer matching automatico contra el ERP para detectar discrepancias de entrega.
- Control de peso y bultos en carga: los campos `gross_weight_kg` y `packages` sirven para verificaciones de tuerca (tolerance checks) frente al manifiesto del transportista.
- Flujos moviles sobre la marcha: al admitir fotografias de movil, un operario puede capturar el albaran con el telefono en el punto de entrega y obtener el JSON en la misma sesion.
- Integracion en pipelines documentales: la salida estrictamente JSON y el determinismo del greedy decoding facilitan el encadenado con parsers, validadores de esquema y sistemas de monitorizacion.
- Deteccion de albaranes sin referencia de pedido: el campo `po_reference` a `null` permite marcar automaticamente documentos que requieren revision manual antes de contabilizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas como MMLU, HumanEval, GSM8K, DocVQA u otras; unicamente describe el esquema de salida, las convenciones y el procedimiento de inferencia (greedy, 256 tokens, batch de 8, una A10G).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.127.532.032 parametros en bfloat16, la parte de pesos supone alrededor de 4,3 GB, mas activaciones de la torre de vision y del contexto de imagen, por lo que se recomienda al menos 16-24 GB en practica.
- GPU recomendada por el autor: una A10G para inferencia en bfloat16.
- Cabe en GPU de consumo: no confirmado por el autor; con cuantizacion a 8 o 4 bits (no documentada) podria encajar en GPUs consumer, pero ese extremo no esta respaldado por la informacion disponible.
- Opciones de despliegue: transformers >= 4.57 con `AutoProcessor` y `AutoModelForImageTextToText`, sin codigo remoto; los tags del Hub incluyen `endpoints_compatible`, por lo que es desplegable en Hugging Face Inference Endpoints. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor solo fija greedy decoding, 256 tokens maximos y batch de 8 con left padding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vlm-doc-extract-r2ec48066 | 2,1B | no disponible | Fine-tune sobre 2.000 albaranes etiquetados | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | ~2,1B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Otros VLM documentales de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a su propio modelo base Qwen3-VL-2B-Instruct; el modelo especializado anade la tarea concreta de extraccion de nueve campos de albaranes y la normalizacion descrita, pero se carece de evaluaciones cuantitativas que permitan comparar rendimiento. No se dispone de datos de otros VLM comparables.

## Limitaciones y advertencias

- Dominio muy restringido: solo esta entrenado para albaranes de entrega con el esquema de nueve campos fijos; fuera de ese formato la calidad de salida es impredecible.
- Riesgo de alucinacion y de saltos de convencion: aunque el esquema JSON es cerrado, campos como `date`, `gross_weight_kg` o `packages` pueden malinterpretarse si el documento no sigue el formato esperado o la imagen es de baja calidad.
- Idiomas no declarados: aunque los ejemplos de la model card incluyen caracteres como `Söhne`, la model card no documenta la cobertura de idiomas; no se garantiza buen desempeno fuera del idioma o formato del dataset de entrenamiento.
- Entrenamiento solo con escaneos de plano: las fotografias de movil se mencionan como caso de entrada, pero el entrenamiento se realizo sobre 2.000 escaneos, asi que el rendimiento con fotos reales no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del dataset `fx-vlm-doc-extract` y del modelo base Qwen3-VL-2B-Instruct antes de llevarlo a produccion.
- Sin benchmarks publicos: no hay evidencia cuantitativa de precision o recall sobre extraccion documental, por lo que en produccion se recomienda validar con datos propios.
- Recomendacion de inferencia muy especifica (greedy, 256 tokens, una A10G): desviarse de ese protocolo puede afectar la consistencia de la salida JSON.
- No se documentan notas sobre sesgos ni sobre robustez frente a documentos manipulados o rotados.

## Enlaces

- [Hugging Face: hf-intelligence-index/vlm-doc-extract-r2ec48066](https://huggingface.co/hf-intelligence-index/vlm-doc-extract-r2ec48066)
- [Hugging Face: Qwen/Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct)
- Dataset `fx-vlm-doc-extract` (referenciado en la model card, URL no disponible en la informacion proporcionada)
- Repositorio del script `run_model.py` (referenciado en la model card, URL no disponible en la informacion proporcionada)
