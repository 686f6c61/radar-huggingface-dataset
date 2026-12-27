# firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA

## Resumen

Muse-Glimmer-1.5-30B-INT4-HIA es un paquete de pesos cuantizados a INT4 del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado por el usuario firelzrd, orientado a ejecutar atencion dispersa sin entrenamiento (HIA, Hierarchical Indexed Attention) en contextos largos. El repositorio no modifica los pesos: contiene copias exactas de `meta-models/Muse-Glimmer-1.5-30B-INT4` y de su borrador especulativo DFlash-2 (`INT4-assistant`), y la ganancia de rendimiento proviene del motor (vLLM o Gufo), no del modelo.

El objetivo es mitigar el coste cuadratico de la atencion en ventanas de hasta un millon de tokens. Segun las mediciones del autor, con HIA activado el paso de decodificacion en vLLM sobre dos RTX 3090 a 1.039k tokens baja de 67,8 ms a 27,1 ms, y el throughput de prompt sube de 800 a 2.218 tokens/s. Es relevante ahora porque demuestra que es posible servir contextos de un millon de tokens en hardware consumer de gama alta (dos RTX 3090) o en un chip integrado como el Radeon 8060S de Strix Halo, sin reentrenar ni modificar el modelo.

El pipeline declarado es image-text-to-text (modelo con codificador de vision), el tamano del repositorio es de 17,8 GB y la licencia es Apache 2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (image-text-to-text) con cuantizacion INT4 y atencion dispersa jerarquica HIA aplicada en el motor; arquitectura interna del transformer no disponible |
| Parametros totales | 30B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.039k tokens medidos en vLLM; 262.144 tokens configurados en el ejemplo de Gufo |
| Tipos de cuantizacion | INT4 (pesos del modelo base); el codificador de vision se convierte a bf16 en el script de vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluido en `INT4/`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, atencion, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO). Lo que si documenta el repositorio es el mecanismo de inferencia: HIA (Hierarchical Indexed Attention), una atencion dispersa jerarquica y sin entrenamiento que se ejecuta en el motor de inferencia. El paquete incluye dos carpetas: `INT4` (copia de `meta-models/Muse-Glimmer-1.5-30B-INT4`, revision `a40eef9`) y `INT4-assistant`, un borrador DFlash-2 para decodificacion especulativa (copia de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, revision `1966a87`).

La integracion con HIA se ofrece por dos vias: una rama `hia-vllm` del repositorio `github.com/firelzrd/hiattn`, basada en el proyecto Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090, y una rama `hia-gufo` de la extension de Muse Glimmer para Gufo. Los pesos son identicos a los de Meta; el autor atribuye el modelo, la cuantizacion y el borrador a sus creadores originales. La decodificacion especulativa verifica hasta 15 tokens redactados por paso.

## Capacidades

