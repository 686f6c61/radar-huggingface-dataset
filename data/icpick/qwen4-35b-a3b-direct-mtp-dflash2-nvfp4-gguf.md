# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo Qwen4-35B-A3B (v4.3), realizada por el usuario IcPick a partir del checkpoint base de Qwen y de dos variantes intermedias de RadixArk (NVFP4 y Dflash2). El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a razonamiento, generacion de codigo y llamadas a herramientas, con una ventana de contexto nominal de 1 millon de tokens.

La variante anadida por IcPick incorpora tres modificaciones sobre el base: una ablation de rechazos (*abliteration*) de bajo KLD para ingles y chino, un modo de pensamiento conciso que reduce en un 85% el contenido dentro de las etiquetas think, y soporte de decodificacion especulativa mediante un borrador externo DFlash2 en Q8 mas prediccion multi-token (MTP) integrada. Ademas incluye un proyector multimodal (`mmproj`) para entrada de imagen y una sintonizacion especifica de la cache KV en RAM del host para sostener el contexto de 1M en una unica GPU Blackwell de 32 GB.

Su relevancia practica esta en que ofrece, en un unico archivo GGUF de 39,67 GiB, un modelo multimodal con tool calling y contexto de 1M ejecutable en llama.cpp sobre hardware de consumo alto (32 GB de VRAM), algo que el checkpoint original en precision completa no permite. La licencia Apache-2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con prediccion multi-token (MTP) |
| Parametros totales | ~35B en el modelo base; 56.376.752.001 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | ~3B (segun la nomenclatura A3B del autor) |
| Longitud de contexto | 1M tokens (contexto efectivo con cache KV en RAM del host) |
| Tipos de cuantizacion | NVFP4 (GGUF); borrador especulativo DFlash2 en Q8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file), mas `mmproj` para vision y modulo externo DFlash2-Q8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con capas de mezcla dispersas (Mixture-of-Experts), en la que aproximadamente 3.000 millones de parametros se activan por token de los 35.000 millones totales. Esto desacopla la capacidad de la computacion por token y permite ejecutar el modelo con un presupuesto de VRAM muy inferior al que exigiria un transformer denso del mismo tamano. La cuantizacion NVFP4 (formato de coma flotante de 4 bits con escalado por bloque) reduce el peso del archivo principal a 39,67 GiB.

La variante de IcPick anade dos mecanismos de aceleracion: decodificacion especulativa con borrador externo DFlash2 en cuantizacion Q8 y prediccion multi-token (MTP) integrada en el propio modelo, lo que permite validar varias posiciones por paso de verificacion. Tambien incorpora una capa `mmproj` para procesar imagenes junto con texto. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La *abliteration* aplicada por el autor se describe como de bajo KLD para ingles y chino, sin detalle de la metodologia ni de la evaluacion de la degradacion resultante.

## Capacidades

