# minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter

## Resumen

2DSD DFlash drafter para Ouro-1.4B-Thinking es un modelo borrador (drafter) de decodificacion especulativa disenado especificamente para acelerar la inferencia del modelo objetivo ByteDance/Ouro-1.4B-Thinking, un transformer con arquitectura de bucles (looped language model). Lo desarrolla el grupo SqueezeAILab (Minseo Kim, Amir Gholami y colaboradores) y se publica bajo licencia Apache 2.0. El modelo no es un generador autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, manteniendo exactamente la distribucion de salida (greedy o sampling) del modelo grande.

La innovacion clave es que el drafter es "depth-conditioned": un unico borrador sirve para los cuatro niveles de bucle (r = 1 a 4) del modelo objetivo, incorporando contexto de bucle mediante features extraidas de cinco capas del target en cada iteracion. Esto evita entrenar un drafter distinto por profundidad y permite aplicar decodificacion especulativa bidimensional (profundidad de bucle y longitud de secuencia), de ahi el nombre 2DSD.

Con solo 378,5 millones de parametros (5 capas transformer de anchura 2048 y tamano de bloque k = 16), el drafter consigue aceleraciones de entre 3,98x y 8,68x en throughput de decodificacion sobre el modelo autorregresivo en vLLM, con una media de 5,17x en las tareas evaluadas. Es relevante para quien despliegue Ouro-1.4B-Thinking en produccion y quiera reducir coste de inferencia sin alterar las respuestas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter (5 capas, anchura oculta 2048) para decodificacion especulativa DFlash, depth-conditioned sobre modelo con bucles |
| Parametros totales | 378.561.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo objetivo Ouro-1.4B-Thinking) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ByteDance/Ouro-1.4B-Thinking |
| Tamano del bloque especulativo (k) | 16 |
| Profundidades de bucle soportadas (R) | 4 (r = 1, 2, 3, 4) |
| Capas del target usadas como contexto | 1, 6, 11, 16 y 21 (de 24, indices base 0) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con la misma anchura oculta que el modelo objetivo (2048). Emplea los embeddings congelados y la LM head del target, mientras que el mask embedding si se entrena. En cada paso de drafting en el bucle r, la entrada de contexto combina features del bucle R (el ultimo) de los tokens ya confirmados con features del bucle r de los tokens en vuelo, extraidas de cinco capas concretas del target (indices 1, 6, 11, 16 y 21 de 24). Un unico drafter cubre todas las profundidades, lo que simplifica el despliegue frente a esquemas que requieren un borrador por nivel.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). No se documentan en la informacion disponible detalles sobre el dataset, el numero de tokens de entrenamiento ni el uso de RLHF o DPO; el objetivo de entrenamiento es que el drafter reproduzca las predicciones del target. La verificacion se realiza con el ultimo bucle del modelo objetivo, lo que garantiza que se preservan las salidas greedy y la distribucion de muestreo del modelo original.

## Capacidades

