# hocky/kairos-gemma4-e4b-v4-lora

## Resumen

Kairos-gemma4-e4b-v4-lora es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por el usuario hocky sobre el modelo base google/gemma-4-E4B-it. Su tarea es concreta y acotada: dado un conjunto de cuatro momentos de 90 segundos extraidos de un directo (transcritos con ElevenLabs Scribe, con marcas de risas, pausas, hablantes y lineas altas), el modelo debe identificar cual de ellos hizo reir mas al chat. Repitiendo estas comparaciones con el orden de las letras balanceado, las mismas inferencias permiten ordenar todos los momentos de un directo, que es lo que necesita el sistema de seleccion de clips Poiesis.

El adaptador se entrena con Halo (herramienta de la competicion White Circle Halo, pista ft-gemma) mediante LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atencion y MLP, con perdida solo en las completaciones. El conjunto de datos son 2.493 conjuntos de entrenamiento provenientes de 85 directos con licencia CC BY de 27 canales.

Es relevante ahora porque su model card reporta un resultado negativo honesto: el adaptador empeora ligeramente al modelo base en ambas tareas evaluadas (4-way pick y ranking), y el autor lo publica para documentar lo ocurrido en lugar de presentarlo como una mejora. Esto lo convierte en un caso de estudio util sobre los limites del SFT con LoRA en tareas de preferencia subjetiva y sobre la importancia de evaluar contra el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; repo de 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en, id, ms |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones de atencion y MLP del modelo base congelado google/gemma-4-E4B-it. El entrenamiento usa Halo SFT con schedule coseno, batch 4 x 4, perdida solo en las completaciones y semilla 0, durante 2 epocas con learning rate 1e-4 (receta R1, seleccionada entre tres recetas sobre 7 canales de validacion retenidos). Se ejecuto en una H100 sobre Modal con la imagen hopper-1.3.0 de Halo.

Los datos de entrenamiento son 2.493 conjuntos construidos a partir de 85 directos con licencia CC BY de 27 canales, con transcripciones de ElevenLabs Scribe (carpeta v4/train del dataset hocky/kairos-laugh). La innovacion metodologica no esta en el modelo sino en el planteamiento de la tarea: convertir una comparacion por pares de cuatro opciones en un procedimiento de ranking completo mediante comparaciones repetidas con el orden de las letras balanceado.

## Capacidades

- Seleccion de un momento entre cuatro candidatos de un directo segun la intensidad de las risas del chat (tarea 4-way pick).
- Ranking de los 16 momentos mas activos de un directo mediante comparaciones repetidas.
- Lectura de transcripciones con marcas de risas, pausas, hablantes y lineas altas.
- Generacion de una unica letra como respuesta (decodificacion greedy).
- Capacidades generales heredadas del base: en la evaluacion general, GSM8K pasa de 0,86 a 0,87, MMLU de 0,69 a 0,72 y las 30 instrucciones de formato de 26 a 27 aciertos.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en, id y ms.

## Casos de uso

- Seleccion automatica de clips para creadores de contenido: el adaptador puede puntuar cuatro momentos candidatos de un directo y elegir el que mas hizo reir al chat, reduciendo el trabajo manual de revision de horas de grabacion.
- Ranking de momentos destacados en plataformas de video: aplicando comparaciones repetidas con orden balanceado se puede ordenar los 16 momentos mas activos de un directo para alimentar una seccion de highlights.
- Investigacion sobre SFT con LoRA en tareas subjetivas: el adaptador y su evaluacion reproducible sirven como referencia para estudiar por que el ajuste supervisado puede degradar el rendimiento en tareas de preferencia.
- Evaluacion de modelos base para tareas de humor: los benchmarks publicados (4-way y ranking) permiten comparar gemma-4-E4B-it con alternativas como GPT-6.2 Astra o GLM-5.4 en la misma tarea.
- Prototipado de sistemas de seleccion de clips: el codigo y las recetas del fork publico de Halo permiten reproducir el pipeline completo de entrenamiento y evaluacion.
- Docencia y divulgacion sobre resultados negativos: el caso documenta de forma transparente un adaptador que no supera a su base, util para formar criterio sobre validacion y reporte honesto.

## Benchmarks y rendimiento

