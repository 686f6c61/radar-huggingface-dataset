# amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert

## Resumen

Alpamayo2-Edge-Comma2k19-Expert es un checkpoint de ajuste fino publicado por el usuario amitkumariitm sobre el modelo base nvidia/Alpamayo2-Edge. Se trata de un modelo multimodal orientado a la prediccion de trayectorias de conduccion autonoma, en el que un modelo vision-lenguaje congelado condiciona a un "action expert" (experto de accion) que genera trayectorias futuras a partir de imagenes de camara. El ajuste se ha realizado sobre el conjunto de datos Comma2k19, con 780 ventanas de entrenamiento y 294 actualizaciones.

El resultado principal reportado es una reduccion del error de validacion minADE@6 de 3,8631 m (modelo base) a 2,8865 m en el checkpoint-294, una mejora de -0,9766 m (-25,28 %). El modelo tiene 2.651.163.378 parametros y un tamano de repositorio de 10,6 GB en formato safetensors. La relevancia actual radica en que ejemplifica el paradigma de modelos fundacionales para conduccion (VLA, vision-language-action) ajustados con recetas abiertas de NVIDIA (alpamayo-recipes), aunque su uso declarado es exclusivamente de investigacion offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje congelado que condiciona un action expert (arquitectura exacta no disponible) |
| Parametros totales | 2.651.163.378 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos componentes: un modelo vision-lenguaje (VLM) congelado que actua como codificador de la escena a partir de una unica camara, y un action expert ajustado que produce trayectorias de movimiento. La tarea utiliza una sola camara, sin prompts de navegacion ni de razonamiento. El checkpoint completo incluye el VLM sin cambios y el action expert fine-tuneado.

El entrenamiento se realizo sobre el dataset amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert-data con 780 ventanas, 294 actualizaciones, un batch efectivo de 8 y 3 epocas. El tiempo de ejecucion fue de 1016,7 segundos y el pico de memoria asignada de 13,28 GiB. El codigo de reproduccion se basa en NVlabs/alpamayo-recipes (commit 1f940006d8d875cc3ab50f113ad1afe111b6e51a) y el modelo base nvidia/Alpamayo2-Edge (commit b92b6aa326bd3e2235db28f248ad5a30b5890e64), con el script code/comma_edge.py y la configuracion code/finish/finish.sh. No se indica el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Prediccion de trayectorias de conduccion: genera multiples candidatos de trayectoria (best-of-six) en coordenadas relativas a la camara a partir de imagenes.
- Evaluacion a 10 Hz: las metricas se calculan sobre 64 pasos temporales (6,4 segundos de horizonte) promediando el error XY.
- Condicionamiento multimodal por vision: procesa vistas de camara como entrada.
- Generacion de candidatos multiples: el protocolo de evaluacion usa seis trayectorias candidatas y selecciona la de menor error.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en planificacion de trayectorias: el modelo permite reproducir y comparar experimentos de prediccion de trayectorias sobre Comma2k19 con una receta abierta, sirviendo como linea base para nuevos ajustes.
- Evaluacion comparativa de action experts: al mantener congelado el VLM, permite estudiar de forma aislada el efecto del fine-tuning del experto de accion sobre el error minADE.
- Prototipado de sistemas de conduccion asistida en simulacion offline: las trayectorias generadas pueden alimentar simuladores o analisis de escenarios sin riesgo real.
- Analisis de escenas con una sola camara: util para estudiar el rendimiento de modelos VLA con entrada monocamara y sin prompts de navegacion.
- Generacion de datasets sinteticos de trayectorias: los candidatos generados pueden usarse como datos aumentados para entrenar otros modelos de planificacion.
- Docencia y formacion en IA para conduccion: el repositorio incluye scripts de reproduccion y visualizaciones de escenas que facilitan entender el pipeline completo.
- No es adecuado para despliegue en vehiculo real: el propio autor lo restringe a investigacion offline.

## Benchmarks y rendimiento

| Modelo | minADE@6 (metros) |
|---|---:|
| Base (nvidia/Alpamayo2-Edge) | 3,8631 |
| checkpoint-98 | 3,1668 |
| checkpoint-196 | 2,9055 |
| checkpoint-294 | 2,8865 |
| Prediccion de velocidad constante | 6,1400 (ADE) |

La comparativa usa 182 ventanas de validacion de 4 drive IDs, semillas 42 y 43 y seis candidatos. Las puntuaciones promedian el error XY en 64 pasos a 10 Hz antes de elegir el de menor error por ventana. El autor advierte de que seleccionar la trayectoria con ground truth es optimista, que los mismos datos de validacion determinaron el checkpoint y la puntuacion reportada, y que las ventanas se solapan y las rutas pueden repetirse. Estos resultados descriptivos no establecen seguridad ni rendimiento en test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento alcanzo un pico de 13,28 GiB de memoria asignada, por lo que la inferencia en precision completa deberia situarse en torno a esa cifra o por debajo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el pico de entrenamiento de 13,28 GiB sugiere que podria caber en GPUs de 16-24 GB, pero no se especifica.
- Opciones de despliegue: el autor indica usar el evaluador de trayectorias de NVIDIA con code/comma_edge.py y code/finish/finish.sh; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | minADE@6 (m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo2-Edge-Comma2k19-Expert | 2.651.163.378 | no disponible | 2,8865 | openmdw-1.1 | Hugging Face |
| nvidia/Alpamayo2-Edge (base) | no disponible | no disponible | 3,8631 | no disponible | Hugging Face |
| Prediccion de velocidad constante | no aplica | no aplica | 6,1400 (ADE) | no aplica | linea base |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre Comma2k19 el modelo hereda las condiciones de conduccion de ese dataset (rutas, climatologia y geografia concretas).
- Riesgo de alucinacion: no aplica de forma directa al tratarse de prediccion de trayectorias, pero las trayectorias generadas pueden ser fisicamente inviables en escenarios no vistos.
- Limitaciones de contexto o idioma: no se documentan; la tarea no usa prompts de navegacion ni de razonamiento.
- Restricciones de licencia: licencia openmdw-1.1; el autor restringe explicitamente el uso a investigacion offline, por lo que no debe emplearse en vehiculo real ni en produccion sin evaluacion adicional.
- Caveats de evaluacion: la seleccion de la mejor trayectoria con ground truth es optimista; los datos de validacion se usaron tanto para elegir el checkpoint como para reportar la metrica; las ventanas se solapan y las rutas pueden repetirse; los resultados no establecen seguridad ni rendimiento en test independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert
- Modelo base: https://huggingface.co/nvidia/Alpamayo2-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert-data
- Repositorio de recetas: https://github.com/NVlabs/alpamayo-recipes
- Licencia: https://huggingface.co/amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert/blob/main/LICENSE
- Notas de upstream: https://huggingface.co/amitkumariitm/Alpamayo2-Edge-Comma2k19-Expert/blob/main/UPSTREAM.md
