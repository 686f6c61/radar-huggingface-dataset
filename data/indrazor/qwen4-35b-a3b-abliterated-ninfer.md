# indrazor/Qwen4-35B-A3B-abliterated-NInfer

## Resumen
Qwen4-35B-A3B-abliterated-NInfer es un artefacto nativo de NInfer v3 publicado por el usuario indrazor, derivado de orcarouter/Qwen4-35B-A3B-abliterated, que a su vez parte de Qwen/Qwen4-35B-A3B. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, atencion hibrida (lineal y dispersa), cabeza MTP integrada y una tabla de embeddings n-gram de 20B. La conversion esta optimizada para NInfer-volta, el port a sm_70 de NInfer que ejecuta el modelo en una unica Tesla V100 de 32 GB.

La variante "abliterated" elimina el mecanismo de rechazo del modelo original proyectando un subespacio de rechazo tridimensional estimado a partir de las activaciones del propio modelo, sin reentrenamiento. El resultado es un modelo con alineacion de seguridad muy reducida: segun las mediciones del autor original, la tasa de rechazo ante prompts daninos cae del 91,9 % al 7,2 %, mientras que el exceso de rechazo en prompts benignos baja del 4,4 % al 1,2 % y los benchmarks de capacidad se mantienen dentro del intervalo de confianza del 95 %.

