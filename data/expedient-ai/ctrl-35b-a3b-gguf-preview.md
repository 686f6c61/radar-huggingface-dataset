# expedient-ai/CTRL-35B-A3B-GGUF-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE), desarrollado por expedient-ai, que parte de Qwen4-35B-A3B y se somete a un post-entrenamiento orientado a responder preguntas sobre historia documentada a partir del registro fechado. Esta ficha corresponde al repositorio GGUF de la version Preview (epoch 1), una publicacion temprana conservada como referencia antes de la version final, que se distribuye por separado en el repositorio base.

El modelo declara 3.000 millones de parametros activos por token y una ventana de contexto de hasta 1.000.000 de tokens, e incorpora capacidad de entrada de imagen (pipeline image-text-to-text). Los pesos reales en safetensors suman 56.376.690.560 parametros totales, un dato que conviene contrastar con la denominacion comercial "35B-A3B" del autor.

Su relevancia practica esta en la combinacion de contexto muy largo, vision y una tabla n-gram (engram) de 20.000 millones de parametros que se mantiene en RAM del sistema, lo que permite ejecutar el resto del modelo en una sola GPU. La licencia es Apache 2.0 y los archivos cubren desde BF16 hasta cuantizaciones de 1 bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); base Qwen4-35B-A3B con post-entrenamiento propio; incluye torre de vision y tabla n-gram (engram) de 20B parametros |
| Parametros totales | 56.376.690.560 (dato de safetensors); el autor denomina el modelo 35B |
| Parametros activos | 3B por token (segun el autor) |
| Longitud de contexto | Hasta 1.000.000 de tokens (1M); el ejemplo de arranque usa -c 262144 |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien BF16 completo y MLX 4-bit en otros repositorios) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos construida sobre Qwen4-35B-A3B, con 3B parametros activos por token y un contexto declarado de 1M tokens. Ademas de los expertos, incorpora una tabla n-gram denominada engram de 20.000 millones de parametros, que en los archivos GGUF se mantiene a 4.5 bits o mas porque sus filas tienen 128 valores de ancho y solo encajan en formatos de bloque de 32 valores; esto fija un suelo de tamano de unos 21 GB. La torre de vision se conserva intacta respecto al modelo base y su proyector se convierte a F16.

El post-entrenamiento esta orientado a responder preguntas sobre historia documentada a partir del registro fechado; los resultados, datos de entrenamiento y metodo se detallan en la model card del repositorio base, no incluida en la informacion disponible. Esta publicacion es la Preview de epoch 1, conservada como referencia. Las cuantizaciones se generaron con llama-quantize estandar sobre los layouts por tensor publicados por Unsloth para Qwen4-35B-A3B, con una importance matrix calculada sobre 128 x 2.048 tokens de texto mixto. El autor advierte que sus archivos quedan ligeramente por detras de los de Unsloth (en el modelo base, IQ2_XXS: 0.43 frente a 0.53 de divergencia KL en texto mixto) y que planea un cuantizador mejorado.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas, con especializacion declarada en historia documentada a partir de fuentes fechadas.
- Razonamiento multi-paso y modo thinking, con parametros de muestreo diferenciados (thinking off: 0.7 / 0.8 / 20 con presence penalty 1.5; thinking on: 1.0 / 0.95 / 20).
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en F16.
- Contexto muy largo, hasta 1M tokens, adecuado para corpus extensos y documentos multiples.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta sobre archivo historico: el modelo puede recibir lotes de documentos fechados y responder preguntas citando el registro, aprovechando la ventana de hasta 1M tokens para no fragmentar el corpus.
- Analisis de documentos escaneados con vision: al aceptar imagen y texto, permite procesar facsimiles o capturas junto con transcripciones y contrastar ambas fuentes en una sola sesion.
- Investigacion academica asistida: util para resumir y relacionar cronologias extensas, con el modo thinking activado para tareas que requieren varios pasos de inferencia.
- Despliegue en estacion de trabajo con una sola GPU: gracias a mantener la tabla engram en RAM del sistema (-ot per_layer_token_embd=CPU), el resto del modelo cabe en una GPU unica, lo que facilita entornos de investigacion sin cluster.
- Prototipado local con llama.cpp, Ollama o LM Studio: los multiples niveles de cuantizacion (de BF16 a IQ1_S) permiten ajustar el equilibrio entre calidad y memoria segun el hardware disponible.
- Evaluacion comparativa de cuantizaciones: las tablas de divergencia KL y coincidencia de token superior permiten seleccionar el archivo adecuado para un pipeline de produccion con requisitos de fidelidad concretos.
- Generacion de contenido divulgativo sobre historia: redaccion de borradores y explicaciones apoyadas en el registro documental, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de fidelidad de cuantizacion frente al archivo BF16 de referencia, medidas sobre dos textos reservados (corpus mixto y WikiText, 16 x 2.048 tokens cada uno):