- Generacion de texto y razonamiento en cadena con control del nivel de detalle del bloque de pensamiento (modo conciso, ~85% menos tokens dentro de las etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos de varios pasos.
- Tool calling y function calling, con compatibilidad declarada con endpoints.
- Razonamiento agente multietapa con contexto de hasta 1M tokens.
- Capacidades multimodales: entrada de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj`.
- Bilingue: ingles y chino.
- Decodificacion especulativa con borrador externo DFlash2 y MTP integrado.
- Comportamiento sin mecanismos de rechazo (*abliterated*), lo que elimina negativas por politicas de contenido del modelo base.
- Despliegue en llama.cpp con descarga de la cache KV a RAM del host (`kvmem`).

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto efectivo y cache KV en RAM del host, el modelo puede cargar grandes bases de codigo y responder preguntas transversales sobre ellas sin trocear el contexto.
- Asistentes de programacion integrados en IDE: el modo conciso reduce el coste en tokens del razonamiento, y el tool calling permite invocar funciones del entorno para editar archivos o ejecutar comandos.
- Agentes autonomos multietapa: la combinacion de tool calling, contexto largo y decodificacion especulativa permite encadenar decenas de pasos de herramienta manteniendo el historial completo.
- Procesamiento de documentos con imagenes: el proyector multimodal permite extraer informacion de capturas, diagramas y paginas escaneadas junto con el texto del documento.
- Atencion al cliente y analisis de conversaciones extensas: ventanas de hasta 1M tokens permiten mantener historiales de soporte muy largos sin resumir.
- Generacion de codigo en pipelines de CI/CD: el modelo puede revisar diffs, proponer parches y validar cambios gracias a la compatibilidad con endpoints y tool calling.
- Investigacion con contenido sensible o no filtrado: la version *abliterated* reduce los rechazos en tareas de analisis de contenido, red teaming o seguridad ofensiva autorizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el paquete, las cuantizaciones y los mecanismos de aceleracion, pero no incluye tablas comparativas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- El archivo principal NVFP4 ocupa 39,67 GiB, por lo que requiere al menos 40 GB de VRAM si se carga completo en GPU, o combinacion de GPU con el borrador DFlash2-Q8 en memoria adicional.
- El autor disena la sintonizacion KVMem para funcionar en una unica GPU Blackwell de 32 GB, descargando parte de la cache KV a RAM del host para sostener el contexto de 1M.
- GPUs recomendadas: Blackwell con 32 GB o mas (RTX 5090, B100/B200 para produccion); GPUs de 80 GB (A100, H100) para contexto completo sin offload.
- En GPUs de consumo: es viable en RTX 5090 (32 GB) con KVMem y cuantizacion NVFP4; en RTX 4090 (24 GB) no cabe el archivo principal completo y exigiria versiones GGUF mas agresivas o descarga parcial.
- Opciones de despliegue: llama.cpp (principal, con soporte de `mmproj`, MTP y KVMem) y el motor KVMem del autor publicado en GitHub; la compatibilidad con vLLM, Ollama o TGI no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles; el autor menciona decodificacion especulativa y MTP como mecanismos para acelerar la generacion, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF | 35B (3B activos) | 1M | Sin benchmarks publicados | Apache-2.0 | GGUF en HF, 11.302 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Pesos originales en HF |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Cuantizacion NVFP4 intermedia |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) | no disponible | no disponible | Apache-2.0 | Variante con borrador DFlash2 |

La comparativa con modelos de otras familias (Llama, Mistral, DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La *abliteration* elimina mecanismos de rechazo del modelo base, lo que puede derivar en respuestas a solicitudes para las que el modelo original aplicaba politicas de seguridad; no es adecuado para despliegues publicos sin moderacion adicional.
- Sin benchmarks publicados, el impacto de la ablation y de la cuantizacion NVFP4 sobre la calidad del razonamiento y el codigo no esta cuantificado.
- Solo ingles y chino: el rendimiento en castellano u otros idiomas no esta garantizado.
- El contexto de 1M depende de la sintonizacion KVMem y de la descarga de cache KV a RAM del host; sin ese componente, la longitud de contexto efectiva sera la del modelo base sin tuning.
- La nomenclatura es confusa: el titulo del archivo y el repositorio referencian dos identificadores distintos (`Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF` en el repo y `Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF` en la model card); conviene verificar el archivo descargado antes de desplegar.
- Los metadatos del Hub indican 56.376.752.001 parametros de pesos completos, cifra superior a los ~35B del nombre, lo que sugiere pesos multiplicados por la cuantizacion o conteo de tensores empaquetados; no se ofrece explicacion en la informacion disponible.
- El modelo es una cuantizacion de terceros; la trazabilidad hacia el base de Qwen requiere confiar en el repositorio de RadixArk como paso intermedio.
- Riesgo de alucinacion no evaluado en la model card; se recomienda validacion de salidas en tareas de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF
- Variante referenciada en la model card: https://huggingface.co/IcPick/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4-GGUF
- Motor KVMem y scripts: https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 intermedia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 intermedia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
