# 7ucina/yaruo-aa-lm

## Resumen

yaruo-aa-lm (publicado en el repositorio de Hugging Face 7ucina/yaruo-aa-lm y tambien conocido en la model card como yaruo-aa-base) es un modelo de lenguaje a nivel de caracter entrenado desde cero para generar arte ASCII japones en codificacion Shift_JIS, el estilo habitual de los hilos de 2channel, 5channel y las comunidades de "yaruO". Lo desarrolla el usuario 7ucina y se distribuye con licencia Apache 2.0 bajo un unico checkpoint publicado en este repositorio, del que la model card describe dos variantes (195M y 63M parametros) con vocabulario de caracteres compartido y 2.048 tokens de contexto.

El problema que resuelve es especifico: los modelos genericos de texto no alinean correctamente los glifos de ancho variable en arte ASCII. Para ello incorpora un esquema de 2D RoPE que codifica por separado fila y columna, y la variante de 195M calcula el ancho de cada glifo con las metricas de la fuente Saitamaar.

Es relevante ahora como ejemplo de modelo pequeno de dominio (character-level, con cuantificacion no documentada) entrenado sobre un corpus propio de 1,66 mil millones de caracteres y 1,38 millones de piezas, con evaluaciones publicadas en bits por caracter (BPC) y perplexity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de caracter con 2D RoPE (posicion fila/columna) |
| Parametros totales | 195M (checkpoint principal) y 63M (checkpoint alternativo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,5 GB; el checkpoint de 195M ocupa 390 MB, el de 63M 126 MB) |

## Arquitectura y entrenamiento

Se trata de un modelo autoregresivo a nivel de caracter (vocabulario de caracteres Shift_JIS, compartido entre los dos checkpoints, disponible en GitHub como vocab.json). La innovacion principal es el uso de embeddings rotacionales 2D (2D RoPE) que representan de forma independiente la fila y la columna, de modo que el modelo pueda predecir la siguiente posicion de trazo en una cuadricula. La variante de 195M utiliza los anchos de glifo de Saitamaar (por ejemplo, en la fuente incluida a 16 px, `...` ocupa 9 pixeles y `///` ocupa 24); la de 63M asigna uno o dos unidades por caracter segun East Asian Width.

El entrenamiento se realizo desde cero sobre el dataset 1anon8anon1/yaruo-mlt-aa, que contiene 1.381.069 piezas y 1,66 mil millones de caracteres. El script de preprocesado (src/data.py en GitHub) conserva 1.223.470 piezas con entre dos lineas y 16.384 caracteres, y reserva aproximadamente un 2 % de los archivos de origen para validacion. En la informacion disponible no se detalla el numero exacto de tokens de entrenamiento de los modelos liberados ni si hubo fases de RLHF o DPO. Si se documenta una ablacion separada de 20,9M parametros (semilla 42, 16.384.000 tokens de entrenamiento por ejecucion, 96 ventanas de validacion) en la que sustituir East Asian Width por los anchos de pixel de Saitamaar divididos por 5,5 bajo el BPC de validacion de 1,8720 a 1,8407.

## Capacidades

- Generacion de arte ASCII japones en Shift_JIS a nivel de caracter, con prompts en formato `categoria | mlt_name` propios del dataset.
- Control de alineacion de glifos mediante 2D RoPE y metricas de ancho (Saitamaar en 195M, East Asian Width en 63M).
- Generacion de sujetos sin prompt explicito (el muestreador puede elegir el sujeto por si mismo).
- Renderizado de la salida a PNG mediante el renderer incluido en el repositorio de GitHub, basado en la fuente Saitamaar de keage.
- No disponible: tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio o capacidades multilingues distintas del japones.

## Casos de uso

- Recreacion de personajes de los hilos de yaruo: el modelo genera, a partir de una cabecera `categoria | mlt_name`, arte ASCII de personajes como Reimu o Marisa; el renderer a PNG del repositorio permite obtener la imagen con el espaciado correcto.
- Generacion de cabeceras para hilos de foros japoneses en estilo 2channel: con 2.048 tokens de contexto y entrenamiento sobre 1,22 millones de piezas del dominio, el modelo produce cabeceras y arte de forma coherente con el formato del dataset.
- Pruebas de investigacion sobre modelado character-level con position embeddings 2D: la ablacion publicada (20,9M parametros, 16,38M tokens) ofrece un punto de partida reproducible para comparar esquemas de ancho de glifo.
- Generacion de arte ASCII para terminales o documentacion tecnica con fuente monoespaciada: basta con renderizar la salida con Saitamaar para evitar el desalineado que produce un terminal generico.
- Integracion en herramientas de dibujo asistido por prompt: el repositorio de GitHub incluye sampler y renderer en Python (sample.py, --seed, --prompt, --render), con soporte de CUDA y caida a CPU, lo que permite incorporarlo a scripts de generacion por lotes.
- Demostraciones y galerias de modelos pequenos de dominio: los checkpoints de 63M (126 MB) y 195M (390 MB) permiten ejecutar la generacion en equipos modestos para ejemplos de arte ASCII.

