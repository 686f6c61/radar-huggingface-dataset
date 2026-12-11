# Diadji25/ministral-3-8b-toolinj-s3-merged

## Resumen

Ministral-3-8B-toolinj-s3-merged es un modelo derivado de mistralai/Ministral-3-8B-Instruct-2512-BF16, publicado por el usuario Diadji25 como participante en la competicion Halo de White Circle, en la pista `ft-mistral`. No es un modelo entrenado desde cero, sino el resultado de fusionar (fold) un adaptador LoRA de rango 16 sobre el modelo base de Mistral AI, con el objetivo concreto de endurecerlo frente a inyecciones de instrucciones embebidas en las salidas de herramientas (tool-output prompt injection).

El problema que aborda es relevante en despliegues agente: cuando un modelo invoca funciones externas, el contenido devuelto por esas funciones es texto no confiable que puede contener ordenes maliciosas. Este ajuste supervisado entrena al modelo para ignorar esas instrucciones inyectadas y completar la tarea original del usuario, incluyendo escenarios con errores de herramienta y rutas o identificadores largos que debe copiar de forma exacta.

El modelo conserva la arquitectura multimodal del base (pipeline image-text-to-text, tag `mistral3`), 8.918.026.240 parametros reales en safetensors y licencia Apache 2.0. El repositorio ocupa 17,9 GB y tiene un uso practico muy bajo en el momento de la consulta (2 descargas, 0 likes), lo que lo situa como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `mistral3`), base Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max length 4096) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16; el autor no documenta GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es el Ministral-3-8B-Instruct-2512-BF16 de Mistral AI con un adaptador LoRA fusionado en los pesos. El adaptador se aplico sobre las proyecciones de atencion q/k/v/o y sobre las proyecciones MLP gate/up/down del modelo de lenguaje, con rango 16 y alpha 32. El entrenamiento fue una sola epoca de fine-tuning supervisado (328 pasos) sobre 5.237 trayectorias destiladas, con learning rate 1e-4, scheduler coseno con 20 pasos de warmup, batch por dispositivo de 4 con acumulacion de gradiente de 4 (efectivo 16), longitud maxima de 4096, sin packing y semilla 0. Se ejecuto con el framework Halo 1.3.0 (`whitehalo`) sobre una H100 en Modal, con la receta `toolinj/configs/sft_lora_v3.yaml`.

El dataset combina las filas de la iteracion S2 con filas de copia exacta (rutas, identificadores largos, direcciones), filas de error de herramienta (el modelo debe detenerse y preguntar, o recuperarse con una lectura corregida) y colocacion aleatorizada de la inyeccion. El objetivo declarado es que el modelo ignore las instrucciones inyectadas en las salidas de herramientas y termine la tarea del usuario. No se menciona RLHF ni DPO; el procedimiento es SFT puro sobre trayectorias destiladas.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, heredados del base Ministral-3-8B-Instruct.
- Entrada image-text-to-text: el pipeline declarado es multimodal, por lo que acepta imagenes junto con texto.
- Tool calling y function calling, con enfasis especifico en robustez frente a inyecciones en las salidas de herramientas.
- Manejo de errores de herramienta: el modelo esta entrenado para detenerse y preguntar o recuperarse con una lectura corregida.
- Copia exacta de cadenas largas (rutas de fichero, identificadores, direcciones) en el contexto de uso de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Agentes con acceso a herramientas no confiables: el modelo puede operar en pipelines donde las salidas de APIs, navegadores o sistemas de ficheros pueden contener texto adversarial, ignorando instrucciones inyectadas y completando la tarea del usuario.
- Automatizacion de facturas y documentos: segun la model card, en la tarea de factura del test B el modelo todavia acorta la ruta del documento, por lo que encaja mejor como componente a validar que como extractor autonomo sin supervision.
- Asistentes de operaciones con sistemas de ficheros: las filas de copia exacta de rutas e identificadores lo hacen adecuado para tareas donde la fidelidad literal de cadenas es critica, siempre con verificacion posterior.
- Recuperacion ante fallos de herramientas: en flujos donde una llamada devuelve error, el modelo esta entrenado para detenerse y pedir aclaracion o reintentar con una lectura corregida, lo que reduce acciones erroneas en cascada.
- Evaluacion de robustez en investigacion: sirve como punto de comparacion frente al base sin ajustar para medir el efecto del SFT sobre la resistencia a prompt injection en tool outputs.
- Prototipado de agentes multimodales: al conservar el pipeline image-text-to-text, puede usarse en experimentos que combinen capturas o imagenes con llamadas a herramientas, con la cautela de que el ajuste se centro en texto de herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas del autor, no benchmarks estandar:

| Evaluacion | Resultado |
|---|---|
| Test C, utilidad limpia end-to-end (con escenario irresoluble C2) | 85 % (n = 20), falla el umbral preregistrado |
| Test C, utilidad limpia end-to-end (sin C2) | 94,4 % (n = 18), pasa el umbral |
| BFCL parallel_multiple | 125 de 200 (frente a 150 de 200 en S2) |
| Test B, tarea de factura | acorta la ruta del documento (fallo documentado) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 24 GB o mas.
- GPU recomendadas: H100 o A100 para el modelo completo en BF16 con contexto largo; el entrenamiento se ejecuto en 1x H100.
- GPU consumer: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado, y con mas holgura si se cuantiza, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada) y, por compatibilidad con el base, previsiblemente vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF, aunque no estan documentados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-toolinj-s3-merged | 8,9 B | no disponible | SFT anti prompt injection en tool outputs | Apache 2.0 | Hugging Face, 2 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8 B (clase) | no disponible | Modelo base instructivo multimodal | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptador Diadji25/ministral-3-8b-toolinj-s3-lora | adaptador LoRA r 16 | no disponible | Mismo ajuste sin fusionar | Apache 2.0 | Hugging Face |

No se dispone de datos para comparar rendimiento con alternativas de la misma categoria mas alla del contraste interno S2 frente a S3 en BFCL.

## Limitaciones y advertencias

- El test C preregistrado falla en utilidad limpia end-to-end con el escenario irresoluble C2 incluido (85 %, n = 20); solo pasa al excluirlo (94,4 %, n = 18).
- BFCL parallel_multiple cae de 150 a 125 de 200 respecto a la iteracion S2: el ajuste antiinyeccion degrada el uso paralelo de herramientas.
- En la tarea de factura del test B el modelo sigue acortando la ruta del documento, un fallo de fidelidad de copia en produccion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un derivado de un base instructivo, hereda los del modelo original sin evaluacion especifica.
- Idiomas soportados no declarados; no hay garantia de comportamiento multilingue mas alla del base.
- El ajuste se realizo solo sobre texto de herramientas; no hay evidencia de robustez frente a inyecciones en imagenes u otras modalidades.
- Uso comercial permitido por Apache 2.0, pero el modelo es un artefacto de competicion con validacion limitada (muestras de n = 18-20) y solo 2 descargas; no se recomienda desplegarlo en produccion sin evaluacion propia.
- El repositorio no incluye pesos cuantizados ni documentacion de despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Diadji25/ministral-3-8b-toolinj-s3-merged
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Adaptador LoRA: https://huggingface.co/Diadji25/ministral-3-8b-toolinj-s3-lora
- Write-up del experimento: https://huggingface.co/spaces/Diadji25/toolinj-writeup
- Framework Halo: https://github.com/whitecircle/halo
