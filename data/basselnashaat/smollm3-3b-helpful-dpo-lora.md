# BasselNashaat/SmolLM3-3B-helpful-dpo-lora

## Resumen

SmolLM3-3B-helpful-dpo-lora es un adaptador LoRA que aplica alineamiento por preferencias (DPO) sobre el modelo base HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parametros desarrollado por Hugging Face. El adaptador lo publica BasselNashaat como ejercicio practico del curso smol-course de Hugging Face, concretamente la unidad dedicada al alineamiento por preferencias, y se entreno en una GPU T4 gratuita de Google Colab en 20,3 minutos.

El objetivo declarado no es producir un modelo mejor, sino documentar un experimento reproducible: el autor concluye explicitamente que "el resultado principal es una leccion, no un modelo mejor". El adaptador aprende a preferir las respuestas elegidas en pares de validacion (68-69% de acierto), pero las respuestas que lee una persona no mejoran de forma clara en la evaluacion manual limitada que realizo.

Por su naturaleza (adaptador de 0,1 GB sobre un modelo de 3B), su relevancia es educativa y metodologica: ilustra como DPO puede subir metricas internas de preferencia sin traducirse en mejoras perceptibles de calidad, y sirve como referencia para quien quiera replicar el flujo TRL + PEFT en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); adaptador LoRA sobre capas lineales |
| Parametros totales | No disponible en la informacion proporcionada (modelo base de 3B; el adaptador LoRA es de rango 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base SmolLM3-3B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B mediante LoRA con rango 8 y alpha 16, cubriendo todas las capas lineales del modelo base (q, k, v, o, gate, up, down). El entrenamiento usa DPO implementado con TRL y PEFT, con beta 0,1, learning rate 5e-5 con schedule coseno y un tamano efectivo de batch de 8 pares (1 x 8 de acumulacion de gradientes). Se realizaron 100 actualizaciones, lo que equivale a 800 pares, el 40% de los pares conservados.

Los datos provienen del subconjunto `helpful-base` de Anthropic/hh-rlhf, convertido a formato de chat, con 1.983 pares conservados y 100 pares reservados para validacion. El modo de razonamiento (thinking) del modelo base se desactivo durante el entrenamiento mediante la etiqueta `/no_think`. El entrenamiento completo consumio 7,17 GB de pico de memoria GPU en una T4.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base SmolLM3-3B.
- Alineamiento por preferencias orientado a utilidad (helpfulness) segun los pares de hh-rlhf.
- Soporte de plantilla de chat (`apply_chat_template`) con opcion de desactivar el modo thinking.
- Capacidad de razonamiento del modelo base (SmolLM3-3B incorpora modo thinking), aunque el adaptador se entreno con thinking desactivado.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Estudio de DPO sobre modelos pequenos: replicar el flujo TRL + PEFT con LoRA r=8 en una T4 para entender como evoluciona la loss y el margen de recompensa a lo largo de las actualizaciones.
- Docencia y formacion: usar el adaptador como ejemplo practico de la unidad de alineamiento por preferencias del smol-course, comparando respuestas antes y despues del adaptador en preguntas concretas.
- Investigacion metodologica sobre metricas de preferencia: analizar la discrepancia entre el acierto en pares de validacion (68-69%) y la calidad percibida en lectura manual, como caso de estudio de por que las metricas internas no bastan.
- Experimentos de bajo coste en hardware de consumo: el adaptador cabe y se entrena en una GPU T4, lo que permite iterar sobre datos de preferencia sin infraestructura dedicada.
- Base para comparativas de datasets de alineamiento: sustituir hh-rlhf por otros conjuntos de preferencias y medir el efecto en el margen de recompensa con el mismo pipeline.
- Prototipado de asistentes conversacionales en ingles con requisitos minimos de recursos, siempre que se acepten las limitaciones de calidad documentadas y se valide con evaluacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card presenta unicamente metricas internas de DPO sobre 100 pares de validacion:

| Paso | DPO loss | Acierto respuesta elegida | Margen de recompensa | Recompensa elegida | Recompensa rechazada |
|---|---|---|---|---|---|
| 25 | 0,671 | 60% | 0,055 | -0,029 | -0,083 |
| 50 | 0,638 | 69% | 0,153 | 0,303 | 0,149 |
| 75 | 0,631 | 68% | 0,200 | 0,603 | 0,403 |
| 100 | 0,630 | 68% | 0,203 | 0,589 | 0,386 |

La loss parte de 0,693 (sin preferencia) y la mayor parte del progreso se alcanza hacia el paso 50. Una segunda ejecucion obtuvo cifras casi identicas (loss 0,630, 69% de acierto). Ambas recompensas suben; la elegida gana mas que la rechazada, pero el modelo no empuja a la baja las respuestas rechazadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base SmolLM3-3B requiere memoria adicional segun precision y cuantizacion (no se detalla en la informacion proporcionada).
- Entrenamiento documentado: 7,17 GB de pico de memoria GPU en una NVIDIA T4 de Colab, en 20,3 minutos.
- GPU recomendadas: T4 es suficiente para el entrenamiento realizado; para inferencia, cualquier GPU con memoria suficiente para el modelo base de 3B.
- Cabe en GPU de consumo: si, segun el entrenamiento en T4; el modelo base de 3B es apto para GPUs consumer con cuantizacion adecuada (no se detallan cifras concretas).
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-helpful-dpo-lora | 3B (base) + LoRA r=8 | No disponible | DPO sobre hh-rlhf helpful-base | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | No disponible en la informacion proporcionada | Instruct base | Apache 2.0 | Hugging Face |
| Otros adaptadores DPO del smol-course | 3B (base) + LoRA | No disponible | DPO con distintos datasets | Segun autor | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ejecucion corta: solo 800 pares de un unico dataset (hh-rlhf helpful-base), el 40% de los pares conservados.
- Sin evaluacion con benchmarks ni preferencia humana: solo acierto en pares de validacion y 4 respuestas leidas manualmente.
- Las 8 respuestas comparadas alcanzaron el limite de 200 tokens, por lo que solo se comparo el inicio de cada respuesta.
- El autor advierte que cuatro preguntas juzgadas por lectura no bastan para afirmar una mejora.
- hh-rlhf contiene peticiones daninas por diseno; el adaptador no fue probado para seguridad.
- El dataset puede no ser una buena via para mejorar un modelo instruct ya fuerte.
- Idioma limitado al ingles segun la model card.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen su propia licencia (consultar la pagina del dataset).
- No se documentan sesgos especificos mas alla de los heredados del modelo base y del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BasselNashaat/SmolLM3-3B-helpful-dpo-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Curso smol-course de Hugging Face: https://github.com/huggingface/smol-course
- Libreria TRL: https://github.com/huggingface/trl
- Libreria PEFT: https://github.com/huggingface/peft