## Benchmarks y rendimiento

Evaluacion en BPC (menor es mejor) y perplexity por caracter sobre ventanas retenidas de 2.048 tokens (512 ventanas para la evaluacion general; la puntuacion "art-only" excluye cabeceras):

| Evaluacion | BPC solo arte | Perplexity por caracter |
|---|---:|---:|
| 195M | 1,3526 | 2,494 |
| 63M | 1,4320 | 2,629 |

| Checkpoint | BPC de validacion | Posicion horizontal |
|---|---:|---|
| 195M | 1,3187 | Anchos de glifo de Saitamaar |
| 63M | 1,3946 | East Asian Width |

Ablacion de 20,9M parametros (semilla 42, 16.384.000 tokens de entrenamiento por ejecucion, 96 ventanas de validacion): East Asian Width 1,8720 BPC frente a anchos de pixel de Saitamaar divididos por 5,5 1,8407 BPC. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; por tamano de checkpoint, el 63M ocupa 126 MB en pesos y el 195M 390 MB, por lo que la inferencia en precision completa cabe en GPU consumer de gama media y tambien en CPU.
- GPU recomendadas: no se indican modelos concretos; el muestreador usa CUDA cuando esta disponible y cae a CPU en caso contrario.
- Cabe en GPU consumer: si, para ambos checkpoints (126 MB y 390 MB de pesos); la limitacion principal es el contexto de 2.048 tokens y el coste de generar caracter a caracter.
- Opciones de despliegue: el repositorio no incluye servidores como vLLM, TGI, llama.cpp u Ollama; el flujo documentado es el sampler de Python del repositorio de GitHub (sample.py) con el checkpoint descargado automaticamente.
- Latencia y throughput: no disponibles.
- Nota: las muestras pueden variar entre dispositivos incluso con la misma semilla, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| yaruo-aa-lm 195M | 195M | 2.048 tokens | Character-level, 2D RoPE | Apache 2.0 | BPC 1,3526 (solo arte) |
| yaruo-aa-lm 63M | 63M | 2.048 tokens | Character-level, 2D RoPE | Apache 2.0 | BPC 1,4320 (solo arte) |
| Otros modelos de arte ASCII japones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de arte ASCII a nivel de caracter en la informacion proporcionada; la unica comparacion documentada es interna (checkpoint 195M frente a 63M y la ablacion de 20,9M).

## Limitaciones y advertencias

- Alucinacion y defectos de dibujo: la model card indica que las muestras pueden repetir filas, terminar antes de tiempo o variar entre dispositivos con la misma semilla.
- Sesgos y contenido: el dataset 1anon8anon1/yaruo-mlt-aa no tiene licencia explicita del arte, muchas piezas representan personajes con derechos de autor y la coleccion incluye una categoria para adultos.
- Licencia: el codigo y los pesos son Apache 2.0, pero el dato de entrenamiento no lleva licencia explicita propia; la responsabilidad sobre el uso del arte generado recae en el usuario.
- Idioma y contexto: solo japones, contexto maximo de 2.048 tokens, sin soporte de tool calling ni de conversaciones largas.
- Renderizado: en un terminal monoespaciado las columnas pueden desalinearse; conviene usar el renderer PNG con la fuente Saitamaar.
- Cuantizacion: no hay informacion publicada sobre archivos GGUF ni cuantizaciones disponibles.
- Repositorio con 0 descargas y 3 likes en el momento de la consulta; proyecto muy reciente (creado el 29 de diciembre de 2026).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/7ucina/yaruo-aa-lm
- Modelo base en Hugging Face: https://huggingface.co/7ucina/yaruo-aa-base
- Codigo en GitHub: https://github.com/7ucina/yaruo-aa-base
- Galeria: https://github.com/7ucina/yaruo-aa-base#gallery
- Entrenamiento: https://github.com/7ucina/yaruo-aa-base#training
- Dataset: https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa
- Dataset (caveats): https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa#caveats
- Vocabulario: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/vocab.json
- Checkpoint 195M: https://huggingface.co/7ucina/yaruo-aa-base/tree/main/yaruo-aa-195m
- Checkpoint 63M: https://huggingface.co/7ucina/yaruo-aa-base/tree/main/yaruo-aa-63m
- Evaluacion 195M: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/yaruo-aa-195m/eval_summary.json
- Evaluacion 63M: https://huggingface.co/7ucina/yaruo-aa-base/blob/main/yaruo-aa-63m/eval_summary.json
- Script de preprocesado: https://github.com/7ucina/yaruo-aa-base/blob/main/src/data.py
- Tips de muestreo: https://github.com/7ucina/yaruo-aa-base#quickstart
- Licencia: https://github.com/7ucina/yaruo-aa-base/blob/main/LICENSE
- Fuente Saitamaar: https://github.com/asciiart-development/SaitamaarFont
- Imagen de muestra: https://raw.githubusercontent.com/7ucina/yaruo-aa-base/main/assets/showcase/01_195m_yukkuri_duo.png
