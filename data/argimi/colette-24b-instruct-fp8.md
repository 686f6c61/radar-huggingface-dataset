# argimi/Colette-24B-Instruct-FP8

## Resumen

Colette-24B-Instruct-FP8 es un ajuste fino del modelo Mistral Small 3.2 24B Instruct (version 2506) desarrollado por Mistral AI en el marco del consorcio ArGiMi, que reune a Artefact, la Bibliothèque nationale de France (BnF), Giskard, INA y Mistral AI. El modelo esta especializado en la correccion posterior de transcripciones OCR de documentos historicos en frances, manteniendo al mismo tiempo las capacidades generales del modelo base.

Se distribuye en dos variantes de pesos: BF16 (argimi/Colette-24B-Instruct) y FP8 (este repositorio). La version FP8 ocupa 24,9 GB en el repositorio y esta pensada para su despliegue con vLLM. El modelo es solo de texto: corrige transcripciones OCR, no procesa imagenes de paginas.

La relevancia actual del modelo radica en su rendimiento especializado: reduce la proporcion de muestras degradadas en correccion OCR del 26,3% al 8,9% respecto al modelo base, y el sistema basado en Colette gano la competicion ICDAR 2026 HIPE-OCRepair con un cMER global de 0,0050. Ademas, mejora el seguimiento de instrucciones (IFScale pasa de 37,47% a 56,07%) manteniendo el conocimiento general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Mistral Small 3.2 24B Instruct) |
| Parametros totales | 24B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens (hasta 131.072 en configuracion completa) |
| Tipos de cuantizacion | FP8 (este repo), BF16 (repo argimi/Colette-24B-Instruct) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para vLLM (carga con --load-format mistral); repo de 24,9 GB |

## Arquitectura y entrenamiento

Colette parte de Mistral Small 3.2 24B Instruct (2506) y se obtiene mediante ajuste fino supervisado sobre datos de la BnF y datos adicionales proporcionados por Artefact. No se utilizaron datos de INA para el entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal no es arquitectonica sino de especializacion: el ajuste se orienta a dos ejes, la correccion de errores OCR en documentos historicos (preservando ortografia historica, formas arcaicas y puntuacion) y el seguimiento preciso de instrucciones. El modelo conserva la ventana de contexto de 128k del modelo base, lo que permite procesar documentos largos en una sola pasada. Los pesos se ofrecen en BF16 y FP8, y la model card recomienda el despliegue con vLLM usando tokenizer, config y load format de Mistral.

## Capacidades

- Correccion posterior de OCR sobre transcripciones de documentos historicos, con preservacion de grafias antiguas y puntuacion original.
- Generacion de texto y comprension lectora general, heredadas del modelo base.
- Razonamiento y matematicas basicas a nivel de modelo instruct de 24B.
- Generacion de codigo (MBPP pass@1 de 76,26%).
- Seguimiento de instrucciones mejorado (IFScale 56,07%, COLLIE 35,33%).
- Procesamiento de contexto largo: hasta 128k tokens para documentos extensos.
- Capacidades multilingues limitadas a frances e ingles, con especial refuerzo en frances.
- No soporta vision ni audio: es un modelo solo de texto y no procesa imagenes de paginas.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Correccion de transcripciones OCR de fondos historicos: digitalizacion de documentos de la BnF y archivos similares, donde el modelo corrige errores de OCR sin modernizar el lenguaje ni alterar el contenido original. Su tasa de degradacion del 8,9% lo hace adecuado para pipelines de calidad documental.
- Procesamiento de prensa historica digitalizada: correccion de articulos escaneados y OCRizados en frances, con contexto de 128k para tratar numeros completos o secciones extensas en una sola llamada.
- Enriquecimiento de corpus para humanidades digitales: limpieza de transcripciones antes de indexarlas o analizarlas linguisticamente, preservando formas arcaicas que otros modelos tenderian a normalizar.
- Servicio de correccion como API interna: despliegue con vLLM y un system prompt especifico de correccion OCR, exponiendo el endpoint a herramientas de gestion documental.
- Control de calidad de pipelines OCR existentes: uso del modelo como segunda pasada que detecta y corrige errores residuales tras un motor OCR clasico, midiendo mejoras y degradaciones por muestra.
- Asistencia a transcripcion en archivos y bibliotecas: apoyo a transcriptores humanos que revisan documentos historicos, reduciendo el tiempo de correccion manual.
- Evaluacion comparativa de motores OCR: dado que el modelo se entreno para no introducir ediciones incorrectas, sirve como referencia en la evaluacion de calidad de sistemas de reconocimiento de texto.

## Benchmarks y rendimiento

Correccion OCR (evaluacion interna de la BnF):

| Modelo | Mejorados ↑ | Sin cambios | Degradados ↓ |
|---|---:|---:|---:|
| Mistral Small 3.2 | 51,3% | 22,3% | 26,3% |
| Colette (FP8) | 61,2% | 29,9% | 8,9% |

Capacidades generales:

| Benchmark | Mistral Small 3.2 | Colette |
|---|---:|---:|
| MMLU | 81,25% | 81,72% |
| MMLU-Redux | 82,47% | 83,63% |
| MMLU-FR | 76,58% | 77,35% |
| Natural Questions (5-shot, exact match) | 32,63% | 34,32% |
| MBPP (pass@1) | 75,49% | 76,26% |
| IFScale | 37,47% | 56,07% |
| COLLIE | 32,75% | 35,33% |

En la competicion ICDAR 2026 HIPE-OCRepair, el sistema basado en Colette (equipo BnF-Mistral) obtuvo un cMER global de 0,0050, ganando la competicion.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 24,9 GB, por lo que se necesitan al menos 2 GPUs con memoria suficiente para el modelo mas cache KV. Para contexto completo de 128k se requiere mas memoria; la model card sugiere tensor-parallel-size 2 como configuracion de ejemplo.
- GPUs recomendadas: A100 80GB, H100 80GB o similares; con dos GPUs en tensor parallel se cubre el modelo y un contexto de servicio de 32k tokens.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en FP8 sin cuantizacion adicional; seria necesario cuantizar a 4 bits o usar offloading, no documentado en la informacion disponible.
- Despliegue: vLLM es la opcion recomendada por el autor (tokenizer-mode, config-format y load-format mistral). No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colette-24B-Instruct-FP8 | 24B | 128k | Correccion OCR historica en frances | Apache 2.0 | Hugging Face (FP8 y BF16) |
| Mistral Small 3.2 24B Instruct | 24B | 128k | Proposito general | Apache 2.0 | Hugging Face |
| Modelos OCR especializados (genericos) | no disponible | no disponible | Reconocimiento de texto | no disponible | no disponible |

La comparacion mas directa es con su modelo base, Mistral Small 3.2: Colette mejora la correccion OCR (61,2% frente a 51,3% de muestras mejoradas) y el seguimiento de instrucciones (IFScale 56,07% frente a 37,47%), con un ligero incremento en benchmarks generales. No se dispone de datos de otros modelos especializados en correccion OCR historica en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: no procesa imagenes, por lo que no sustituye a un motor OCR sino que opera sobre su salida.
- Idiomas limitados a frances e ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y de ediciones incorrectas: aunque la tasa de degradacion es baja (8,9%), el modelo puede introducir cambios no deseados en el texto; se recomienda validacion en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al estar entrenado con fondos historicos de la BnF, puede heredar sesgos de esos corpus.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base Mistral Small 3.2.
- El contexto completo de 128k requiere hardware significativo; en configuraciones reducidas hay que limitar --max-model-len.
- No se documenta soporte de tool calling ni de agentes multi-paso; su uso como agente no esta validado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopcion muy temprana.

## Enlaces

- Modelo en Hugging Face (FP8): https://huggingface.co/argimi/Colette-24B-Instruct-FP8
- Version BF16: https://huggingface.co/argimi/Colette-24B-Instruct
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Competicion ICDAR 2026 HIPE-OCRepair: https://hipe-eval.github.io/HIPE-OCRepair-2026/
- Informe de la competicion (arXiv): https://arxiv.org/abs/2607.08143
