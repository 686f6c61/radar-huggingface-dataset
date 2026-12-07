# midorin-Linux/KototokLM-300M-Base

## Resumen

KototokLM-300M-Base es un modelo de lenguaje base en japones desarrollado por midorin-Linux, publicado bajo licencia Apache 2.0. Se trata de un transformer con arquitectura GPT-2 (`GPT2LMHeadModel`) de 12 capas, 12 cabezas de atencion y 768 dimensiones de embedding, con un total de 291,6 millones de parametros (de los cuales solo 85 millones no corresponden a la matriz de embeddings). El modelo ha sido preentrenado desde cero sobre 2.000 millones de tokens del dataset `hotchpotch/fineweb-2-edu-japanese`, un corpus de documentos web japoneses de caracter educativo.

La particularidad tecnica mas destacable es el uso del tokenizador `kototok_global_264k` del proyecto kototok, con un vocabulario de 267.818 tokens (267.817 del tokenizador original mas el token `<|endoftext|>` con ID 267817). Este vocabulario tan amplio explica que 205,8 millones de parametros (el 70,6% del total) correspondan a la capa de embeddings, compartida con la capa de salida. El modelo no ha recibido ajuste por instrucciones ni alineamiento de seguridad.

El modelo es relevante como ejemplo de entrenamiento reproducible de un modelo japones de bajo coste: el codigo de entrenamiento esta publicado en GitHub, derivado de `karpathy/build-nanogpt`, y el entrenamiento se realizo en una unica GPU A100 de 40 GB en Google Colab (con los ultimos 65 pasos en una RTX 5060 Ti). Su tamano reducido y su licencia permisiva lo hacen adecuado como base para experimentacion e investigacion en procesamiento del japones, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (`GPT2LMHeadModel`): 12 capas, 12 cabezas, 768 dimensiones |
| Parametros totales | 291.592.704 (291,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estilo GPT-2 clasico, con la misma configuracion del modelo de 124M en cuanto a cuerpo (12 capas, 12 cabezas, 768 dimensiones), ampliado mediante un vocabulario de 267.818 tokens. La matriz de embeddings, compartida con la capa de salida, ocupa 205,8M parametros; el resto del cuerpo suma 85M. La longitud maxima de contexto es de 1024 tokens, coherente con GPT-2. Los pesos se publican en FP32.

El entrenamiento cubre 2.000 millones de tokens del split `sample_10BT` de `hotchpotch/fineweb-2-edu-japanese` (menos de una epoch). Se realizo en 3.815 pasos con un batch efectivo de 524.288 tokens por paso, optimizador AdamW (beta1=0,9, beta2=0,95, weight decay=0,1), learning rate maximo de 6e-4 con warmup de 300 pasos y decaimiento coseno hasta 6e-5, y precision mixta BF16 (pesos, gradientes y estado del optimizador en FP32). No hubo RLHF, DPO ni ajuste por instrucciones. El tokenizador antepone automaticamente `<|endoftext|>` al inicio de cada documento durante el entrenamiento y en la tokenizacion por defecto.

## Capacidades

- Generacion de texto en japones: continuacion de texto libre y completado de frases con sintaxis natural.
- Modelado de lenguaje base: calculo de verosimilitud y perplexidad sobre texto japones.
- Razonamiento de sentido comun basico a traves de evaluacion por completado (JCommonsenseQA en formato 0-shot).
- Capacidad de completado de preguntas de opcion multiple mediante comparacion de perdidas por candidato.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision ni audio.
- No dispone de modo de razonamiento explicito (thinking mode).
- Multilingue: no; unicamente japones segun la model card.

## Casos de uso

- Investigacion sobre tokenizadores japoneses: permite estudiar el efecto de un vocabulario de 267.818 tokens en la eficiencia de representacion y en el reparto de parametros entre embeddings y cuerpo del modelo, comparandolo con tokenizadores SentencePiece de menor tamano.
- Punto de partida para ajuste fino supervisado: al ser un modelo base con licencia Apache 2.0 y solo 85M parametros no-embedding, es viable afinarlo en una unica GPU consumer para tareas japonesas concretas (clasificacion, extraccion, resumen corto) antes de pasar a modelos mayores.
- Generacion de texto japones de bajo coste en entornos con recursos limitados: su tamano permite inferencia en CPU o en GPU de gama baja para prototipos de autocompletado o generacion de parrafos cortos.
- Evaluacion comparativa de modelos japoneses pequenos: sirve como referencia en pipelines de evaluacion propios con JCommonsenseQA en formato de completado, replicando la metodologia documentada por el autor.
- Docencia y reproduccion de entrenamientos: el codigo basado en `build-nanogpt` y las especificaciones completas de hiperparametros permiten reproducir el entrenamiento en una A100 de 40 GB y estudiar el efecto de la escala de datos.
- Generacion de datos sinteticos de texto japones para aumento de corpus: util para producir texto gramaticalmente plausible en tareas de data augmentation, con revision humana obligatoria por el riesgo de errores facticos.
- Analisis de sesgos en corpus web japoneses: al no tener alineamiento, permite estudiar que sesgos emergen de `fineweb-2-edu-japanese` en un modelo pequeno y controlado.

## Benchmarks y rendimiento

Los resultados publicados por el autor son los siguientes. La evaluacion de JCommonsenseQA se realizo en formato de completado 0-shot (se elige la opcion con menor perdida), por lo que no es directamente comparable con resultados de `llm-jp-eval` u otras herramientas que solicitan el numero de la opcion.

| Modelo | Parametros | JCommonsenseQA acc_norm | JCommonsenseQA acc_sum |
|---|---|---|---|
| sarashina2.2-0.5b | 793M | 0,735 | 0,721 |
| japanese-gpt2-medium | 336M | 0,594 | 0,610 |
| japanese-gpt2-small | 110M | 0,535 | 0,561 |
| llm-jp-3-980m | 990M | 0,515 | 0,677 |
| **KototokLM-300M-Base** | **292M** | **0,464** | **0,506** |
| llm-jp-3-440m | 447M | 0,446 | 0,614 |
| japanese-gpt2-xsmall | 37M | 0,437 | 0,453 |
| Qwen2.5-0.5B | 494M | 0,430 | 0,469 |

Perdida de validacion sobre el split de test completo de `fineweb-2-edu-japanese` (6,17M tokens): 3,606 nats/token, equivalente a 2,42 bits por caracter y 2,15 caracteres por token. La referencia aleatoria en JCommonsenseQA es 0,20. Cargando el modelo en BF16 los valores varian ligeramente (acc_norm 0,463; acc_sum 0,509).

## Requisitos de hardware

- VRAM para inferencia en FP32: aproximadamente 1,2 GB para los pesos (el repositorio ocupa 1,2 GB), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM en BF16: aproximadamente 0,6 GB para pesos; viable en GPU integradas y en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para inferencia; el cuello de botella real es el vocabulario de 267.818 tokens en la capa de salida, que domina el coste de computo por token generado.
- Cabe en GPU consumer: si, en todas las GPU con 2 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama, aunque la conversion seria directa dado el formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion sera lenta en terminos relativos por el coste de la proyeccion sobre el vocabulario de 267.818 tokens en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | JCommonsenseQA acc_norm | Disponibilidad |
|---|---|---|---|---|---|
| KototokLM-300M-Base | 292M (85M no-embedding) | 1024 | Apache 2.0 | 0,464 | Hugging Face |
| rinna/japanese-gpt2-medium | 336M | 1024 (GPT-2) | No disponible en la informacion | 0,594 | Hugging Face |
| llm-jp/llm-jp-3-440m | 447M | No disponible en la informacion | No disponible en la informacion | 0,446 | Hugging Face |
| sbintuitions/sarashina2.2-0.5b | 793M | No disponible en la informacion | No disponible en la informacion | 0,735 | Hugging Face |

KototokLM-300M-Base compite en la franja de modelos japoneses pequenos. Frente a `llm-jp-3-440m` obtiene mejor acc_norm (0,464 frente a 0,446) con menos parametros, pero peor acc_sum (0,506 frente a 0,614). Frente a `japanese-gpt2-medium` y `sarashina2.2-0.5b` queda por debajo en ambas metricas, con la salvedad de que estos ultimos tienen mas parametros y, en el caso de sarashina, probablemente mas datos de entrenamiento. La ventaja principal del modelo es su licencia Apache 2.0 explicita y su caracter reproducible.

## Limitaciones y advertencias

- Entrenamiento con solo 2.000 millones de tokens (menos de una epoch): el modelo genera japones gramaticalmente natural pero con frecuencia produce afirmaciones facticamente incorrectas y tiende a repetir expresiones.
- Sin ajuste por instrucciones ni alineamiento de seguridad: no es adecuado para uso conversacional directo ni para produccion sin una capa de ajuste fino y filtrado.
- Sesgos heredados del corpus web `fineweb-2-edu-japanese`: pueden aparecer sesgos sociales, estereotipos y contenido inapropiado en las salidas.
- Riesgo elevado de alucinacion factica por la escasez de datos y la ausencia de RLHF.
- Contexto limitado a 1024 tokens, insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Solo japones: no hay soporte verificado de otros idiomas.
- La evaluacion publicada usa un formato de completado propio, no comparable con `llm-jp-eval` ni con otras herramientas estandar; los numeros no deben cruzarse con los de otras fichas sin recalibrar.
- Licencia Apache 2.0 permisiva para uso comercial del modelo, pero el dataset de entrenamiento (`hotchpotch/fineweb-2-edu-japanese`) es ODC-By y el tokenizador kototok es MIT/Apache-2.0; conviene revisar las condiciones de atribucion de cada componente antes de un despliegue comercial.
- El modelo es de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/midorin-Linux/KototokLM-300M-Base
- Codigo de entrenamiento: https://github.com/midorin-Linux/KototokLM-300M
- Repositorio base del entrenamiento: https://github.com/karpathy/build-nanogpt
- Tokenizador kototok: https://github.com/sahenjp/kototok
- Dataset de entrenamiento: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset de evaluacion: https://huggingface.co/datasets/sbintuitions/JCommonsenseQA
