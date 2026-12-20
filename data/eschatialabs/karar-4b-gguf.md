# eschatialabs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la distribucion cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje pequeno orientado a la toma de decisiones y clasificacion de texto en turco, desarrollado por Eschatia Labs junto con el autor del modelo base, Mert Kaya. El modelo no esta pensado para generacion libre de texto, sino como un "modelo de decision": recibe un estado (por ejemplo, el texto de un ticket de soporte) y una lista corta de acciones o categorias etiquetadas, y devuelve cual es la siguiente opcion adecuada en una sola pasada.

Con 4.205.751.296 parametros y una licencia Apache-2.0, Karar-4B se posiciona como alternativa local y ejecutable en CPU para tareas de enrutamiento, etiquetado y triage en turco (con soporte tambien de ingles en la metadata). Su relevancia actual reside en que permite desplegar decisiones automatizadas sobre datos sensibles sin depender de APIs en la nube, con un pico de RAM de 3,03 GB para la cuantizacion Q4_K_M en un contexto de 4k tokens.

La model card reporta un 96,8% de precision en el modelo a precision completa sobre decisiones turcas de validacion, y una concordancia del 96,7% en la seleccion de opcion para la cuantizacion Q4_K_M frente al modelo sin cuantizar. El modelo se integra con llama.cpp, Ollama, LM Studio y el servidor propio JevAlt, que aplica calibracion de probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mertkayacs/Karar-4B; inferencia via llama.cpp/GGUF) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la medicion de RAM se hace a 4k de contexto) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (mertkayacs/Karar-4B), por lo que no se puede confirmar si es un transformer denso convencional, una variante MoE u otra topologia. El artefacto distribuido en este repositorio es una cuantizacion GGUF generada con imatrix para su ejecucion en llama.cpp y derivados, con 4.205.751.296 parametros totales.

El modelo se entreno con el dataset mertkayacs/jevalt-data y forma parte del proyecto JevAlt, una familia de "modelos de decision" para ingles (Deem-4B), turco (Karar-4B) y aleman (Wähler-4B). El enfoque de entrenamiento esta orientado a la decision en una sola pasada: el modelo recibe un estado y un conjunto de acciones etiquetadas y devuelve la opcion seleccionada con probabilidades por token, que el servidor JevAlt calibra mediante un archivo calibration.json. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona un parametro "reasoning" (activado o desactivado) y una opcion "abstain" en la interfaz de ejemplo, aunque no se detalla el mecanismo subyacente.

## Capacidades

- Clasificacion de texto y toma de decisiones por eleccion entre opciones etiquetadas (pipeline text-classification).
- Enrutamiento y triage: asignacion de tickets o solicitudes a categorias (por ejemplo, Fatura, Teknik destek, Satis, Hesap).
- Etiquetado automatico de documentos y mensajes.
- Salida con probabilidades por opcion, calibrables mediante calibration.json en el servidor JevAlt.
- Ejecucion local en CPU mediante llama.cpp, Ollama y LM Studio.
- Soporte de ingles y turco segun la metadata del modelo.
- Interfaz de acciones etiquetadas con parametro de razonamiento opcional ("reasoning": "off"/"on") y opcion de abstencion.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Triage de tickets de soporte: el modelo recibe el texto del ticket y una lista de categorias (facturacion, soporte tecnico, ventas, cuenta) y devuelve la categoria adecuada con probabilidad asociada. El ejemplo de la model card muestra una clasificacion de un ticket sobre un doble cargo con 0,9135 de confianza en Fatura.
- Enrutamiento de correos y mensajes entrantes: en un flujo de atencion al cliente, se usa para decidir a que equipo o cola debe ir cada solicitud antes de que la lea un humano.
- Clasificacion de documentos internos: etiquetado de facturas, contratos o incidencias en repositorios documentales turcos sin enviar datos a servicios externos.
- Agente de decision en localdive: Karar-4B actua como modelo de decision en localdive, alternativa local y open source a OpenAI Skydive, eligiendo la siguiente accion etiquetada en cada paso del bucle del agente.
- Automatizacion de back-office en entornos con requisitos de privacidad: al ejecutarse en CPU con 3,03 GB de RAM en Q4_K_M, permite clasificar datos sensibles en la propia infraestructura.
- Filtrado y moderacion de contenido: clasificacion de mensajes en categorias predefinidas con umbrales calibrados sobre datos propios.
- Prototipado rapido de clasificadores con LLM: uso de llama.cpp u Ollama para validar categorias y prompts antes de entrenar un clasificador dedicado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (Karar-4B a precision completa) | 96,8% en decisiones turcas de validacion |
| Precision (Kev-4B, comparativa del proyecto) | 87,1% |
| Concordancia de opcion seleccionada, Q4_K_M vs precision completa | 96,7% (61 decisiones de validacion) |
| Concordancia de opcion seleccionada, Q5_K_M vs precision completa | 100,0% (61 decisiones de validacion) |
| Concordancia de opcion seleccionada, Q8_0 vs precision completa | 100,0% (61 decisiones de validacion) |
| Brecha maxima de probabilidad, Q4_K_M | 0,1430 |
| Brecha maxima de probabilidad, Q5_K_M | 0,1154 |
| Brecha maxima de probabilidad, Q8_0 | 0,0396 |

