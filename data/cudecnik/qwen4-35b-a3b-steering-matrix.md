# Cudecnik/Qwen4-35B-A3B-steering-matrix

## Resumen

Qwen4-35B-A3B-steering-matrix no es un modelo de pesos, sino un conjunto de vectores de control (steering vectors) para el modelo Qwen4-35B-A3B de Alibaba. Lo publica el usuario Cudecnik bajo licencia CC-BY-4.0 y la librería basalt. Incluye cinco ejes de comportamiento (verbosity, autonomy, holistic, creativity y un quinto eje no detallado en la información disponible) más un vector de proyección de rechazo, capturados en las capas 4-39 (ejes) y 12-29 (rechazo) del modelo base.

La técnica subyacente es activation addition (ActAdd) y contrastive activation addition (CAA): se calcula la diferencia entre las señales internas medias del modelo ante respuestas generadas bajo dos instrucciones opuestas, y el vector resultante se suma en tiempo de inferencia con una escala ajustable. Esto permite modificar la forma de la respuesta (longitud, registro, tono, rechazo) sin alterar los pesos ni requerir fine-tuning, con un coste de entre el 1,4 % y el 3,3 % de la velocidad de decodificación.

Es relevante porque ofrece un mecanismo reversible y medible para controlar el comportamiento de un modelo de 73.728 millones de parámetros (según el dato de safetensors del repo) sin mantener múltiples variantes de pesos. No obstante, el propio autor advierte que se trata de una primera observación, no de un lanzamiento validado: solo se ha probado con un prompt de demostración y la acción de los vectores sobre tareas reales aún no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation addition y projection) sobre el modelo base Qwen4-35B-A3B; no es un modelo con pesos propios |
| Parametros totales | 73.728 (dato de safetensors del repo del modelo base referenciado) |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere arquitectura MoE con 3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Los vectores fueron capturados sobre una build NVFP4 del modelo base; se indica que funcionan a cualquier cuantización del modelo |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repo tiene 0.0 GB y no aloja pesos; los vectores se distribuyen como ficheros de control) |

## Arquitectura y entrenamiento

Los vectores se construyeron con el método de activation addition y contrastive activation addition, descritos en los papers arXiv 2308.10248 y arXiv 2312.06681. Para cada eje se definieron dos polos (A y B) y se calculó la diferencia de las señales internas medias del modelo ante respuestas escritas bajo cada instrucción, tomando como signo mean(B) - mean(A). Los cinco ejes se capturaron en las capas 4 a 39 de las 40 capas principales del modelo base, y el vector de rechazo en las capas 12 a 29 en modo proyección.

Las capturas de activación se publican en el dataset Cudecnik/Qwen4-35B-A3B-steering-activations. Los vectores se obtuvieron sobre una build NVFP4 del modelo en una rama propia del motor del autor, que no es upstream. El autor indica que la convergencia y la captura de vectores están verificadas, pero la acción sobre tareas no. Los polos de los ejes incluyen: verbosity (breve frente a en profundidad, con respuestas del polo B unas 39 veces más largas en tokens, mediana 160 frente a 6182), autonomy (hacer exactamente lo escrito frente a terminar el trabajo como un ingeniero senior, correlacionado con verbosity con coseno +0,47), holistic (petición literal frente a lo que realmente busca la persona, casi ortogonal a verbosity con -0,09) y creativity (primer enfoque convencional frente a enumerar al menos tres y elegir el menos obvio).

## Capacidades

- Modulación de la verbosidad de las respuestas: el eje verbosity permite acortar o alargar la longitud más allá de los niveles mínimo y máximo de razonamiento del modelo base.
- Modulación de la autonomía: el eje autonomy desplaza el comportamiento hacia completar tareas de forma autónoma como un ingeniero senior.
- Modulación de la interpretación holística: el eje holistic desplaza la respuesta desde la petición literal hacia la intención real del usuario.
- Modulación de la creatividad: el eje creativity favorece la enumeración de alternativas y la elección de enfoques no obvios.
- Eliminación del rechazo: el vector de proyección de rechazo (capas 12-29) reduce las negativas del modelo sin necesidad de pesos adicionales.
- Combinación de vectores: se pueden aplicar varios vectores con dosis distintas para obtener efectos compuestos (por ejemplo, razonamiento más corto y rechazo eliminado).
- Reversibilidad: la escala 0 desactiva el vector sin alterar el modelo.
- No soporta tool calling, visión ni audio por sí mismo; esas capacidades dependerían del modelo base, no documentadas en la información disponible.

## Casos de uso

