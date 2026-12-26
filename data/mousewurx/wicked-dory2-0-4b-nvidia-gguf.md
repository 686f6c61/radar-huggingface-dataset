# MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF

## Resumen

Wicked Dory2.0 4B Nvidia GGUF es una cuantizacion en formato GGUF del modelo NVIDIA Nemotron-Labs Dory2.0 4B (BF16), realizada por MouseWurX mediante su metodo propio WickTrim con calibracion imatrix y precision mixta. El modelo base es un transformer "looped" de NVIDIA, disenado para razonar antes de responder, con aproximadamente 4.116 millones de parametros, y esta orientado a generacion de texto conversacional y razonamiento en ingles.

El interes de esta version radica en que reduce el modelo original a ficheros de entre 2,4 GB (IQ4_XS) y 3,0 GB (Q5_K_M), lo que permite ejecutarlo en GPU de consumo, manteniendo una desviacion (error) respecto al modelo BF16 original medida sobre seis dominios de texto: Wikipedia, codigo, medicina, ciencia e ingenieria, matematicas y llamadas a herramientas.

Es relevante ahora porque Dory2.0 es un modelo reciente cuya arquitectura looped aun no es compatible con llama.cpp estandar; su ejecucion requiere motores especificos (Lamplight, la bifurcacion de llama.cpp de NVIDIA o la espera a que se acepte el PR correspondiente). Ademas, la model card compara directamente la calidad de estas cuantizaciones con las de otros autores (Xylolabs, netprojects, JoaoZaokk, Me-Daniel, niruai, superbolt-labs, maternion y tenet-lab) a tamanos equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped del modelo base NVIDIA Nemotron-Labs Dory2.0 4B (capas intermedias repetidas de 1 a 4 veces por token) |
| Parametros totales | 4.116.202.816 (aprox. 4,12 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en el ejemplo de ejecucion de la model card (-c 16384); no se especifica el maximo nativo |
| Tipos de cuantizacion | GGUF con cuantizacion de precision mixta, calibracion imatrix (metodo WickTrim): IQ4_XS, Q4_K_M, Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (tamano total del repositorio: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en NVIDIA Nemotron-Labs Dory2.0 4B, un transformer de tipo looped: las capas centrales se ejecutan entre una y cuatro veces por cada token generado. El numero de repeticiones se controla mediante el parametro `dory2.num_loops` (en formato entero); NVIDIA recomienda 2, valor usado en el ejemplo de la model card. Mas iteraciones implican mayor esfuerzo de razonamiento y mayor latencia.

Esta ficha corresponde a una cuantizacion, no a un modelo entrenado desde cero. MouseWurX aplica su tecnica WickTrim, descrita como cuantizacion de precision mixta calibrada con imatrix, con el objetivo de minimizar la divergencia en logits (clasificacion del siguiente token) respecto al modelo BF16 original, medida como error medio sobre seis dominios. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline: text-generation, tipo conversational).
- Razonamiento previo a la respuesta ("thinking"): el modelo esta disenado para pensar antes de contestar; la model card menciona "reasoning" y el modelo base produce etiquetas think segun la documentacion consultada.
- Razonamiento y precision en matematicas, codigo, medicina, ciencia e ingenieria, evaluados como dominios de referencia en la medicion de error de las cuantizaciones.
- Llamadas a herramientas (tool calls): dominio incluido explicitamente en la evaluacion de error de la cuantizacion.
- Control del grado de computo por token mediante el numero de loops (`dory2.num_loops`).
- Compatibilidad con `llama-server` con `--jinja` (plantillas de chat Jinja).

## Casos de uso

- Asistente conversacional local en GPU de consumo: la cuantizacion Q4_K_M (2,7 GB) o IQ4_XS (2,4 GB) cabe en tarjetas con 4-6 GB de VRAM y soporta conversaciones multi-turno de hasta 16.384 tokens en el ejemplo oficial.
- Generacion de codigo con llamadas a herramientas: las cuantizaciones de WickTrim se desvio menos del BF16 original justamente en el dominio de codigo (error 0.0052 en Q4_K_M, frente a 0.0060 de Xylolabs al mismo tamano), lo que la hace adecuada para integrarse en flujos de asistencia de codigo con tool calling.
- Prototipado de agentes en maquinas modestas: el soporte de tool calls y razonamiento con control de loops permite ajustar el equilibrio entre profundidad de razonamiento y latencia.
- Evaluacion de precision de razonamiento en entornos offline (medicina, ciencia e ingenieria): la cuantizacion mantiene desviacion baja respecto al BF16 en estos dominios (Q5_K_M: error 0.0022 promedio sobre seis dominios).
- Inferencia en servidor con llama-server: el formato GGUF y la compatibilidad con `llama-server --jinja` permiten desplegar una API local de generacion de texto.
- Comparacion y seleccion de cuantizaciones en pipelines de investigacion: la model card publica graficas comparativas de error por dominio frente a otros cuantizadores, util para decidir que fichero usar segun el tipo de texto dominante en la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo publica metricas de fidelidad de la cuantizacion (error medio de prediccion del siguiente token frente al modelo BF16, sobre seis tipos de texto; menor es mejor):

| Fichero (tamano) | Error medio WickTrim | Error medio Xylolabs (mismo tamano) | Error Wikipedia WickTrim | Error Wikipedia Xylolabs |
|---|---|---|---|---|
| IQ4_XS (2,4 GB) | 0.0094 | 0.0119 | 0.0134 | 0.0146 |
| Q4_K_M (2,7 GB) | 0.0047 | 0.0051 | 0.0068 | 0.0058 |
| Q5_K_M (3,0 GB) | 0.0022 | 0.0022 | 0.0031 | 0.0025 |

Nota declarada por el autor: en texto de Wikipedia, las cuantizaciones de Xylolabs superan a las de WickTrim a 2,7 GB y 3,0 GB (17 % y 26 % mas de error); en codigo, medicina, ciencia, matematicas y tool calls, WickTrim se acerca mas al original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con IQ4_XS (2,4 GB de pesos), 2,8-3 GB con Q4_K_M (2,7 GB) y 3,2-3,5 GB con Q5_K_M (3,0 GB), dejando margen para contexto KV segun longitud (la ejecucion de ejemplo usa 16.384 tokens).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor afirma que los ficheros son lo bastante pequenos "para casi cualquier tarjeta grafica". Con `-ngl 99` se descargan todos los pesos a GPU.
- GPU de consumo: cabe en tarjetas de gama media con 6-8 GB (por ejemplo, RTX 3060 o superiores); el autor no nombra modelos concretos.
- Despliegue: no funciona en llama.cpp estandar (Dory2.0 aun no esta soportado). Requiere Lamplight (compilacion propia de llama.cpp de MouseWurX, desde la release 56), la bifurcacion de llama.cpp de NVIDIA (PR pendiente en ggml-org/llama.cpp #32766) o la version oficial de NVIDIA si incorpora la arquitectura.
- Comando de ejecucion de referencia: `llama-server -m Wicked-Dory2.0-4B-Nvidia-2.4GB-IQ4_XS.gguf --jinja -ngl 99 -c 16384 --override-kv dory2.num_loops=int:2`.
- Latencia y throughput: no disponibles. El numero de loops (~`num_loops`) afecta directamente a la latencia; con 2 loops (recomendado) el modelo recorre las capas intermedias dos veces por token.

## Comparativa con modelos similares

Comparativa con las cuantizaciones alternativas del mismo modelo base a tamanos equivalentes (datos de la model card):

| Cuantizacion | Tamano | Error medio (seis dominios) | Autor |
|---|---|---|---|
| Wicked Dory2.0 IQ4_XS | 2,4 GB | 0.0094 | MouseWurX (este modelo) |
| Xylolabs (4 bits) | 2,4 GB | 0.0119 | Xylolabs |
| netprojects (4 bits) | 2,4 GB | 0.0217 | netprojects |
| Wicked Dory2.0 Q4_K_M | 2,7 GB | 0.0047 | MouseWurX (este modelo) |
| Xylolabs (4 bits) | 2,7 GB | 0.0051 | Xylolabs |
| Me-Daniel (4 bits) | 2,7 GB | 0.0055 | Me-Daniel |
| JoaoZaokk (4 bits) | 2,7 GB | 0.0147 | JoaoZaokk |
| Wicked Dory2.0 Q5_K_M | 3,0 GB | 0.0022 | MouseWurX (este modelo) |
| Xylolabs (5 bits) | 3,0 GB | 0.0022 | Xylolabs |

Otros cuantizadores evaluados a 3,0-3,1 GB: Me-Daniel (0.0038), netprojects (0.0043), maternion (0.0045), JoaoZaokk (0.0058), niruai (0.0069), superbolt-labs (0.0091). La model card indica que ISTA DASLab y Unsloth no tienen ficheros para este modelo. Alternativas de cuantizacion de otros modelos de ~4 B no se comparan en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles: el campo de idioma es unicamente "en".
- No es una version oficial de NVIDIA: es una cuantizacion independiente de terceros y NVIDIA no la respalda.
- Dory2.0 es reciente y llama.cpp estandar no puede abrirlo todavia; hay que usar Lamplight o la bifurcacion de NVIDIA. El funcionamiento en la bifurcacion de NVIDIA "no esta probado" en el laboratorio del autor (sic: "unproven in our lab").
- En texto de tipo Wikipedia es peor que Xylolabs a 2,7 GB y 3,0 GB (mas error por token); si el caso de uso es ese, el autor recomienda la cuantizacion alternativa.
- Riesgo de alucinacion: no evaluado en la informacion; al ser un modelo de razonamiento de 4 B, la fidelidad depende del numero de loops elegido.
- La licencia OpenMDW-1.1 (etiquetada como "other" en el Hub) condiciona el uso comercial; conviene revisar el texto de la licencia del modelo base NVIDIA antes de produccion.
- El control de loops cambia el comportamiento y la latencia: valores distintos de 2 (recomendado por NVIDIA) pueden alterar la calidad y el tiempo de respuesta.
- La medicion de calidad de la cuantizacion es sobre desviacion de logits frente al BF16 original, no sobre tareas evaluadas; no sustituye benchmarks de MMLU, HumanEval o GSM8K, que no se han publicado.
- Sin datos de latencia ni throughput medidos, el dimensionamiento en produccion requiere pruebas propias.

## Enlaces

- Ficha Hugging Face: https://huggingface.co/MouseWurX/Wicked-Dory2.0-4B-Nvidia-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Alternativa Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Codigo WickTrim (GitHub): https://github.com/MouseWurX/WickTrim
- Lamplight (compilacion de llama.cpp de MouseWurX): https://github.com/MouseWurX/lamplight/releases
- Articulo tecnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Perfil del autor: https://huggingface.co/MouseWurX
- PR de soporte Dory2.0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Papers referenciados en los tags del Hub: https://arxiv.org/abs/2505.22988 y https://arxiv.org/abs/2611.26157
