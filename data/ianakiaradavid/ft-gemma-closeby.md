# ianakiaradavid/ft-gemma-closeby

## Resumen

`ft-gemma-closeby` es un adaptador LoRA desarrollado por el usuario ianakiaradavid sobre el modelo base `google/gemma-4-E2B`, orientado a la deteccion de caidas a partir de video. No se trata de un modelo conversacional, sino de un clasificador de margen construido sobre un modelo de lenguaje: cada 0,25 segundos puntua una ventana de 2 segundos compuesta por 4 fotogramas de video y texto de pose, y responde a la pregunta de si la persona se cae en el clip. Una regla congelada convierte la diferencia entre los logits del token de respuesta en alertas.

El adaptador se creo para la competicion White Circle Halo y utiliza LoRA de rango 8 y alpha 16 aplicado exclusivamente a las capas `mlp.down_proj` del modelo de lenguaje. El entrenamiento consistio en 2 epocas con una tasa de aprendizaje de 2,0e-4 y semilla 42, usando el dataset `ianakiaradavid/ft-gemma-fall-stream-train`. La evaluacion sellada sobre 83 clips (38 con caida y 45 sin caida) muestra una mejora sustancial frente al modelo base: F1 por clip de 0,6666 frente a 0,4601, y AUROC por ventana de 0,8271 frente a 0,4437.

El interes del proyecto reside en su enfoque poco convencional: reutiliza un modelo de lenguaje multimodal como base para una tarea de vision temporal especializada, mediante un adaptador de muy bajo rango y un conjunto de datos de video con pose. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar publicados o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base `google/gemma-4-E2B` (transformer multimodal, detalles no disponibles) |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base no especifica parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | `google/gemma-4-E2B`, revision `433813a669639fd7eaa83155828e9000ed357d53` |
| Rango LoRA / alpha | 8 / 16 |
| Capas adaptadas | `mlp.down_proj` del modelo de lenguaje |
| Dataset de entrenamiento | `ianakiaradavid/ft-gemma-fall-stream-train` |
| Dataset de evaluacion | conjunto sellado de 83 clips (38 caidas, 45 sin caida) |
| Epocas / LR / semilla | 2 / 2,0e-4 / 42 |
| Frecuencia de puntuacion | cada 0,25 s sobre ventana de 2 s con 4 fotogramas y texto de pose |
| Tarea | deteccion de caidas en video (clasificacion binaria) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 aplicado unicamente a las capas `mlp.down_proj` del modelo de lenguaje del base `google/gemma-4-E2B`. El modelo base es multimodal (procesa video e imagen junto con texto), aunque la informacion disponible no detalla su arquitectura interna ni su numero de parametros. La tarea se formula como una pregunta binaria: dado un clip de 2 segundos con 4 fotogramas y texto de pose, el modelo debe responder si la persona se cae. La salida se procesa mediante una regla congelada que calcula la diferencia entre los logits de los tokens de respuesta (si/no) y genera una alerta cuando supera un umbral.

El entrenamiento uso 2 epocas, tasa de aprendizaje 2,0e-4 y semilla 42, con el dataset `ft-gemma-fall-stream-train`. El script de entrenamiento reconstruye fotogramas y pose a partir de los videos fuente fijados, y tanto entrenamiento como evaluacion usan el mismo decodificador de video fijado. No se menciona uso de RLHF ni DPO; se trata de supervised fine-tuning (SFT) con LoRA. La innovacion principal es el uso de un modelo de lenguaje multimodal como clasificador de margen sobre una ventana temporal corta, con una regla de alerta determinista y congelada antes de la evaluacion sellada.

## Capacidades

- Deteccion de caidas en video: puntua ventanas de 2 segundos con 4 fotogramas y texto de pose cada 0,25 segundos.
- Clasificacion binaria si/no sobre la presencia de caida en el clip, mediante diferencia de logits del token de respuesta.
- Procesamiento conjunto de video (fotogramas) y texto de pose.
- Generacion de alertas temporales con regla congelada (no es un modelo de chat).
- No soporta tool calling ni function calling (no documentado; el modelo es un clasificador de margen).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- Capacidades multilingues: no disponible.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales documentadas.

## Casos de uso

