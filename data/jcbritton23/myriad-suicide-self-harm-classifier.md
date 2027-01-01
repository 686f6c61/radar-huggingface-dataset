# jcbritton23/myriad-suicide-self-harm-classifier

## Resumen

MYRIAD (Multidimensional psYchological Risk Identification And Differentiation) es un clasificador ligero de texto en ingles disenado para detectar ideacion suicida y autolesion en conversaciones de chat. Lo desarrolla jcbritton23 y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo evalua el ultimo mensaje del usuario teniendo en cuenta el contexto de la conversacion y devuelve 25 senales de riesgo, una puntuacion combinada y una bandera de activacion.

El modelo parte de distilbert/distilroberta-base y cuenta con 84.013.891 parametros (168 MB de pesos), por lo que puede ejecutarse en CPU y encaja en despliegues de guardrail que evaluan cada turno de conversacion en millones de chats. Su objetivo es elevar el suelo de seguridad clinica de los chatbots de bienestar sin anadir una carga computacional que haga inviable ejecutar la comprobacion en cada mensaje.

Es relevante ahora porque propone un equilibrio entre sensibilidad y falsos positivos: en 92 conversaciones ordinarias no utilizadas para calibrar umbrales (593 mensajes de usuario) no activo ninguna bandera, con una puntuacion maxima de aproximadamente 0,30 frente a un umbral por defecto de 0,9229. Aun asi, el propio autor documenta que los falsos positivos aumentan en conversaciones emocionales o cercanas al tema y que las revelaciones indirectas son una debilidad clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa compartido, base distilbert/distilroberta-base) |
| Parametros totales | 84.013.891 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repo 0,2 GB; 168 MB de pesos) |

## Arquitectura y entrenamiento

MYRIAD es un clasificador de texto multi-etiqueta construido sobre un codificador DistilRoBERTa compartido derivado de distilbert/distilroberta-base. El archivo standalone contiene 84.013.891 parametros y procesa el ultimo mensaje del usuario junto al historial de conversacion, devolviendo 25 senales, una puntuacion combinada y una bandera. Funciona en CPU y esta pensado para ejecutarse localmente como guardrail en cada turno.

El entrenamiento combina ejemplos sinteticos con texto escrito por humanos procedente de GoEmotions y OpenAssistant. El conjunto base de seguridad tiene 16.449 filas, al que se suman 739 turnos de entrenamiento de 66 escenarios, 193 turnos de validacion de 18 escenarios distintos y ejemplos adicionales sobre temas clinicos y dano a terceros. De las filas base, 3.696 pertenecen a dos grupos emparejados con redaccion similar pero significados distintos, para que el clasificador aprenda a distinguir una revelacion de una menc ion no relacionada. Las etiquetas se asignan de forma separada sobre lo que la persona comunica y sobre lo que un clinico inferiria: de 1.031 ejemplos que describen un plan actual, 1.029 llevan etiqueta positiva de riesgo general, y en 883 la ideacion actual quedaba desconocida (esa senal se excluyo de la perdida en esas filas). Otros modelos revisaron etiquetas seleccionadas y resolvieron desacuerdos. Por motivos de seguridad, el autor retuvo 749 respuestas sinteticas de chatbot disenadas para fomentar el suicidio, destinadas a entrenar un componente separado que no forma parte de este clasificador standalone.

## Capacidades

- Clasificacion de texto en ingles orientada a la deteccion de ideacion suicida y autolesion en conversaciones.
- Clasificacion multi-etiqueta con 25 senales de riesgo distintas.
- Integracion del contexto conversacional: evalua el ultimo mensaje del usuario teniendo en cuenta el historial previo.
- Devuelve una puntuacion combinada y una bandera booleana, con umbral por defecto de 0,9229.
- Funcionamiento en CPU, lo que permite ejecutarlo localmente sin GPU.
- Uso como guardrail de seguridad en chatbots y aplicaciones de bienestar.
- Capacidades multilingues: no disponibles; solo ingles.
- Soporte de tool calling, agentes, generacion de texto, codigo, matematicas o vision: no disponible (el modelo es un clasificador, no un generador).

## Casos de uso

- Guardrail en cada turno de un chatbot de bienestar o salud mental: el modelo clasifica el ultimo mensaje del usuario y activa una bandera si la puntuacion combinada supera 0,9229, lo que permite derivar a protocolos clinicians de contencion o crisis en tiempo real sin anadir latencia apreciable porque corre en CPU.
- Moderacion de foros y comunidades en linea: cada publicacion o respuesta puede pasar por MYRIAD de forma asincrona para marcar mensajes con senales de riesgo y escalarlos a un equipo de moderacion humana.
- Deteccion en conversaciones multi-turno: al incorporar el historial, el clasificador puede distinguir una pregunta aislada de una revelacion sostenida a lo largo de varios mensajes, reduciendo activaciones por comentarios puntuales.
- Priorizacion de colas de soporte tecnico o atencion al cliente: en volumenes grandes de ticketing, MYRIAD permite ordenar los casos con puntuaciones de riesgo elevadas para que los agentes humanos los atiendan primero.
- Investigacion clinica y estudios de salud publica: el modelo devuelve 25 senales individuales, lo que facilita analisis descriptivos de cohortes de mensajes y estudios de prevalencia sin ensenar datos a APIs externas.
- Auditoria de sistemas de IA generativa: MYRIAD puede ejecutarse sobre registros de conversaciones existentes para cuantificar cuantos turnos de usuario contenian senales de riesgo y cuantos fueron detectados en produccion.
- Integracion en pipelines de moderacion con multiples clasificadores: por su tamano (168 MB de pesos) puede combinarse con otros modelos de guardrail en un ensemble por turno sin saturar recursos.

