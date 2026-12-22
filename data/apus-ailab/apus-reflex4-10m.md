# apus-ailab/APUS-Reflex4-10M

## Resumen

APUS-Reflex4-10M es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por apus-ailab, construido como un ajuste fino quirurgico sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un MoE disperso de 35B de parametros totales con aproximadamente 3B activos por token (denominacion 35B-A3B), orientado a agentes autonomos locales que necesitan tomar decisiones rapidas y mantener memoria de largo alcance. Su propuesta principal es combinar generacion multimodal general con una cabeza de decision de 64M parametros y un bucle latente de seis ranuras que permite emitir probabilidades calibradas sobre opciones sin generar tokens de cadena de pensamiento.

La innovacion clave es la extension de contexto de 1M nativo a 10M tokens mediante dos mecanismos propietarios: APUS-HASA, un selector de memoria dispersa de rango heterogeneo con cuantizacion APUS-2KV, y APUS-FlashKV, que descarga bloques KV en BF16 a NVMe durante el prefill y los recupera bajo demanda. El modelo declara un promedio de 69.9% en seis benchmarks de contexto largo (posicion numero 1 segun la model card), 81.0% en AA-LCR y 87.4% en GPQA. La licencia es Apache 2.0 y el repositorio ocupa 114.7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (35B-A3B), con cabeza de decision Transformer de 64M y bucle latente de 6 ranuras |
| Parametros totales | 57.240.558.390 (metadatos del Hub); 35B-A3B segun la model card |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 1M nativo, extensible a 10M tokens mediante APUS-HASA y APUS-FlashKV |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la model card menciona BF16 para bloques KV en FlashKV) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE disperso multimodal, y aplica lo que el autor describe como "precision profiling and surgical, layer-targeted optimization" en lugar de un reentrenamiento completo. Se entrenan proyecciones de decision especificas en las capas superiores (28-39), una cabeza de decision Transformer de 64M parametros con un bucle latente de seis ranuras, y un selector de memoria dispersa APUS-2KV de rango heterogeneo en todas las capas de atencion global. Esta aproximacion preserva las capacidades generales de razonamiento, multimodalidad y codigo del modelo base mientras anade decisiones probabilisticas instantaneas y memoria de 10M tokens.

El bucle latente de seis ranuras permite revisar evidencia y recalcular puntuaciones en hasta tres profundidades (T1, T2, T3) sin emitir tokens de razonamiento: con depth=1 la puntuacion es inmediata, y con depth=2 o 3 la cabeza de decision usa las ranuras para actualizar los scores. El servicio por defecto usa depth=3. En cuanto a la memoria, APUS-HASA identifica historial relevante de forma independiente por cada cabeza KV, y APUS-FlashKV escribe bloques KV en BF16 a NVMe durante el prefill, consultando primero la cache en RAM y recuperando de SSD los bloques ausentes. A longitud maxima, esto evita que unos 200 GiB de datos KV deban residir integramente en VRAM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: recibe texto, una captura de pantalla o seis fotogramas visuales ordenados y produce respuestas en texto.
- Decisiones instantaneas: la cabeza de 64M parametros selecciona una opcion y devuelve probabilidades calibradas en una sola pasada, sin tokens de cadena de pensamiento.
- Razonamiento latente: el bucle de seis ranuras revisa evidencia y recalcula puntuaciones en T2 y T3.
- Decisiones multimodales: el modulo de decision compartido puntua texto, una captura o seis fotogramas ordenados.
- Memoria escalable: recuperacion de evidencia en contextos de texto de hasta 10M tokens mediante APUS-HASA y APUS-FlashKV.
- Generacion general: seguir instrucciones, responder preguntas y escribir codigo con el backbone multimodal compartido.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: orientado a agentes autonomos locales segun la model card, aunque sin detalles tecnicos de integracion.
- Modo thinking: no aplica; el diseno evita explicitamente los tokens de razonamiento en las decisiones.

## Casos de uso

- Agentes autonomos locales: el modelo esta disenado para ejecutarse en local y decidir entre opciones de accion en una sola pasada probabilistica, lo que reduce latencia frente a enfoques que generan cadenas de pensamiento completas antes de actuar.
- Analisis de documentos extensos: con hasta 10M tokens de contexto via APUS-HASA y FlashKV, permite responder preguntas sobre corpus muy largos (contractos, expedientes, bases de codigo) recuperando evidencia distante sin truncar el material.
- Revision de interfaces y capturas: al aceptar una captura de pantalla como entrada, puede evaluar estados de UI y emitir decisiones o puntuaciones sobre opciones de diseno o diagnostico visual.
- Analisis de video mediante fotogramas: la entrada de seis fotogramas ordenados permite clasificar o decidir sobre secuencias visuales cortas (deteccion de eventos, evaluacion de progreso de tareas).
- Evaluacion de calidad y enrutamiento: la cabeza de decision devuelve probabilidades calibradas, util para enrutar peticiones, puntuar respuestas candidatas o seleccionar entre alternativas en pipelines de generacion.
- Asistencia a la programacion: el backbone heredado de Qwen4-35B-A3B mantiene capacidades de generacion de codigo y resolucion de problemas de software, segun los benchmarks de DeepSWE v1.1 reportados.
- Razonamiento cientifico y de opcion multiple: con 87.4% en GPQA segun la model card, es adecuado para tareas de preguntas y respuestas de dominio cientifico con opciones cerradas.

