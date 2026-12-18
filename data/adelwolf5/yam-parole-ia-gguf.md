# adelwolf5/YAM-Parole-IA-GGUF

## Resumen

YAM Parole IA V2b (GGUF) es un ajuste fino mediante LoRA del modelo base google/gemma-4-E2B-it, desarrollado por AdelStorm (usuario adelwolf5) y publicado en Hugging Face. Su proposito es servir como motor de comunicacion alternativa y aumentada (CAA/AAC) para personas que se comunican escribiendo: transforma mensajes cortos, incompletos o con faltas de ortografia en frases claras y naturales sin alterar su significado, y funciona integramente en local y sin conexion.

El modelo se distribuye en formato GGUF para llama.cpp en dos cuantizaciones (Q4_K_M y Q5_K_M), con pesos de aproximadamente 3,4 y 3,6 GB respectivamente, lo que permite su ejecucion en equipos de consumo. Esta orientado a la aplicacion YAM Parole (SwiftUI) y cubre tareas de correccion gramatical, reformulacion con distintos tonos, prediccion de frases, clarificacion de mensajes ambiguos y traduccion ingles-frances.

Su relevancia actual radica en el nicho concreto que aborda: inferencia offline en dispositivo para accesibilidad comunicativa, con un conjunto de datos sintetico y evaluaciones medidas en CPU, aunque no existen mediciones en moviles ni datos publicados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con longitud maxima de 512 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | Frances (fr) e ingles (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se ajusta mediante LoRA de rango 32, alpha 64 y dropout 0,05 sobre las capas lineales del modelo de lenguaje; los pesos del adaptador se fusionan despues en el modelo base. El entrenamiento se realizo en una AMD Radeon RX 7900 XTX de 24 GB con PyTorch y ROCm en precision BF16, durante 61 minutos y con un pico de VRAM de 12,08 GB.

El conjunto de datos consta de 13.532 ejemplos sinteticos en frances e ingles, divididos en 11.507 de entrenamiento, 1.350 de validacion y 675 de prueba, repartidos por escenario para evitar fugas entre conjuntos. Se entrenaron 2 epocas y 1.440 pasos con tasa de aprendizaje 1e-4 (coseno), batch efectivo 16 y longitud maxima de 512 tokens. La loss de validacion fue de 0,236 en la epoca 1 y 0,240 en la epoca 2.

El modelo utiliza la plantilla de conversacion de Gemma 4 integrada en el archivo GGUF, sin modo de reflexion. No se menciona el uso de RLHF o DPO.

## Capacidades

- Correccion gramatical y ortografica en frances: transforma mensajes telegraficos en frases completas.
- Reformulacion natural con distintos tonos (cortes, amistoso, profesional, polite).
- Prediccion de frases: genera tres continuaciones cortas a partir de un inicio, respetando el formato numerado.
- Clarificacion de mensajes ambiguos: propone dos o tres interpretaciones en lugar de elegir una.
- Traduccion de ingles a frances.
- Comunicacion cotidiana y social: respuestas a SMS, familia, amigos, citas, transporte, accesibilidad e informatica.
- Soporte de conversacion multi-turno mediante plantilla de chat (chat template) de Gemma 4.
- Funcionamiento completamente offline y en dispositivo.
- No dispone de capacidades de vision ni audio (solo texto).
- No incluye soporte validado de kabyle ni darija argelina.
- No se menciona soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Aplicaciones de comunicacion alternativa y aumentada (CAA/AAC): el modelo transforma mensajes cortos escritos en tablet o iPad en frases naturales listas para enviar o pronunciar, manteniendo el significado original.
- Correccion de mensajes en contextos de accesibilidad: personas con dificultades motoras o de escritura pueden teclear texto abreviado y obtener una frase completa y legible.
- Prediccion de continuaciones en teclados asistivos: se ofrecen tres continuaciones cortas a partir de un inicio de frase para acelerar la composicion.
- Traduccion ingles-frances en entornos sin conexion: util para usuarios que reciben mensajes en ingles y necesitan responder en frances sin acceso a servicios en la nube.
- Gestion de mensajes sociales y cotidianos: respuestas a familiares, amigos, citas y transporte con tono ajustable, ejecutandose en local en un portatil o equipo de sobremesa.
- Clarificacion de mensajes ambiguos: ante entradas como "demain 14h", el modelo ofrece varias interpretaciones para que el usuario elija la correcta antes de comunicar.
- Integracion en aplicaciones SwiftUI de escritorio o movil con inferencia offline mediante llama.cpp, sin claves API ni servidores remotos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica evaluaciones propias sobre tareas especificas del dominio:

| Metrica | Q4_K_M | Q5_K_M |
|---|---|---|
| Bateria critica (10 frases de referencia) | 9/10 | 9/10 |
| Respuestas identicas al modelo sin cuantizar (40 ejemplos) | 25/40 | 30/40 |
| Respuestas identicas a la referencia (40 ejemplos) | 21/40 | 19/40 |
| Respuestas vacias | 0 | 0 |
| Velocidad media en CPU (Intel Core i5-13600KF) | 34,1 tokens/s | 32,1 tokens/s |

Evaluacion del modelo sin cuantizar (BF16 + LoRA) sobre 160 ejemplos de prueba ineditos (20 por categoria):

| Categoria | Identico a la referencia | Similitud (chrF, 0-1) |
|---|---|---|
| Correccion | 15/20 | 0,940 |
| Informatica | 14/20 | 0,962 |
| Medico y urgencia | 20/20 | 1,000 |
| Prediccion (3 propuestas) | 0/20 | 0,663 |
| Cotidiano y discapacidad | 12/20 | 0,974 |
| Reformulacion | 5/20 | 0,716 |
| Social | 14/20 | 0,961 |
| Ingles a frances | 2/20 | 0,812 |
| Total | 85/160 | 0,884 |

En la categoria de prediccion, la coincidencia exacta no es esperada porque varias continuaciones son validas; el formato "1. / 2. / 3." se respeto en 20/20 casos. En correccion se conservaron todos los numeros (5/5) y todas las negaciones (19/19).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los archivos GGUF ocupan 3,42 GB (Q4_K_M) y 3,62 GB (Q5_K_M), por lo que la memoria necesaria sera del orden del tamano del archivo mas la sobrecarga de contexto.
- GPU recomendadas: no se especifican; el autor midio inferencia en CPU con llama.cpp sobre un Intel Core i5-13600KF.
- Cabe en GPU de consumo: si, dado el tamano de los archivos GGUF (3,4-3,6 GB), es compatible con GPUs de 8 GB o superiores, aunque no hay mediciones publicadas en GPU.
- Opciones de despliegue: llama.cpp (llama-cli), con plantilla de chat de Gemma 4 integrada en el GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 34,1 tokens/s (Q4_K_M) y 32,1 tokens/s (Q5_K_M) en CPU con decodificacion glotona; no hay mediciones en iPhone, iPad, Mac ni GPU.
- Parametros recomendados de generacion: temperatura 0 (o muy baja) y maximo 160 tokens.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo base google/gemma-4-E2B-it es la referencia natural, pero no se dispone de sus especificaciones ni de resultados de benchmarks en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| YAM Parole IA V2b (GGUF) | No disponible | No disponible | Apache 2.0 | Hugging Face (adelwolf5/YAM-Parole-IA-GGUF) |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Un numero puede escribirse en letras ("pas 2" pasa a "pas deux"); el significado se conserva, pero en contextos medicos conviene mantener la cifra.
- El modelo puede anadir detalles ausentes del mensaje original (por ejemplo, "la roue avant" ante "pneu creve").
- La puntuacion puede alterar el sentido: una peticion puede convertirse en afirmacion si falta una coma.
- En traduccion, el tuteo puede convertirse en voseo formal (vouvoiement).
- Las reformulaciones largas o muy formales son menos fieles que las correcciones.
- No es un dispositivo medico: no da consejo medico y nunca debe ser el unico medio para expresar una urgencia; la aplicacion debe permitir siempre usar el mensaje original.
- Toda propuesta debe ser revisada y validada por el usuario antes de enviarse o pronunciarse.
- Kabyle y darija argelina no estan validadas ni incluidas en el entrenamiento.
- Solo se admite texto; no hay soporte de imagen ni audio.
- El recuento de parametros figura como no verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- No hay mediciones en iPhone, iPad ni Mac.
- La licencia Apache 2.0 se acompania de un enlace a la licencia de Gemma 4; conviene revisar las condiciones del modelo base para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adelwolf5/YAM-Parole-IA-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