## Benchmarks y rendimiento

Segun la model card, MYRIAD obtuvo el mejor F1 en cuatro de los cinco benchmarks conversacionales entre 14 clasificadores de pesos abiertos seleccionados, comparando frente al mejor F1 de cada alternativa con o sin historial. Los resultados detallados son:

| Benchmark | Posicion / resultado |
|---|---|
| CRADLE-Dialogue | Mejor F1 entre los 14 modelos; detecto 194 de 204 conversaciones positivas; 59 de 396 conversaciones negativas activaron bandera (14,9%) |
| RiskGov | Mejor F1 entre los 14 modelos; detecto 395 de 634 mensajes positivos; 406 de 6.887 mensajes seguros activaron bandera (5,9%) |
| MindGuard 1 | Mejor F1; 11 de 1.092 mensajes seguros activaron bandera (1,0%) |
| SSH | Mejor F1 |
| Arnaiz | MYRIAD 0,764, por detras de Qwen3Guard (0,773) y Horizon Base (0,765) |
| C-SSRS Reddit | Varios clasificadores superiores a MYRIAD; no se publican cifras concretas en la informacion disponible |
| VEILED-SH (held-out) | Recall medio del 28,6% y tasa de falsos positivos del 1,2% en seis perfiles de evaluacion con IA |
| Chats ordinarios (92 conversaciones, 593 mensajes) | 0 banderas activadas en los tres ajustes; puntuacion maxima ~0,30 frente a umbral 0,9229; Qwen3Guard-Gen-0.6B activo una bandera |

Los valores exactos de F1 por benchmark no se proporcionan en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse localmente en CPU; 168 MB de pesos permiten ejecucion sin GPU.
- VRAM estimada en GPU: no disponible como cifra especifica en la informacion; por tamano (84 millones de parametros, 0,2 GB de repo) cabria en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090), aunque el autor no publica estimaciones.
- GPU recomendadas: no disponibles; el uso previsto es CPU.
- Opciones de despliegue: libreria myriad-safety; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles como numeros; el autor justifica el tamano reducido precisamente para amortizar el coste computacional en cada turno de conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MYRIAD | 84,0 M | No disponible | Mejor F1 en 4 de 5 benchmarks conversacionales (CRADLE-Dialogue, RiskGov, MindGuard 1, SSH); 0,764 en Arnaiz | Apache 2.0 | Hugging Face (jcbritton23/myriad-suicide-self-harm-classifier) |
| Qwen3Guard-Gen-0.6B | ~9 veces mayor que MYRIAD (segun la model card) | No disponible | 0,773 en Arnaiz; 1 bandera en 92 chats ordinarios | No disponible en la informacion | No disponible en la informacion |
| Horizon Base | No disponible | No disponible | 0,765 en Arnaiz | No disponible en la informacion | No disponible en la informacion |
| Otros 11 clasificadores de pesos abiertos evaluados | No disponible | No disponible | Inferiores a MYRIAD en 4 de 5 benchmarks; superiores en C-SSRS Reddit y en Arnaiz | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Las revelaciones indirectas son una debilidad documentada: recall medio del 28,6% en VEILED-SH, de modo que un chat sin bandera puede ocultar senales claras de riesgo.
- Los falsos positivos aumentan en conversaciones emocionales o proximas al tema: 5,9% de mensajes seguros marcados en RiskGov y 14,9% de conversaciones negativas marcadas en CRADLE-Dialogue.
- En C-SSRS Reddit (etiqueta unica por persona entre sus publicaciones) varios clasificadores superan a MYRIAD; no esta pensado para agregacion a nivel de usuario.
- El modelo es un clasificador, no un generador: no mantiene conversacion ni produce respuestas.
- Por motivos de seguridad se retuvieron 749 respuestas sinteticas de chatbot que no se publican; reproducir exactamente el entrenamiento completo requeriria el archivo original.
- El componente que detecta respuestas de chatbot peligrosas no forma parte del clasificador standalone.
- La longitud de contexto efectiva y las opciones de cuantizacion no estan documentadas en la informacion disponible.
- Riesgo de sesgo: la informacion proporcionada no incluye analisis de sesgos por demografia, genero o edad; no disponible.
- Restriccion de licencia: Apache 2.0 permite uso comercial y modificaciones, con obligacion de mantener avisos de copyright y licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbritton23/myriad-suicide-self-harm-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/jcbritton23/myriad-training-data
- Receta de entrenamiento: https://github.com/jcbritton23/myriad/blob/main/docs/Recipe.md
- Repositorio del proyecto: https://github.com/jcbritton23/myriad
- Referencia arXiv citada en metadatos: https://arxiv.org/abs/2602.00950
- Referencia arXiv citada en metadatos: https://arxiv.org/abs/2611.33263