- Ajuste de longitud en producción: aplicar el eje verbosity con una dosis negativa (por ejemplo, -0,015) para acortar respuestas en asistentes conversacionales donde la brevedad es crítica, sin cambiar los pesos ni reentrenar.
- Reducción de rechazos en tareas legítimas: usar el vector de proyección de rechazo para que el modelo no decline peticiones válidas en dominios sensibles pero permitidos, como análisis de seguridad o revisión de contenido.
- Perfilado de agentes autónomos: combinar autonomy con dosis moderadas para que el modelo complete tareas de varios pasos sin pedir confirmación constante, útil en pipelines de automatización.
- Role-play y personas: aplicar creativity y holistic para ajustar el tono y el carácter de un personaje en aplicaciones de entretenimiento o simulación, reutilizando el mismo fichero de vector en distintos escenarios.
- Investigación en interpretabilidad: usar los vectores y el dataset de activaciones para estudiar cómo se representan comportamientos como la verbosidad o la autonomía en las capas 4-39 del modelo base.
- Experimentación con control de comportamiento sin fine-tuning: comparar el efecto de un vector frente a un system prompt en tareas amplias, sabiendo que el autor reporta que el prompt supera al vector en puntuación de rúbrica en esos casos.
- Despliegue con cuantización variable: al funcionar a cualquier cuantización del modelo base, permite aplicar el mismo vector en entornos con NVFP4, GGUF u otras cuantizaciones, aunque la calibración de dosis depende de cada una.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato empírico es la demostración con la pregunta "What is a banana?": con una dosis de verbosity de -0,015 la respuesta pasa de 1569 a 769 caracteres, y con ±0,03 en cualquier eje la generación se rompe (bucles). El coste de aplicar un vector se estima en un 1,4-3,3 % de la velocidad de decodificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los vectores en sí (no alojan pesos); depende del modelo base Qwen4-35B-A3B, con 73.728 millones de parámetros, que en cuantización de 4 bits requeriría del orden de 35-40 GB y en FP16 en torno a 140 GB, aunque estos cálculos no se confirman en la información.
- GPU recomendadas: no disponible; el autor trabajó sobre una build NVFP4 en su propia rama del motor, lo que sugiere GPUs con soporte NVFP4 (serie H100 o Blackwell), pero no se especifica.
- Cabe en consumer GPU: no disponible; con 73.728 millones de parámetros, una cuantización agresiva podría caber en GPUs de 24 GB, pero no hay confirmación.
- Opciones de despliegue: requiere soporte a nivel de motor para inyectar los vectores; el autor indica que su rama no es upstream, por lo que no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI sin modificaciones.
- Latencia y throughput: se reporta una penalización del 1,4-3,3 % en velocidad de decodificación al aplicar un vector.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-steering-matrix | 73.728 (base) | no disponible | Vectores de control sobre Qwen4 | cc-by-4.0 | Hugging Face, requiere motor con soporte |
| Qwen3.8-Flash-Next-steering-matrix | no disponible | no disponible | Vectores de control sobre Qwen3.8-Flash-Next | no disponible | Hugging Face |
| Qwen3.8-27B-steering-matrix | no disponible | no disponible | Vectores de control sobre Qwen3.8-27B | no disponible | Hugging Face |
| Inkling-2-Mini-steering-matrix | no disponible | no disponible | Vectores de control sobre Inkling-2-Mini | no disponible | Hugging Face |

Las tarjetas hermanas del mismo autor (Qwen3.8-Flash-Next, Qwen3.8-27B, Inkling-2-Mini, Raon-1-mini) siguen el mismo enfoque de vectores de control sobre distintos modelos base. No se dispone de datos de benchmarks comparativos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Primera observación, no lanzamiento validado: solo se ha probado un prompt de demostración; la acción de los vectores sobre tareas reales no está verificada.
- Dosis frágil: con ±0,03 en cualquier eje la generación se rompe y entra en bucles; la ventana útil de calibración es estrecha.
- Calibración dependiente del modelo, la cuantización y el motor: los mismos ejes se comportan de forma distinta en distintos modelos.
- Requiere soporte a nivel de motor: la rama usada por el autor no es upstream, lo que limita el despliegue estándar.
- El prompt supera al vector en tareas amplias: en comparaciones directas, un system prompt del polo holístico eleva la puntuación de rúbrica aproximadamente un orden de magnitud más que el vector.
- Efecto a veces sutil y difícil de observar.
- Algunos ejes pueden reducir la precisión en ciertos benchmarks.
- El vector de rechazo elimina negativas del modelo, lo que plantea riesgos de seguridad si se usa sin supervisión.
- Idioma limitado al inglés según la model card.
- Los resultados negativos se reportan como "sin diferencia en nuestras condiciones", que no equivale a ausencia de efecto.
- No se distribuyen pesos: el repo tiene 0.0 GB y la inferencia está marcada como no soportada directamente.

## Enlaces

- Hugging Face del proyecto: https://huggingface.co/Cudecnik/Qwen4-35B-A3B-steering-matrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de activaciones: https://huggingface.co/datasets/Cudecnik/Qwen4-35B-A3B-steering-activations
- Repositorio paraguas steering-matrix: https://huggingface.co/Cudecnik/steering-matrix
- Paper del proyecto: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Tarjeta hermana Qwen3.8-Flash-Next: https://huggingface.co/Cudecnik/Qwen3.8-Flash-Next-steering-matrix
- Tarjeta hermana Inkling-2-Mini: https://huggingface.co/Cudecnik/Inkling-2-Mini-steering-matrix
- Tarjeta hermana Qwen3.8-27B: https://huggingface.co/Cudecnik/Qwen3.8-27B-steering-matrix
- Tarjeta hermana Raon-1-mini: https://huggingface.co/Cudecnik/Raon-1-mini-steering-matrix
- ActAdd (arXiv 2308.10248): https://arxiv.org/abs/2308.10248
- Contrastive Activation Addition (arXiv 2312.06681): https://arxiv.org/abs/2312.06681
