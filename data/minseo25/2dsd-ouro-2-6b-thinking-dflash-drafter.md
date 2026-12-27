# minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter

## Resumen

El 2DSD DFlash drafter para Ouro-2.6B-Thinking es un modelo auxiliar (drafter) de decodificación especulativa publicado por minseo25, derivado del modelo base ByteDance/Ouro-2.6B-Thinking. Su funcion es acelerar la inferencia del modelo objetivo prediciendo bloques de tokens candidatos que luego se verifican en una sola pasada del modelo grande. No es un modelo de lenguaje autonomo: sin el objetivo Ouro-2.6B-Thinking y el repositorio 2DSD no genera respuestas validas.

La innovacion principal es que soporta decodificacion especulativa sobre modelos con bucles ("looped language models"), donde el modelo objetivo ejecuta varias pasadas recurrentes sobre la misma arquitectura. El drafter usa 5 capas Transformer con el ancho oculto del objetivo (2048) y tamano de bloque k = 16, y un unico drafter sirve para todas las profundidades de bucle r = 1,...,4. Con 378,6 millones de parametros, el repositorio ocupa solo 0,8 GB y se distribuye bajo licencia Apache 2.0.

Es relevante para desarrolladores que despliegan modelos de razonamiento con bucles y necesitan reducir la latencia de generacion: segun la model card, 2DSD reporta un incremento medio de throughput de 8,02x respecto a la decodificacion autoregresiva del objetivo en H100 NVL, manteniendo la distribucion de muestreo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas (drafter de decodificacion especulativa DFlash), ancho oculto 2048, tamano de bloque k = 16 |
| Parametros totales | 378.561.792 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del objetivo Ouro-2.6B-Thinking; sin dato publicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con la misma anchura oculta que el modelo objetivo (2048) y un tamano de bloque especulativo k = 16. Un unico drafter cubre todas las profundidades de bucle r = 1,...,4 del objetivo (R = 4). Para construir el contexto de borrador, toma caracteristicas de cinco capas del objetivo por bucle (indices 0-based 1, 12, 23, 34 y 45 de las 48 capas del objetivo): al redactar en el bucle r, combina caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en curso. Reutiliza los embeddings congelados y la cabeza LM del objetivo, mientras que el embedding de mascara es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16 y profundidades r en {1, 2, 3, 4} muestreadas con probabilidades (0,5; 0,125; 0,125; 0,25). El drafter se entrena para igualar las predicciones del objetivo y se distribuye con una copia de la cabeza LM del objetivo. La verificacion en 2DSD se realiza con el ultimo bucle, de modo que se conservan las salidas greedy y la distribucion de muestreo del modelo objetivo. No se especifican datos sobre RLHF, DPO ni composicion del corpus de entrenamiento del drafter.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Ouro-2.6B-Thinking con bucles recurrentes (r = 1,...,4).
- Aceleracion de inferencia en tareas de razonamiento, matematicas y codigo, manteniendo la distribucion de muestreo del objetivo.
- Compatible con decodificacion greedy (por defecto) y con muestreo (`--temperature 0.6 --top-p 0.95`).
- No es un modelo autonomo: no razona, no responde prompts ni ejecuta tool calling por si mismo.
- Soporte de agentes, vision, audio y capacidades multilingues: no disponibles en el drafter (dependen del modelo objetivo).
- Etiquetas think: el modelo objetivo es de tipo thinking; el drafter no genera texto visible, solo tokens candidatos.

## Casos de uso

- Servicio de razonamiento matematico de baja latencia: desplegando el drafter junto a Ouro-2.6B-Thinking en el repositorio 2DSD, se acelera la generacion en GSM8K y MATH-500 con speedups reportados de 6,55x y 7,13x respectivamente, manteniendo las salidas del objetivo.
- Generacion de codigo en pipelines interactivos: en HumanEval+ y MBPP+ el speedup reportado es de 9,95x y 10,10x, lo que resulta adecuado para asistentes de codigo con requisitos estrictos de latencia.
- Evaluacion de modelos de razonamiento a gran escala: permite ejecutar benchmarks como AIME24/25, GPQA-Diamond u OlympiadBench mas rapido (speedups reportados de 7,94x, 7,12x y 8,06x) sin cambiar el comportamiento greedy del objetivo.
- Batch offline de generacion sintetica: al procesar grandes volumenes de prompts con concurrencia 1, el aumento de throughput medio de 8,02x reduce el tiempo total de generacion frente a la decodificacion autoregresiva.
- Investigacion sobre decodificacion especulativa en modelos con bucles: el drafter sirve como referencia reproducible para experimentar con depths de bucle, tamano de bloque k y combinaciones de caracteristicas entre capas.
- Despliegue en GPU con VRAM limitada: el drafter anade solo 0,8 GB al modelo objetivo, por lo que puede incorporarse a despliegues existentes de Ouro-2.6B-Thinking sin cambiar de hardware.
- Comparativa de drafters: la model card indica que existe un drafter DFlash-2 mas reciente para el mismo objetivo, lo que permite medir el impacto de la version del drafter en throughput y calidad.