- Monitorizacion de personas mayores en residencias: el adaptador puede puntuar ventanas de 2 segundos cada 0,25 segundos sobre video de camaras fijas y generar alertas cuando detecta una caida, con una mediana de tiempo hasta la alerta de 1,044 segundos en la evaluacion sellada.
- Teleasistencia con video: integrado en un pipeline que recibe fotogramas y texto de pose de un dispositivo domestico, el modelo puede emitir alertas de caida para que un operador humano verifique y contacte con el usuario.
- Analisis post-incidente en grabaciones: procesar videos archivados para localizar caidas y medir tiempos de respuesta, usando el AUROC por ventana de 0,8271 como indicador de separabilidad.
- Investigacion en vision aplicada a salud: servir como baseline reproducible para experimentos de deteccion de caidas con adaptadores LoRA sobre modelos multimodales, dado que el script de entrenamiento y evaluacion esta documentado en la model card.
- Prototipado en competiciones y benchmarks: el adaptador y su conjunto de evaluacion sellado permiten comparar variantes de reglas de alerta y de adaptadores bajo condiciones controladas.
- Sistemas de alerta en entornos supervisados con alta tolerancia a falsos positivos: dado el recuento de falsos positivos (80,6 por hora monitorizada en clips de actividad escenificada), el modelo es adecuado para entornos donde un operador filtra alertas, no para alertas autonomas.

## Benchmarks y rendimiento

Evaluacion sellada sobre 83 clips (38 con caida, 45 sin caida), con reglas de alerta ajustadas en clips de desarrollo y congeladas antes de la evaluacion:

| Metrica | Modelo base | Adaptador |
|---|---:|---:|
| F1 por clip | 0,4601 | 0,6666 |
| Intervalo F1 por clip (95%) | [0,335, 0,5751] | [0,5412, 0,7826] |
| AUROC por ventana | 0,4437 | 0,8271 |
| Clips con caida detectados | 24,5 | 29,0 |
| Clips sin caida con falsa alarma | 44,0 | 20,0 |
| Falsas alarmas por hora monitorizada | 134,7776 | 80,6147 |
| Mediana de tiempo hasta la alerta (s) | 2,125 | 1,044 |
| F1 por clip, adaptador con semilla 43 | 0,4601 | 0,6823 |
| F1 por clip, adaptador con semilla 44 | 0,4601 | 0,6521 |

El modelo base y el adaptador se evaluaron 3 veces cada uno con metricas e intervalos coincidentes. La puntuacion de evaluacion no usa muestreo de tokens. Los clips con caida detectados pueden ser fraccionarios porque el evaluador promedia sobre fases del paso de la regla de alerta. Los adaptadores etiquetados con semilla 43 y 44 tienen un unico informe de evaluacion cada uno; sus recibos de entrenamiento no se incluyen y solo los nombres de los ficheros de informe llevan las semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base `google/gemma-4-E2B`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT (safetensors) y se carga sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo indica que el modelo puntua cada 0,25 segundos una ventana de 2 segundos, y que la mediana de tiempo hasta la alerta en la evaluacion sellada es de 1,044 segundos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion de caidas en video con adaptadores LoRA sobre modelos multimodales en la informacion proporcionada. La unica comparacion disponible es contra el modelo base `google/gemma-4-E2B` sin adaptador, cuyos resultados se recogen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | F1 por clip (sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ianakiaradavid/ft-gemma-closeby` | no disponible (LoRA rango 8) | no disponible | 0,6666 | apache-2.0 | Hugging Face |
| `google/gemma-4-E2B` (base) | no disponible | no disponible | 0,4601 | licencia Gemma 4 | Hugging Face |

## Limitaciones y advertencias

- La alerta cubre unicamente caidas; la inactividad y el malestar medico quedan fuera de su alcance.
- Es un clasificador de margen sobre una clave de respuesta fija, no un modelo de chat.
- El elevado numero de falsas alarmas (80,6 por hora monitorizada) proviene de clips de actividad escenificada; no se midieron falsas alarmas en video cotidiano de larga duracion.
- Las configuraciones con menos falsas alarmas probadas en clips de desarrollo y de pantalla no detectaron ninguna caida.
- El adaptador publicado proviene de una unica ejecucion de entrenamiento; las reglas se ajustaron sobre 14 clips de desarrollo y los intervalos de F1 por clip del conjunto sellado se solapan.
- Los adaptadores con semilla 43 y 44 no incluyen recibos de entrenamiento; solo los nombres de los ficheros de informe llevan las semillas.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma.
- La licencia declarada es apache-2.0, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar ambas antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador podrian no estar disponibles o ser de tamano despreciable.
- Las alertas no constituyen consejo medico.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/ianakiaradavid/ft-gemma-closeby
- Espacio de la competicion y writeup: https://huggingface.co/spaces/ianakiaradavid/ft-gemma-closeby
- Dataset de entrenamiento: https://huggingface.co/datasets/ianakiaradavid/ft-gemma-fall-stream-train
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