La concordancia de opcion seleccionada es una comprobacion de cuantizacion, no una puntuacion de benchmark, y se calcula sobre 61 decisiones de validacion por cuantizacion. La model card advierte que mas precision no garantiza mayor concordancia en una muestra tan pequena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,03 GB de pico con Q4_K_M a contexto de 4k; 3,39 GB con Q5_K_M; 4,77 GB con Q8_0.
- Tamano de archivo: 2,71 GB (Q4_K_M), 3,08 GB (Q5_K_M), 4,48 GB (Q8_0).
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU de consumo: si, dado el tamano (2,71-4,48 GB), cabe en cualquier GPU con 6 GB o mas de VRAM, aunque no se documentan pruebas especificas.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (mertkayacs/karar-4b), servidor JevAlt (`jevalt serve`), ModelScope y Kaggle.
- Latencia y throughput: medido en una maquina HF de 8 vCPU con 4 hilos, contexto de 4k, sin mmap y con repack activado: 15,74 s por peticion con Q4_K_M, 28,17 s con Q5_K_M y 18,56 s con Q8_0.
- Configuracion de carga recomendada: sin mmap y repack activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B (precision completa) | 4,2B | no disponible | 96,8% en decisiones turcas | Apache-2.0 | Hugging Face |
| Karar-4B-GGUF (Q4_K_M) | 4,2B | no disponible | 96,7% concordancia con precision completa | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 87,1% en decisiones turcas | no disponible | proyecto JevAlt |
| Deem-4B / Wähler-4B | 4B (segun nombre) | no disponible | no disponible | no disponible | proyecto JevAlt (ingles y aleman) |

Las alternativas directas del mismo proyecto son los modelos de decision para otros idiomas (Deem-4B para ingles y Wähler-4B para aleman). No se dispone de comparativas frente a modelos de clasificacion o LLM generalistas de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que las instrucciones plantadas (prompt injection), el texto largo irrelevante y la aritmetica de fechas siguen siendo puntos debiles del modelo.
- No esta pensado para generacion libre de texto: los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, pero las decisiones calibradas requieren el servidor JevAlt.
- Es necesario recalibrar el modelo (refit de calibration.json) sobre datos propios antes de fijar umbrales de decision.
- La evaluacion de cuantizacion se basa en solo 61 decisiones de validacion, por lo que la concordancia reportada tiene poca significacion estadistica.
- El soporte multilingue se limita a turco e ingles; no hay datos sobre otros idiomas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; conviene revisar los terminos completos antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en generacion libre ni limitaciones de contexto mas alla de la medicion a 4k.
- La arquitectura interna y el proceso de entrenamiento no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Modelo base a precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub de JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.info
- Informe de exportacion: https://huggingface.co/eschatialabs/Karar-4B-GGUF/blob/main/export-report.json
- Play Emberwick: https://emberwick.mertkayacs.com