## Benchmarks y rendimiento

Los datos disponibles corresponden a throughput de decodificacion (tokens de salida por segundo) y speedup frente a decodificacion autoregresiva, medidos con concurrencia 1, decodificacion greedy, R = 4 y H100 NVL, descartando respuestas repetitivas. El valor autoregresivo corresponde al modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 64,3 | 421,0 | 6,55x |
| MATH-500 | 60,6 | 432,2 | 7,13x |
| HumanEval+ | 63,6 | 632,9 | 9,95x |
| MBPP+ | 62,7 | 633,6 | 10,10x |
| AIME24/25 | 49,7 | 394,6 | 7,94x |
| GPQA-Diamond | 52,6 | 374,5 | 7,12x |
| OlympiadBench | 53,5 | 431,3 | 8,06x |
| Media (media geometrica) | 57,9 | 464,3 | 8,02x |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como exactitud) para el drafter; la model card solo reporta metricas de rendimiento y afirma que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 0,76 GB en precision de 16 bits (378,6 millones de parametros); con cuantizacion menor no se han publicado datos.
- VRAM total del sistema: la del modelo objetivo Ouro-2.6B-Thinking mas el drafter, mas el overhead de KV cache por bucle; no se especifican cifras exactas en la informacion disponible.
- GPU de referencia: H100 NVL (mediciones de la model card). No se publican resultados en otras GPU.
- Cabe en GPU de consumo: no disponible como dato medido; por tamano, tanto el objetivo de 2,6B como el drafter de 378M son compatibles en teoria con GPUs de consumo (por ejemplo RTX 4090), pero no hay mediciones publicadas.
- Opciones de despliegue: el drafter se ejecuta con el repositorio SqueezeAILab/2DSD (`--model ouro-2.6b-thinking --target original --drafter-type dflash`); la comparativa autoregresiva se midio con vLLM. No se menciona soporte directo en llama.cpp, Ollama o TGI.
- Latencia y throughput: media de 464,3 tok/s con 2DSD frente a 57,9 tok/s autoregresivo en H100 NVL, concurrencia 1 y R = 4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 2DSD DFlash drafter (Ouro-2.6B-Thinking) | Drafter especulativo DFlash | 378,6 M | no disponible | 8,02x de throughput medio (H100 NVL) | Apache 2.0 | Hugging Face y repo SqueezeAILab/2DSD |
| 2DSD DFlash-2 drafter (Ouro-2.6B-Thinking) | Drafter especulativo DFlash-2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter) |
| Ouro-2.6B-Thinking (modelo objetivo) | Modelo de razonamiento con bucles | 2,6 B (nombre) | no disponible | 57,9 tok/s autoregresivo medio (vLLM, H100 NVL) | Apache 2.0 | Hugging Face (ByteDance/Ouro-2.6B-Thinking) |

No se dispone en la informacion proporcionada de otros drafters comparables ni de resultados del DFlash-2 drafter para establecer una comparativa numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el drafter hereda indirectamente las caracteristicas del modelo objetivo, pero no se documentan sesgos.
- Riesgo de alucinacion: el drafter no genera respuestas finales; su funcion es proponer tokens que se verifican contra el objetivo. Sin verificacion mediante el repositorio 2DSD, su uso carece de sentido.
- Dependencia estricta del objetivo: esta disenado para Ouro-2.6B-Thinking con KV por bucle (`ByteDance/Ouro-2.6B-Thinking`); no es intercambiable con otros modelos.
- Limitaciones de idioma: no se documentan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el drafter incluye una copia de la cabeza LM del objetivo y se deriva de el, por lo que la licencia del objetivo (Apache 2.0) es determinante.
- Caveats para produccion: las mediciones de throughput son con concurrencia 1, decodificacion greedy, R = 4 y H100 NVL; no se ha publicado comportamiento con concurrencia alta, otros precisos de GPU ni cuantizacion. La fecha de actualizacion del repositorio (diciembre de 2026) y el bajo numero de descargas (91) indican poca validacion externa.
- La model card indica que actualmente existe un drafter DFlash-2 mas nuevo para el mismo objetivo; conviene evaluarlo antes de fijar esta version en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash-drafter
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: arXiv:2612.35772 (referenciado en tags y cita)
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
- Drafter DFlash-2: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter
