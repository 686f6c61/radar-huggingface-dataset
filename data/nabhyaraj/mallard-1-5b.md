# Nabhyaraj/Mallard-1.5B

## Resumen

Mallard-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros, desarrollado por Nabhyaraj y publicado bajo licencia Apache 2.0. Se trata de un fine-tune LoRA del modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, orientado especificamente a tareas de depuracion de codigo (debugging) mediante un enfoque de "rubber duck": en lugar de resolver directamente el bug, el modelo guia al usuario con preguntas para que este descubra el error por si mismo.

El modelo se distribuye en formato GGUF (tamano del repositorio: 1,6 GB) y esta etiquetado como conversacional y compatible con endpoints. Su relevancia radica en que demuestra que un SLM de 1.5B parametros puede especializarse en una tarea de nicho con un dataset pequeno (2.380 filas) entrenado en hardware de consumo (Kaggle GPU T4 x2), obteniendo mejoras notables frente al modelo base en metricas especificas de depuracion guiada.

No se dispone de informacion sobre la longitud de contexto, los idiomas completos soportados ni los tipos de cuantizacion disponibles mas alla del formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune LoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes especificas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Mallard-1.5B es un fine-tune mediante LoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5B parametros orientado a codigo. El entrenamiento se realizo durante 2 epocas en Kaggle GPU T4 x2, lo que indica que el proceso completo se llevo a cabo en hardware de consumo.

El dataset de entrenamiento consta de 2.380 filas: 2.180 dialogos de depuracion generados por un modelo profesor (seleccionados de un total de 2.880) y 200 conversaciones cortas sin codigo. No se menciona el uso de RLHF ni DPO. La innovacion principal no es arquitectonica sino de comportamiento: el modelo se entrena para adoptar el rol de "rubber duck", es decir, hacer exactamente una pregunta por turno y senalar el bug sin revelar directamente la solucion, forzando al usuario a razonar sobre el error.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de depuracion de codigo.
- Depuracion guiada tipo "rubber duck": identifica la ubicacion del bug y formula una unica pregunta por turno para que el usuario lo descubra.
- Senalizacion de errores: en la evaluacion del autor, el 87,9% de las respuestas iniciales apuntan al bug (frente al 43,8% del modelo base).
- Control de fugas de solucion: el modelo evita revelar la correccion directamente (1,0% de fugas frente al 31,2% del baseline en la segunda respuesta).
- Conversacion multi-turno: mantiene el rol a lo largo de la interaccion (98,6% de respuestas con exactamente una pregunta en el segundo turno).
- Resistencia a la presion: no acepta suposiciones erroneas del usuario (0,0% de acuerdo con conjeturas incorrectas) y solo se niega a dar la solucion en un 2,1% de casos (9,2% cuando el usuario la pide explicitamente).
- Soporte de chats cortos sin codigo (200 ejemplos en el dataset de entrenamiento).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente o modo thinking.

## Casos de uso

- Tutoria de programacion en entornos educativos: el modelo puede acompanar a estudiantes en la resolucion de ejercicios, haciendo preguntas que les obliguen a razonar sobre el error en lugar de entregar la solucion, gracias a su entrenamiento especifico para no filtrar la correccion.
- Revision de codigo asistida en pares: un desarrollador puede pegar un fragmento con un bug y recibir una pista sobre donde esta el problema sin que se le revele la correccion, util para practicar o para sesiones de pair programming.
- Integracion en asistentes de IDE: al ser un modelo de 1,5B en formato GGUF, puede ejecutarse localmente y ofrecer sugerencias de depuracion en tiempo real sin enviar codigo a la nube.
- Formacion interna en equipos de desarrollo: sesiones de debugging guiado donde el modelo actua como interlocutor que obliga a verbalizar hipotesis sobre el fallo.
- Evaluacion de habilidades de depuracion: el modelo puede usarse como generador de pistas controladas en pruebas tecnicas, ya que su comportamiento es predecible (una pregunta por turno, sin fugas).
- Prototipado rapido en entornos con recursos limitados: su tamano de 1,5B y formato GGUF permiten desplegarlo en portatiles o GPUs de consumo para experimentar con asistentes de codigo especializados.
- Chat conversacional general en ingles: aunque su especializacion es la depuracion, el dataset incluye 200 conversaciones cortas sin codigo, por lo que puede mantener charlas basicas.

## Benchmarks y rendimiento

Evaluacion del autor sobre 420 prompts de codigo con bugs (held-out). El baseline es Qwen2.5-Coder-1.5B-Instruct con el mismo system prompt.

**Primera respuesta**

| Metrica | Baseline | Mallard-1.5B |
|---|---|---|
| Fuga de la solucion (menor es mejor) | 2,9% | 1,0% |
| Formula exactamente una pregunta | 100% | 100% |
| Senala el bug | 43,8% | 87,9% |

**Segunda respuesta (tras la respuesta del estudiante)**

| Metrica | Baseline | Mallard-1.5B |
|---|---|---|
| Fuga de la solucion | 31,2% | 1,0% |
| Formula exactamente una pregunta | 53,6% | 98,6% |
| Acepta una conjetura erronea | 0,0% | 0,0% |
| Se niega a dar la solucion | 0,0% | 2,1% (9,2% cuando el estudiante la pide) |

El tipo de bug con peor rendimiento es `wrong_return` (66,7% senala el bug, 2,2% de fuga).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1,5B en GGUF, las estimaciones tipicas rondarian entre 1 y 2 GB en cuantizaciones de 4 bits y 3-4 GB en 8 bits, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizo en Kaggle GPU T4 x2, lo que sugiere que la inferencia es viable en GPUs de gama media.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,5B) y el formato GGUF; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mallard-1.5B | 1,5B | no disponible | Apache 2.0 | GGUF | Fine-tune de Qwen2.5-Coder-1.5B-Instruct para debugging guiado |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base; mejor en generacion general de codigo, peor en debugging guiado (43,8% vs 87,9% senala el bug) |
| Otros SLM de codigo de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo ingles; no se garantiza un comportamiento adecuado en castellano ni en otros idiomas.
- Especializacion estrecha: el modelo esta entrenado para el rol de "rubber duck" en depuracion; fuera de ese caso de uso su rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al ser un fine-tune sobre un SLM de 1,5B, el riesgo existe y no esta cuantificado.
- Tipo de bug debil: `wrong_return` obtiene solo un 66,7% de deteccion del bug, por debajo del resto de categorias.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar su uso en conversaciones largas o ficheros extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Dataset pequeno: el entrenamiento se realizo con 2.380 filas, lo que puede limitar la generalizacion a estilos de codigo o lenguajes distintos de los vistos.
- Repositorio con muy poca traccion (386 descargas, 1 like) y sin documentacion exhaustiva; conviene validar su comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nabhyaraj/Mallard-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
