# monoboard/Llama-3.1-Typhoon2-8B-LBT-QA-adapters

## Resumen

Llama-3.1-Typhoon2-8B-LBT-QA-adapters es una coleccion de 58 adaptadores QLoRA publicados por el usuario monoboard sobre el modelo base scb10x/llama3.1-typhoon2-8b-instruct, un modelo tai de 8B construido sobre Meta Llama 3.1. Los adaptadores estan especializados en una unica tarea: question answering con citas verificables sobre el impuesto tai de tierras y edificios (land and building tax). Cada carpeta del repositorio corresponde a una ejecucion experimental distinta del articulo de referencia, variando curriculum de entrenamiento, rango LoRA, semilla, presupuesto de epocas y tasa de aprendizaje.

El modelo no es un modelo autonomo, sino un conjunto de pesos delta que deben cargarse junto al base mediante PEFT. El objetivo es que el modelo responda preguntas legales en tai citando explicitamente los pasajes normativos en los que se basa, una capacidad critica en dominios juridicos donde la trazabilidad de la fuente es tan importante como la respuesta. El repositorio esta pensado para investigacion reproducible: permite comparar sistematicamente configuraciones de fine-tuning sobre la misma tarea.

La relevancia actual es doble. Por un lado, demuestra un flujo completo de QLoRA sobre un modelo tai especializado en un dominio administrativo concreto. Por otro, publica el barrido experimental completo (58 ejecuciones) en lugar de un unico adaptador, lo que facilita el analisis de sensibilidad a hiperparametros. La licencia es Llama 3.1 Community License y el autor declara explicitamente que es para uso de investigacion y no constituye asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptadores LoRA/QLoRA |
| Parametros totales | 8B en el modelo base; los adaptadores anaden entre 0,17 y 1,34 GB por ejecucion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, sin confirmar) |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante el entrenamiento); los adaptadores se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | tai (th) |
| Licencia | llama3.1 (Llama 3.1 Community License y Acceptable Use Policy) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; libreria PEFT |

## Arquitectura y entrenamiento

El modelo base es Llama3.1-Typhoon2-8B-Instruct, un transformer decoder-only de 8B parametros derivado de Meta Llama 3.1 y adaptado al tai por SCB 10X. Sobre el se aplican adaptadores LoRA de bajo rango entrenados con QLoRA, es decir, con el modelo base cuantizado durante el entrenamiento para reducir requisitos de memoria. Los rangos LoRA explorados son 16, 32, 64 y 128, con alpha igual al rango en todos los casos.

El entrenamiento sigue cuatro curriculos documentados: C1 (solo formato explicito), C2 (RAFT), C3 (implicito y luego explicito) y C4 (explicito y luego implicito). Se varian tres semillas (1234, 3407, 42) y, en algunos casos, semillas adicionales (1 a 5). El presupuesto por defecto es de dos epocas, con variantes de tres epocas marcadas con el sufijo `-ep3`. La tasa de aprendizaje por defecto es 2e-4. Existe un control de actualizaciones emparejadas (`-full`) que usa todos los pasos y los pesos finales. Los checkpoints conservados se registran por paso (por ejemplo, 5884, 5500, 4413 o 2942 segun configuracion). Los prompts exactos estan en el Material Suplementario S1 del articulo, y en inferencia la entrada debe usar el formato explicito.

## Capacidades

