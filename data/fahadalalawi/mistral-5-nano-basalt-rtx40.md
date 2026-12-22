# FahadAlAlawi/Mistral-5-Nano-Basalt-RTX40

## Resumen

Mistral-5-Nano-Basalt-RTX40 es un empaquetado cuantizado en un unico fichero del checkpoint de Mistral 5 Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), un modelo MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token. Lo publica FahadAlAlawi dentro del ecosistema Basalt-RTX40, un runtime orientado a GPU NVIDIA de la serie RTX 40 (arquitectura Ada, sm_89) que descarga a RAM del sistema los expertos que no caben en VRAM.

El modelo integra texto, imagenes, uso de herramientas (tool calling) y un bloque MTP (multi-token prediction) que actua como drafter para decodificacion especulativa verificada por el modelo principal. Su relevancia practica es que permite ejecutar un MoE de 95B con cuantizacion MXFP4 de los expertos (59,2 GB en disco) en una GPU consumer de 16 GB como la RTX 4080, apoyandose en RAM del sistema, con ventanas de contexto de hasta 1.048.576 tokens.

La distribucion se hace en un unico fichero `.basalt` autocontenido (pesos, tokenizer, formato de chat, encoder de vision y bloque MTP) que requiere el runtime Basalt-RTX40, no otros runners habituales como llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 72 bloques (32 mixers DeltaProduct, 8 atencion dispersa, 28 MoE y 4 MLP densos) mas bloque MTP |
| Parametros totales | 95B (segun el modelo base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | Aproximadamente 7B por token (MoE, top 10 de 512 expertos por capa) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 32.768) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados y bloque MTP; MXFP8 en proyecciones de atencion dispersa, expertos compartidos, MLP densos, mixers DeltaProduct y cabeza de salida; BF16 en embeddings, routers y torre de vision; F32 en normas y convoluciones cortas |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | Fichero unico `.basalt` (59,2 GB / 55,15 GiB), SHA-256 `a4112e8130f4ac34979a4e3b41ef93327786e5cb85a8ccc64d8a25a653fcc200` |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con dos mecanismos de mezcla de secuencia: 32 bloques DeltaProduct (mixers lineales de estado recurrente) y 8 bloques de atencion dispersa, intercalados con 28 capas MoE y 4 capas MLP densas. Cada capa MoE enruta entre 512 expertos con top-10, con dimension oculta de 3.072, ancho de experto de 4.096 y latente de 768. Se anade un bloque MTP que predice varios tokens por paso y sirve de drafter en decodificacion especulativa: el bloque MTP propone y el modelo principal verifica, de modo que la salida es la del modelo principal.

