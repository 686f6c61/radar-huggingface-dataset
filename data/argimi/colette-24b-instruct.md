# argimi/Colette-24B-Instruct

## Resumen

Colette-24B-Instruct es un ajuste fino (finetune) del modelo Mistral Small 3.2 24B Instruct de Mistral AI, desarrollado por el consorcio ArGiMi (Artefact, Bibliothèque nationale de France, Giskard, INA y Mistral AI) y publicado bajo el identificador `argimi/Colette-24B-Instruct`. Su proposito principal es la correccion posterior de OCR (OCR post-correction) sobre documentos historicos en frances, ademas de mejorar el seguimiento de instrucciones y el rendimiento en contexto largo respecto al modelo base. El modelo es solo texto: corrige transcripciones OCR, no procesa imagenes de pagina.

Con 24 mil millones de parametros y una ventana de contexto de 128 000 tokens, Colette esta pensado para procesar documentos historicos extensos y corregir errores de OCR preservando grafias arcaicas y puntuacion original. Segun la model card, el sistema basado en Colette gano la competicion ICDAR 2026 HIPE-OCRepair con un cMER global de 0,0050. El modelo se distribuye con pesos abiertos bajo licencia Apache 2.0, en formatos BF16 (este repositorio) y FP8 (repositorio separado), y esta preparado para servirse con vLLM.

La relevancia actual del modelo reside en su especializacion: mantiene las capacidades generales del modelo base (conocimiento general, codigo, matematicas basicas) mientras mejora de forma medible la correccion de OCR y el seguimiento de instrucciones, lo que lo convierte en una herramienta practica para proyectos de digitalizacion de patrimonio documental y para pipelines de calidad de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small 3.2); detalles internos no disponibles |
| Parametros totales | 24B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128 000 tokens (128k) |
| Tipos de cuantizacion | BF16 (este repositorio) y FP8 (repositorio `argimi/Colette-24B-Instruct-FP8`) |
| Idiomas soportados | frances (fr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); tamano del repositorio 47,2 GB |
| Modelo base | mistralai/Mistral-Small-3.2-24B-Instruct-2506 |
| Libreria de inferencia | vLLM |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

Colette es un finetune del modelo Mistral Small 3.2 24B Instruct (version 2506), por lo que hereda la arquitectura transformer del modelo base; la model card no detalla innovaciones arquitectonicas adicionales (atencion, capas, etc.). El modelo se entreno con datos de la Bibliotheque nationale de France (BnF) y datos adicionales proporcionados por Artefact. La model card indica explicitamente que no se utilizaron datos de INA para entrenar Colette.

El entrenamiento esta orientado a dos objetivos: la correccion posterior de OCR sobre documentos historicos y la mejora del seguimiento de instrucciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si documenta mejoras medibles en benchmarks de seguimiento de instrucciones (IFScale y COLLIE) y en comprension y traduccion del frances, lo que sugiere un ajuste supervisado orientado a instrucciones. El modelo se distribuye en BF16 y FP8, y la configuracion de servicio recomendada usa el tokenizador y el formato de carga especificos de Mistral en vLLM.

## Capacidades

- Correccion posterior de OCR sobre transcripciones de documentos historicos, preservando grafias arcaicas, formas antiguas y puntuacion original.
- Generacion de texto y comprension lectora en frances e ingles.
- Seguimiento de instrucciones preciso (mejoras documentadas en IFScale y COLLIE).
- Razonamiento y conocimiento general (MMLU, MMLU-Redux, MMLU-FR, Natural Questions).
- Generacion de codigo basica (MBPP pass@1).
- Procesamiento de documentos largos gracias a la ventana de contexto de 128k tokens.
- Traduccion y comprension del frances mejoradas respecto al modelo base.
- No soporta vision: no procesa imagenes de pagina, solo texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Correccion de transcripciones OCR de patrimonio documental: el modelo recibe una transcripcion ruidosa y devuelve el texto corregido, con una tasa de mejora del 61,2 % y solo un 8,9 % de muestras degradadas en la evaluacion interna de la BnF, lo que lo hace adecuado para pipelines de digitalizacion masiva.
- Digitalizacion de fondos historicos de bibliotecas: con 128k tokens de contexto puede procesar documentos completos o lotes de fragmentos en una sola pasada, reduciendo la fragmentacion manual.
- Control de calidad de OCR existente: integrado como etapa posterior a un motor OCR (Tesseract, etc.), corrige errores sin modernizar el lenguaje, preservando la fidelidad filologica del original.
- Procesamiento de archivos y prensa historica en frances: su especializacion en frances y su entrenamiento con datos de la BnF lo hacen adecuado para corpus de prensa, actas y manuscritos transcritos.
- Traduccion y analisis de documentos franceses: mantiene y mejora la comprension y traduccion del frances respecto al modelo base, util para equipos que trabajan con corpus francophones.
- Asistentes de investigacion documental: puede resumir, extraer y responder preguntas sobre documentos largos en frances e ingles gracias a su contexto extendido.
- Servicio de inferencia en produccion con vLLM: el modelo se sirve con `vllm serve` usando tokenizador y formato Mistral, lo que facilita su despliegue en infraestructura existente de vLLM.
- Tareas generales de generacion de texto e instrucciones: al mantener las capacidades del modelo base, puede usarse como modelo generalista en frances e ingles con un sesgo hacia el seguimiento preciso de instrucciones.