Evaluacion sobre 46 directos retenidos de 18 canales no vistos en entrenamiento.

**4-way pick (benchmark oficial):** 161 items, letras balanceadas, una letra, decodificacion greedy, azar 0,250.

| Modelo | Precision 4-way (IC 95 %) | Aciertos de 161 | Eligio el senuelo mas activo (menor es mejor) |
|---|---|---|---|
| google/gemma-4-E4B-it | 0,453 (0,379-0,530) | 73 | 0,199 |
| + este adaptador | 0,429 (0,355-0,506) | 69 | 0,255 |

Cambio: -2,5 puntos. Referencias en los mismos items: GPT-6.2 Astra (thinking high) 0,646; mejor modelo abierto, GLM-5.4 (thinking low) 0,491; azar 0,250.

**Ranking (segundo benchmark):** ordenar los 16 momentos activos de cada directo. Precision en pares claros: pares donde un momento obtuvo al menos el doble de risas y al menos 5 mas.

| Modelo | Precision en pares claros (IC 95 %) | Calidad top-3 (NDCG@3) | Pick-4 desde el ranking |
|---|---|---|---|
| google/gemma-4-E4B-it | 0,715 (0,683-0,750) | 0,614 | 0,472 |
| + este adaptador | 0,643 (0,582-0,713) | 0,544 | 0,410 |

Diferencia pareada en pares claros: -0,072 (-0,126 a -0,015). Referencias en los mismos directos: GPT-6.2 Astra (thinking max) 0,789; mejor modelo abierto, Qwen4-Max (thinking off) 0,749; azar 0,500.

**Comprobacion general (base a adaptador):** GSM8K (100) 0,86 a 0,87; MMLU (100) 0,69 a 0,72; 30 instrucciones de formato 26 a 27.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB; el modelo base google/gemma-4-E4B-it requiere su propio espacio, no disponible en la informacion proporcionada.
- Entrenamiento realizado en una H100 sobre Modal con la imagen hopper-1.3.0 de Halo.
- VRAM estimada para inferencia: no disponible.
- GPU consumer compatibles: no disponible.
- Opciones de despliegue: el adaptador se usa dentro de la imagen Halo 1.3.0 desde un checkout de la rama ft-gemma; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision 4-way | Precision pares claros | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (sobre gemma-4-E4B-it) | no disponible | no disponible | 0,429 | 0,643 | Apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 0,453 | 0,715 | no disponible | Hugging Face |
| GPT-6.2 Astra (thinking high/max) | no disponible | no disponible | 0,646 | 0,789 | propietaria | API |
| GLM-5.4 (thinking low) | no disponible | no disponible | 0,491 | no disponible | no disponible | no disponible |
| Qwen4-Max (thinking off) | no disponible | no disponible | no disponible | 0,749 | no disponible | no disponible |

## Limitaciones y advertencias

- Resultado negativo: el adaptador es peor que el modelo base en ambas tareas evaluadas (-2,5 puntos en 4-way pick y -0,072 en pares claros). No debe presentarse como una mejora.
- Tarea muy especifica: solo responde a la seleccion y ranking de momentos de directos a partir de transcripciones; no es un modelo de proposito general.
- Idiomas limitados a en, id y ms; no se ha validado en castellano.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada.
- Dependencia del pipeline: requiere transcripciones de ElevenLabs Scribe con marcas de risas, pausas, hablantes y lineas altas; sin ese formato de entrada el adaptador no es utilizable.
- Dependencia del entorno: el uso esta documentado dentro de la imagen Halo 1.3.0 y la rama ft-gemma del fork publico; fuera de ese entorno no hay garantias.
- Licencia Apache-2.0 heredada del base, lo que permite uso comercial, pero el autor no documenta restricciones adicionales ni garantias de produccion.
- Contexto, cuantizacion y requisitos de hardware no documentados; deben consultarse en la model card del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hocky/kairos-gemma4-e4b-v4-lora
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Codigo (rama ft-gemma): https://github.com/hockyy/halo/tree/ft-gemma/kairos
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Reproduccion: https://huggingface.co/datasets/hocky/kairos-laugh/tree/main/repro
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio Halo: https://github.com/whitecircle/halo
