# kawshikbuet17/bangla-punctuation-restoration-models

## Resumen

Este repositorio no contiene un modelo unico, sino una coleccion de once modelos de restauracion de puntuacion para bengali (bangla), empaquetados en formato ONNX para su ejecucion en CPU de baja potencia y en el navegador mediante ONNX Runtime Web. El autor, kawshikbuet17, actua como recopilador y conversor: no entrena los pesos, sino que reempaqueta modelos de terceros (1-800-BAD-CODE, omnixima, HasinManjare, Horizon-Labs, itsmeaminul y SayedShaun) junto con tokenizador, fichero de configuracion `browser.json`, licencia original y README de verificacion.

La tarea que resuelven es la restauracion de puntuacion: insertar los signos danda (।), coma, interrogacion y exclamacion en texto que carece de ellos, tipicamente salida de sistemas de reconocimiento automatico del habla (ASR) o texto informal sin formato. El rango de tamanos va de 58,2 M a 237,0 M de parametros, lo que los situa en la categoria de modelos BERT pequenos y aptos para despliegue en el borde.

La relevancia actual es practica: el bengali cuenta con pocos recursos de puntuacion y estos modelos permiten postprocesar transcripciones ASR en tiempo real dentro del navegador, sin backend. El repositorio ocupa 16,4 GB e incluye copias de seguridad de cada modelo original por si estos desaparecen. La licencia es mixta y depende de cada subcarpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (token classification); variantes Muril y modelos ASR de 6, 8, 11 y 12 capas |
| Parametros totales | Entre 58,2 M y 237,0 M segun el modelo (ver tabla de componentes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen ficheros ONNX; no se detalla si estan cuantizados) |
| Idiomas soportados | Bengali (bn); un modelo adicional es multilingue con truecasing |
| Licencia | Mixta por subcarpeta: Apache-2.0 en la mayoria, "other" en dos modelos de HasinManjare, sin licencia declarada en `bangla-punct-model` |
| Formato de pesos | ONNX (variantes para navegador y servidor) |

Desglose de componentes del repositorio:

| Carpeta | Modelo original | Parametros | Licencia |
|---|---|---|---|
| punct_cap_seg_47_language | 1-800-BAD-CODE/punct_cap_seg_47_language | 58,2 M | Apache-2.0 |
| bangla-punctuation-muril6 | omnixima/bangla-punctuation-muril6 | 63,5 M | Apache-2.0 |
| bangla-punctuation-v2 | HasinManjare/bangla-punctuation-v2 | 110,0 M | other |
| bangla-punctuation-extended-v3 | HasinManjare/bangla-punctuation-extended-v3 | 110,0 M | other |
| punctuation-restoration-small | Horizon-Labs/punctuation-restoration-small | 140,6 M | Apache-2.0 |
| multilingual-punctuation-truecase-small | Horizon-Labs/multilingual-punctuation-truecase-small | 140,6 M | Apache-2.0 |
| bangla-punct-model | itsmeaminul/bangla-punct-model | 163,8 M | no declarada |
| asr-punctuation-restore-bn-6layers | SayedShaun/asr-punctuation-restore-bn | 194,4 M | Apache-2.0 |
| asr-punctuation-restore-bn-8layers | SayedShaun/asr-punctuation-restore-bn | 208,6 M | Apache-2.0 |
| asr-punctuation-restore-bn-11layers | SayedShaun/asr-punctuation-restore-bn | 229,9 M | Apache-2.0 |
| asr-punctuation-restore-bn-12layers | SayedShaun/asr-punctuation-restore-bn | 237,0 M | Apache-2.0 |

## Arquitectura y entrenamiento

Todos los modelos son encoders transformer de la familia BERT adaptados a etiquetado de tokens (token classification), con una cabeza de clasificacion que asigna a cada token una etiqueta de puntuacion (sin signo, danda, coma, interrogacion, exclamacion, y en algunos casos capitalizacion y segmentacion de frases). El modelo `bangla-punctuation-muril6` deriva de MuRIL, el encoder multilingue de Google entrenado sobre 17 lenguas indias, lo que aporta representaciones especificas para bengali. Los modelos de SayedShaun varian en profundidad (6, 8, 11 y 12 capas) y fueron entrenados por tugstugi, lo que permite elegir el equilibrio entre precision y coste computacional.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si hubo ajuste fino con RLHF o DPO (procedimientos poco habituales en tareas de etiquetado). La innovacion tecnica del repositorio no esta en el entrenamiento, sino en el empaquetado: conversion a ONNX con dos variantes por modelo (navegador y servidor), inclusion de `browser.json` con los ajustes que consume el codigo del demo y verificacion documentada de cada fichero contra el original. Esto habilita inferencia en ONNX Runtime Web sin dependencias de Python.

## Capacidades