- Propuesta de tokens especulativos para el modelo objetivo Ouro-1.4B-Thinking en tareas de razonamiento, matematicas y codigo.
- Drafting depth-conditioned: un unico modelo sirve para los cuatro niveles de bucle del target.
- Preservacion exacta de la distribucion del target: la verificacion con el ultimo bucle mantiene salidas greedy y de sampling identicas al modelo autorregresivo.
- Soporte de decodificacion greedy (por defecto) y de muestreo con temperatura y top-p (por ejemplo, `--temperature 0.6 --top-p 0.95`).
- No es un modelo autonomo: no genera texto por si mismo sin el modelo objetivo y el codigo de 2DSD.
- Capacidades multilingues: no disponibles de forma independiente; dependen del target.
- No se documentan tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia en produccion de Ouro-1.4B-Thinking: desplegar el drafter junto al target con el codigo de 2DSD para reducir latencia en servicios de generacion de texto, manteniendo respuestas identicas al modelo autorregresivo.
- Razonamiento matematico de alto volumen: en cargas con muchas consultas tipo GSM8K o MATH-500, el drafter ofrece speedups de 3,98x y 4,61x respectivamente, lo que abarata el coste por consulta en asistentes de resolucion de problemas.
- Generacion de codigo en pipelines: con speedups de 4,71x en HumanEval+ y 8,68x en MBPP+, es adecuado para autocompletado o generacion de tests en herramientas de desarrollo donde el throughput es critico.
- Evaluacion de modelos en bucle: para investigadores que ejecutan suites de benchmarks sobre Ouro-1.4B-Thinking (AIME24/25, GPQA-Diamond, OlympiadBench), el drafter reduce el tiempo de evaluacion entre 4,56x y 5,48x.
- Servicios interactivos de baja latencia: en aplicaciones de chat o asistencia con concurrencia 1 y decodificacion greedy, el drafter eleva el throughput medio de 115,9 a 617,3 tok/s en H100 NVL, mejorando la experiencia de usuario.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar drafting depth-conditioned en modelos con bucles, con codigo y paper publicos en el repositorio de SqueezeAILab.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (tok/s), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL. El baseline autorregresivo es el modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 126,9 | 505,2 | 3,98x |
| MATH-500 | 120,0 | 553,1 | 4,61x |
| HumanEval+ | 125,1 | 589,1 | 4,71x |
| MBPP+ | 121,8 | 1057,1 | 8,68x |
| AIME24/25 | 99,2 | 543,5 | 5,48x |
| GPQA-Diamond | 110,3 | 503,3 | 4,56x |
| OlympiadBench | 108,0 | 570,1 | 5,28x |
| Media | 115,9 | 617,3 | 5,17x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K como accuracy) en la informacion disponible; el modelo es un drafter y su calidad se mide por la tasa de aceptacion de tokens, no documentada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,8 GB en safetensors; en precision completa el drafter requiere aproximadamente 0,8-1,5 GB adicionales sobre la memoria del modelo objetivo.
- GPU recomendadas: los datos de throughput se obtuvieron en H100 NVL; por tamano, el drafter cabe holgadamente en cualquier GPU con al menos 2 GB libres junto al target.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y GPUs similares, siempre que quede memoria libre para el modelo objetivo Ouro-1.4B-Thinking.
- Opciones de despliegue: la informacion disponible solo documenta el codigo de 2DSD (`scripts/generate.py`) con el flag `--model ouro-1.4b-thinking --target original`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este drafter.
- Latencia y throughput: media de 617,3 tok/s frente a 115,9 tok/s del autorregresivo en H100 NVL, con concurrencia 1 y decodificacion greedy (speedup medio de 5,17x).

## Comparativa con modelos similares

No se dispone de datos sobre otros drafters publicos comparables en la informacion proporcionada. Como referencia del ecosistema, se compara con el modelo objetivo y con el esquema autorregresivo:

| Modelo / esquema | Parametros | Contexto | Throughput (media, H100 NVL) | Licencia |
|---|---|---|---|---|
| 2DSD DFlash drafter (este modelo) | 378,6 M | no disponible | 617,3 tok/s (con target) | Apache 2.0 |
| Ouro-1.4B-Thinking autorregresivo en vLLM | 1,4 B (target) | no disponible | 115,9 tok/s | Apache 2.0 |
| Otros drafters de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo ByteDance/Ouro-1.4B-Thinking y el codigo de 2DSD para funcionar; no puede usarse como generador independiente.
- Solo es valido para el target especifico: el drafter esta entrenado para replicar las predicciones de Ouro-1.4B-Thinking con KV por bucle; usarlo con otro modelo o configuracion invalida la garantia de preservacion de la distribucion.
- Las cifras de throughput se midieron con concurrencia 1 y decodificacion greedy en H100 NVL; el rendimiento en otros entornos, con batching o con sampling puede diferir y no esta documentado.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma propias; estas dependen del modelo objetivo y de su model card.
- No se documentan variantes cuantizadas (GGUF, AWQ, GPTQ) ni soporte en frameworks de inferencia distintos del repositorio de 2DSD.
- La licencia Apache 2.0 permite uso comercial, pero el modelo incorpora una copia de la LM head del target; conviene revisar las condiciones del modelo base ByteDance/Ouro-1.4B-Thinking.
- Modelo con muy poca adopcion (70 descargas, 0 likes en el momento de la consulta) y sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash-drafter
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
