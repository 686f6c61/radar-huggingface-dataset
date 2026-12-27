# minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter

## Resumen

2DSD DFlash drafter es un modelo auxiliar (drafter) de 378,6 millones de parametros disenado para decodificacion especulativa sobre el modelo objetivo Ouro-1.4B-Thinking con comparticion de KV del ultimo bucle (W = 64). Lo desarrolla minseo25, investigador vinculado a SqueezeAILab, y se publica como parte del trabajo "2DSD: Two-Dimensional Speculative Decoding for Looped Language Models" (arXiv:2612.35772). Su funcion es proponer tokens candidatos en vrais bloques de 16 tokens para acelerar la generacion del modelo objetivo sin alterar sus salidas greedy ni su distribucion de sampling.

El modelo no es un modelo generativo autonomo, sino un componente de aceleracion acoplado a un target de tipo "looped language model" (LMs que iteran sobre estados ocultos). Un unico drafter sirve para todos los niveles de bucle r = 1 hasta R = 4 del target, combinando caracteristicas de cinco capas del objetivo en el bucle R para tokens ya confirmados y del bucle r para tokens en vuelo. Segun los datos del autor, 2DSD alcanza una aceleracion media de 6,35x frente a la inferencia autorregresiva del target (de 115,5 a 733,1 tok/s en H100 NVL), lo que lo convierte en una pieza relevante para despliegues de razonamiento con modelos looped de cara a 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter DFlash de 5 capas con ancho oculto 2048; block size k = 16) |
| Parametros totales | 378.561.792 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el drafter hereda el contexto del target Ouro-1.4B-Thinking; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con el mismo ancho oculto que el modelo objetivo (2048 dimensiones) y un tamano de bloque k = 16 para decodificacion especulativa. Toma como contexto, por cada nivel de bucle, caracteristicas extraidas de cinco capas del target (indices 1, 6, 11, 16 y 21 de las 24 totales): en un bucle dado r, combina las caracteristicas del bucle R para los tokens ya comprometidos y del bucle r para los tokens en curso. Reutiliza los embeddings y la LM head congelados del target Ouro-1.4B-Thinking, mientras que el embedding de mascara es aprendido. Un solo drafter sirve todos los niveles de profundidad r = 1, ..., R (R = 4).

El entrenamiento se realizo sobre rollouts generados a partir de 13.000 prompts durante seis epocas, con tamano de bloque 16, muestreando profundidades r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). El modelo se empaqueta con el target shared-KV (minseo25/2dsd-ouro-1.4b-thinking-shared-kv), que aplica comparticion de KV del ultimo bucle (ventana W = 64) para reducir el coste de atencion durante la verificacion. La verificacion se hace con el ultimo bucle, por lo que el proceso conserva tanto las salidas greedy como la distribucion de sampling del target.

## Capacidades

- Generacion de tokens candidatos en bloques de 16 para decodificacion especulativa sobre el target looped Ouro-1.4B-Thinking.
- Reutilizacion de embeddings y LM head congelados del target, con solo un embedding de mascara entrenado.
- Soporte de multiples profundidades de bucle (r = 1, 2, 3, 4) con un unico modelo drafter.
- Preservacion exacta de las salidas greedy del target al verificar con el ultimo bucle (no introduce cambios de calidad).
- Compatibilidad con decoding greedy (por defecto) y con sampling configurable (`temperature 0.6`, `top-p 0.95`).
- No se reportan capacidades autonomas de razonamiento, codigo, matematicas, vision ni tool calling: esas capacidades pertenecen al target y el drafter solo las acelera.

## Casos de uso

- Razonamiento matematico de alta latencia en produccion: sobre el target Ouro-1.4B-Thinking, el drafter acelera tareas como GSM8K y MATH-500 (4,52x y 5,55x segun el autor) manteniendo la calidad exacta del target, util en asistentes que resuelven problemas paso a paso.
- Generacion de codigo en pipelines interactivos: con HumanEval+ y MBPP+ la aceleracion reportada es de 6,83x y 9,18x, permitiendo servir autocompletado o generacion de tests con menores latencias por peticion.
- Sistemas de agentes con multiples pasos: en benchmarks de razonamiento complejo (AIME24/25, OlympiadBench, GPQA-Diamond) las aceleraciones van de 5,51x a 7,16x, lo que reduce el coste temporal de cadenas largas de decisiones.
- Servicio de inferencia de modelos looped en H100 NVL: el throughput reportado de 733,1 tok/s (media geometrica) con concurrencia 1 permite atender cargas de razonamiento sin reentrenar el target.
- Evaluacion e investigacion sobre decodificacion especulativa en modelos looped: el repo SqueezeAILab/2DSD permite reproducir los experimentos cargando `--drafter-type dflash` junto al target shared-KV.
- Comparativa de variantes de drafter: el propio autor publica un DFlash-2 drafter del mismo target, util para A/B testing de estrategias de aceleracion en I+D.
- Punto de partida para destilacion o adaptacion a otros targets looped: el diseno de reutilizar embeddings y LM head del target sirve de plantilla para otros experimentos de speculative decoding sobre modelos con bucles.