## Benchmarks y rendimiento

Correccion posterior de OCR (evaluacion interna de la BnF):

| Modelo | Mejorados ↑ | Sin cambios | Degradados ↓ |
|---|---:|---:|---:|
| Mistral Small 3.2 | 51,3 % | 22,3 % | 26,3 % |
| Colette (FP8) | 61,2 % | 29,9 % | 8,9 % |

Capacidades generales:

| Benchmark | Mistral Small 3.2 | Colette |
|---|---:|---:|
| MMLU | 81,25 % | 81,72 % |
| MMLU-Redux | 82,47 % | 83,63 % |
| MMLU-FR | 76,58 % | 77,35 % |
| Natural Questions (5-shot, exact match) | 32,63 % | 34,32 % |
| MBPP (pass@1) | 75,49 % | 76,26 % |
| IFScale | 37,47 % | 56,07 % |
| COLLIE | 32,75 % | 35,33 % |

En la competicion ICDAR 2026 HIPE-OCRepair, el sistema basado en Colette (equipo BnF-Mistral) obtuvo un cMER global de 0,0050, segun el informe de la competicion (arXiv:2607.08143, tabla 5).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48 GB solo para pesos (24B parametros a 2 bytes), mas memoria para KV cache y activaciones; en la practica requiere multiples GPU.
- VRAM estimada en FP8: aproximadamente 24 GB para pesos, mas KV cache; permite despliegue en una GPU de 40-80 GB con contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100, y configuraciones multi-GPU con tensor parallelism. La model card muestra `--tensor-parallel-size 2` como ejemplo.
- GPU de consumo: el modelo en BF16 no cabe en una RTX 4090 (24 GB); la version FP8 podria caber en una RTX 4090 o A6000 con contexto reducido, aunque no se documenta oficialmente.
- Opciones de despliegue: vLLM es la libreria recomendada por el autor, con tokenizador y formato Mistral; llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Contexto de servicio: el ejemplo usa `--max-model-len 32768`; para el contexto completo de 128k se indica `--max-model-len 131072` con memoria GPU suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Colette-24B-Instruct | 24B | 128k | Apache 2.0 | OCR historico en frances + instrucciones | Hugging Face (BF16 y FP8) |
| Mistral Small 3.2 24B Instruct | 24B | 128k | Apache 2.0 | Modelo generalista | Hugging Face |
| Otros modelos especializados en OCR post-correction | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible es con su modelo base, Mistral Small 3.2: Colette mejora la correccion de OCR (61,2 % frente a 51,3 % de muestras mejoradas y 8,9 % frente a 26,3 % de degradadas), el seguimiento de instrucciones (IFScale 56,07 % frente a 37,47 %) y ligeramente los benchmarks generales, manteniendo el mismo tamano y contexto. No se dispone de informacion sobre otros modelos comparables de la misma categoria especializada.

## Limitaciones y advertencias

- El modelo es solo texto: no procesa imagenes de pagina ni realiza OCR directamente, solo corrige transcripciones existentes.
- Enfocado principalmente al frances (e ingles); el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion y de ediciones incorrectas: aunque reduce las muestras degradadas al 8,9 %, sigue introduciendo cambios erroneos en una parte de los casos, por lo que se recomienda revision humana en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos de la BnF y de Artefact, puede reflejar sesgos de esos corpus.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- El entrenamiento no uso datos de INA, segun la model card; no se detalla la composicion completa del dataset.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse.
- El despliegue en contexto completo de 128k requiere memoria GPU considerable y configuracion especifica de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/argimi/Colette-24B-Instruct
- Version FP8: https://huggingface.co/argimi/Colette-24B-Instruct-FP8
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Competicion ICDAR 2026 HIPE-OCRepair: https://hipe-eval.github.io/HIPE-OCRepair-2026/
- Informe de la competicion (arXiv): https://arxiv.org/abs/2607.08143
