# Lokai-Sovereign/DeepSeek-V4.1-Flash-1214-MLF

## Resumen

DeepSeek-V4.1-Flash-1214-MLF es un reempaquetado experimental del modelo Mixture-of-Experts DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por Lokai-Sovereign el 30 de diciembre de 2026. No introduce ningún entrenamiento ni cuantización adicional: conserva byte a byte los 96.085 tensores originales (incluidos 266 de visión) en su precisión mixta publicada (expertos en FP4 y proyecciones en FP8) y los redistribuye en 48 volúmenes ZIP64 que un motor propio de Lokai lee directamente desde disco, sin desempaquetar.

El paquete pesa 510,3 GB (510.286.023.000 bytes de payload antes del empaquetado MLF) e incluye únicamente los pesos: se distribuye con licencia MIT heredada del modelo base, sin datasets ni código de entrenamiento públicos en esta ficha. Su interés ahora es logístico: un reenvasado de este tipo permite ejecutar un MoE de más de 500 GB sobre hardware modesto (el autor midió una ejecución híbrida CPU/GPU con una sola RTX 3090 y 187 GiB de RAM) siempre que se disponga de almacenamiento local rápido y se use el runner específico.

Las capacidades reales que expone este reempaquetado son de generación y conversación de texto: el runner suministrado es solo de texto y no ejecuta los tensores de visión ni de draft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, según los tags y la composición de tensores publicada; detalle de capas y atención no disponible |
| Parametros totales | No disponible en número de parámetros (se conoce el tamaño de los pesos: 510,3 GB en el repositorio, 510.286.023.000 bytes de payload) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta nativa: expertos en FP4, proyecciones en FP8, escalas y resto de tensores tal cual se publicaron. Sin cuantización adicional en este repack |
| Idiomas soportados | No disponible |
| Licencia | MIT (la del upstream, incluida en el repo) |
| Formato de pesos | 48 volúmenes ZIP64 en formato MLF; no safetensors, GGUF ni transformable en loader estándar. Requiere el lector propio de Lokai |

## Arquitectura y entrenamiento

El repack parte de DeepSeek-V4.1-Flash-1214, un modelo MoE ya publicado en precisión mixta, y no altera ni su arquitectura ni su entrenamiento. Lokai conserva los expertos en FP4 y las proyecciones en FP8, junto con escalas y el resto de tensores, y verifica que el contenido coincide a nivel de byte con el origen en todos los 96.085 tensores, de los cuales 266 corresponden a visión. En el repositorio se conservan además los tensores de draft (probablemente para decodificación especulativa), aunque el runner de texto no los ejecuta. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, RLHF, DPO ni sobre innovaciones internas de atención o predicción.

La única pieza ejecutable es el runner adjunto (Lokai-DeepSeek-Runner.zip, SHA-256 `b26e7c9085b80f73599190e7cf5f721f21ce4d964362f41ae6d7f4709f302cce`), una aplicación de inferencia de texto independiente con su propia licencia, distinta de la de los pesos. El índice del paquete (`INDEX_SHA256=c6dbe2a4d2478a48cd184dbc3e648a7c3829d5f476a77c5030d81307dbf3b5d7`) liga metadatos, SHA-256 por volumen y hash de cada tensor. El autor midió una ejecución sobre Linux con dos Xeon, 187 GiB de RAM, almacenamiento local rápido y una RTX 3090: lectura de capas de texto en CPU y GPU a la vez, 20 workers con un hilo BLAS por worker, mapeo compartido, expertos enrutados mapeados, prefill de 48, 12 partes de cabeza de salida, 2 partes de expertos enrutados y un presupuesto CUDA de 9 GiB (no es el uso total de memoria). Con un prompt de planificación de entregas de 67 filas, ambas ejecuciones reprodujeron los IDs de token y el digest de enrutamiento de expertos de la ejecución original en safetensors. El autor advierte que eso valida una tarea y una representación de almacenamiento, no la calidad general ni la longitud máxima de contexto, y que el estado de la caché de archivos y la velocidad del disco influyen.

## Capacidades

- Generación de texto autoregresiva y registro conversacional, según el `pipeline_tag` y los tags del repositorio.
- Razonamiento y generación de código en sentido amplio a través del modelo base; no hay evaluación publicada en este repack.
- Expertos enrutados en FP4 y proyecciones FP8 que permiten ejecutar el MoE con un presupuesto CUDA reducido (9 GiB en la prueba del autor) y el resto en CPU y memoria de sistema.
- Verificación criptográfica del paquete: índice con SHA-256 por volumen y por tensor, y comprobación completa de los 96.085 payloads.
- Reutilización del estado presente en el base (los tensores de visión y draft siguen en el archivo) está fuera del alcance del runner de texto: no hay ejecución de visión ni de decodificación especulativa.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso y modo de razonamiento (etiquetas think): no disponibles en la información proporcionada.
- Multilingüe: no disponible.

## Casos de uso