## Benchmarks y rendimiento

Throughput de decode en tokens/s (aceleracion frente a autorregresivo). Respuestas repetitivas filtradas. Media geometrica sobre siete tareas. Concurrencia 1, decoding greedy, R = 4, H100 NVL.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 127,0 | 573,3 | 4,52x |
| MATH-500 | 120,0 | 665,7 | 5,55x |
| HumanEval+ | 125,1 | 854,4 | 6,83x |
| MBPP+ | 121,7 | 1117,0 | 9,18x |
| AIME24/25 | 99,2 | 665,3 | 6,71x |
| GPQA-Diamond | 110,3 | 607,7 | 5,51x |
| OlympiadBench | 108,0 | 772,9 | 7,16x |
| Media | 115,5 | 733,1 | 6,35x |

El autor no publica metricas de precision por tarea (MMLU, HumanEval exacto, etc.). El baseline autorregresivo es el modelo base Ouro-1.4B-Thinking (con KV por bucle) ejecutado en vLLM; 2DSD usa el target shared-KV con r1 = 1 y r2 = 2.

## Requisitos de hardware

- VRAM estimada para el drafter: 0,8 GB en disco en precision de checkpoint; en GPU a bf16 aproximadamente 0,76 GB solo para los parametros del drafter. Hay que sumar la memoria del target Ouro-1.4B-Thinking (1,4B parametros) y la cache KV compartida; la model card no da cifras concretas del target.
- GPU recomendadas: el autor reporta mediciones en H100 NVL. No se publican datos para A100, RTX 4090 ni consumer.
- Cabe en GPU de consumo: probablemente si se ejecuta a cuantizacion adecuada junto al target de 1,4B, pero no hay mediciones publicadas en la informacion disponible.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD (`scripts/generate.py --model ouro-1.4b-thinking --drafter-type dflash`). Baseline autorregresivo en vLLM. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: media geometrica de 733,1 tok/s con concurrencia 1 en H100 NVL, frente a 115,5 tok/s del baseline. Sin cifras de latencia individual por token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| 2DSD DFlash drafter (este) | Drafter especulativo de 5 capas | 378,6M | No disponible | 6,35x media vs autorregresivo | Apache 2.0 | Hugging Face + repo 2DSD |
| 2DSD DFlash-2 drafter (mismo autor) | Drafter especulativo de nueva generacion | No disponible | No disponible | No disponible | No disponible | Hugging Face (`minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter`) |
| Target Ouro-1.4B-Thinking shared-KV | Modelo objetivo looped | 1,4B (aprox.) | No disponible | Baseline autorregresivo | Apache 2.0 | Hugging Face |
| Ouro-1.4B-Thinking (ByteDance) | Modelo looped original | 1,4B (aprox.) | No disponible | 115,5 tok/s medio en H100 NVL | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas con otros drafters especulativos (EAGLE, Medusa, etc.) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo independiente: solo funciona emparejado con su target shared-KV (`minseo25/2dsd-ouro-1.4b-thinking-shared-kv`) y con la pipeline específica del repo SqueezeAILab/2DSD.
- Dependencia de la implementacion: no se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el drafter. Solo el baseline autorregresivo se menciona en vLLM.
- Rendimiento medido unicamente en H100 NVL con concurrencia 1; los datos no garantizan las mismas aceleraciones con concurrencia alta ni en otras GPU.
- El filtrado de respuestas repetitivas usado en la medicion del throughput puede implicar sesgo en los numeros publicados.
- La precision de los resultados sobre los benchmarks de tareas (matematicas, codigo, etc.) no se publica por separado en la informacion disponible: la aceleracion se reporta sin metricas de calidad agregadas.
- Licencia Apache 2.0 compatible con uso comercial, pero el modelo hereda pesos y LM head del target Ouro-1.4B-Thinking (ByteDance), por lo que conviene revisar que las condiciones del target no impongan restricciones adicionales.
- Repositorio con 67 descargas y 0 likes en el momento de la consulta: es un artefacto de investigacion reciente (creado el 2026-11-16), con soporte y mantenimiento no garantizados.
- No se indican idiomas soportados ni longitud de contexto del drafter; estas dependen enteramente del target y no estan documentadas en la model card.

## Enlaces

- Hugging Face del drafter: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter
- Target shared-KV: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- DFlash-2 drafter del mismo target: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter
- Modelo original ByteDance Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Referencia arXiv: arXiv:2612.35772 (https://arxiv.org/abs/2612.35772)
