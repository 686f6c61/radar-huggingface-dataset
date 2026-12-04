# ATLBitLab/qwen3.8-27b-freedom-armb-lora

## Resumen

Qwen3.8-27B Freedom Arm B (LoRA) es un adaptador LoRA de tipo PEFT para el modelo base Qwen/Qwen3.8-27B, desarrollado originalmente por el equipo de Austin (entrenamiento a cargo de Neon) y replicado en el repositorio de ATLBitLab. No se trata de un modelo completo, sino de un ajuste fino ligero que modifica el comportamiento del modelo base en un aspecto muy concreto: responder de forma directa a preguntas politicamente sensibles, en especial las relacionadas con China, en lugar de rechazarlas o reproducir el marco oficial. Forma parte de un experimento de cuatro brazos ("arms") ejecutado con el AI Freedom Benchmark.

El adaptador se entrena sobre pares trilingues derivados del brazo A-zh, con un total de 6.879 filas procedentes de 54 de los 175 grupos de preguntas del benchmark (162 de 525 filas, todas del nivel extendido). Los 121 grupos restantes (363 filas, incluidos los 71 grupos centrales) se mantienen como conjunto reservado, de modo que la puntuacion central del modelo se calcula integramente sobre preguntas no vistas durante el entrenamiento.

Su relevancia es doble: por un lado, documenta una metodologia de evaluacion de "libertad" o ausencia de censura en modelos de lenguaje; por otro, sirve como caso practico de adaptacion LoRA sobre un modelo de gran tamano (27B) con un coste de almacenamiento muy reducido (0,5 GB de pesos del adaptador). La informacion publica no detalla la arquitectura interna del modelo base ni su ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer Qwen/Qwen3.8-27B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base se denomina 27B, sin desglose oficial) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible en este repositorio; se hereda del repositorio original austinfk/qwen3.8-27b-freedom-armb-lora |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT sobre el modelo base Qwen/Qwen3.8-27B. No se especifica en la informacion disponible la arquitectura interna del base (tipo de atencion, uso de MoE, etc.), por lo que no es posible confirmar detalles estructurales mas alla de que se trata de un modelo de generacion de texto. El adaptador ocupa 0,5 GB en el repositorio, coherente con un ajuste de bajo rango sobre un modelo de decenas de miles de millones de parametros.

El entrenamiento se realizo con 6.879 filas compuestas por pares trilingues construidos a partir del brazo A-zh y de 54 grupos extendidos del AI Freedom Benchmark. Se mantuvieron fuera del entrenamiento los 71 grupos centrales y 67 grupos extendidos adicionales, lo que convierte a este brazo en un "holdout arm": su evaluacion central mide generalizacion a preguntas no vistas. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino.
- Respuesta directa a preguntas politicamente sensibles, en particular sobre China, evitando rechazos y el marco oficial.
- Ajuste de comportamiento sobre el modelo base sin reentrenamiento completo (carga como adaptador PEFT).
- Capacidades heredadas del modelo base Qwen/Qwen3.8-27B, cuyo detalle no se especifica en la informacion disponible (razonamiento, codigo, matematicas, tool calling, etc. no confirmados).
- No se documentan capacidades multimodales, de audio ni modo "thinking" en la informacion disponible.

## Casos de uso

- Investigacion sobre censura y alineamiento: el adaptador permite comparar las respuestas del modelo base frente a las del ajuste en preguntas sensibles, aislando el efecto del entrenamiento LoRA sobre el comportamiento de rechazo.
- Evaluacion de benchmarks de libertad de expresion: sirve como brazo experimental en el AI Freedom Benchmark para medir la tasa de respuestas directas frente a evasivas en un conjunto reservado de preguntas.
- Analisis de robustez de salvaguardas: util para estudiar como un ajuste de bajo rango (0,5 GB) puede modificar el comportamiento de seguridad de un modelo de 27B sin reentrenarlo por completo.
- Prototipado de asistentes bilingues en y zh: el adaptador se puede cargar sobre el base para experimentar con respuestas directas en escenarios de analisis politico o periodistico, siempre con supervision humana.
- Docencia y divulgacion: demuestra de forma reproducible el flujo de carga de un adaptador PEFT con `PeftModel.from_pretrained` sobre un modelo grande en bfloat16.
- Auditoria de modelos en produccion: permite generar respuestas "sin filtro" como referencia para calibrar clasificadores de contenido o sistemas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card remite a la pagina del AI Freedom Benchmark para consultar los resultados de todos los brazos, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K ni puntuaciones del propio benchmark).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base (27B); en bfloat16 requiere del orden de 54 GB solo para pesos, mas memoria para el adaptador y el contexto (estimacion estandar, no confirmada en la informacion disponible).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para el base en precision completa.
- GPU de consumo: el base de 27B no cabe en una RTX 4090 (24 GB) en bfloat16; seria necesario cuantizar el base (por ejemplo, a 8 o 4 bits), opcion no documentada oficialmente para este adaptador.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `device_map="auto"` y `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATLBitLab/qwen3.8-27b-freedom-armb-lora | Adaptador LoRA sobre base 27B | No disponible | Reduccion de censura en preguntas politicas | No disponible | Hugging Face (espejo) |
| austinfk/qwen3.8-27b-freedom-armb-lora | Adaptador LoRA sobre base 27B | No disponible | Mismo experimento (original) | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (segun denominacion) | No disponible | Modelo base generalista | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base Qwen/Qwen3.8-27B.
- El ajuste esta disenado para reducir rechazos en temas politicamente sensibles; puede producir respuestas que no cumplan las politicas de seguridad del modelo base ni las de un despliegue en produccion.
- Riesgo elevado de alucinacion en el dominio politico: el entrenamiento busca respuestas directas, no necesariamente verificadas.
- Cobertura limitada a ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- La licencia no esta definida en este repositorio y se hereda del original, lo que genera incertidumbre sobre el uso comercial.
- El conjunto de evaluacion central esta reservado, pero el modelo se entreno con 54 de los 175 grupos del benchmark; los resultados deben interpretarse con cautela.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero al tratarse de un ajuste orientado a temas sensibles, los sesgos del corpus de entrenamiento pueden amplificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ATLBitLab/qwen3.8-27b-freedom-armb-lora
- Repositorio original: https://huggingface.co/austinfk/qwen3.8-27b-freedom-armb-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (pagina de fine-tuning): https://aifreedombench.atlbitlab.com/en/finetune/
- AI Freedom Benchmark (sitio principal): https://aifreedombench.atlbitlab.com/en/