- Restauracion de puntuacion en texto bengali sin signos: inserta danda (।), coma, interrogacion y exclamacion.
- Segmentacion de frases y capitalizacion en el modelo `punct_cap_seg_47_language` (segun su nombre, puntuacion, mayusculas y segmentacion).
- Postprocesado de salida ASR: pensado explicitamente para limpiar transcripciones de reconocimiento del habla.
- Truecasing en la variante `multilingual-punctuation-truecase-small`.
- Ejecucion en navegador mediante ONNX Runtime Web y en servidor con ONNX Runtime.
- Capacidad multilingue limitada en el modelo de Horizon-Labs; el resto es especifico de bengali.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de transcripciones ASR en bengali: tras un sistema de reconocimiento del habla, el modelo inserta los signos de puntuacion ausentes en la salida, mejorando la legibilidad de subtitulos y actas. Los modelos de 6 a 12 capas de SayedShaun estan entrenados especificamente para este escenario.
- Subtitulado en tiempo real en el navegador: al ejecutarse con ONNX Runtime Web, permite puntuar subtitulos generados por Web Speech API o modelos ASR en el propio cliente, sin enviar audio a un servidor.
- Limpieza de corpus para entrenamiento: textos raspados de redes sociales o foros bengalies suelen carecer de puntuacion; estos modelos permiten normalizarlos antes de usarlos en el preentrenamiento de modelos mayores.
- Normalizacion de documentos historicos digitalizados: OCR de prensa antigua en bengali que pierde signos puede repunturarse con el modelo de 58,2 M, el mas ligero, para procesar grandes volumenes en CPU.
- Preprocesado para traduccion automatica: insertar puntuacion antes de enviar texto bengali a un traductor mejora la segmentacion de frases y la calidad de la traduccion.
- Aplicaciones de accesibilidad: conversion de voz a texto punteado en herramientas para personas con discapacidad, ejecutandose localmente en el dispositivo.
- Enriquecimiento de chatbots y asistentes en bengali: puntuar respuestas generadas o mensajes de usuario antes de mostrarlos o almacenarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall o F1 para la tarea de restauracion de puntuacion, ni comparaciones cuantitativas entre las variantes.

## Requisitos de hardware

- VRAM estimada: al ser modelos de 58 a 237 M de parametros, la inferencia en FP32 requiere aproximadamente 0,25 a 1 GB de memoria; en INT8 se reduce a la mitad. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no necesarias. Cualquier GPU moderna (RTX 3060 en adelante) ofrece latencia muy baja, pero el diseno apunta a CPU.
- CPU: el objetivo declarado es "una CPU pequena"; los modelos de 58 a 140 M son adecuados para portatiles convencionales, y los de 194 a 237 M pueden requerir algunos cientos de milisegundos por frase en CPU de gama baja.
- Navegador: soportado mediante ONNX Runtime Web (WebAssembly, con posible aceleracion WebGPU no confirmada).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime Web, y potencialmente servidores de inferencia compatibles con ONNX como Triton. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| punct_cap_seg_47_language (este repo) | 58,2 M | no disponible | Apache-2.0 | ONNX | El mas ligero; puntuacion, mayusculas y segmentacion |
| bangla-punctuation-muril6 (este repo) | 63,5 M | no disponible | Apache-2.0 | ONNX | Basado en MuRIL, encoder multilingue indio |
| asr-punctuation-restore-bn-12layers (este repo) | 237,0 M | no disponible | Apache-2.0 | ONNX | El mas grande; orientado a ASR |
| Modelos de puntuacion bengali fuera de este repo | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre alternativas comparables |

La comparativa mas util es interna: para despliegue en navegador conviene el modelo de 58,2 M; para maxima calidad en servidor, el de 237,0 M o el de 229,9 M; para contextos multilingues, el de Horizon-Labs.

## Limitaciones y advertencias

- Licencia mixta: dos modelos de HasinManjare usan licencia "other" con restricciones propias, y `bangla-punct-model` no declara licencia, por lo que no es apto para uso comercial sin aclaracion previa.
- El repositorio es una recopilacion de terceros: la calidad y el mantenimiento dependen de los autores originales, no del recopilador.
- Riesgo de errores de puntuacion: al ser un clasificador token a token, puede insertar signos incorrectos en textos con estructuras atipicas (listas, codigo, nombres propios).
- Cobertura limitada al bengali en la mayoria de variantes; el modelo multilingue de Horizon-Labs no detalla que lenguas cubre.
- No es un modelo generativo: no puede reescribir, resumir ni razonar sobre el texto; solo etiqueta tokens.
- No se han publicado metricas de evaluacion, por lo que la eleccion entre variantes debe hacerse por prueba empirica.
- El repositorio pesa 16,4 GB por las copias de seguridad; la descarga completa es innecesaria si solo se necesita un modelo.
- Sin garantias de soporte ni actualizaciones por parte del autor del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kawshikbuet17/bangla-punctuation-restoration-models
- Demo en Spaces: https://huggingface.co/spaces/kawshikbuet17/bangla-punctuation-restoration-demo
- Modelo original 1-800-BAD-CODE/punct_cap_seg_47_language: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
- Modelo original omnixima/bangla-punctuation-muril6: https://huggingface.co/omnixima/bangla-punctuation-muril6
- Modelo original HasinManjare/bangla-punctuation-v2: https://huggingface.co/HasinManjare/bangla-punctuation-v2
- Modelo original HasinManjare/bangla-punctuation-extended-v3: https://huggingface.co/HasinManjare/bangla-punctuation-extended-v3
- Modelo original Horizon-Labs/punctuation-restoration-small: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo original Horizon-Labs/multilingual-punctuation-truecase-small: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Modelo original itsmeaminul/bangla-punct-model: https://huggingface.co/itsmeaminul/bangla-punct-model
- Modelo original SayedShaun/asr-punctuation-restore-bn: https://huggingface.co/SayedShaun/asr-punctuation-restore-bn
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
