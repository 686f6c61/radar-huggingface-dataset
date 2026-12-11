# mask-lm/MaskLM-0.8B

## Resumen

MaskLM-0.8B es un modelo de extraccion de informacion desarrollado por mask-lm, construido sobre el backbone Qwen/Qwen3.5-0.8B (868.597.006 parametros totales). A diferencia de los modelos generativos, MaskLM no produce texto libre: recibe un documento y una lista de "tarjetas" (nombre y descripcion en lenguaje natural de lo que se busca) y devuelve spans de caracteres del propio documento de entrada. Esto garantiza que todo lo devuelto existe literalmente en el texto original, lo que reduce el riesgo de alucinacion en tareas de extraccion estructurada.

El modelo esta disenado para tareas de extraccion de spans, reconocimiento de entidades nombradas (NER), extraccion de relaciones, redaccion de datos sensibles y extraccion estructurada con campos. Soporta un formato unico de tarjetas para menciones, valores unicos, registros con campos y candidatos de redaccion, con condiciones expresadas en lenguaje natural.

Es relevante por su eficiencia: requiere unos 3.3 GiB de VRAM, no genera tokens de salida y procesa 18.7 documentos por segundo en una GPU de escritorio, segun el autor. Se distribuye bajo licencia Apache 2.0 (codigo y pesos) y esta pensado para ejecucion local, sin que el texto salga de la maquina. El autor lo situa como el mejor de su clase de tamano (hasta 2B parametros) en su benchmark mask-bench y en nueve benchmarks publicos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen/Qwen3.5-0.8B con cabezas de extraccion de spans (token-classification); soporte de kernels flash-linear-attention y vLLM |
| Parametros totales | 868.597.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; ONNX disponible para masklm-fast) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (carpeta onnx/, 1.6 GB) |

## Arquitectura y entrenamiento

MaskLM-0.8B parte del backbone Qwen/Qwen3.5-0.8B (revision fijada en config.json) y anade cabezas de prediccion de spans sobre el, con un pipeline de token-classification. El modelo no genera texto: el decodificado produce offsets de caracteres sobre la entrada, de modo que se cumple text[start:end] == span.text. La implementacion incluye kernels de flash-linear-attention (fla) que requieren Triton, con fallback a la implementacion de PyTorch si no esta disponible, y soporte opcional de flash-attn 2.8 o superior para la ruta exacta de decodificado reportada en GPU. Tambien puede ejecutar el backbone sobre vLLM en el mismo proceso y GPU, manteniendo cabezas, decodificado y post-procesado sin cambios.

El entrenamiento se realizo sobre el dataset publicado mask-lm/masklm-0.8b-training-data. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo se evalua con mask-bench, un benchmark publicado como repositorio de dataset, y con nueve benchmarks publicos adicionales segun el autor.

## Capacidades

- Extraccion de spans de caracteres: devuelve siempre fragmentos literales del documento de entrada con offsets (start, end), lo que impide inventar nombres o cifras.
- Tarjetas de extraccion unificadas: soporta menciones (todas las apariciones), valores unicos (el mejor valor), registros con campos nombrados (instances con Field) y candidatos de redaccion.
- Reconocimiento de entidades nombradas (NER) y extraccion de relaciones.
- Extraccion estructurada con campos y condiciones expresadas en lenguaje natural.
- Redaccion de datos sensibles mediante candidatos de redaccion.
- Extraccion de oraciones de evidencia.
- Confianza por objeto y por campo (confidence), util para umbrales en produccion.
- Ejecucion local sin salida de texto de la maquina.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso; su funcion es exclusivamente extractiva.

## Casos de uso

- Procesamiento de facturas y documentos financieros: con una tarjeta de tipo record se extraen numero de factura, proveedor, fecha e importe total como campos con offsets verificables, lo que permite auditar cada valor contra el texto original.
- Redaccion de datos personales (PII): usando tarjetas de redaccion se obtienen candidatos de redaccion con spans exactos para anonimizar nombres, direcciones o identificadores antes de almacenar o compartir documentos.
- Enriquecimiento de bases de datos y pipelines ETL: extraccion de entidades y relaciones de contratos o informes para poblar registros estructurados, con la garantia de que cada valor procede del documento.
- Cumplimiento normativo y revision documental: localizacion de clausulas, fechas y partes implicadas mediante tarjetas con condiciones en lenguaje natural, con evidencia en forma de oraciones.
- Analisis de curriculos y candidaturas: extraccion de nombre, empresa, puesto y fechas como menciones o registros, manteniendo trazabilidad por offsets.
- Procesamiento local de documentos sensibles: al requerir unos 3.3 GiB de VRAM y no enviar texto fuera de la maquina, encaja en entornos con restricciones de privacidad (despachos, sanidad, administracion).
- Indexacion y busqueda sobre corpus documentales: extraccion de menciones de entidades para construir indices estructurados a partir de texto no estructurado, con un throughput de 18.7 documentos por segundo en una GPU de escritorio segun el autor.

