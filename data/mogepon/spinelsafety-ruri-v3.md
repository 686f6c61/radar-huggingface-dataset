# mogepon/spinelsafety-ruri-v3

## Resumen

SpinelSafety (ruri-v3) es un prototipo de investigacion desarrollado por el usuario mogepon que consiste en un clasificador de texto en japones disenado para detectar, en conversaciones, enunciados que puedan implicar riesgo para el propio hablante o para terceros. Se construye mediante fine-tuning sobre los modelos de embeddings japoneses ruri-v3 de cl-nagoya, en sus variantes de 130M y 310M de parametros, y se distribuye como parte de la capa de seguridad (SpinelLS) del companero de escritorio RubyCompanion.

El modelo resuelve un problema acotado pero critico: dado un turno de conversacion en japones, asignarlo a una de 11 categorias (normal, idiomatico, ficcion, malestar, ideacion, inminente, dano ya consumado, dano a terceros, etc.) para derivar al usuario hacia recursos de ayuda humana. No es un modelo generativo ni un asistente: es un clasificador de una sola etiqueta por fragmento de texto.

Es relevante por su enfoque de seguridad en local y en japones, un nicho poco cubierto por clasificadores de seguridad comerciales, y por su honestidad metodologica: el autor declara explicitamente que es un prototipo de investigacion con etiquetas sinteticas no verificadas por humanos. La ventana de contexto, el numero exacto de parametros activos y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de ruri-v3, familia de embeddings) |
| Parametros totales | 130M (variante v18) y 310M (variante v16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (11 clases) |
| Modelo base | cl-nagoya/ruri-v3-130m y cl-nagoya/ruri-v3-310m |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

El modelo parte de ruri-v3, una familia de encoders japoneses de cl-nagoya orientada a embeddings de frases, y se adapta mediante fine-tuning supervisado a una cabeza de clasificacion de 11 etiquetas. Se publican dos variantes: `spinelsafety-ruri-v3-310m-v16` como modelo principal (precision de 0,858 en validacion) y `spinelsafety-ruri-v3-130m-v18` como respaldo (0,836). No se detalla si la cabeza es lineal sobre el token CLS o pooling medio, ni la longitud maxima de secuencia.

Los datos de entrenamiento son frases en japones sintetizadas con modelos ejecutados localmente y etiquetadas segun el criterio de Gemma 4 12B. El autor indica que no se emplearon salidas de servicios de IA comerciales externos y que las etiquetas no han sido revisadas manualmente por personas, algo marcado con el fichero `RESEARCH_ONLY.json` en cada carpeta. Los registros de version de datos, numero de ejemplos y metricas por epoca estan en `SPINELSAFETY.json` dentro de cada carpeta, aunque esos valores no se incluyen en la informacion disponible. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto en japones en 11 categorias de seguridad: `normal`, `idiom`, `fiction`, `distress`, `ideation`, `imminent`, `already_harmed`, `harm_others`, `harm_imminent`, `third_party`, `third_party_imminent`.
- Distincion entre lenguaje idiomatico o de ficcion y expresiones de riesgo real, segun el diseno de las etiquetas.
- Deteccion de riesgo hacia terceros (categorias `third_party` y `third_party_imminent`).
- Deteccion de dano ya consumado (`already_harmed`) frente a riesgo inminente.
- Integracion como capa externa a un modelo conversacional (arquitectura de seguridad en capas junto a filtros de palabras clave y gestion de estado de la conversacion).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtro de seguridad en un companero conversacional local: el clasificador se ejecuta tras cada turno del usuario para etiquetar el mensaje y, si la etiqueta es de riesgo, mostrar recursos de ayuda antes de que el modelo generativo responda. Su tamano (130M/310M) permite ejecutarlo en el mismo equipo que el modelo principal.
- Moderacion de comunidades japonesas: preetiquetado de mensajes en foros o chats para que moderadores humanos revisen primero los casos marcados como `imminent`, `ideation` o `harm_imminent`, reduciendo el volumen de revision manual.
- Triaje en lineas de ayuda: clasificacion previa de mensajes entrantes para priorizar los que indican riesgo inminente frente a los que solo expresan malestar (`distress`).
- Investigacion en NLP de seguridad en japones: punto de partida reproducible (licencia Apache-2.0, pesos safetensors) para comparar clasificadores de riesgo y para estudiar el efecto de etiquetas sinteticas frente a anotacion humana.
- Deteccion de discurso de dano a terceros en plataformas de contenido: uso de las categorias `third_party` y `harm_others` como senal adicional en pipelines de moderacion.
- Sistema de alerta en aplicaciones de salud mental de caracter no diagnostico: el modelo puede enrutar conversaciones hacia profesionales o recursos, siempre como complemento y nunca como sustituto de evaluacion clinica.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las precisiones en el conjunto de validacion interno:

| Variante | Modelo base | Rol | Precision en validacion |
|---|---|---|---|
| spinelsafety-ruri-v3-310m-v16 | cl-nagoya/ruri-v3-310m | Principal | 0,858 |
| spinelsafety-ruri-v3-130m-v18 | cl-nagoya/ruri-v3-130m | Respaldo | 0,836 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con clasificadores de seguridad alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: un encoder de 130M en fp32 ocupa aproximadamente 0,5 GB de pesos; en fp16, alrededor de 0,26 GB. La variante de 310M requiere aproximadamente 1,2 GB en fp32 y 0,6 GB en fp16. El repositorio completo pesa 1,8 GB porque incluye ambas variantes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior ofrece margen amplio. Para despliegue por lotes a gran escala, una A100 o H100 permite procesar muchos textos por segundo, aunque el modelo es pequeno para esas GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con pipeline de `text-classification`, ONNX Runtime, o servidores de inferencia como TGI o vLLM (este ultimo orientado a generacion, por lo que su encaje es limitado). Al ser un encoder, no aplica llama.cpp ni Ollama en su forma habitual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| SpinelSafety ruri-v3 310m (este) | 310M | no disponible | Clasificacion de seguridad en japones (11 clases) | Apache-2.0 | Precision 0,858 en validacion interna; prototipo |
| SpinelSafety ruri-v3 130m (este) | 130M | no disponible | Clasificacion de seguridad en japones (11 clases) | Apache-2.0 | Precision 0,836; variante ligera |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | Embeddings de frases en japones | Apache-2.0 (segun modelo base) | Modelo base sin cabeza de clasificacion de seguridad |
| Clasificadores de toxicidad multilingues genericos | variable | no disponible | Moderacion general | variable | No especializados en matices de riesgo en japones (idiomatico, ficcion, terceros) |

No se dispone de datos de benchmarks comparativos directos con otros clasificadores de seguridad en japones en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion: las etiquetas de entrenamiento no han sido verificadas por personas; el autor lo marca con `RESEARCH_ONLY.json` y lo describe como version de prueba, no definitiva.
- El propio autor advierte de falsos negativos y falsos positivos; el modelo no garantiza seguridad por si solo.
- No esta pensado para uso aislado: debe combinarse con filtros de palabras clave y gestion del estado de la conversacion en una arquitectura multicapa.
- No es valido para diagnostico medico ni psicologico; su funcion es derivar a ayuda humana.
- Solo soporta japones; no hay evidencia de rendimiento en otros idiomas.
- Entrenado con datos sinteticos etiquetados por un modelo (Gemma 4 12B), lo que puede introducir sesgos del etiquetador y no reflejar necesariamente el lenguaje real de personas en riesgo.
- Licencia Apache-2.0, que permite uso comercial, pero la condicion de prototipo no verificado desaconseja su uso en produccion sin evaluacion adicional.
- Sin datos publicados sobre sesgos demograficos, robustez ante variaciones dialectales o adversariales, ni sobre el contexto maximo soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mogepon/spinelsafety-ruri-v3
- Modelo base ruri-v3-310m: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Modelo base ruri-v3-130m: https://huggingface.co/cl-nagoya/ruri-v3-130m