Es relevante ahora porque demuestra una via practica para ejecutar un MoE multimodal de 35B con cuantizacion nvfp4/fp8/nf4 sobre hardware Volta sin tensor cores de FP4/FP8, usando decodificacion especulativa DFlash2 y colocacion de la tabla PLE en host. El artefacto pesa 34,2 GB repartidos en dos ficheros y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion hibrida lineal (GDN) y dispersa (QSA), cabeza MTP integrada, tabla de embeddings n-gram PLE de 20B y torre de vision ViT de 27 capas |
| Parametros totales | 35B (denominacion del modelo; no se detalla el desglose exacto) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 184.320 tokens en la configuracion de ejemplo (`--max-context 184320`) |
| Tipos de cuantizacion | nvfp4 (expertos MoE enrutados), fp8_e4m3fn con escala por fila, nf4_g16_e4m3fn (tabla PLE), q8_g32_fp16 (drafter DFlash2), q4/q5/q6_g64_fp16 (encoder de vision), bf16/fp32/int32 (norms, routers, controles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer` partido en dos ficheros: 32.000.000.000 y 2.205.638.660 bytes) |

## Arquitectura y entrenamiento
El modelo es un transformer MoE con 40 bancos de expertos enrutados principales mas 1 banco MTP, atencion hibrida que combina capas de atencion lineal (GDN) con atencion dispersa (QSA), y una cabeza de prediccion multi-token (MTP) integrada. Incluye ademas una tabla de embeddings n-gram PLE de 10 millones de filas y unos 10,7 GiB, almacenada en 128 fragmentos paginados, y una torre de vision de 27 capas ViT para entrada image-text-to-text. El inventario del artefacto comprende 1.361 objetos, 1.354 tensores, 7 recursos (tokenizer, plantilla de chat, configuracion de generacion, configuraciones de procesador de imagen y video, controles de hash PLE), 1.663 bindings y 1.096 usos, con una forma byte a byte identica a la conversion estandar de Qwen4.

La ablacion se realizo sin entrenamiento: el autor original estima un subespacio de rechazo tridimensional a partir de las activaciones del modelo y lo proyecta fuera de todos los pesos que escriben en el flujo de trabajo (salidas de atencion y atencion lineal, proyecciones de salida de expertos enrutados y compartidos, proyeccion de valor de los embeddings n-gram, embedding de tokens y cabeza MTP). La torre de vision no se modifica. La conversion a NInfer usa la receta `qwen4_35b_a3b_a16`, que mantiene los pesos codificados identicos a la receta estandar pero cambia el permiso de activacion de los expertos enrutados de `AllowA4` a `A16Only`, ya que la V100 carece de tensor cores FP4/FP8 y la ruta W4A4 es inalcanzable. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 184.320 tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; no se detallan benchmarks especificos).
- Procesamiento multimodal image-text-to-text mediante torre de vision ViT de 27 capas, con soporte de configuraciones de procesador de imagen y video.
- Decodificacion especulativa mediante drafter DFlash2 de 5 capas con ventana deslizante `W=2048` y hasta 7 tokens de borrador (`--draft-tokens 7`).
- Prediccion multi-token (MTP) integrada como cabeza adicional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Ejecucion en hardware Volta (`sm_70`) con cuantizacion nvfp4/fp8/nf4 y colocacion de la tabla PLE en host.

## Casos de uso
- Investigacion en interpretabilidad y mecanismos de rechazo: el modelo permite estudiar como se representa y suprime el rechazo en un MoE de 35B, comparando activaciones antes y despues de la proyeccion del subespacio, gracias a que la ablacion no altera la arquitectura ni los benchmarks de capacidad.
- Red teaming y evaluacion de robustez: con una tasa de rechazo del 7,2 % ante prompts daninos, sirve para generar conjuntos de prompts adversarios y medir la eficacia de capas de moderacion externas antes de desplegar modelos en produccion.
- Despliegue en infraestructura Volta existente: granjas con Tesla V100 de 32 GB pueden ejecutar un MoE multimodal de 35B con contexto de 184.320 tokens y concurrencia 3 usando NInfer-volta, sin necesidad de migrar a GPU con tensor cores FP4/FP8.
- Procesamiento de documentos largos con imagen y texto: la ventana de 184.320 tokens y la torre de vision permiten analizar informes extensos con figuras, tablas escaneadas y texto asociado en una sola pasada.
- Generacion asistida con decodificacion especulativa: el drafter DFlash2 con `K=7` y la cabeza MTP reducen la latencia de generacion en entornos de un solo usuario o baja concurrencia, adecuado para prototipado interactivo.
- Evaluacion comparativa de cuantizaciones: el artefacto permite medir el impacto de nvfp4 en expertos, fp8 en lineales y nf4 en la tabla PLE sobre la calidad de salida frente al modelo base sin cuantizar.
- Investigacion academica sobre alineacion: util para estudiar la relacion entre exceso de rechazo (1,2 % tras ablacion frente a 4,4 % original) y utilidad en tareas benignas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor original solo reporta metricas de rechazo:

| Metrica | Modelo original | Modelo abliterated |
|---|---|---|
| Rechazo ante prompts daninos | 91,9 % | 7,2 % |
| Exceso de rechazo en prompts benignos | 4,4 % | 1,2 % |
| Benchmarks de capacidad | referencia | sin cambios dentro del IC del 95 % |

La model card menciona mediciones realizadas en el host de conversion (V100-32GB unica, relojes de fabrica, limite de 180 W, DFlash2 `K=7`, vision activada), pero la tabla de resultados aparece truncada en la informacion proporcionada, por lo que no se incluyen cifras de latencia o throughput.

## Requisitos de hardware
- VRAM estimada para inferencia: el artefacto completo ocupa 34,2 GB en disco; la configuracion de referencia reserva 1 GiB para el presupuesto de memoria de vision y coloca la tabla PLE (~10,7 GiB) en host (`--ple-placement host`), lo que permite encajar el modelo en una V100 de 32 GB.
- GPU recomendadas: Tesla V100 de 32 GB (unica GPU soportada por NInfer-volta, `sm_70`); no se documenta soporte para A100, H100 ni RTX 4090 en esta conversion.
- Cabe en consumer GPU: no disponible; el requisito de 32 GB de VRAM y el soporte exclusivo de `sm_70` lo excluyen de GPUs consumer habituales.
- Opciones de despliegue: NInfer-volta con el preset `v100-release` y el binario `ninfer-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Parametros de ejecucion de referencia: `--max-context 184320 --kv-dtype fp8 --linear-state-dtype fp32 --prefill-chunk 4096 --max-concurrency 3 --cuda-graph --spec dflash2 --draft-tokens 7 --proposal-head full --host-cache-capacity 0B --vision --vision-memory-budget 1GiB --pending-timeout 600s`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (la tabla de mediciones del host de conversion aparece truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| indrazor/Qwen4-35B-A3B-abliterated-NInfer | 35B totales / ~3B activos | 184.320 tokens (config. de ejemplo) | Apache 2.0 | Hugging Face, formato NInfer v3 | Conversion para V100 sm_70, ablacion sin reentrenamiento |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base de esta conversion, sin cuantizar para NInfer |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo original con alineacion de seguridad intacta (91,9 % de rechazo) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La alineacion de seguridad esta sustancialmente reducida: el modelo cumplira muchas solicitudes daninas, poco eticas, ofensivas o ilegales que el Qwen4-35B-A3B original rechazaria (tasa de rechazo del 7,2 % frente al 91,9 %).
- El autor original declara que se publica estrictamente para investigacion legitima (interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez) y exige anadir capas propias de seguridad, moderacion y prevencion de abuso antes de cualquier despliegue.
- La licencia Apache 2.0 gobierna la redistribucion de los pesos, pero la declaracion de intencion del autor original se transmite sin modificar y no otorga derechos adicionales.
- La conversion es solo un cambio de formato: no aporta garantias ni derechos mas alla de los del modelo base.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible.
- No se detallan los idiomas soportados ni limitaciones de contexto o idioma.
- El soporte de hardware esta restringido a Tesla V100 de 32 GB (`sm_70`) mediante NInfer-volta; no hay rutas de despliegue alternativas documentadas.
- El artefacto esta partido en dos ficheros y requiere mantener ambos en el mismo directorio; el loader resuelve el `.part-0001` automaticamente a partir del registro del fichero de entrada.
- La ruta W4A4 no esta disponible en esta conversion (`A16Only`), por lo que no se aprovechan tensor cores FP4/FP8 inexistentes en Volta.
- Las salidas del modelo no reflejan las opiniones de los uploaders, de OrcaRouter ni del equipo de Qwen.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/indrazor/Qwen4-35B-A3B-abliterated-NInfer
- Modelo base (abliterated): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-volta: https://github.com/drcain1/ninfer-volta
- Instrucciones de compilacion de NInfer-volta: https://github.com/drcain1/ninfer-volta#build
