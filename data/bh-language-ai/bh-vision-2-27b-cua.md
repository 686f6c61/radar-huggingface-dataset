# BH-Language-AI/bh-vision-2-27b-cua

## Resumen

BH-Vision-2-27B-CUA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-27B, desarrollado por BH-Language-AI, especializado en GUI grounding para computer-use: dada una instruccion en lenguaje natural y una captura de pantalla, localiza el elemento de interfaz solicitado y devuelve sus coordenadas normalizadas en el rango 0-1000. El modelo resuelve el problema de la localizacion precisa de elementos en interfaces de escritorio profesionales, una tarea critica para sistemas de agentes que operan ordenadores de forma autonoma.

Tecnicamente es un adaptador PEFT (LoRA con rango 64 y alpha 128, entrenado en bf16) sobre una arquitectura densa de 27,8 mil millones de parametros. Se entreno sobre 408.000 pares de escritorio profesionales del dataset GroundCUA mas un 15 % de pares propios de accesibilidad de Windows, durante 320 pasos de optimizacion en 8 GPU MI250X del cluster LUMI-G. El repo ocupa 1,3 GB y se distribuye en safetensors bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece un rendimiento competitivo en ScreenSpot-Pro (71,73 % sin zoom, 78,05 % con zoom al 50 %) con una estrategia de dos pasadas que recupera la resolucion efectiva mediante recorte y reescalado, acercandose a modelos de 8B especializados pese a no haberse entrenado con el conjunto de test de ese benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 27,8B (modelo base) + adaptador LoRA r64/alpha128 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento y uso en bf16) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 sobre el transformer denso Qwen/Qwen3.5-27B, un vision-language model de 27,8B parametros. El adaptador se entreno en bf16 con entrenamiento distribuido en 8 GPU MI250X (LUMI-G), usando 320 pasos de optimizacion con acumulacion de gradiente 2 (aproximadamente 5.100 muestras), tasa de aprendizaje 1e-6 y resolucion de 2 megapixeles. Los datos de entrenamiento combinan 408.000 pares de escritorio profesionales del dataset GroundCUA con un 15 % de pares propios de accesibilidad de Windows.

La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de inferencia: una estrategia de dos pasadas con zoom al 50 % en la que el recorte debe reescalarse obligatoriamente al tamano original con interpolacion BICUBIC. Sin ese reescalado, el zoom solo aporta +2,5 puntos porcentuales; con el, +6,3 puntos. La razon es que un recorte al 50 % tiene cuatro veces menos pixeles, de modo que sin reescalar el modelo recibe menos tokens y el zoom solo estrecha el encuadre en lugar de aumentar la resolucion efectiva. El modelo devuelve coordenadas normalizadas 0-1000 mediante tool calling con la funcion `computer_use`.

## Capacidades

- GUI grounding en aplicaciones de escritorio: localiza elementos de interfaz a partir de una instruccion y una captura de pantalla, devolviendo coordenadas normalizadas 0-1000.
- Tool calling / function calling: emite llamadas a la funcion `computer_use` con accion `left_click` y coordenadas, en formato JSON dentro de etiquetas tool_call.
- Vision-language: procesamiento conjunto de imagen y texto mediante el pipeline image-text-to-text.
- Computer-use: disenado para integrarse en bucles de agentes que operan raton y pantalla.
- Multilingue: instrucciones en bosnio, croata, serbio e ingles.
- Grounding de texto e iconos: rendimiento medido separado para elementos textuales (87,1 % con zoom) y no textuales (63,4 % con zoom).
- Estrategia de dos pasadas con zoom para aumentar la precision en elementos pequenos.

## Casos de uso

- Automatizacion de pruebas de interfaz: el modelo puede localizar botones, menus y campos de formulario en capturas de aplicaciones de escritorio para generar scripts de test end-to-end, usando las coordenadas normalizadas como entrada del driver de automatizacion.
- Agentes de computer-use: integrado en un bucle de agente que recibe una tarea en lenguaje natural, captura la pantalla, pide al modelo el punto de click y ejecuta la accion, aprovechando el soporte de tool calling para encadenar pasos multi-turno.
- Asistencia a usuarios con accesibilidad: dado que se entreno con pares de accesibilidad de Windows, puede usarse para guiar a usuarios con dificultades motoras o visuales hacia el elemento correcto de la pantalla mediante instrucciones en lenguaje natural.
- RPA (automatizacion robotica de procesos) en escritorio: localizacion robusta de controles en aplicaciones legacy donde los selectores por DOM o accesibilidad no estan disponibles, usando vision pura sobre la captura de pantalla.
- Soporte tecnico remoto asistido: el modelo puede identificar el elemento que el usuario debe pulsar en una captura enviada durante una sesion de soporte, devolviendo la coordenada exacta para resaltarla.
- Entrenamiento y evaluacion de agentes GUI: sirve como modelo de grounding de referencia en pipelines de investigacion que comparan politicas de click sobre ScreenSpot-Pro y otros benchmarks de computer-use.
- Localizacion multilingue en interfaces: al soportar bosnio, croata, serbio e ingles, puede operar sobre aplicaciones con interfaz en lenguas eslavas del sur, un nicho poco cubierto por modelos de grounding genericos.

