# minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Ouro-1.4B-Thinking es un modelo borrador (drafter) de decodificación especulativa desarrollado por Minseo Kim y colaboradores (SqueezeAILab, con autores de UC Berkeley y otros centros), publicado como parte del trabajo "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models" (arXiv:2612.35772). No es un modelo generativo autonomo: es un componente auxiliar que predice tokens candidatos para acelerar la inferencia del modelo objetivo ByteDance/Ouro-1.4B-Thinking, un transformer con bucles iterativos (looped language model) de 1.4B parametros.

El drafter emplea un backbone DFlash de 5 capas Transformer con ancho oculto 2048, convoluciones causales dentro de cada bloque y un selector de candidatos (rango 256, top 16 tokens) con tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1..4 del modelo objetivo, combinando caracteristicas del ultimo bucle de los tokens ya confirmados con caracteristicas del bucle en curso de los tokens en vuelo.

Su relevancia radica en el rendimiento medido: en H100 NVL con concurrencia 1 y decodificacion greedy, 2DSD alcanza una media geometrica de 715,7 tok/s frente a 115,5 tok/s del modelo autoregresivo en vLLM, un speedup medio de 6,20x en siete tareas de razonamiento y codigo, manteniendo las salidas greedy y la distribucion de muestreo del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: backbone Transformer de 5 capas, ancho oculto 2048, convoluciones causales por bloque, selector de candidatos (rango 256, top 16), tamano de bloque k = 16 |
| Parametros totales | 414.819.584 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (hereda el comportamiento linguistico del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,8 GB) |
| Modelo base | ByteDance/Ouro-1.4B-Thinking (fine-tune) |
| Profundidades de bucle soportadas | r = 1, 2, 3, 4 (R = 4) |

## Arquitectura y entrenamiento

El drafter es una red DFlash de 5 capas Transformer con la anchura oculta del objetivo (2048), que incorpora convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que filtra los 16 tokens mas probables por bloque. El tamano de bloque es k = 16. Un unico drafter cubre todas las profundidades de bucle del modelo objetivo (r = 1..4), lo que evita entrenar un borrador por iteracion.

Las entradas de contexto de bucle provienen de cinco capas del objetivo (indices 0-based 1, 6, 11, 16 y 21 de 24). Al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. El modelo reutiliza los embeddings congelados y la LM head del objetivo, mientras que el embedding de mascara (mask embedding) si se entrena. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante 20 epocas con tamano de bloque 16, muestreando la profundidad r en {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo Ouro-1.4B-Thinking en todas sus profundidades de bucle (r = 1..4).
- Verificacion con el ultimo bucle del objetivo: 2DSD preserva las salidas greedy y la distribucion de muestreo del modelo base.
- Decodificacion greedy por defecto; soporte de muestreo con temperatura 0,6 y top-p 0,95.
- Aceleracion de tareas de razonamiento matematico (GSM8K, MATH-500, AIME24/25, OlympiadBench), generacion de codigo (HumanEval+, MBPP+) y conocimiento cientifico (GPQA-Diamond).
- Integracion como baseline DFlash-2 mediante los scripts del repositorio (benchmark.py --method dflash).
- Capacidades multilingues, tool calling, agentes y modalidades adicionales: no disponibles como capacidades propias del drafter (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de servicios de razonamiento matematico en produccion: desplegando Ouro-1.4B-Thinking con el drafter, tareas como MATH-500 pasan de 120,0 a 675,9 tok/s (5,63x), lo que reduce la latencia por respuesta en asistentes de resolucion de problemas.
- Generacion de codigo asistida de baja latencia: en HumanEval+ y MBPP+, el throughput sube a 830,6 y 1208,2 tok/s respectivamente (hasta 9,93x), adecuado para completado de codigo interactivo en IDE.
- Investigacion en decodificacion especulativa para modelos con bucles: el drafter permite reproducir el metodo 2DSD y comparar frente a la línea base DFlash-2 con scripts de benchmark incluidos.
- Evaluaciones de razonamiento de nivel olimpiada: AIME24/25 y OlympiadBench pasan de 99,2 y 108,0 tok/s a 607,3 y 643,7 tok/s (6,12x y 5,96x), util para pipelines de evaluacion de modelos que ejecutan muchos prompt en serie.
- Prototipado de inferencia en una sola GPU H100 NVL: con concurrencia 1 y decodificacion greedy, el sistema completo alcanza 715,7 tok/s de media, viable para demos y pruebas de carga sin cluster.
- Fine-tuning experimental de drafters: el diseño reutiliza la LM head y los embeddings del objetivo y entrena solo un embedding de mascara, lo que sirve como punto de partida para adaptar borradores a variantes de Ouro-1.4B-Thinking.

## Benchmarks y rendimiento

Datos de throughput de decodificacion en tok/s de salida (speedup frente a autoregresivo), con respuestas repetitivas filtradas; media geometrica sobre siete tareas; concurrencia 1, decodificacion greedy, R = 4, GPU H100 NVL. El autoregresivo es el modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 127,0 | 583,1 | 4,59x |
| MATH-500 | 120,0 | 675,9 | 5,63x |
| HumanEval+ | 125,1 | 830,6 | 6,64x |
| MBPP+ | 121,7 | 1208,2 | 9,93x |
| AIME24/25 | 99,2 | 607,3 | 6,12x |
| GPQA-Diamond | 110,3 | 621,9 | 5,64x |
| OlympiadBench | 108,0 | 643,7 | 5,96x |
| Media | 115,5 | 715,7 | 6,20x |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K accuracy, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 0,8 GB en safetensors (drafter de 414,8M parametros), con lo que la suma de modelo objetivo y drafter requiere una GPU con capacidad para el objetivo Ouro-1.4B-Thinking mas el drafter.
- Las mediciones publicadas se realizaron en H100 NVL con concurrencia 1.
- El drafter por si solo tiene 414,8M parametros, por lo que cabe en GPU consumer; no se especifica la VRAM minima para el conjunto objetivo + drafter.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD (generate.py y benchmark.py); el modelo objetivo base se ejecuta en vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 715,7 tok/s de media en H100 NVL con 2DSD frente a 115,5 tok/s autoregresivo; no hay datos para otras GPU ni para concurrencia superior a 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este modelo) | 414,8M | No disponible | 6,20x speedup medio vs. autoregresivo en H100 NVL | Apache 2.0 | Hugging Face (92 descargas) |
| DFlash-2 baseline | No disponible | No disponible | Baseline ejecutable con benchmark.py --method dflash; cifras no disponibles | No disponible | Incluido en SqueezeAILab/2DSD |
| Drafter especulativo convencional | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay mas modelos comparables documentados en la informacion proporcionada; los drafters especulativos suelen ser mas pequenos que el modelo objetivo, con una relacion tipica de entre decenas de millones y unos cientos de millones de parametros, pero no se aportan datos concretos de alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona junto a ByteDance/Ouro-1.4B-Thinking y el codigo del repositorio 2DSD; no puede generar texto por si mismo.
- Las cifras de speedup se midieron en H100 NVL, concurrencia 1, decodificacion greedy, R = 4 y r1 = 1, r2 = 2; extrapolar a otras configuraciones (sampling, lotes, otras GPU) puede variar sustancialmente.
- Las respuestas repetitivas se filtraron de las mediciones de throughput, por lo que el rendimiento real con salidas repetitivas no esta cubierto.
- Longitud de contexto, idiomas soportados y cuantizaciones no estan documentados; dependen del modelo objetivo.
- Riesgo de alucinacion: el drafter hereda las salidas del objetivo y la verificacion es con el ultimo bucle, pero no se publican estudios de calidad mas alla de la preservacion de la distribucion greedy.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incluye una copia de la LM head del objetivo Ouro-1.4B-Thinking, por lo que las obligaciones de la licencia del modelo base siguen aplicando.
- Repositorio con muy baja traccion (92 descargas, 0 likes a fecha de actualizacion) y creado en diciembre de 2026: revisar estabilidad y soporte antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: 2612.35772 (https://arxiv.org/abs/2612.35772)