- Question answering con citas sobre normativa tai de impuesto de tierras y edificios.
- Generacion de respuestas ancladas a pasajes normativos (citation-grounded QA), lo que permite verificar la fuente de cada afirmacion.
- Manejo de formatos de entrada explicitos e implicitos durante el entrenamiento; en inferencia solo se admite el formato explicito.
- Razonamiento multi-paso limitado al dominio legal tai, segun el curriculo RAFT y los curriculos combinados.
- Capacidades generales heredadas del base Typhoon2-8B-Instruct en tai (generacion, instrucciones), aunque el fine-tuning las especializa hacia el dominio fiscal.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistencia a contribuyentes: el adaptador responde consultas sobre el impuesto tai de tierras y edificios citando el articulo o pasaje normativo aplicable, lo que permite al usuario contrastar la respuesta con la fuente original.
- Revision documental en despachos: integrado en un pipeline RAG, el modelo puede generar respuestas preliminares que un profesional revisa antes de emitir criterio, reduciendo el tiempo de busqueda normativa.
- Formacion interna: servir como herramienta de consulta para equipos de asesoria fiscal que necesitan localizar rapidamente la base legal de una interpretacion.
- Investigacion academica sobre QA juridico: el repositorio ofrece 58 configuraciones comparables para estudiar el efecto del curriculum, el rango LoRA y la semilla en tareas de citation-grounded QA.
- Evaluacion de robustez: las multiples semillas y presupuestos permiten medir la varianza de resultados y detectar configuraciones inestables antes de desplegar.
- Prototipado de asistentes legales en tai: al ser adaptadores ligeros (0,17 a 1,34 GB), se pueden intercambiar rapidamente sobre el mismo base para comparar comportamientos en una demo o prueba de concepto.
- Control experimental: las variantes `-full` sirven como linea base de actualizaciones emparejadas para aislar el efecto del submuestreo de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia un articulo con Material Suplementario S1 (prompts) y resultados experimentales, pero no se incluyen cifras numericas en la model card proporcionada.

## Requisitos de hardware

- VRAM para el modelo base en inferencia: aproximadamente 16 GB en FP16 para los 8B parametros; alrededor de 5-6 GB en cuantizacion de 4 bits.
- VRAM adicional para el adaptador: entre 0,17 GB (rango 16) y 1,34 GB (rango 128) en precision de entrenamiento; en la practica, el adaptador se fusiona o se carga en FP16 y anade una fraccion pequena sobre el base.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y barridos; RTX 4090 (24 GB) suficiente para inferencia del base en FP16 junto con el adaptador; RTX 3090/4080 (16-24 GB) viables en cuantizacion 4 bits.
- Cabe en GPU de consumo: si, con el base cuantizado a 4 bits en GPUs de 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB), aunque el throughput sera limitado.
- Despliegue: PEFT + transformers para carga de adaptadores; vLLM y TGI para servir el base fusionado; llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no se distribuye en ese formato).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-Typhoon2-8B-LBT-QA-adapters | 8B + adaptador | no disponible | Fiscal tai con citas | Llama 3.1 | Hugging Face (adaptadores PEFT) |
| scb10x/llama3.1-typhoon2-8b-instruct | 8B | no disponible | General tai | Llama 3.1 | Hugging Face |
| Meta Llama 3.1 8B Instruct | 8B | 128k (segun documentacion de Meta, no verificada aqui) | General multilingue | Llama 3.1 | Hugging Face, Ollama, etc. |

La comparacion directa con otros adaptadores de QA legal tai no esta disponible en la informacion proporcionada. Frente al base Typhoon2, este repositorio anade especializacion y citacion pero pierde generalidad; frente a Llama 3.1 8B Instruct, gana dominio y idioma tai a costa de un alcance muy restringido.

## Limitaciones y advertencias

- Uso de investigacion unicamente: el autor declara explicitamente que no constituye asesoramiento legal.
- Alcance muy restringido: solo impuesto tai de tierras y edificios; fuera de ese dominio el adaptador puede degradar el comportamiento del base.
- Entrada en inferencia limitada al formato explicito; usar el formato implicito puede producir respuestas incorrectas.
- Riesgo de alucinacion en citas: aunque el entrenamiento busca anclaje a fuentes, no se garantiza que cada referencia sea exacta; requiere verificacion humana.
- Idioma unico: solo tai; no se documenta soporte para otros idiomas en el adaptador.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial y obligaciones de atribucion; revisar la Acceptable Use Policy antes de cualquier despliegue.
- Repositorio de gran tamano (44 GB) por acumular 58 ejecuciones; la descarga completa no es necesaria si solo se usa una configuracion.
- Sin benchmarks publicados en la model card: no hay evidencia cuantitativa de calidad relativa entre configuraciones en la informacion disponible.
- Sin pipeline declarado ni demo: la integracion requiere cargar manualmente el adaptador con PEFT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monoboard/Llama-3.1-Typhoon2-8B-LBT-QA-adapters
- Modelo base: https://huggingface.co/scb10x/llama3.1-typhoon2-8b-instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Documentacion de PEFT: no disponible en la informacion proporcionada
- Articulo de referencia y Material Suplementario S1: no disponible en la informacion proporcionada
