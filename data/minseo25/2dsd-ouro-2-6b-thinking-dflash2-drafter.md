# minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Ouro-2.6B-Thinking es un modelo auxiliar de decodificacion especulativa desarrollado por minseo25 (laboratorio SqueezeAILab) que se acopla al modelo base ByteDance/Ouro-2.6B-Thinking, un transformer con arquitectura de capas en bucle (looped language model) de 2.600 millones de parametros. El drafter no genera texto de forma autonoma: propone bloques de tokens candidatos que el modelo objetivo verifica, acelerando la decodificacion sin alterar la distribucion de salida del modelo base.

El componente tecnico clave es su diseno "two-dimensional": un unico drafter sirve para cualquier profundidad de bucle r = 1, ..., 4 del modelo objetivo, combinando caracteristicas del ultimo bucle para tokens ya confirmados con caracteristicas del bucle en curso para tokens en vuelo. Segun la model card, esto permite multiplicar por 8,43x de media el throughput de decodificacion (de 57,9 a 487,8 tok/s) en siete tareas de razonamiento y codigo sobre H100 NVL, manteniendo salidas greedy identicas y la misma distribucion de muestreo que el modelo base. Es relevante porque demuestra que la decodificacion especulativa puede adaptarse a arquitecturas no convencionales como los modelos en bucle, donde el coste de inferencia se multiplica por el numero de iteraciones internas.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y un tamano de repositorio de 0,8 GB. Su uso esta pensado para integrarse en el repositorio de referencia SqueezeAILab/2DSD, no como modelo independiente de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter: backbone de 5 capas Transformer con convoluciones causales dentro del bloque y selector de candidatos; se acopla a un modelo objetivo en bucle (Ouro-2.6B-Thinking) |
| Parametros totales | 414.819.584 (segun metadatos del Hub; no incluye embeddings ni LM head del modelo objetivo, que se reutilizan congelados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un backbone DFlash de 5 capas Transformer con el ancho oculto del modelo objetivo (2048 dimensiones), convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 con top-16 tokens. Opera con tamano de bloque k = 16 tokens y esta disenado como "two-dimensional" (2DSD): un mismo drafter propone tokens para cualquier profundidad de bucle r = 1, ..., R con R = 4. Para construir el contexto de cada paso de borrador toma entradas de cinco capas del modelo objetivo (indices 0-based 1, 12, 23, 34 y 45 de 48 capas): al proponer en el bucle r, la informacion combina caracteristicas del ultimo bucle (r = R) de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo.

El modelo reutiliza los embeddings y el LM head congelados del modelo objetivo Ouro-2.6B-Thinking, mientras que el embedding de mascara se entrena. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante 20 epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). La verificacion final se hace con el ultimo bucle del modelo objetivo, por lo que el procedimiento conserva las salidas greedy y la distribucion de muestreo del modelo base. No se dispone de informacion sobre el dataset de prompts, el numero total de tokens de entrenamiento ni el uso de tecnicas de RLHF o DPO para este drafter.

## Capacidades

- Generacion de borradores especulativos de 16 tokens alineados con el modelo objetivo Ouro-2.6B-Thinking.
- Aceleracion de decodificacion en arquitecturas en bucle: un unico drafter atiende las cuatro profundidades de iteracion del modelo objetivo.
- Preservacion de la fidelidad del modelo base: no altera las salidas greedy y mantiene la misma distribucion de muestreo cuando se usa temperatura (0,6) y top-p (0,95).
- Aplicable a razonamiento matematico, codigo y QA de conocimiento, segun las tareas evaluadas por el autor (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond, OlympiadBench).
- Compatible con el pipeline de decodificacion 2DSD y con el baseline DFlash-2 del repositorio SqueezeAILab/2DSD.
- Soporte de tool calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible.
- Modo think: el modelo objetivo es de tipo Thinking, pero las capacidades propias del drafter al respecto no estan detalladas.

## Casos de uso

