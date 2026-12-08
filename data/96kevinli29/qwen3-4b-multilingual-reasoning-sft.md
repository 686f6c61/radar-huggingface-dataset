# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT

## Resumen

Qwen3-4B-Multilingual-Reasoning-SFT es un ajuste fino supervisado (SFT) de Qwen3-4B, desarrollado por 96kevinli29, que aborda un problema concreto de los modelos de razonamiento abiertos: resolver problemas planteados en frances, espanol o arabe pero razonar internamente en ingles. El autor parte del checkpoint Qwen3-4B y aplica un ajuste de parametros completos sobre un corpus de 43.218 soluciones matematicas con cadena de pensamiento larga en seis idiomas. El resultado es un modelo que escribe su razonamiento visible en el idioma de la consulta en el 99,4% de las respuestas no inglesas, frente al 39,8% del modelo base.

La relevancia practica es doble. Por un lado, mejora la auditabilidad: si el razonamiento se emite en el idioma del usuario, este puede verificarlo, aprender de el y detectar pasos erroneos o inseguros. Por otro, sirve como punto de partida para entrenamiento con refuerzo: el propio autor publica dos variantes RL (RL-Mul y RL-Sum) que corrigen la principal deficiencia de este checkpoint, los bucles de repeticion que dejan sin terminar el 21,1% de las respuestas no inglesas.

El modelo mantiene la arquitectura y el tamano del Qwen3-4B original (4.411 millones de parametros, transformer causal denso) y la licencia Apache 2.0. Es un checkpoint de la epoca 2 del entrenamiento SFT, pensado mas como base para post-entrenamiento que como modelo de produccion autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), heredada de Qwen3-4B |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el presupuesto de evaluacion usado es de 24.576 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso de aproximadamente 4.400 millones de parametros. Sobre ese checkpoint se aplica un ajuste fino supervisado de parametros completos (full-parameter fine-tuning) durante dos epocas, tomando como resultado el checkpoint de la epoca 2. El dataset de entrenamiento es OpenR1-Math-Multilingual-43k, derivado de open-r1/OpenR1-Math-220k, con 43.218 soluciones matematicas de cadena de pensamiento larga distribuidas en seis idiomas. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada por idioma del corpus.

La innovacion tecnica no esta en la arquitectura sino en el objetivo del ajuste: alinear el idioma del razonamiento visible con el idioma de la pregunta. La evaluacion introduce una metrica compuesta, J = C y L y T (respuesta correcta, razonamiento en el idioma solicitado y terminacion correcta), que penaliza explicitamente los casos en que el modelo acierta pero razona en otro idioma o no termina. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa en este checkpoint.

## Capacidades

- Generacion de texto y razonamiento matematico con cadena de pensamiento larga (medias de 5.000 a 9.000 tokens por respuesta segun idioma).
- Razonamiento en el idioma de la consulta: 99,4% de media en las cinco lenguas no inglesas evaluadas.
- Capacidades multilingues en ingles, chino, espanol, frances, arabe y ruso.
- Resolucion de problemas de competicion (AIME, AMC) y de conjuntos de evaluacion multilingues (PolyMath, MMLU-ProX-Lite).
- Soporte de generacion conversacional (tag conversational en la model card).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma especifica.
- Modo thinking: el modelo produce razonamiento visible con etiquetas think, aunque la model card no detalla un control explicito de activacion/desactivacion.
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria matematica multilingue: el modelo resuelve un problema planteado en espanol, frances o arabe y muestra el desarrollo en ese mismo idioma, de modo que el estudiante puede seguir y verificar cada paso sin traduccion intermedia.
- Generacion de material didactico en lenguas no inglesas: producir soluciones paso a paso en el idioma del curriculo, aprovechando que el 99,4% de las respuestas no inglesas razonan en la lengua solicitada.
- Investigacion en post-entrenamiento multilingue: usar el checkpoint como inicializacion para RL, tal como hace el autor con las variantes RL-Mul y RL-Sum, que reducen los fallos de terminacion del 21,1% al 1,2-1,8%.
- Evaluacion de sesgos linguisticos: medir con la metrica J (correcto, en idioma, terminado) cuanto se pierde por razonar en ingles, comparando este SFT con el Qwen3-4B original.
- Asistencia a usuarios que no leen ingles: escenarios de soporte tecnico o educativo donde el usuario necesita inspeccionar el razonamiento para confiar en la respuesta.
- Prototipado de bajo coste: al ser un modelo de 4.400 millones de parametros con licencia Apache 2.0, permite desplegar razonamiento multilingue en hardware modesto antes de escalar a modelos mayores.
- Baseline para ablaciones: comparar estrategias de SFT frente a RL sobre el mismo corpus y la misma metrica compuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, espanol, frances, arabe y ruso:

