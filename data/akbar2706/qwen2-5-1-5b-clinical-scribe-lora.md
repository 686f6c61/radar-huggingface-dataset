# Akbar2706/qwen2.5-1.5b-clinical-scribe-lora

## Resumen

El modelo `Akbar2706/qwen2.5-1.5b-clinical-scribe-lora` es un adaptador LoRA (entrenado con QLoRA y Unsloth) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario de Hugging Face Akbar2706. Su proposito es convertir una conversacion medico-paciente en una nota clinica estructurada en JSON con cinco campos: `chief_complaint`, `history`, `medications`, `assessment` y `plan`. Resuelve una tarea concreta de documentacion clinica automatica (clinical scribing) sobre el conjunto de datos ACI-Bench.

El modelo tiene 1.500 millones de parametros en su base, un tamano que permite ejecutarlo en GPU de consumo, y se distribuye como adaptador PEFT en formato safetensors. Su relevancia radica en que demuestra que un ajuste fino muy ligero (rango 8, 1,7 minutos de entrenamiento en una RTX 5080, 13,46 GiB de VRAM pico) puede mejorar drasticamente la adherencia a un formato JSON estricto frente al modelo base, pasando de un 0,0 % a un 98,3 % de salidas JSON validas con exactamente cinco campos de texto.

Ahora bien, el propio autor advierte explicitamente de que el modelo no es apto para uso clinico: se entreno con solo 66 encuentros sinteticos o simulados, inventa hechos (incluidas dosis de farmacos) y en el 62 % de sus notas de test aparece una afirmacion de tipo "denies ..." sobre algo que no figura en la conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador LoRA: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | mkieffer/ACI-Bench |
| Pipeline | text-generation |
| Tamano del repositorio | 0,0 GB (solo adaptador) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros. El ajuste se realizo con QLoRA usando Unsloth, con tasa de aprendizaje 0,0002, 5 epocas (la mejor fue la 3), tamano de lote efectivo 4 y un tiempo total de entrenamiento de 1,7 minutos en una NVIDIA GeForce RTX 5080 con un pico de VRAM de 13,46 GiB. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

Los datos de entrenamiento proceden de ACI-Bench (Yim et al., 2023, licencia CC BY 4.0), pero solo se usaron 66 encuentros sinteticos o simulados. Los objetivos de cinco campos se derivaron de las notas de referencia mediante reglas, no son etiquetas de clinicos. La evaluacion se hizo sobre 120 encuentros de test reservados de ACI-Bench. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.); la unica recomendacion de inferencia es usar el prompt de sistema de `scribe/prompts.py`, decodificacion greedy y una penalizacion de repeticion de 1,1 sobre los ultimos 256 tokens, sin la cual el modelo tiende a repetirse.

## Capacidades

- Generacion de texto en ingles orientada a resumen y estructura de notas clinicas.
- Conversion de conversaciones medico-paciente en JSON con cinco campos de texto: `chief_complaint`, `history`, `medications`, `assessment` y `plan`.
- Salida JSON valida y con formato estricto en el 98,3 % de los casos de test (frente al 0,0 % del base).
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-1.5B-Instruct, aunque no evaluados en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Prototipado de documentacion clinica automatica: convertir transcripciones de consultas en notas estructuradas JSON con cinco campos, aprovechando que el adaptador produce JSON valido en el 98,3 % de los casos de test. Adecuado para demostraciones y validacion de pipelines, no para uso real con pacientes.
- Investigacion en ajuste fino eficiente: servir como ejemplo reproducible de QLoRA con Unsloth sobre un modelo de 1,5B, con codigo, evaluacion y analisis de errores publicados en el repositorio de GitHub del autor.
- Generacion de datos sinteticos de notas clinicas: usar el modelo para producir borradores JSON que luego se revisan y corrigen manualmente, dado que inventa hechos y dosis.
- Evaluacion de formatos estructurados: emplear el modelo como linea base en experimentos de adherencia a esquemas JSON, comparando la salida del adaptador con la del base.
- Educacion y formacion: mostrar a estudiantes de informatica medica como un modelo pequeno puede ajustarse a una tarea de dominio con muy pocos recursos (1,7 minutos en una RTX 5080).
- Integracion en pipelines de investigacion sobre ACI-Bench: reproducir las metricas ROUGE-L y de validez JSON sobre los 120 encuentros de test reservados.
- Pruebas de inferencia en GPU de consumo: desplegar el adaptador junto al base en una unica GPU consumer para experimentos de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 120 encuentros de test reservados de ACI-Bench:

| Metrica | Base | Fine-tuned |
|---|---|---|
| JSON valido, exactamente cinco campos de texto | 0,0 % | 98,3 % |
| ROUGE-L F1 (salida invalida puntua 0) | 0,000 | 0,300 |
| Cinco campos, cualquier forma JSON | 94,2 % | 98,3 % |
| ROUGE-L F1 (contenido, cualquier formato) | 0,182 | 0,304 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento QLoRA alcanzo un pico de 13,46 GiB en una RTX 5080. La inferencia del adaptador sobre el base de 1,5B en precision completa o cuantizada sera muy inferior, pero no se documenta.
- GPU recomendadas: NVIDIA GeForce RTX 5080 para entrenamiento (dato del autor); para inferencia, cualquier GPU consumer con suficiente VRAM para el modelo base de 1,5B.
- Cabe en GPU consumer: si, segun el dato de entrenamiento en RTX 5080; no se especifican modelos concretos de inferencia.
- Opciones de despliegue: no se documentan; al ser un adaptador PEFT sobre Qwen2.5-1.5B-Instruct, seria compatible con el ecosistema de transformers/PEFT, pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `Qwen/Qwen2.5-1.5B-Instruct` actua como alternativa directa (misma arquitectura y tamano, sin adaptador), y los resultados de la tabla de benchmarks muestran la diferencia entre ambos en la tarea de notas clinicas.

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-clinical-scribe-lora | 1,5B (base) + adaptador LoRA | no disponible | 98,3 % JSON valido; ROUGE-L 0,300 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible | 0,0 % JSON valido; ROUGE-L 0,000 | Apache 2.0 | Hugging Face |
| Otros modelos de clinical scribing | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para uso clinico: el autor lo declara explicitamente.
- Entrenado con solo 66 encuentros sinteticos o simulados, lo que limita la generalizacion.
- Inventa hechos, incluidas dosis de farmacos.
- El 62 % de las notas de test contienen una afirmacion "denies ..." sobre algo que no aparece en la conversacion.
- Los objetivos de cinco campos se derivaron con reglas de las notas de referencia, no son etiquetas de clinicos.
- Tiende a repetirse sin penalizacion de repeticion de 1,1 sobre los ultimos 256 tokens.
- Solo soporta ingles.
- Requiere el prompt de sistema de `scribe/prompts.py` y decodificacion greedy para un funcionamiento correcto.
- Licencia Apache 2.0: permite uso comercial, pero el caveat clinico anterior prevalece.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de validacion independiente.
- Longitud de contexto no documentada en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Akbar2706/qwen2.5-1.5b-clinical-scribe-lora
- Repositorio de codigo, evaluacion y analisis de errores: https://github.com/AkbarSheikh-debug/clinical-scribe-slm
- Paper de ACI-Bench (Yim et al., 2023): https://www.nature.com/articles/s41597-023-02487-3
- Dataset ACI-Bench en Hugging Face: https://huggingface.co/datasets/mkieffer/ACI-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
