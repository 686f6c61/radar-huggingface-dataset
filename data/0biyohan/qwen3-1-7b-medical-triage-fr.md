# 0biyohan/qwen3-1.7b-medical-triage-fr

## Resumen

Qwen3-1.7B triage medical (frances) es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario 0biyohan como prueba de concepto (POC) de un agente de IA para el triaje en el servicio de urgencias de un hospital publico, en el marco de un proyecto de formacion. El modelo adapta el transformer de 1.720.574.976 parametros al dominio medico mediante SFT con LoRA y posterior alineamiento por preferencias con DPO, fusionando ambos adaptadores en los pesos publicados en bf16.

El objetivo concreto es proponer un nivel de prioridad de triaje sobre un conjunto cerrado de tres opciones (urgencia maxima, moderada o diferida), leido a partir de las probabilidades de la respuesta del modelo, ademas de responder cuestionarios medicos de opcion multiple en frances e ingles. El modelo no ha sido entrenado con etiquetas de nivel de triaje: se apoya en casos clinicos y preguntas de dominios medicos, y en el POC las decisiones se enmarcan con reglas deterministas sobre constantes vitales y motivos benignos.

Es relevante como ejemplo reproducible de pipeline SFT+DPO sobre un modelo pequeno (1,7B) con adaptadores publicados por separado, y como caso de estudio de las limitaciones de los modelos pequenos en tareas clinicas: sobre 60 casos publicos de triaje solo acierta 23, con una fuerte tendencia a la sobretriaje. La licencia Apache 2.0 y el soporte de vLLM facilitan su experimentacion, aunque el autor advierte explicitamente que es una demostracion tecnica no validada clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA SFT + DPO fusionados |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa `--max-model-len 2048` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptadores LoRA en subcarpetas `adapters/sft` y `adapters/dpo` |
| Tamano del repositorio | 7,0 GB |
| Tamano de los pesos fusionados | 3,4 GB (bf16) |
| Parametros de los adaptadores | 17,4 M por adaptador (1 % del modelo), 70 MB cada uno |
| Plantilla de chat | ChatML (`chat_template.jinja`); fin de respuesta con `<|endoftext|>` |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Libreria | transformers; compatible con text-generation-inference y vLLM |
| Fecha de creacion | 2026-11-13 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de 1,7B parametros. Sobre el se aplica SFT con LoRA de rango 16 y alpha 32, dropout 0,05, sobre todas las capas lineales, con perdida calculada sobre todas las respuestas, 1 epoca, learning rate 2e-4 con decaimiento coseno, batch efectivo de 16 y longitud de 1.536 tokens (semilla 42). El conjunto de SFT contiene 3.500 preguntas: casos clinicos de MediQAl (preguntas abiertas y de opcion multiple con una o varias respuestas correctas, un caso por linea con todas sus preguntas) y 1.400 preguntas en ingles de UltraMedical. Los datos se anonimizaron con Presidio y spaCy y se dividieron por caso clinico, sin solapamiento entre SFT, DPO y evaluacion.

Posteriormente se aplica DPO con LoRA sobre el modelo SFT fusionado, con beta 0,1, learning rate 5e-5, 1 epoca y batch efectivo de 16, sobre 2.234 pares: 1.507 preguntas de MediQAl con la respuesta rechazada generada mediante sustitucion, omision o adicion, y 727 pares de UltraMedical-Preference verificados contra la respuesta correcta. La perdida combina DPO con un termino de verosimilitud de la respuesta elegida, que segun el autor mantiene el formato de respuesta (sin el, una de cada diez respuestas anadia explicacion). El entrenamiento uso PyTorch, Transformers, PEFT, TRL y MLflow. Los adaptadores publicados permiten reproducir exactamente los pesos fusionados (diferencia maxima nula en los 310 tensores).

## Capacidades

- Generacion de texto en frances e ingles con registro clinico, tras un mensaje de sistema de asistente medico experto.
- Clasificacion de triaje en un conjunto cerrado de tres niveles (urgencia maxima, moderada, diferida) mediante la letra generada y las probabilidades de A, B y C con `max_tokens: 1` y `logprobs`.
- Respuesta a cuestionarios medicos de opcion multiple con proposiciones A a E, tanto de respuesta unica como de respuesta multiple (2 a 5 correctas), devolviendo la letra y el texto o una lista de letras.
- Razonamiento clinico basico sobre casos con edad, motivo, sintomas, antecedentes y constantes vitales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el POC lo enmarca con reglas deterministas externas.
- Capacidades multilingues limitadas a frances e ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Triaje asistido en urgencias como POC: el modelo recibe un caso clinico estructurado y devuelve un nivel de prioridad con probabilidades asociadas, que se combinan con reglas deterministas sobre constantes vitales fuera de umbral y motivos benignos para encuadrar la decision. Adecuado por su formato de salida cerrado y su bajo coste de inferencia, siempre como apoyo y no como decision clinica.
- Formacion de personal sanitario: generacion y resolucion de cuestionarios de opcion multiple sobre casos clinicos en frances, con correccion automatica del formato (99 % de respeto al formato segun el autor) para construir bancos de preguntas y simulaciones.
- Evaluacion comparativa de tecnicas de ajuste: el repositorio publica los adaptadores SFT y DPO por separado con `run_config.json`, lo que permite reproducir el pipeline y medir el efecto del DPO sobre el SFT en un dominio acotado.
- Investigacion sobre calibracion en modelos pequenos: el sesgo de sobretriaje documentado (probabilidad a priori de 0,74 para urgencia maxima en un caso vacio) lo convierte en un caso de estudio util para probar tecnicas de calibracion y analizar el compromiso entre sensibilidad y falsos positivos.
- Prototipado de asistentes clinicos bilingues: con 1,7B parametros y pesos en bf16 de 3,4 GB, sirve para validar rapidamente interfaces de chat medico en frances e ingles antes de escalar a modelos mayores.
- Despliegue de bajo coste con vLLM: el autor documenta el servicio con `--max-model-len 2048` y `temperature: 0`, lo que permite montar un endpoint compatible con la API de OpenAI para demos y pruebas de integracion en entornos con recursos limitados.
- Clasificacion de texto clinico con logprobs: el patron de lectura de probabilidades sobre letras puede reutilizarse para otras tareas de clasificacion cerrada en dominio medico, como derivacion a especialidades o cribado de motivos de consulta.