- Servicio de razonamiento matematico con baja latencia: desplegado junto a Ouro-2.6B-Thinking via 2DSD, multiplica por entre 6,90x y 7,92x el throughput en GSM8K y MATH-500 (444,0 y 480,3 tok/s en H100 NVL), haciendo viable el razonamiento multi-iteracion en tiempo real con un modelo de 2,6B.
- Asistente de codigo en tiempo real: en HumanEval+ y MBPP+ el drafter ofrece aceleraciones de 10,86x y 10,38x (690,8 y 651,0 tok/s), lo que permite autocompletado generativo y resolucion de problemas de programacion con latencias interactivas.
- Evaluacion de modelos en bucle en pipelines de investigacion: permite reproducir los experimentos de decodificacion especulativa 2DSD del paper sin reentrenar un drafter especifico por cada profundidad r.
- Tareas de razonamiento competitivo: con aceleraciones de 7,42x en AIME24/25 y 8,39x en OlympiadBench, el par drafter-objetivo es adecuado para generar soluciones largas paso a paso en entornos donde el presupuesto computacional es limitado.
- QA de conocimiento de dominio cientifico: en GPQA-Diamond supera 7,86x la velocidad del modelo autoregresivo (413,7 tok/s), util para asistentes de investigacion con preguntas de nivel experto.
- Benchmarking de arquitecturas de decodificacion especulativa: el script `scripts/benchmark.py --method dflash --target original` permite comparar el baseline DFlash-2 frente a 2DSD con la misma infraestructura.
- Inferencia a gran escala con restricciones de coste: al mantener la distribucion de salida del modelo base, puede integrarse en productos donde no es aceptable cambiar el comportamiento del modelo objetivo pero si reducir el coste por token generado.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (y speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4, sobre H100 NVL:

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 64,3 | 444,0 (6,90x) |
| MATH-500 | 60,6 | 480,3 (7,92x) |
| HumanEval+ | 63,6 | 690,8 (10,86x) |
| MBPP+ | 62,7 | 651,0 (10,38x) |
| AIME24/25 | 49,7 | 368,9 (7,42x) |
| GPQA-Diamond | 52,6 | 413,7 (7,86x) |
| OlympiadBench | 53,5 | 449,0 (8,39x) |
| Media | 57,9 | 487,8 (8,43x) |

La media es la media geometrica de las siete tareas. La columna autoregresiva corresponde al modelo base ejecutado en vLLM; 2DSD usa r1 = 1 y r2 = 2. No se han publicado resultados de precision (accuracy) del drafter en la informacion disponible: los numeros miden velocidad, no calidad de respuesta.

## Requisitos de hardware

- VRAM estimada del drafter: aproximadamente 0,8 GB adicionales sobre la memoria del modelo objetivo Ouro-2.6B-Thinking (en safetensors, segun el tamano del repositorio).
- VRAM estimada del par completo: no disponible de forma explicita en la informacion; depende de la cuantizacion y de la implementacion del modelo objetivo, que no se detallan.
- GPU de referencia en los benchmarks: H100 NVL (NVIDIA).
- Cabeza en GPU de consumo: el drafter por si solo cabe en cualquier GPU consumer actual; el requisito dominante es el modelo objetivo de 2,6B asociado, cuyo consumo exacto no se especifica.
- Opciones de despliegue: el drafter se ejecuta mediante el repositorio SqueezeAILab/2DSD (`scripts/generate.py` con `--model ouro-2.6b-thinking --target original`). El modelo base autoregresivo de referencia se ejecuta en vLLM. No se mencionan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 487,8 tok/s de media en H100 NVL con concurrencia 1 y decodificacion greedy; el detalle por tarea aparece en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Rol | Contexto | Rendimiento | Licencia |
|---|---|---:|---|---|---|
| 2DSD DFlash-2 drafter (este modelo) | 414,8 M | Drafter especulativo para Ouro-2.6B-Thinking | no disponible | 487,8 tok/s de media en H100 NVL (8,43x frente a autoregresivo) | Apache 2.0 |
| Ouro-2.6B-Thinking (objetivo) | 2.600 M (aproximado, por nombre) | Modelo base en bucle con modo Thinking | no disponible | 57,9 tok/s autoregresivo en H100 NVL; referencia de calidad | Apache 2.0 |
| Baseline DFlash-2 (single-loop) | no disponible | Drafter especulativo para modelos convencionales | no disponible | no disponible en la informacion proporcionada | no disponible |

No se dispone de datos en la informacion proporcionada sobre otros drafters especulativos comparables (por ejemplo, drafters EAGLE o Medusa) aplicados a modelos en bucle, ni sobre modelos Ouro de mayor tamano.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Ouro-2.6B-Thinking y el codigo de SqueezeAILab/2DSD para funcionar; no puede desplegarse como generador de texto independiente.
- Sesgos conocidos del drafter: no disponibles; hereda los sesgos del modelo objetivo, cuyo analisis no se incluye en la informacion.
- Riesgo de alucinacion: el drafter propone candidatos y el modelo objetivo los verifica en el ultimo bucle, por lo que la calidad final depende del objetivo y no del drafter; aun asi, no se publican evaluaciones de precision especificas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo incluye una copia del LM head del modelo base; conviene verificar el cumplimiento de la licencia de Ouro-2.6B-Thinking.
- En produccion: el speedup depende de la profundidad de bucle configurada (r1 = 1, r2 = 2 en los benchmarks), la concurrencia (medida solo con concurrencia 1) y la GPU (solo se reporta H100 NVL); el rendimiento en otros entornos no esta medido.
- El entrenamiento se realizo sobre 13.000 prompts, un volumen limitado; el comportamiento fuera de dominios similares a las tareas evaluadas no esta garantizado.
- El modelo tiene 94 descargas y 0 likes en el Hub, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-dflash2-drafter
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Repositorio de codigo SqueezeAILab/2DSD: https://github.com/SqueezeAILab/2DSD
- arXiv: https://arxiv.org/abs/2612.35772
- Modelo base ByteDance/Ouro-2.6B-Thinking: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