- Generacion de texto y procesamiento de imagen y texto (pipeline image-text-to-text).
- Contextos extremadamente largos: hasta 1.039k tokens medidos con vLLM y HIA.
- Decodificacion especulativa mediante el borrador DFlash-2 incluido en `INT4-assistant`.
- Atencion dispersa jerarquica (HIA) activada por variable de entorno en vLLM (`HIA=1`) o por parametros en Gufo (`MUSE_GLIMMER_HIA`, `MUSE_GLIMMER_HIA_PROMPT`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con ventanas de hasta ~1M de tokens en dos RTX 3090, el modelo puede procesar bases de codigo o manuales completos en una sola pasada; HIA reduce el coste del paso de decodificacion de 67,8 ms a 27,1 ms a 1.039k tokens.
- RAG de altisima fidelidad: al admitir contextos de cientos de miles de tokens, se pueden inyectar decenas de documentos completos sin troceado agresivo, lo que evita perdida de informacion en la recuperacion.
- Serverless local sobre hardware consumer: el ejemplo oficial de vLLM usa dos RTX 3090, una configuracion asequible frente a nodos con A100/H100.
- Despliegue en equipos con memoria unificada: la rama `hia-gufo` permite servir el modelo con contexto de 262.144 tokens en un Radeon 8060S (Strix Halo), util para portatiles o mini-PC con GPU integrada.
- Procesamiento de imagenes y texto combinados: al ser un modelo image-text-to-text, sirve para tareas de descripcion de imagenes o preguntas sobre capturas y documentos escaneados; el autor advierte que HIA solo se ha probado con texto, no con imagenes.
- Evaluacion e investigacion de atencion dispersa: el repositorio permite comparar directamente atencion completa frente a HIA en el mismo modelo, con metricas de recuperacion de codigos ocultos (60/60 con HIA frente a 58/60 con atencion completa).

## Benchmarks y rendimiento

Datos medidos por el autor con decodificacion especulativa (cada paso verifica hasta 15 tokens redactados):

| Motor, GPU | Contexto | Paso, atencion completa | Paso, HIA | Prompt, atencion completa | Prompt, HIA |
|---|---|---|---|---|---|
| vLLM, dos RTX 3090 | 500k | 44,4 ms | 25,9 ms | 1.291 tokens/s | 2.387 tokens/s |
| vLLM, dos RTX 3090 | 1.039k | 67,8 ms | 27,1 ms | 800 tokens/s | 2.218 tokens/s |
| Gufo, Radeon 8060S | 241k | 108,7 ms | 85,3 ms | 372 tokens/s | 559 tokens/s |

Precision en la recuperacion de codigos ocultos:

| Prueba | Atencion completa | HIA |
|---|---|---|
| vLLM, 500k | 60/60 | 60/60 |
| vLLM, 1.039k | 58/60 | 60/60 |
| Gufo, 241k | 60/60 | 60/60 |

Notas del autor: la atencion completa de vLLM es una version cuyo kernel int8 se optimizo previamente, no la de serie; a unos 100k tokens la diferencia en vLLM es pequena y en Gufo a 85k el paso solo se acorta un 2-3 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 17,8 GB en INT4, por lo que la inferencia necesita del orden de 18-20 GB de memoria mas el contexto y las reservas del motor; para contextos de 1M la cache KV puede crecer notablemente (el autor señala que es ahi donde HIA aporta ganancia).
- GPU recomendadas: dos RTX 3090 (24 GB cada una) segun el script oficial de vLLM; Radeon 8060S (Strix Halo) para Gufo.
- Cabe en GPU consumer: si, en dos RTX 3090; una unica GPU de 24 GB no esta documentada.
- Opciones de despliegue: vLLM (rama `hia-vllm`), Gufo (rama `hia-gufo`); llama.cpp, Ollama y TGI no aparecen documentados.
- Latencia y throughput: 25,9-27,1 ms por paso en vLLM con dos RTX 3090; 2.218-2.387 tokens/s de prompt a 500k-1.039k; 85,3 ms por paso y 559 tokens/s de prompt en Gufo con 241k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en contexto largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-HIA | 30B | hasta 1.039k (vLLM) | 27,1 ms/paso a 1.039k; 2.218 tok/s prompt | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B | segun configuracion del modelo | base del paquete; atencion completa | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 (pesos, sin HIA) | 30B | no disponible | atencion completa: 67,8 ms/paso a 1.039k | Apache 2.0 | Hugging Face |
| Otros modelos de 30B con contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es con sus propios repositorio base y predecesores, ya que no hay datos de modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- HIA es una aproximacion: las respuestas pueden diferir de las obtenidas con atencion completa.
- Las pruebas publicadas son solo con texto; no se ha comprobado el comportamiento con imagenes bajo HIA.
- Las ganancias son pequenas en contextos moderados (unos 100k en vLLM, 2-3 % en Gufo a 85k), donde la atencion completa apenas penaliza.
- El rendimiento medido depende de cuantos tokens redactados acepta la decodificacion especulativa en cada paso.
- La comparacion en vLLM usa un kernel int8 mejorado a proposito como linea base; no es el rendimiento de serie.
- Sesgos: no disponible.
- Riesgo de alucinacion: no disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Uso comercial: permitido bajo Apache 2.0, pero se incluye `INT4/USAGE_POLICY.md` de Meta que conviene revisar antes de desplegar.
- El autor no ha creado los pesos ni la cuantizacion: el soporte y las incidencias sobre el modelo corresponden a Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/firelzrd/Muse-Glimmer-1.5-30B-INT4-HIA
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Repositorio HIA: https://github.com/firelzrd/hiattn
- Base de la rama vLLM: https://github.com/tonyd2wild/Muse-Glimmer-1.5-30B-vLLM-2x-RTX3090
- Extension de Gufo: https://github.com/franzmoca/muse-glimmer-gufo-extension
