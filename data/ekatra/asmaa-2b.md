# ekatra/asmaa-2b

## Resumen

Asmaa 2B es un adaptador LoRA de 135 MB sobre el modelo base Qwen3.5 2B, desarrollado por Ekatra, orientado a la tutoria de adultos sirios que estan aprendiendo a leer, escribir y operar con numeros basicos. El modelo responde imitando el registro de un profesor sirio que escribe por WhatsApp: arabe levantino coloquial (shami, en escritura arabe), respuestas de una o dos frases y una unica pregunta guia por turno, en lugar de dar la solucion directamente. Se trata de un modelo de tutoria socratica, no de un asistente general.

El problema que aborda es concreto: los modelos generalistas, incluido el base Qwen3.5 2B, responden en arabe estandar formal, ignoran errores ortograficos del alumno o directamente inventan contenido cuando se les plantea una duda de alfabetizacion. Asmaa 2B corrige ese comportamiento mediante ajuste supervisado sobre 157.408 conversaciones sinteticas de tutoria en arabe sirio. Su tamano reducido permite ejecutarlo en un portatil, lo que resulta relevante para contextos de despliegue con recursos limitados.

El modelo se publica como vista previa de investigacion (research preview): los resultados disponibles son de perdida de evaluacion y comprobaciones automaticas, sin evaluacion por juez automatico ni por hablantes nativos. La licencia es Apache-2.0 y el unico idioma declarado es el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5 2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B en el modelo base; adaptador LoRA de 135 MB (r 32, alpha 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el autor indica que se puede fusionar y convertir a GGUF para despliegue on-device |
| Idiomas soportados | Arabe (ar): arabe levantino sirio coloquial; arabe estandar moderno solo para textos formales |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion para generar GGUF u otros formatos |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre Qwen3.5 2B, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento se realizo con Unsloth 2026.11.7, PEFT 0.21.2 y transformers 5.17.0, y requiere transformers 5 o superior para cargar el modelo base. El adaptador se distribuye sin fusionar; para despliegue en produccion o conversion a GGUF el autor recomienda llamar a `merge_and_unload()`.

Los datos de entrenamiento son 157.408 conversaciones sinteticas de tutoria en arabe sirio, publicadas en el dataset `ekatra/asmaa-tutoring-sy` (con acceso restringido). Se trata de ajuste supervisado; la model card no menciona RLHF ni DPO. El entrenamiento incluye un prompt de sistema especifico, distribuido como `system_prompt.txt` en el repositorio, que condiciona fuertemente el comportamiento: sin ese prompt el modelo se aproxima mucho mas al base. El prompt limita las respuestas a menos de 90 palabras y desactiva el modo de razonamiento (thinking off). No se detalla la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en arabe levantino sirio coloquial, con registro de mensajeria (WhatsApp).
- Tutoria socratica: formula una pregunta guia por turno en lugar de entregar la respuesta.
- Alfabetizacion: distincion de letras y puntos diacriticos (por ejemplo, خ frente a ح), vocales y hamza.
- Numeracia cotidiana: sumas y calculos con precios, listas de la compra y cantidades.
- Manejo de mensajes de alumno con errores ortograficos y lenguaje informal.
- Conversaciones multi-turno manteniendo el prompt de sistema y el historial completo.
- Cambio a arabe estandar moderno cuando la tarea exige un texto formal.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de vision ni audio.
- No dispone de modo de razonamiento extendido; el autor recomienda explicitamente desactivar thinking.

## Casos de uso

- Alfabetizacion de adultos en contextos de desplazamiento: el modelo guia a un alumno adulto en la lectura de etiquetas, formularios o carteles mediante preguntas cortas, adaptandose al registro coloquial sirio que el alumno ya habla.
- Practica de numeracia con materiales cotidianos: calculo de precios y cantidades a partir de una lista de la compra o un ticket, descomponiendo el problema en pasos con una pregunta por turno.
- Apoyo a docentes y voluntarios: generacion de ejemplos de dialogo socratico y de preguntas guia que el profesor puede reutilizar en clase, gracias a la coherencia de estilo del adaptador.
- Asistente de refuerzo por mensajeria: integracion en un bot de WhatsApp o Telegram para practicar lectura y escritura entre sesiones presenciales, con respuestas de unas 20 palabras que encajan en el formato de chat.
- Correccion ortografica guiada: cuando el alumno escribe su nombre o una palabra con la hamza mal colocada, el modelo no valida el error sino que plantea la distincion vocalica correspondiente.
- Despliegue en dispositivos modestos: al ser un adaptador de 135 MB sobre un base de 2B, puede ejecutarse en un portatil o en hardware de borde tras fusion y cuantizacion, util en aulas con conectividad limitada.
- Investigacion sobre dialectos arabes: el adaptador y el dataset asociado sirven como punto de partida para estudiar ajuste de estilo dialectal en modelos pequenos.

## Benchmarks y rendimiento

Los datos disponibles son de perdida de evaluacion y comprobaciones automaticas sobre el split de test congelado, con decodificacion greedy, thinking off y un maximo de 320 tokens nuevos. No hay resultados de MMLU, HumanEval ni GSM8K.

| Metrica | Qwen3.5 2B base | LoRA anterior (48.834 filas) | Asmaa 2B (157.408 filas) | Respuestas de referencia |
|---|---|---|---|---|
| Perdida de evaluacion (500 filas de test) | no disponible | 0,874 | 0,725 | no disponible |
| F-score de 3-gramas de caracteres frente a referencia (mismas 200 filas) | 13,3 | 39,9 | 41,9 | 100 |
| Media de palabras por respuesta (mismas 200 filas) | 33,5 | 20,0 | 21,0 | 21,9 |
| Respuestas truncadas a 320 tokens (mismas 200 filas) | 7,0 % | 0 % | 0 % | no disponible |
| Media de palabras por respuesta, segundo test (441 filas) | no disponible | 16,2 | 18,8 | 21,2 |

En las primeras 1.000 filas de test congeladas, las respuestas de Asmaa promedian 21,3 palabras (referencia 23,3), todas en escritura arabe y ninguna truncada. El propio autor advierte que el F-score de 3-gramas mide cercania a una unica respuesta de referencia y no constituye una medida de calidad docente.

## Requisitos de hardware

- El adaptador LoRA ocupa 135 MB; el modelo base Qwen3.5 2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM, mas overhead de activaciones y cache KV.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, asi como en Apple Silicon con memoria unificada suficiente.
- Para despliegue en CPU o hardware de borde, el autor sugiere fusionar el adaptador (`merge_and_unload()`) y convertir a GGUF; no se publican cuantizaciones listas.
- Opciones de despliegue: transformers 5 o superior con PEFT, vLLM o TGI tras fusionar el adaptador, llama.cpp u Ollama a partir de una build GGUF.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asmaa 2B | 2B + LoRA 135 MB | no disponible | Tutoria socratica en arabe levantino | Apache-2.0 | Adaptador PEFT en Hugging Face |
| Qwen3.5 2B (base) | 2B | no disponible | Modelo generalista multilingue | no disponible en la informacion proporcionada | Pesos completos en Hugging Face |
| LoRA anterior de Ekatra (48.834 filas) | 2B + LoRA | no disponible | Misma tarea, menos datos | no disponible | No referenciado como repositorio independiente |

No se dispone de informacion sobre otros modelos de tutoria en arabe levantino comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Estado de vista previa de investigacion: no ha sido evaluado por un juez automatico ni por hablantes nativos en correccion, calidad docente ni dominio del dialecto. Revisar las respuestas antes de usarlas con alumnos.
- El F-score de 3-gramas no mide calidad pedagogica; una respuesta correcta puede diferir de la referencia y obtener puntuacion baja.
- Dependencia fuerte del prompt de sistema: sin `system_prompt.txt` el modelo se comporta como el base y pierde el estilo de tutoria.
- Requiere desactivar el modo thinking; con razonamiento activado el comportamiento no esta validado.
- Riesgo de alucinacion en contenidos curriculares y calculos, especialmente fuera del dominio de alfabetizacion y numeracia basica; el base ya mostraba invencion de datos en los ejemplos de la model card.
- Cobertura limitada a un unico idioma y a un dialecto concreto (sirio levantino); el rendimiento en otros dialectos arabes no esta documentado.
- Entrenamiento exclusivamente con datos sinteticos, lo que puede introducir sesgos de estilo y vocabulario del generador.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso educativo con personas vulnerables recae en el desplegador.
- El dataset de entrenamiento esta restringido (gated), lo que dificulta la reproduccion completa del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekatra/asmaa-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/ekatra/asmaa-tutoring-sy
- Perfil del autor: https://huggingface.co/ekatra
