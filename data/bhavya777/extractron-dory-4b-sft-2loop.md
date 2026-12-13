# bhavya777/Extractron-Dory-4B-SFT-2Loop

## Resumen
Extractron Dory 4B SFT 2Loop es un ajuste fino supervisado (SFT) del modelo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicado por el usuario bhavya777 en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 3.975 millones de parametros (4B) obtenido mediante la fusion de un LoRA entrenado en BF16 sobre el modelo base de NVIDIA. El objetivo declarado es la extraccion de informacion estructurada a partir de correos electronicos, documentos estilo OCR y transcripciones.

El entrenamiento se realizo con dos bucles recurrentes ("two loops") sobre 240 ejemplos sinteticos independientes, con un conjunto de validacion sintetico de 30 registros. El modelo conserva la plantilla de chat nativa de Dory, que por defecto desactiva el modo de razonamiento (thinking off), lo que coincide con la evaluacion de servicio publicada. La relevancia de esta ficha es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin documentacion tecnica detallada ni resultados de benchmarks mas alla de una comparacion externa en EvalRouter.

Al estar construido sobre Dory 1.0 4B de NVIDIA, hereda la arquitectura y las capacidades del modelo base, pero el ajuste fino esta orientado especificamente a tareas de extraccion. No se dispone de informacion sobre idiomas soportados ni sobre el volumen total de tokens de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de NVIDIA Nemotron-Labs Dory 1.0 4B) |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del checkpoint nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16. La model card indica que se fusiono un LoRA entrenado en BF16 sobre el modelo base, con dos bucles recurrentes de entrenamiento ("two recurrent loops") aplicados sobre 240 ejemplos sinteticos independientes que cubren correos electronicos, documentos con formato OCR y transcripciones. El conjunto de validacion sintetico consta de 30 registros y el conjunto publico SOB se uso exclusivamente para evaluacion.

No se especifica en la informacion disponible la arquitectura interna exacta del modelo base (tipo de atencion, uso de capas recurrentes o hibridas, numero de capas o dimension del modelo), el numero total de tokens de entrenamiento del modelo base, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la composicion completa del dataset sintetico mas alla de las tres categorias mencionadas. La innovacion declarada es el entrenamiento en dos bucles recurrentes sobre el LoRA, aunque no se aportan detalles tecnicos sobre que implica exactamente ese esquema.

## Capacidades
- Generacion de texto conversacional en formato chat, heredada del modelo base Dory 1.0 4B.
- Extraccion de informacion estructurada de correos electronicos, documentos estilo OCR y transcripciones, que es el objetivo declarado del ajuste fino.
- Modo de razonamiento (thinking) disponible pero desactivado por defecto en la plantilla de chat nativa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades de vision o audio: no disponible (pipeline text-generation).

## Casos de uso
- Extraccion de datos de correos electronicos: el modelo puede procesar mensajes de correo y devolver campos estructurados (remitente, fecha, entidades, importe, accion requerida) gracias al ajuste fino sobre ejemplos sinteticos de este dominio.
- Digitalizacion de documentos escaneados con OCR: al haberse entrenado con documentos estilo OCR, puede convertir texto ruidoso procedente de OCR en registros estructurados normalizados.
- Transcripcion de reuniones a actas estructuradas: puede tomar transcripciones y extraer acuerdos, responsables y fechas limite, aprovechando el entrenamiento especifico sobre transcripciones.
- Pipeline de enriquecimiento documental: integrado como paso de extraccion en un flujo ETL, transformando texto no estructurado en JSON para su carga en base de datos.
- Prototipado de asistentes de gestion documental: util para validar rapidamente un flujo de extraccion antes de invertir en un modelo mayor o en anotacion humana.
- Investigacion sobre ajuste fino con LoRA y bucles recurrentes: el checkpoint sirve como referencia reproducible para estudiar el efecto de dos bucles de entrenamiento sobre 240 ejemplos sinteticos.
- Evaluacion comparativa en entornos de investigacion: al estar publicado con pesos abiertos y licencia openmdw-1.1, permite reproducir la comparacion publicada en EvalRouter frente al Dory 4B de dos bucles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card unicamente referencia una comparacion externa en EvalRouter frente al modelo Dory 4B de dos bucles, sin cifras reproducidas en la ficha.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Comparacion EvalRouter | enlace externo, cifras no incluidas |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (3.975 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB de pesos, con overhead adicional.
- GPU recomendadas: A100, H100 o L40S para servicio de produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en tarjetas con 6-8 GB si se cuantiza.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Extractron Dory 4B SFT 2Loop | ~4B | no disponible | openmdw-1.1 | Hugging Face (0 descargas) | SFT sobre Dory 1.0 4B con LoRA fusionado |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | ~4B | no disponible | no disponible en esta ficha | Hugging Face (NVIDIA) | Modelo base del que deriva |
| Dory 4B, two loops (referencia EvalRouter) | ~4B | no disponible | no disponible | EvalRouter | Punto de comparacion publicado por el autor |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenamiento con datos sinteticos: 240 ejemplos independientes es un volumen muy reducido, lo que limita la generalizacion a dominios reales y aumenta el riesgo de sobreajuste a los patrones sinteticos.
- Riesgo de alucinacion: al ser un modelo de 4B ajustado con pocos ejemplos, puede inventar campos o valores en tareas de extraccion cuando el documento de entrada difiere del formato de entrenamiento.
- Idiomas no declarados: no se especifica que idiomas soporta, por lo que no se debe asumir cobertura multilingue.
- Longitud de contexto no documentada: no se puede garantizar el procesamiento de documentos largos sin validacion previa.
- Licencia openmdw-1.1: es una licencia de pesos abiertos de NVIDIA; deben revisarse sus terminos concretos antes de un uso comercial, y en particular las condiciones de atribucion y las restricciones de uso aceptable.
- Checkpoint de investigacion: cero descargas y cero likes en el momento de la consulta, sin mantenimiento declarado ni documentacion tecnica completa; no se recomienda para produccion sin una evaluacion propia.
- Modo thinking desactivado por defecto: si se requiere razonamiento explicito, hay que activarlo manualmente en la plantilla de chat, y no se documenta su impacto en la calidad de extraccion.
- Sin datos de benchmarks propios: la unica referencia es un enlace externo a EvalRouter, cuyas cifras no se reproducen en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bhavya777/Extractron-Dory-4B-SFT-2Loop
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Revision concreta del modelo base citada: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/tree/ee517dd388a9b348890ae1e00dacc5eb4d0c750d
- Comparacion EvalRouter (Dory 4B, two loops): https://evalrouter.ai/evaluations/016bee4c-cded-492c-9a5d-33f55c011d1f