La cuantizacion preserva los bits MXFP4 originales de los expertos enrutados y redondea como maximo una vez desde BF16 el resto de componentes. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; el modelo base procede de un checkpoint de Mistral en estado preview.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento obligatorio, con esfuerzo de razonamiento configurable en `low`, `high` (por defecto) y `max`.
- Entrada de imagenes mediante torre de vision, merger y adapter en BF16, activada con `--vision dynamic`.
- Tool calling: las llamadas se devuelven como `tool_calls`, completas o en streaming.
- Decodificacion especulativa con bloque MTP (`--spec 4` por defecto, `--spec 0` la desactiva).
- Contexto largo de hasta 1.048.576 tokens, con cache KV opcional en INT8 (`--kv int8`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con hasta 1.048.576 tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola peticion, usando los mixers DeltaProduct para mantener coste lineal en secuencia.
- Asistente de codigo con herramientas: el soporte de `tool_calls` en streaming permite integrarlo en agentes que ejecutan comandos, consultan APIs o editan ficheros en pipelines de desarrollo.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y razonamiento configurable, ajustando `reasoning_effort=low` para respuestas rapidas o `max` para casos complejos.
- Analisis de imagenes en produccion: con `--vision dynamic` puede describir capturas, diagramas o documentos escaneados; en el benchmark del autor, una peticion de imagen a 256K de contexto rindio 106,5 tok/s con `media_ms=353,9`.
- Despliegue en estaciones de trabajo con GPU consumer: al apoyarse en RAM del sistema para los expertos, es viable en equipos con RTX 4080 de 16 GB y 64 GB de RAM, sin necesidad de GPUs de centro de datos.
- Prototipado de agentes multi-paso: el modo de pensamiento con esfuerzo ajustable y la verificacion por MTP permiten iterar sobre tareas de razonamiento encadenado con latencia controlada.
- Evaluacion de modelos MoE de gran escala en local: util para investigadores que quieran medir el comportamiento de un MoE de 95B/A7B en hardware Ada sin acceso a clusters.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad de la cuantizacion y de velocidad en una RTX 4080 de 16 GB con 64 GB de RAM:

| Metrica | Resultado |
|---|---|
| KLD frente a la referencia | 0,00601 |
| Acuerdo top-1 | 97,32% |
| Ratio de perplejidad | 1,00529 |
| Decode a 8K de contexto (`--spec 4`) | 128,4 tok/s en caliente (104,8 en la primera peticion) |
| Decode a 256K de contexto con vision | 115,6 tok/s en caliente (97,7 en la primera peticion) |
| Peticion de imagen a 256K (360x200 PNG, 112 tokens de imagen) | 106,5 tok/s, `media_ms=353,9` |
| Prefill maximo | 1.886 tok/s con prompt de 30.751 tokens (16,3 s) |
| Decode con `--spec 0` a 8K / 256K | 91,0-96,0 tok/s / 88,2-93,9 tok/s |

Las metricas de calidad (KLD, top-1, PPL) proceden de la evaluacion original del pack card de jesdga/Mistral-5-Nano-Basalt y no se reejecutaron en la build Ada. Las cifras de velocidad son mediciones HTTP del endpoint de chat, no una fila completa de `basalt-bench`.

## Requisitos de hardware

- VRAM: el fichero pesa 59,2 GB, por lo que no cabe completo en ninguna GPU consumer; el runtime descarga a RAM del sistema los expertos que no caben en VRAM. Con una RTX 4080 de 16 GB y 64 GB de RAM (unos 51 GiB libres) el modelo funciona completamente desde RAM, sin capa SSD.
- GPU recomendadas: NVIDIA RTX 40 (Ada, sm_89), validado en RTX 4080 de 16 GB. No hay datos de rendimiento en A100, H100 ni otras series.
- GPU consumer: si, en RTX 40 con suficiente RAM del sistema; el autor advierte que el modelo es intensivo en memoria.
- Despliegue: exclusivamente con Basalt-RTX40 (`basalt serve Mistral-5-Nano-Preview-MXFP4.basalt --vision dynamic --max-context 262144`). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128,4 tok/s de decode a 8K y 115,6 tok/s a 256K en RTX 4080; prefill de hasta 1.886 tok/s. La primera peticion tras la carga es mas lenta por el calentamiento de las copias de expertos.
- Opciones utiles: `--kv int8` para cache KV en INT8, `--spec 0` para desactivar la decodificacion especulativa, `--max-context` para fijar la ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Mistral-5-Nano-Basalt-RTX40 | 95B totales, ~7B activos (MoE) | Hasta 1.048.576 tokens | Mistral 5 Ecosystem Open-Weight License | `.basalt` / Basalt-RTX40 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, ~7B activos (MoE) | No disponible | Mistral 5 Ecosystem Open-Weight License | Checkpoint original (BF16/MXFP4) |
| jesdga/Mistral-5-Nano-Basalt | 95B totales, ~7B activos (MoE) | No disponible | Mistral 5 Ecosystem Open-Weight License | Pack Basalt (referencia de calidad) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Basalt-RTX40 y de GPUs Ada (sm_89); no hay soporte documentado para otros runners ni para GPUs de otras arquitecturas.
- Consumo intensivo de memoria: requiere RAM del sistema abundante (del orden de 50 GiB libres en el caso medido) porque los expertos no caben en VRAM.
- La cuantizacion MXFP4 de los expertos introduce una perdida pequena pero no nula (KLD 0,00601, acuerdo top-1 del 97,32%), evaluada solo en el pack original y no reejecutada en esta build.
- El modelo siempre piensa antes de responder, lo que anade tokens de razonamiento y latencia; el esfuerzo se controla con `reasoning_effort`.
- Las peticiones con imagenes se rechazan si no se activa `--vision dynamic`.
- Licencia: es una MIT modificada que exige conservar el aviso; se necesita licencia comercial de Mistral para negocios de Model-as-a-Service y para organizaciones con mas de 1.000 millones de dolares de ingresos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es un checkpoint en estado preview.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Las mediciones de velocidad son puntuales sobre el endpoint HTTP y varian con el calentamiento y la carga del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FahadAlAlawi/Mistral-5-Nano-Basalt-RTX40
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/Basalt-RTX40
- Pack de referencia de calidad: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