## Benchmarks y rendimiento

Resultados de triaje sobre 60 casos publicos del conjunto clinical-triage-bilingual (20 por nivel, niveles fijados por el autor del conjunto sin validacion medica), modelo solo:

| Metrica | Resultado |
|---|---|
| Niveles correctos | 23 / 60 |
| Urgencias vitales subtriadas | 1 / 20 |
| Casos sobretriados | 36 / 60 |

Resultados en cuestionarios medicos franceses (828 preguntas del test, casos no vistos), respuesta exactamente igual a la correcta:

| Conjunto | Preguntas | SFT solo | SFT + DPO | Respuesta mas frecuente |
|---|---|---|---|---|
| MediQAl `mcqu` (una respuesta) | 389 | 0,432 | 0,445 | 0,211 |
| MediQAl `mcqm` (2 a 5 respuestas) | 439 | 0,109 | 0,121 | 0,059 |

Segun el autor, no hay regresion atribuible al DPO (McNemar, p = 0,36), el formato se respeta en el 99 % de los casos y las proposiciones marcadas de mas son 0. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 para los pesos fusionados (3,4 GB) mas el espacio de cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja a rangos de 2 GB o 1,2 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente con vLLM; RTX 4090, RTX 3090, RTX 4080 o superiores para inferencia en consumer GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM (documentado por el autor con `--max-model-len 2048`), transformers, text-generation-inference (etiqueta `text-generation-inference`), y llama.cpp/Ollama solo si se generan pesos GGUF, que no se publican en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B triage medical (este) | 1,72B | no disponible (ejemplo a 2048) | SFT LoRA + DPO para triaje y QCM medicos en fr/en | apache-2.0 | Hugging Face, adaptadores publicados |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | Modelo base generalista sin ajuste medico | apache-2.0 | Hugging Face |
| MediQAl (referencia de datos) | no aplica | no aplica | Conjunto de evaluacion de QCM medicos en frances | no disponible | Hugging Face (ANR-MALADES/MediQAl) |
| UltraMedical-Preference (referencia de datos) | no aplica | no aplica | Preferencias medicas en ingles usadas para DPO | no disponible | Hugging Face (TsinghuaC3I) |

No se dispone en la informacion proporcionada de resultados de benchmarks de otros modelos medicos comparables para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo de demostracion tecnica: no emite diagnosticos, no sustituye el criterio medico y no esta validado clinicamente. No ha visto ningun ejemplo etiquetado con nivel de triaje.
- Sesgo de sobretriaje: probabilidad a priori de 0,74 para urgencia maxima en un caso vacio y 36 de 60 casos sobretriados en la evaluacion publica. Una calibracion del prior mejora 5 niveles pero subtria mas de la mitad de las urgencias vitales, por lo que el autor no la usa.
- Dificultad para distinguir urgencia vital de urgencia moderada, con 1 de 20 urgencias vitales subtriadas en el conjunto de prueba.
- Riesgo de alucinacion inherente a un modelo de 1,7B en dominio clinico; el formato cerrado de respuesta reduce pero no elimina este riesgo.
- Cobertura limitada a frances e ingles; no se documenta soporte de castellano ni de otros idiomas.
- El conjunto de evaluacion de triaje tiene niveles fijados por su autor sin validacion medica, lo que limita la interpretabilidad de las metricas.
- La respuesta termina en `<|endoftext|>` y no en `<|im_end|>`, porque el modelo base no fue entrenado con ese token; debe respetarse la plantilla ChatML para evitar degradacion.
- El adaptador DPO debe aplicarse despues de fusionar el SFT; su `adapter_config.json` cita el modelo base, lo que puede inducir a error si se carga de forma aislada.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja explicitamente cualquier uso clinico real sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0biyohan/qwen3-1.7b-medical-triage-fr
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/0biyohan/triage-medical-bilingual
- Dataset MediQAl: https://huggingface.co/datasets/ANR-MALADES/MediQAl
- Dataset UltraMedical-Preference: https://huggingface.co/datasets/TsinghuaC3I/UltraMedical-Preference
- Dataset de evaluacion de triaje: https://huggingface.co/datasets/BenoitJT-GIRARD/clinical-triage-bilingual