## Benchmarks y rendimiento

Resultados medidos con el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), `max_pixels=1e8`, `smart_resize(factor=32)`, decodificacion greedy, prompt de tool call y metrica point-in-bbox inclusiva sin tolerancia, sobre las 1.581 anotaciones completas:

| Modo | Avg | Text (977) | Icon (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con valores publicados en el mismo harness:

| Modelo | Avg | Text | Icon |
|---|---|---|---|
| Cascade Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La brecha con el mejor modelo de 8B es de 2,9 puntos porcentuales y casi toda se concentra en los iconos. La model card indica tambien que dos etapas de zoom empeoran el resultado (73,86 % sobre 528 muestras), que un zoom del 35 % en una sola pasada da 75,55 % (683 muestras) y que la seleccion de K candidatos con un verificador YES/NO no aporta ganancia (oracle@8 = 84,5 %, pero el selector no captura la mejora).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base denso de 27,8B en bf16 se requiere del orden de 55-60 GB solo para pesos, mas memoria para el procesador de vision y el contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB, MI250X (la usada en entrenamiento) o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; requeriria cuantizacion, para la que no se documentan tipos soportados.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` + `PeftModel`, procesador con `trust_remote_code=True` y `max_pixels=1e8`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo de dos pasadas duplica el coste de inferencia respecto a una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CUA | 27,8B denso + LoRA | no disponible | 78,05 % (zoom 50 %) | Apache-2.0 | Hugging Face |
| Indeed-UI-8B | 8B | no disponible | 80,96 % (zoom-in) | no disponible | no disponible |
| KV-Ground-8B | 8B | no disponible | 80,5 % (zoom) | no disponible | no disponible |
| Indeed-UI-32B | 32B | no disponible | 82,73 % (zoom-in) | no disponible | no disponible |

El modelo compite en la misma categoria de GUI grounding para computer-use, pero con un tamano mayor que los especializados de 8B y un rendimiento ligeramente inferior a estos en el benchmark, con la ventaja de una licencia Apache-2.0 explicita y pesos publicos.

## Limitaciones y advertencias

- Los iconos no textuales son la principal fuente de error: 63,4 % con zoom frente al 87,1 % en elementos de texto.
- Dos etapas de zoom empeoran el resultado (73,86 %): demasiado zoom destruye el contexto.
- El zoom al 35 % en una sola pasada rinde peor (75,55 %) que el zoom al 50 %.
- La seleccion de K candidatos con verificador YES/NO no mejora la prediccion base porque las puntuaciones se saturan.
- El modelo no se entreno con ScreenSpot-Pro, por lo que no hay contaminacion del test, pero tampoco ajuste especifico a ese benchmark.
- El reescalado del recorte al tamano original es obligatorio en el flujo de dos pasadas; omitirlo reduce la ganancia a +2,5 puntos.
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion de coordenadas cuando la instruccion es ambigua: la model card recomienda adivinar el punto mas probable en caso de duda, lo que puede producir clicks erroneos.
- Sesgos conocidos: no documentados explicitamente; al entrenarse sobre escritorios profesionales y accesibilidad de Windows, puede rendir peor en interfaces moviles, web o de otros sistemas operativos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-27B.
- Los mirrors en GitCode, AtomGit y CSDN pueden no estar actualizados; la version oficial es la de Hugging Face, incluida una correccion del tokenizer del 2026-12-05.
- El repo se mantiene por reproducibilidad de resultados antiguos; los resultados medidos del sistema completo (cascada de tres modelos, 85,71 %) pertenecen a otro repositorio y no a este modelo individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cascada del sistema: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Repositorio de predicciones y scorer: https://github.com/gamai-io/cua
- Harness de evaluacion: https://huggingface.co/likaixin2000/ScreenSpot-Pro-GUI-Grounding
