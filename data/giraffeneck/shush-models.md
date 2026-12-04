# giraffeneck/shush-models

## Resumen

Shush cleanup models es una colección de dos modelos pequenos publicados por el usuario giraffeneck bajo el identificador `giraffeneck/shush-models`. No son modelos de proposito general, sino ajustes finos especializados en una unica tarea: limpiar texto dictado. Reciben la salida cruda de un sistema de reconocimiento de voz y devuelven el texto que el hablante queria decir, eliminando muletillas, tartamudeos y arranques falsos, aplicando las autocorrecciones del hablante y arreglando puntuacion, mayusculas y formato sin reescribir las palabras originales.

El repositorio contiene dos variantes cuantizadas a Q4_K_M en formato GGUF para llama.cpp. La primera, `g3-gemma4-e2b-Q4_K_M.gguf` (3,42 GB), deriva de `google/gemma-4-E2B-it` y es la mas precisa; la segunda, `r3-qwen3-1.7b-Q4_K_M.gguf` (1,11 GB), deriva de `Qwen/Qwen3-1.7B` y es aproximadamente tres veces mas ligera y mas rapida, pensada para equipos sin GPU.

La relevancia de esta publicacion es practica: demuestra un patron de despliegue de LLM en local para una tarea acotada de postprocesado de ASR, con latencias por debajo de 300 ms en GPU y un consumo de VRAM de 2,3 a 2,9 GB. Ambos modelos se distribuyen con licencia Apache 2.0, igual que sus modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de cada modelo base: Gemma 4 E2B y Qwen3 1.7B) |
| Parametros totales | 4.628.569.635 (suma de ambos modelos del repo, dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos originales en safetensors tras el merge de LoRA |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base |

## Arquitectura y entrenamiento

Cada variante es un ajuste fino LoRA sobre su modelo base, con rango 64, alpha 128 y dropout 0,05 aplicado a todas las capas lineales. El entrenamiento duro 2 epocas con una tasa de aprendizaje de 2e-4; posteriormente el adaptador se fusiono en los pesos base, se convirtio a GGUF y se cuantizo a Q4_K_M con llama.cpp. No se menciona uso de RLHF ni DPO: el ajuste es supervisado sobre pares entrada-salida.

Los datos de entrenamiento son sinteticos. Se generaron dictados guionizados que contenian muletillas, arranques falsos y autocorrecciones, se sintetizaron a voz, se degradaron y se transcribieron con modelos de reconocimiento de voz. Cada transcripcion se emparejo con el texto limpio que el hablante pretendia. g3 se entreno con 30.061 pares y r3 con 27.639. La innovacion tecnica no esta en la arquitectura, que es la del modelo base, sino en el pipeline de generacion de datos sinteticos y en el contrato de inferencia: un system prompt fijo, decodificacion greedy y la restriccion de que el turno de usuario siempre es dictado, nunca instrucciones.

## Capacidades

- Limpieza de texto dictado: eliminacion de muletillas, tartamudeos y arranques falsos.
- Aplicacion de autocorrecciones del hablante ("quiero decir...", reformulaciones).
- Correccion de puntuacion, mayusculas y formato.
- Preservacion de las palabras propias del hablante, sin parafrasear.
- Salida limitada al texto limpio, sin explicaciones ni texto adicional.
- Inferencia local en CPU o GPU mediante llama.cpp.
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso.
- No es un asistente conversacional: trata cualquier turno de usuario como dictado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Dictado por pulsar para hablar en escritorio: integracion como etapa de postprocesado entre el motor ASR y el campo de texto de la aplicacion; el modelo devuelve el texto limpio en una sola pasada con decodificacion greedy, lo que encaja con la latencia objetivo de una app de dictado.
- Procesado en local sin GPU: la variante r3 Q4_K_M (1,11 GB) procesa 40 palabras en 1,3 s de p95 solo con CPU, adecuada para portatiles sin acelerador grafico.
- Postprocesado de transcripciones de reuniones: aplicar el modelo a cada intervencion de una transcripcion ASR para eliminar ruido verbal antes de generar actas o resumentes.
- Preprocesado de corpus para entrenamiento: normalizar transcripciones crudas de voz a texto limpio y consistente antes de usarlas como datos de entrenamiento o evaluacion.
- Accesibilidad: limpiar la salida de sistemas de reconocimiento de voz para usuarios con dificultades de habla o dictado entrecortado, mejorando la legibilidad del texto final.
- Integracion en pipelines de subtitulado: limpiar segmentos transcritos automaticamente antes de publicarlos, corrigiendo puntuacion y formato sin alterar el contenido.
- Prototipado de asistentes de voz: usar el modelo como componente de limpieza en un pipeline mayor de voz a texto a accion, donde la calidad del texto intermedio condiciona el resto del sistema.

## Benchmarks y rendimiento

Los datos de evaluacion publicados se midieron dentro de la aplicacion Shush en un unico PC con Windows. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se comparan con otros modelos de proposito general.

| Metrica | g3 Q4_K_M | r3 Q4_K_M |
|---|---|---|
| Grabaciones de voz reales reservadas: frases en las que supero al otro modelo | 26 | 6 |
| Conjunto de prueba de numeros: salidas erroneas de 181 | 20 | 13 |
| VRAM maxima | 2,9 GB | 2,3 GB |
| Solo CPU, 40 palabras, p95 | 1,8 s | 1,3 s |
| Solo CPU, 150 palabras, p50 / p95 | 3,4 s / 5,2 s | 2,5 s / 3,4 s |
| GPU, peor caso sobre 1.705 dictados ordinarios | 286 ms | no disponible |

En conjunto, g3 es aproximadamente 1,65 veces mas lento que r3. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,9 GB para g3 Q4_K_M y 2,3 GB para r3 Q4_K_M en el peor caso medido.
- GPU recomendadas: no se especifican modelos concretos; la model card solo indica que g3 funciona mejor en GPU y que r3 es la opcion sin GPU.
- Cabe en GPU de consumo: si, con 2,3-2,9 GB de VRAM maxima cualquier GPU con 4 GB o mas deberia ser suficiente; no se detallan modelos concretos.
- Despliegue: llama.cpp (formato GGUF nativo); tambien compatible con endpoints, segun los tags del repositorio.
- Latencia: en GPU, g3 tardo como maximo 286 ms por dictado en 1.705 casos; en CPU, r3 procesa 150 palabras en 2,5 s de mediana y 3,4 s de p95.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de comparaciones con otros modelos de limpieza de dictado en la informacion proporcionada. La unica comparacion disponible es interna, entre las dos variantes del repositorio:

| Modelo | Base | Tamano | VRAM maxima | Latencia CPU (150 palabras, p95) | Licencia |
|---|---|---|---|---|---|
| g3 Q4_K_M | google/gemma-4-E2B-it | 3,42 GB | 2,9 GB | 5,2 s | Apache 2.0 |
| r3 Q4_K_M | Qwen/Qwen3-1.7B | 1,11 GB | 2,3 GB | 3,4 s | Apache 2.0 |

Comparativa con alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- g3 comete mas errores con numeros que r3 (20 salidas erroneas de 181 frente a 13).
- Los dictados de mas de unas 400 palabras pueden truncarse; la aplicacion Shush lo detecta comparando longitud y solapamiento de palabras con la entrada y recurre a una limpieza basada en reglas cuando la desviacion es excesiva.
- Ambos modelos estan entrenados solo para esta tarea y tratan todo turno de usuario como dictado, por lo que no funcionan como asistente conversacional.
- No se declara lista de idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el diseno del prompt y la decodificacion greedy buscan minimizarlo, pero no hay evaluacion especifica.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0, que permite uso comercial; los modelos son versiones modificadas de Gemma 4 E2B y Qwen3 1.7B, por lo que conviene revisar tambien las condiciones de los modelos base.
- La evaluacion se hizo en un unico PC con Windows, por lo que las cifras de latencia pueden no generalizarse a otros entornos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/giraffeneck/shush-models
- Modelo base g3: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base r3: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia: https://huggingface.co/giraffeneck/shush-models/blob/main/LICENSE