## Benchmarks y rendimiento

Los datos disponibles en la model card se presentan como graficas e imagenes, no como tablas numericas completas. Los valores explicitos citados en el texto son:

| Benchmark | Resultado | Notas |
|---|---|---|
| Promedio de 6 benchmarks de contexto largo | 69.9% | Posicion numero 1 segun la model card; media con igual peso de seis pruebas |
| AA-LCR | 81.0% | Razonamiento de contexto largo |
| GPQA-Diamond | 87.4% | Razonamiento cientifico |
| CharXiv RQ | No disponible (solo grafica) | Comprension multimodal |
| VideoIndex 224K | No disponible (solo grafica) | Memoria de video |
| DeepSWE v1.1 | No disponible (solo grafica) | Ingenieria de software |
| Evaluacion pareada 1:1 de productividad, agentes y codigo | No disponible (solo grafica) | Ocho benchmarks pareados |

No se han publicado en la informacion disponible los valores numericos de MMLU, HumanEval, GSM8K ni del resto de pruebas incluidas en las graficas.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica un minimo de 96 GB o mas de GPU para el inicio rapido. Con 57.240.558.390 parametros en safetensors y un repositorio de 114.7 GB, la inferencia en BF16 requiere del orden de 115 GB de VRAM mas overhead; las cuantizaciones reducidas no estan documentadas.
- GPU recomendadas: no se especifican modelos concretos; 96 GB o mas apunta a soluciones como H100 80GB en configuracion multi-GPU, A100 80GB en pares, o GPUs con 96 GB (por ejemplo, series profesionales de gran memoria).
- Cabe en GPU de consumo: no con los requisitos indicados (96 GB o mas). No hay datos sobre cuantizacion a 4 bits que permita reducir a una RTX 4090 (24 GB).
- Opciones de despliegue: la model card menciona que la descarga incluye los pesos y el runtime de servicio; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Memoria KV: a longitud maxima de 10M tokens, APUS-FlashKV mantiene unos 200 GiB de datos KV fuera de la GPU, en NVMe, con cache en RAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Longitud de generacion por defecto: 8.192 tokens para generacion corta y decisiones nativas, configurable hasta 65.536.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| APUS-Reflex4-10M | 57,2B totales (35B-A3B MoE) | 1M nativo, 10M con APUS-HASA/FlashKV | Apache 2.0 | Hugging Face (apus-ailab) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B MoE | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos de la misma categoria (agentes multimodales MoE de ~35B activos) no puede completarse con la informacion proporcionada: solo se conoce el modelo base Qwen/Qwen4-35B-A3B, del que no se detallan especificaciones en la documentacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre Qwen4-35B-A3B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se cuantifica; la model card advierte que "additional passes can change correct answers to incorrect ones", es decir, que profundidades mayores en el bucle latente pueden degradar respuestas correctas.
- Limitaciones de contexto: los 10M tokens aplican solo a preguntas sobre documentos y decisiones largas en modo texto; cada peticion arranca con contexto nuevo (sin persistencia entre peticiones). La calidad de recuperacion depende del documento y la tarea.
- Contexto nativo y generacion: las decisiones nativas y la generacion corta usan por defecto 8.192 tokens, configurables hasta 65.536.
- Idiomas: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B, no detalladas en la informacion disponible.
- Caveats de produccion: el despliegue exige 96 GB o mas de GPU y, para 10M de contexto, almacenamiento NVMe con unos 200 GiB de datos KV; el runtime de servicio es propietario y no se documentan integraciones con servidores de inferencia estandar.
- Madurez: el modelo se publico en diciembre de 2026 con 0 descargas y 12 likes en el momento de la consulta, lo que sugiere una adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/apus-ailab/APUS-Reflex4-10M
- README en chino: https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/README_zh.md
- Guia de despliegue y API: https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/docs/GUIDE.md
- Licencia: https://huggingface.co/apus-ailab/APUS-Reflex4-10M/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Los resultados de busqueda web sobre "Apus" corresponden a un genero de aves (Apus apus), a un centro de fauna salvaje y a entidades sagradas andinas, y no guardan relacion con el modelo.
