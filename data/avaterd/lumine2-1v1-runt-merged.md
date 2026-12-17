# Avaterd/lumine2-1v1-runT-merged

## Resumen

Lumine2 1v1 runT merged es un modelo multimodal de tipo image-text-to-text derivado de LumineResearch/Lumine2, un modelo base con arquitectura compatible con Qwen3.5 (etiqueta `qwen3_5`). El autor, Avaterd, lo ha publicado como paso intermedio de su participacion en la White Circle Halo Competition: un ajuste fino con LoRA sobre 4.000 pasos de fotogramas de partidas 1v1 en la linea central de League of Legends (Ezreal) y 1.000 pasos adicionales con los pensamientos en modo Adaptive de Lumine2, fusionado posteriormente en los pesos base.

El modelo resuelve una tarea muy concreta: actuar como agente de juego que, a partir de imagenes del estado de la partida y texto, predice acciones. Segun la model card, sobre un conjunto held-out evaluado con teacher forcing alcanza un 82,28 % de precision en tokens de accion y una mediana de error de apuntado Q de 90 px, frente al 69,53 % y 179 px del Lumine2 base. Es relevante ahora porque demuestra que un ajuste fino ligero (LoRA fusionado) sobre un VLM generalista puede mejorar de forma sustancial el control de un agente de videojuego sin necesidad de reentrenar desde cero, y porque sirve como base para la etapa SFT con Halo de su entrada en la competicion.

El repo ocupa 19,3 GB en safetensors, se distribuye bajo licencia Apache-2.0 y no declara idiomas soportados. El recuento de parametros no esta verificado y no se debe inferir el tamano a partir de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (etiqueta `qwen3_5`, derivada de LumineResearch/Lumine2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de LumineResearch/Lumine2, un VLM con pipeline `image-text-to-text` y arquitectura etiquetada como `qwen3_5`. Sobre ese base, Avaterd aplico un LoRA durante 4.000 pasos con fotogramas de partidas 1v1 en la linea central (personaje Ezreal) y despues 1.000 pasos adicionales incorporando los "thoughts" del modo Adaptive de Lumine2, es decir, trazas de razonamiento generadas por el propio modelo base. El adaptador resultante se fusiono en los pesos (de ahi el sufijo `merged`), por lo que el checkpoint se distribuye como modelo completo y no como LoRA separado.

El entrenamiento se realizo sin Halo, segun indica la model card, y el autor lo describe como la base sobre la que se entrena la etapa Halo SFT de su entrada en la competicion. No se especifican el numero de tokens de entrenamiento, la composicion completa del dataset, ni si hubo etapas de RLHF o DPO. La model card indica que el modelo conserva el formato de acciones, la plantilla de chat y el system prompt de Lumine2, lo que implica que la interfaz de entrada y salida sigue el esquema del modelo base.

## Capacidades

- Prediccion de acciones de juego a partir de imagenes (fotogramas) y texto, en el formato de acciones de Lumine2.
- Razonamiento multimodal image-text-to-text, con soporte del modo Adaptive de Lumine2 (etiquetas think) segun la model card.
- Ajuste especifico para el escenario 1v1 en la linea central de League of Legends con el personaje Ezreal.
- Conversacional: el pipeline y las etiquetas indican soporte de interaccion multi-turno con plantilla de chat y system prompt heredados de Lumine2.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: el modelo esta orientado a agentes de juego, pero no se documenta un bucle de agente generico ni herramientas externas.

## Casos de uso

- Agente de juego 1v1 en League of Legends: el modelo consume fotogramas de la partida y emite acciones en el formato de Lumine2; su precision de 82,28 % en tokens de accion y la mediana de apuntado de 90 px lo hacen adecuado para control en tiempo real del personaje en la linea central.
- Investigacion en agentes de videojuego: sirve como linea base reproducible para comparar tecnicas de ajuste fino (LoRA fusionado, pensamientos Adaptive) frente al Lumine2 original, con metricas publicadas de precision de accion y error de apuntado.
- Base para etapas SFT adicionales: el autor lo usa como punto de partida para el entrenamiento con Halo de su entrada en la competicion; otros equipos pueden reutilizarlo para experimentos similares bajo Apache-2.0.
- Evaluacion de modelos multimodales en entornos cerrados: al ser un checkpoint fusionado y autocontenido, se puede desplegar con transformers para medir latencia y throughput en inferencia de imagen-texto sin depender del LoRA original.
- Generacion de datos sinteticos de juego: el modelo puede etiquetar fotogramas con acciones probables para construir datasets de entrenamiento de otros agentes, siempre que se valide la calidad de las etiquetas.
- Prototipado de asistentes conversacionales con vision: aunque su ajuste es especifico de juego, la arquitectura base permite explorar tareas de dialogo con imagenes usando la plantilla de chat de Lumine2.

## Benchmarks y rendimiento

| Metrica | Lumine2 1v1 runT merged | Lumine2 base |
|---|---|---|
| Precision de tokens de accion (held-out, teacher-forced) | 82,28 % | 69,53 % |
| Mediana de error de apuntado Q | 90 px | 179 px |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las dos metricas anteriores son las unicas reportadas por el autor y corresponden a la tarea especifica de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 19,3 GB en safetensors, pero el recuento de parametros no esta verificado y no se debe inferir el tamano del modelo a partir de los pesos.
- GPU recomendadas: no disponible; el autor no publica requisitos de hardware.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: transformers (libreria declarada en el repo). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 1v1 runT merged (Avaterd) | no disponible | no disponible | 82,28 % accion, 90 px Q | Apache-2.0 | Hugging Face, 31 descargas |
| Lumine2 (LumineResearch) | no disponible | no disponible | 69,53 % accion, 179 px Q | Apache-2.0 | Hugging Face (modelo base) |
| Otros agentes de juego 1v1 con vision | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Lumine2, del que este checkpoint es un ajuste fino. No se dispone de datos de otros agentes de juego comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en un unico escenario: 1v1 en la linea central con Ezreal. El rendimiento en otros personajes, mapas o modos de juego no esta documentado y previsiblemente sera inferior.
- Las metricas publicadas (82,28 % de precision de accion, 90 px de mediana de apuntado) se obtuvieron con teacher forcing sobre un conjunto held-out; el rendimiento en bucle cerrado durante partidas reales puede diferir.
- No se declaran idiomas soportados ni datos sobre sesgos; se desconoce el comportamiento fuera del dominio de juego.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de accion sobre imagenes, los errores se manifiestan como acciones incorrectas mas que como texto inventado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que League of Legends es una marca de Riot Games y que el modelo no esta respaldado por Riot Games; el uso en productos comerciales relacionados con el juego puede estar sujeto a las condiciones de Riot.
- El modelo se distribuye como checkpoint fusionado de 19,3 GB; el recuento de parametros no esta verificado, por lo que los requisitos de memoria deben medirse en el entorno de destino.
- No se documentan cuantizaciones ni soporte de motores de inferencia distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runT-merged
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