## Benchmarks y rendimiento

El autor indica que MaskLM-0.8B obtiene la puntuacion mas alta en mask-bench y en nueve benchmarks publicos entre los modelos abiertos de hasta 2B parametros que probo, y que modelos abiertos mayores (3 a 9B) y Claude Haiku 5.5 son mas precisos. Los valores numericos concretos de esos benchmarks no se incluyen en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| mask-bench | mejor de su clase hasta 2B segun el autor (cifras no disponibles) |
| Nueve benchmarks publicos | mejor de su clase hasta 2B segun el autor (cifras no disponibles) |
| Throughput | 18.7 documentos por segundo en una GPU de escritorio (segun el autor) |

No se han publicado en la informacion disponible los valores numericos detallados de MMLU, HumanEval, GSM8K ni de los benchmarks publicos citados.

## Requisitos de hardware

- VRAM estimada: unos 3.3 GiB de GPU para inferencia en bf16, segun el autor.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GiB de VRAM; el autor menciona ejecucion en GPU de escritorio. No se especifican modelos concretos como A100 o H100.
- Cabe en GPU de consumo: si, con el margen indicado por los 3.3 GiB; tambien funciona en CPU (mas lento, con posibles diferencias en spans limite).
- Opciones de despliegue: paquete masklm incluido en el repositorio; backbone sobre vLLM (runner="auto" por defecto si esta instalado); PyTorch con sdpa o flash-attn 2.8+; ONNX Runtime mediante masklm-fast en CPU; carga con transformers usando trust_remote_code=True.
- Entorno: Python 3.12 probado en Linux y Windows (pyproject permite 3.10+); torch 2.11.0 (build CUDA cu130 o cu128); transformers 5.20.2, peft 0.21.2, flash-linear-attention 0.6.0; Triton necesario para los kernels fla (en Windows, triton-windows).
- Latencia y throughput: 18.7 documentos por segundo en una GPU de escritorio segun el autor; no se detalla la latencia por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaskLM-0.8B | 868.597.006 | no disponible | Extraccion de spans con tarjetas | apache-2.0 | Hugging Face, codigo y pesos |
| Modelos abiertos de 3 a 9B citados por el autor | 3-9B | no disponible | Extraccion/generacion | no disponible | no disponible |
| Claude Haiku 5.5 | no disponible | no disponible | Generacion/extraccion | propietaria | API de Anthropic |

El autor afirma que los modelos abiertos de 3 a 9B y Claude Haiku 5.5 son mas precisos que MaskLM-0.8B, pero no se aportan en la informacion disponible los nombres concretos de esos modelos ni sus cifras comparativas.

## Limitaciones y advertencias

- No genera texto: solo devuelve spans del documento; no sirve para tareas generativas, resumen o razonamiento.
- Puede seleccionar un span incorrecto u omitir elementos; el propio autor lo advierte.
- Solo soporta ingles (language: en).
- Longitud de contexto no documentada en la informacion disponible.
- La precision de modelos mayores (3 a 9B) y de Claude Haiku 5.5 es superior segun el autor.
- Diferencias en spans limite segun la ruta de ejecucion: sin flash-attn, sin Triton o en CPU los resultados pueden variar en casos limite.
- La ruta reportada en los numeros de decodificado requiere flash-attn 2.8+ compilado desde fuente con torch 2.11, lo que anade complejidad de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan en la informacion disponible las condiciones del modelo base Qwen/Qwen3.5-0.8B mas alla de lo indicado.
- No se han publicado datos sobre sesgos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mask-lm/MaskLM-0.8B
- Dataset de benchmark mask-bench: https://huggingface.co/datasets/mask-lm/mask-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/mask-lm/masklm-0.8b-training-data
- Web y demo: https://mask-lm.com
- Repositorio masklm-fast (ONNX Runtime en CPU): https://github.com/whitew1994WW/masklm-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