- Evaluación de reempaquetados de gran escala: un investigador puede descargar el repo y servir DeepSeek-V4.1-Flash-1214 en precisión original sin necesitar un segundo copia descomprimida de 510 GB ni los safetensors del upstream, comparando con el runner de Lokai los mismos IDs de token y digest de enrutamiento que obtuvo con el formato original.
- Despliegue de un MoE de 510 GB en un nodo sin GPUs de gran VRAM: con el runner de Lokai y un presupuesto CUDA de 9 GiB sobre una RTX 3090 (como en la prueba del autor) más 187 GiB de RAM de sistema, es posible ejecutar capas de texto razonando sobre el límite de memoria de la CPU.
- Replicación de resultados en entornos con validación de integridad: el índice que liga SHA-256 por volumen y por tensor permite auditar una descarga de 48 volúmenes antes de ejecutarla, útil en labs con requerimientos de trazabilidad de pesos.
- Prototipado de prompts conversacionales y de planificación: los prompts de generar textos largos e instrucciones de proceso (el autor probó un prompt de planificación de entregas de 67 filas) sirven como punto de partida para tareas de redacción estructurada y razonamiento sobre texto.
- Archivo y transporte de un modelo base en un formato compacto y verificable: mantener el paquete en 48 volúmenes ZIP64 con lectura directa simplifica la distribución en clústeres internos con almacenamiento local rápido.
- Banco de pruebas para motores de inferencia de código abierto: al fijar la representación de pesos y el digest de enrutamiento, el paquete se convierte en referencia para comparar ruteo de expertos, estrategias de prefill (tile 48 en la prueba) y reparto CPU/GPU entre implementaciones.
- Base para desarrollos de visión futuros: los 266 tensores de visión están presentes y verificados, de modo que un runner futuro podría habilitar capacidades multimodales sin volver a descargar los pesos (hoy no ejecutables).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única evaluación descrita por el autor es de equivalencia: un prompt de planificación (67 filas) reproduce los token IDs y el digest de enrutamiento de expertos del safetensors original, con dos ejecuciones medidas del archivo reempaquetado. No se publican cifras de calidad, latencia ni throughput.

## Requisitos de hardware

- Almacenamiento: 510,3 GB de pesos en 48 volúmenes ZIP64; el autor recomienda almacenamiento local rápido. No hace falta una copia descomprimida adicional.
- Host: 64 bits; la prueba medida usó Linux, dos Xeon, 187 GiB de memoria de sistema y una RTX 3090.
- VRAM: 9 GiB de presupuesto CUDA medidos en la configuración del autor, con capas de texto repartidas entre CPU y GPU. Ese presupuesto no equivale al uso total de memoria; el resto de los pesos se mapea en memoria de sistema.
- Configuración medida: 20 workers con un hilo BLAS cada uno, mapeo compartido, expertos enrutados mapeados, prefill tile 48, 12 partes de cabeza de salida y 2 partes de expertos enrutados.
- Cabe en GPU consumer: sí, con la estrategia híbrida descrita sobre una RTX 3090; también existe soporte de ejecución solo CPU en el runner.
- Opciones de despliegue: únicamente el runner de Lokai (Lokai-DeepSeek-Runner.zip, release lokai-deepseek-2026.12.30.1, con licencia independiente). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni loaders de Transformers.
- Latencia y throughput: no disponibles. El autor advierte que la velocidad depende del estado de la caché de archivos y de la velocidad del almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de pesos | Licencia | Formato de distribucion | Evaluacion publicada |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLF (este repo) | No disponible (510,3 GB) | No disponible | FP4 expertos / FP8 proyecciones | MIT | 48 volúmenes ZIP64 MLF, lector propio | Solo equivalencia con el safetensors original en una tarea |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (upstream) | No disponible | No disponible | FP4 expertos / FP8 proyecciones | MIT | Safetensors (revisión 1589ebaa...) | No disponible en esta ficha |
| Otros reempaquetados cuantizados (gguf, AWQ, GPTQ) del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables adicionales dentro de la información proporcionada; la diferencia principal del repack de Lokai frente al upstream es el formato de almacenamiento y el motor de ejecución, no el contenido numérico de los pesos.

## Limitaciones y advertencias

- Es un reempaquetado por Lokai, no un modelo nuevo de DeepSeek; la calidad de salida depende exclusivamente del modelo base y este repo no la evalúa.
- Los tensores de visión y de draft están presentes pero el runner de texto no los ejecuta: no hay capacidades multimodales ni decodificación especulativa operativas.
- Restricciones de formato: no es compatible con loaders de Transformers ni con inferencia estándar de safetensors; requiere el lector propio y su licencia separada de los pesos.
- Integridad: la verificación lee los 48 volúmenes completos; omitirla o usar un snapshot generado de GitHub en lugar del runner adjunto invalida la ejecución, según el autor.
- Memoria y disco: el presupuesto CUDA de 9 GiB no cubre el total de memoria; se necesita un host de 64 bits con almacenamiento rápido y memoria de sistema abundante (187 GiB en la prueba).
- La única validación de calidad publicada es una tarea de planificación de 67 filas; no hay datos sobre contexto máximo, idiomas soportados, sesgos, alucinación ni tool calling.
- Longitud de contexto, idiomas y parámetros activos no disponibles: imposible dimensionar costes de inferencia con precisión desde esta ficha.
- Licencia MIT para los pesos, pero el runner tiene licencia propia: revisar sus términos antes de uso comercial.
- Repositorio recién creado (30 de diciembre de 2026), sin descargas ni likes: no existe evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lokai-Sovereign/DeepSeek-V4.1-Flash-1214-MLF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del upstream citada por el autor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runner de Lokai (release): https://github.com/Lokai-io/lokai-engine/releases/tag/lokai-deepseek-2026.12.30.1
- Licencia MIT incluida en el repo: https://huggingface.co/Lokai-Sovereign/DeepSeek-V4.1-Flash-1214-MLF/blob/main/LICENSE
