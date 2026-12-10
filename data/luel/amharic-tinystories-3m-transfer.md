# luel/amharic-tinystories-3M-transfer

## Resumen

Amharic TinyStories 3M (transfer) es un modelo de lenguaje de tipo GPT-Neo de tamano muy reducido (2.357.504 parametros) desarrollado por Luel Hagos (usuario `luel` en Hugging Face) para generar cuentos infantiles cortos en amharico. Se inicializa a partir del checkpoint en ingles `roneneldan/TinyStories-3M` copiando todos los bloques y las embeddings de posicion, y sustituye las embeddings de tokens por unas nuevas inicializadas aleatoriamente y entrenadas sobre un vocabulario amharico de 4.000 piezas SentencePiece.

El modelo se entrena sobre `luel/amharic-tinystories`, un corpus de 48.452 cuentos sinteticos (7.788.069 tokens) que sigue la receta TinyStories descrita en el paper de Eldan y Li (arXiv:2305.07759). Su proposito es de investigacion: estudiar que aprenden modelos extremadamente pequenos al transferir desde un idioma de altos recursos a uno de bajos recursos, en este caso el amharico.

Es relevante ahora porque cuantifica con medidas concretas (perplejidad, deriva de nombres, proporcion de palabras reales y puntuaciones de un juez LLM) el efecto de la transferencia entre idiomas a escalas de 1M, 3M y 8M de parametros. En esta escala de 3M, la transferencia reduce la deriva de nombres del 74,2 % al 46,6 % respecto al entrenamiento desde cero, sin mejorar la gramatica ni las formas de las palabras. No es un modelo apto para produccion ni para generar cuentos para ninos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo, 8 capas, 16 cabezas de atencion, atencion global y local alternada (ventana 256) |
| Parametros totales | 2.357.504 (1.583.360 fuera de las embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explicitamente; el entrenamiento usa secuencias de 512 tokens y la ventana de atencion local es de 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | amharico (am) |
| Licencia | unknown (el checkpoint base en ingles `roneneldan/TinyStories-3M` tampoco declara licencia) |
| Formato de pesos | safetensors |
| Ancho del modelo (d_model) | 128 |
| Vocabulario | 4.000 piezas SentencePiece entrenadas sobre el corpus |
| Modelo base | roneneldan/TinyStories-3M (inicializacion por transferencia) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-Neo con 8 capas, 16 cabezas de atencion y ancho 128. Combina atencion global con atencion local de ventana 256 de forma alternada. La inicializacion parte del checkpoint `roneneldan/TinyStories-3M`: se copian todos los bloques y las embeddings de posicion, mientras que las embeddings de tokens se reinicializan de forma aleatoria para adaptarse al vocabulario amharico de 4.000 piezas.

El entrenamiento usa AdamW (betas 0,9 y 0,95), tasa de aprendizaje maxima de 5e-4 con un 2 % de warm-up y decaimiento coseno hasta el 10 %, weight decay de 0,1, dropout de 0,1, recorte de gradiente de 1,0, lotes de 64 secuencias de 512 tokens, 7.110 pasos (30 epocas) en bfloat16 sobre una sola GPU, con semilla 0. Se conserva el checkpoint con menor perdida de validacion. Los datos son 48.452 cuentos sinteticos (7.788.069 tokens) generados por Gemini 3.8 Flash siguiendo la receta TinyStories. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto: produce continuaciones de cuentos infantiles cortos en amharico a partir de un inicio dado.
- Vocabulario restringido: maneja palabras simples y cotidianas dentro de las 4.000 piezas del tokenizer; fuera de ese lexico su rendimiento cae.
- Coherencia local: las continuaciones suelen ser gramaticales, aunque con frecuencia pierden el hilo de personajes y eventos.
- Sin tool calling ni function calling: no se documenta soporte.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin vision ni audio.
- Sin modo de razonamiento explicito ni etiquetas think.
- Multilingue: no; solo amharico.
- Tokenizer propio: requiere el fichero `amharic_tokenizer.py` del repositorio para cargar el modelo.

## Casos de uso

- Investigacion sobre transferencia entre idiomas: comparar el modelo con `amharic-tinystories-3M-scratch` para medir el efecto de inicializar desde el checkpoint ingles en perplejidad y deriva de nombres a escala de 3M de parametros.
- Estudio de escalado en modelos minimos: usar la serie de 1M, 3M y 8M para analizar como cambia la calidad gramatical y la coherencia con el tamano y con la transferencia.
- Generacion de datos sinteticos de bajo coste: producir borradores de cuentos en amharico como material de partida para filtrado o anotacion posterior, dado que el modelo es muy ligero.
- Evaluacion de tokenizers de bajos recursos: probar el vocabulario de 4.000 piezas SentencePiece entrenado sobre el corpus y medir su cobertura sobre texto amharico real.
- Docencia y demostraciones: ilustrar en un aula o tutorial como funciona un GPT-Neo pequeno y como se hace fine-tuning por transferencia con un unico GPU.
- Pruebas de infraestructura de inferencia: validar pipelines de `transformers`, carga desde Hugging Face Hub y generacion con semilla fija en entornos con recursos minimos.
- Baseline para experimentos de coherencia narrativa: usar la metrica de deriva de nombres (46,6 % en este modelo) como referencia al evaluar modelos mayores o metodos de control de personajes.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre datos de validacion reservados. La deriva de nombres es la proporcion de continuaciones que introducen un nombre de personaje ausente en el inicio del cuento (50 inicios, 10 continuaciones cada uno). Las palabras reales es la proporcion de palabras generadas que aparecen en el corpus de entrenamiento. Las puntuaciones del juez provienen de Gemini 3.1 Pro, en escala de 1 a 10.

| Medida | Este modelo |
|---|---|
| Perplejidad, cuentos sinteticos reservados | 13,82 |
| Perplejidad, 66 cuentos infantiles traducidos por humanos | 625 |
| Deriva de nombres | 46,6 % |
| Deriva de nombres, media de 3 semillas | 49,7 % |
| Palabras reales | 97,0 % |
| Juez: gramatica | 3,68 |
| Juez: consistencia | 2,06 |
| Juez: naturalidad | 2,60 |
| Juez: creatividad | 4,19 |

Referencia: las continuaciones reservadas escritas por Gemini tienen 0,0 % de deriva de nombres y 98,9 % de palabras reales.

Comparativa dentro de la misma release del autor:

| Modelo | Parametros | Perplejidad | Deriva de nombres |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el modelo tiene 2,36M de parametros y el repositorio ocupa 0,0 GB, por lo que cabe en cualquier GPU consumer, en CPU e incluso en entornos embebidos.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada son igualmente validas.
- Cabe en GPU consumer: si, en todas las gamas actuales y en la mayoria de generaciones anteriores.
- Opciones de despliegue: `transformers` con el tokenizer propio del repositorio (`amharic_tokenizer.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no es desplegable directamente en llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la generacion es practicamente instantanea en GPU y muy rapida en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (sintetico) | Deriva de nombres | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| amharic-tinystories-3M-transfer | 2,36M | no disponible (entrenado a 512) | 13,82 | 46,6 % | unknown | Hugging Face |
| amharic-tinystories-3M-scratch | 2,36M | no disponible (entrenado a 512) | 15,36 | 74,2 % | unknown | Hugging Face |
| amharic-tinystories-8M-transfer | 7,86M | no disponible (entrenado a 512) | 9,31 | 15,0 % | unknown | Hugging Face |
| roneneldan/TinyStories-3M (base en ingles) | 2,36M aprox. | no disponible | no disponible | no disponible | no declarada | Hugging Face |

Frente a los modelos de la misma release, la version transfer de 3M mejora la perplejidad y reduce a la mitad la deriva de nombres respecto a la version desde cero. El modelo de 8M con transferencia obtiene mejores resultados en ambas metricas y seria la alternativa natural si el objetivo es la calidad del texto. El checkpoint base en ingles no esta evaluado en amharico en la informacion disponible.

## Limitaciones y advertencias

- Calidad narrativa baja: las historias son gramaticales mas a menudo de lo que son coherentes; el modelo cambia o inventa personajes con frecuencia (46,6 % de deriva de nombres).
- Brecha de dominio: sobre 66 cuentos infantiles traducidos por humanos la perplejidad sube a unos 625, frente a 13,82 en cuentos sinteticos, con o sin transferencia.
- Datos de entrenamiento sinteticos: el corpus fue generado por Gemini 3.8 Flash, y las puntuaciones del juez provienen de un LLM de la misma familia, lo que puede introducir sesgo en la evaluacion.
- Vocabulario limitado: restringido a palabras simples y cotidianas; el modelo sabe poco fuera de ese lexico.
- Licencia sin definir: tanto este modelo como el checkpoint base en ingles declaran licencia `unknown`; hay que revisar los terminos de `roneneldan/TinyStories-3M` antes de cualquier reutilizacion, incluido el uso comercial.
- No apto para produccion ni para generar cuentos para ninos reales, segun el propio autor.
- Solo amharico: no soporta otros idiomas.
- Riesgo de alucinacion: alto en coherencia de personajes y eventos, aunque la proporcion de palabras reales es del 97 %.
- Requiere el tokenizer propio: no se puede cargar con el tokenizer por defecto de `transformers` sin el fichero `amharic_tokenizer.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Dataset de entrenamiento: https://huggingface.co/datasets/luel/amharic-tinystories
- Modelo base en ingles: https://huggingface.co/roneneldan/TinyStories-3M
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- Version desde cero, 3M: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Version desde cero, 1M: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Version transfer, 1M: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Version desde cero, 8M: https://huggingface.co/luel/amharic-tinystories-8M-scratch
- Version transfer, 8M: https://huggingface.co/luel/amharic-tinystories-8M-transfer