| Metrica | Qwen3-4B released | SFT (este modelo) | RL additive | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2% | 61,4% | 60,1% | 61,7% |
| Razonamiento en el idioma solicitado | 39,8% | 99,4% | 99,6% | 99,7% |
| Sin terminar | 4,7% | 21,1% | 1,2% | 1,8% |
| Entregado (J@1) | 28,6% | 60,2% | 59,8% | 61,4% |
| Entregado, best of 16 (J@16) | 35,7% | 84,6% | 83,1% | 83,7% |
| Entregado en menos de 8K tokens | 22,0% | 47,0% | 55,9% | 56,7% |
| Respuesta mediana (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma para el checkpoint SFT:

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | Tokens medianos |
|---|---|---|---|---|---|---|
| Ingles | 71,8% | 100,0% | 3,2% | 71,7% | 94,3% | 5.369 |
| Chino | 57,5% | 99,9% | 20,8% | 57,3% | 85,7% | 5.946 |
| Espanol | 64,8% | 99,6% | 12,3% | 64,6% | 87,1% | 7.044 |
| Frances | 64,9% | 99,0% | 12,9% | 64,6% | 87,1% | 7.512 |
| Arabe | 56,1% | 98,4% | 31,7% | 53,6% | 80,0% | 9.103 |
| Ruso | 63,9% | 99,9% | 27,5% | 61,2% | 82,9% | 8.760 |

Otros conjuntos (media no inglesa, metrica J):

| Conjunto | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8% | 34,1% | 35,4% | 36,8% |
| MMLU-ProX-Lite (588 preguntas) | 24,0% | 49,0% | 56,2% | 55,5% |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): en torno a 9 GB solo para pesos (4.411 millones de parametros), mas overhead de activaciones y cache KV; el repositorio ocupa 8,8 GB.
- Cuantizacion en 8 bits: aproximadamente 4,5-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para mayor throughput y contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en tarjetas de 16 GB o mas en bf16, y en 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), y previsiblemente vLLM y llama.cpp si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia de coste, la respuesta mediana del checkpoint SFT es de 7.673 tokens, superior a los 5.824 del modelo base, lo que implica mayor tiempo de generacion por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma (no ingles) | J@1 | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B (released) | 4.411 M | no disponible | 39,8% | 28,6% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT (este) | 4.411 M | no disponible | 99,4% | 60,2% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4.411 M | no disponible | 99,6% | 59,8% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4.411 M | no disponible | 99,7% | 61,4% | Apache 2.0 |

Las dos variantes RL del mismo autor son las alternativas mas directas: mantienen el rendimiento en J@1 y reducen drasticamente los fallos de terminacion (del 21,1% al 1,2-1,8%), a costa de respuestas mas cortas (4.072-4.463 tokens medianos frente a 7.673). No se dispone de datos de benchmarks frente a otros modelos multilingues de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Bucles de repeticion: el 21,1% de las respuestas no inglesas no termina, con especial incidencia en arabe (31,7%) y ruso (27,5%). Es la limitacion principal y el propio autor recomienda usar las variantes RL para produccion.
- Caida de precision respecto al base: la exactitud en la evaluacion multilingue baja del 76,2% al 61,4%, un intercambio deliberado por razonar en el idioma solicitado.
- Mayor verbosidad: la respuesta mediana crece de 5.824 a 7.673 tokens, lo que encarece la inferencia y aumenta la latencia.
- Solo matemáticas: el entrenamiento se centra en soluciones matematicas con cadena de pensamiento; no hay evidencia de transferencia a otras tareas de razonamiento.
- Cobertura linguistica limitada a seis idiomas; no se documenta comportamiento en otras lenguas.
- Riesgo de alucinacion: no evaluado de forma especifica en la model card; al ser un modelo de 4.400 millones de parametros, la fiabilidad en problemas fuera de distribucion es incierta.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Benchmarks no verificados: los resultados del model-index figuran como no verificados y proceden del propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se presenta como punto de partida para RL, no como producto final; conviene validar el comportamiento en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset original OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Variante RL-Mul: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Variante RL-Sum: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo: https://github.com/96kevinli29/multilingual-reasoning-post-training
