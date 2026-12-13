# bhavya777/Extractron-Dory-4B-SFT-1Loop

## Resumen

Extractron Dory 4B SFT v1 es un ajuste fino supervisado (SFT) del modelo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, publicado por el usuario bhavya777 en Hugging Face. Se trata de un modelo de generacion de texto de aproximadamente 3.975 millones de parametros (unos 4B) derivado de la familia Nemotron de NVIDIA, orientado a conversacion y generacion de texto con soporte para plantilla de chat nativa.

El ajuste se realizo mediante LoRA en BF16 fusionado, entrenado con dos bucles recurrentes sobre 240 ejemplos sinteticos independientes de correo electronico, documentos tipo OCR y transcripciones, con un split de validacion de 30 registros. La evaluacion publica se hizo sobre el conjunto SOB (usado solo para evaluacion). La variante publicada emplea un unico bucle recurrente en inferencia, aunque los pesos fusionados son identicos al checkpoint de dos bucles y el entrenamiento se hizo con dos.

Su relevancia es limitada y muy especifica: es un modelo experimental de un autor individual, sin descargas ni likes en el momento de la ficha, pensado para tareas de extraccion y procesamiento de documentos y transcripciones. No dispone de benchmarks publicos propios mas alla de la comparacion en EvalRouter, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de NVIDIA Nemotron Dory 1.0 4B); detalles internos no disponibles |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de unos 4B parametros de la familia Nemotron. Sobre esa base se aplico un ajuste fino supervisado mediante LoRA en BF16, posteriormente fusionado en los pesos finales. El entrenamiento utilizo dos bucles recurrentes sobre un conjunto de 240 ejemplos sinteticos independientes que cubren correo electronico, documentos con estilo OCR y transcripciones; la validacion se realizo con 30 registros sinteticos y la evaluacion publica con el conjunto SOB, reservado exclusivamente para evaluacion.

La innovacion destacable es el uso de bucles recurrentes (recurrent loops) durante el entrenamiento, un esquema que reutiliza el mismo bloque de computo varias veces para incrementar la profundidad efectiva sin aumentar el numero de parametros. La variante publicada, sin embargo, ejecuta un solo bucle en inferencia, mientras que los pesos fusionados coinciden con el checkpoint de dos bucles. No se detalla la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat nativa de Dory.
- Procesamiento de correo electronico, documentos con estructura tipo OCR y transcripciones, segun el dominio del ajuste.
- Extraccion de informacion de documentos y textos transcritos (orientacion inferida del nombre "Extractron" y del dataset de entrenamiento).
- Modo de razonamiento configurable: la plantilla nativa de Dory desactiva el modo thinking por defecto (etiquetas think), alineado con la evaluacion de serving.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (modelo de texto).

## Casos de uso

- Extraccion de datos de correos electronicos: el modelo puede recibir un correo y devolver campos estructurados (remitente, asunto, entidades, fechas), aprovechando que el ajuste se entreno especificamente con ejemplos de email sinteticos.
- Procesamiento de documentos escaneados con OCR: dado un texto con ruido tipico de OCR, el modelo puede normalizarlo o extraer campos clave, un escenario cubierto por el dataset de entrenamiento tipo OCR.
- Resumen de transcripciones: puede condensar reuniones o llamadas transcritas en puntos clave, gracias al entrenamiento sobre ejemplos de transcripciones.
- Clasificacion y enrutado de documentos: util para pipelines internos que necesitan etiquetar correos o documentos por tipo antes de derivarlos a otros sistemas.
- Prototipado rapido en entornos de investigacion: su tamano de 4B permite experimentar con ajustes SFT y bucles recurrentes en una sola GPU, sin infraestructura grande.
- Generacion asistida en flujos de back office: redaccion de respuestas a correos o extraccion de datos para CRM, con la advertencia de que requiere validacion humana por ser un modelo experimental.
- Evaluacion comparativa de tecnicas de recurrencia: sirve como referencia para estudiar el efecto de uno frente a dos bucles recurrentes en inferencia sobre los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia una comparacion externa en EvalRouter frente a Dory 4B con dos bucles (https://evalrouter.ai/evaluations/016bee4c-cded-492c-9a5d-33f55c011d1f), sin cifras reproducidas en la ficha.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8 GB solo para los pesos (3.975 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, alrededor de 2-3 GB de pesos (cuantizaciones no publicadas oficialmente, requeririan conversion propia).
- GPU recomendadas: A100, H100 o L40S para serving en BF16 con concurrencia; RTX 4090 o RTX 3090 para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 12-16 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para serving, y llama.cpp/Ollama si se genera una conversion a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Extractron Dory 4B SFT v1 | ~4B | no disponible | openmdw-1.1 | Hugging Face (autor individual, 0 descargas) |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | ~4B | no disponible | no disponible en esta ficha | Hugging Face (NVIDIA) |
| Otros modelos de ~4B para extraccion de documentos | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados de este ajuste ni datos de contexto que permitan una comparacion rigurosa frente a otros modelos de 4B.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, sin descargas ni validacion de la comunidad en el momento de la ficha.
- Entrenado sobre solo 240 ejemplos sinteticos: riesgo alto de sobreajuste y de generalizacion pobre fuera del dominio de email, OCR y transcripciones.
- Riesgo de alucinacion elevado en tareas abiertas, dado el volumen y la naturaleza sintetica de los datos de ajuste.
- Idiomas soportados no declarados; no se garantiza un comportamiento correcto fuera del idioma de los datos de entrenamiento.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- La inferencia usa un solo bucle recurrente aunque el entrenamiento uso dos, lo que puede introducir una discrepancia entre entrenamiento e inferencia.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de uso comercial; no se detallan restricciones adicionales en la informacion disponible.
- No hay garantias de soporte, mantenimiento ni actualizaciones del repositorio.
- Uso en produccion desaconsejado sin evaluacion propia y validacion humana en el circuito.

## Enlaces

- Hugging Face: https://huggingface.co/bhavya777/Extractron-Dory-4B-SFT-1Loop
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/tree/ee517dd388a9b348890ae1e00dacc5eb4d0c750d
- Evaluacion en EvalRouter (Dory 4B, dos bucles): https://evalrouter.ai/evaluations/016bee4c-cded-492c-9a5d-33f55c011d1f