| Archivo | Tamano | KL div. (mixto) | KL div. (WikiText) | Mismo token superior (mixto / WikiText) |
|---|---:|---:|---:|:---:|
| BF16 (3 partes) | 112.8 GB | referencia | referencia | 100% / 100% |
| Q8_0 (2 partes) | 60.0 GB | 0.064 | 0.004 | 96.4% / 96.9% |
| Q6_K_XL (2 partes) | 52.2 GB | 0.069 | 0.005 | 96.3% / 96.6% |
| Q5_K_XL | 43.2 GB | 0.075 | 0.006 | 96.2% / 96.3% |
| Q4_K_XL | 36.2 GB | 0.088 | 0.010 | 95.5% / 95.1% |
| IQ4_XS | 32.0 GB | 0.108 | 0.018 | 94.3% / 93.7% |
| Q3_K_XL | 30.9 GB | 0.117 | 0.019 | 94.0% / 93.6% |
| IQ3_XXS | 28.7 GB | 0.133 | 0.029 | 93.3% / 92.3% |
| Q2_K_XL | 27.7 GB | 0.142 | 0.039 | 93.1% / 91.2% |
| IQ2_M | 26.6 GB | 0.152 | 0.048 | 92.3% / 90.2% |
| IQ2_XXS | 23.4 GB | 0.252 | 0.111 | 89.4% / 85.3% |
| IQ1_M | 22.4 GB | 0.311 | 0.157 | 87.9% / 82.7% |
| IQ1_S | 21.3 GB | 0.478 | 0.230 | 85.0% / 79.6% |

## Requisitos de hardware

- VRAM estimada: desde unos 21 GB en IQ1_S hasta 112.8 GB en BF16; Q4_K_XL ocupa 36.2 GB y Q8_0 60.0 GB.
- La tabla engram se puede fijar en RAM del sistema con -ot per_layer_token_embd=CPU, de modo que el resto del modelo quede en una sola GPU.
- GPU recomendadas: A100 o H100 para BF16 y cuantizaciones altas; en consumer, una RTX 4090 (24 GB) solo permite los archivos mas pequenos y con la engram en RAM, mientras que configuraciones de 32-48 GB amplian el margen.
- Cabe en GPU consumer: si, en los formatos IQ1/IQ2/IQ3 y parte de Q4, dependiendo de la VRAM disponible y de mantener la engram en RAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y terrabeam; los archivos de mas de 45 GB se dividen en partes y hay que apuntar llama.cpp a la primera.
- Latencia y throughput: no disponibles. Los archivos de este repositorio se construyeron con llama-quantize estandar y el autor espera que queden ligeramente por detras de los equivalentes de Unsloth.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (este) | 56,4B (safetensors) | 3B | 1M | Apache 2.0 | GGUF, BF16 y MLX |
| Qwen4-35B-A3B | no disponible | 3B | no disponible | no disponible | GGUF (Unsloth) |
| Unsloth Qwen4-35B-A3B-GGUF | no disponible | 3B | no disponible | no disponible | GGUF |

La comparativa se limita al modelo base Qwen4-35B-A3B y a sus cuantizaciones de Unsloth, unicos terminos de referencia presentes en la informacion proporcionada. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- Es una Preview (epoch 1): el autor indica que la version final reemplazara estos archivos, que se conservaran como revision etiquetada.
- Los archivos propios quedan ligeramente por detras de los de Unsloth en divergencia KL a igual layout y tamano (en el modelo base, IQ2_XXS: 0.43 frente a 0.53 en texto mixto).
- La tabla engram no puede bajar de 4.5 bits en GGUF, lo que fija un suelo de unos 21 GB y limita el ahorro en las cuantizaciones mas agresivas.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS) muestran degradacion notable: divergencia KL de 0.478 y 0.230 en texto mixto y WikiText respectivamente para IQ1_S.
- Idiomas soportados no disponibles, lo que impide garantizar cobertura multilingue.
- Especializacion en historia documentada: el alcance tematico es acotado y puede no rendir igual en dominios ajenos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; conviene verificar las respuestas contra las fuentes fechadas.
- Soporte de tool calling, agentes y sesgos conocidos: no disponible.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.
- Los archivos de mas de 45 GB estan divididos en partes y requieren apuntar a la primera al cargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Pesos BF16 y model card del modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version final del modelo: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Coleccion CTRL: https://huggingface.co/expedient-ai
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview/tree/main
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
