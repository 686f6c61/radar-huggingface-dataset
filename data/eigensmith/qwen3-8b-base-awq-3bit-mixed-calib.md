# eigensmith/Qwen3-8B-Base-AWQ-3bit-mixed-calib

## Resumen
Qwen3-8B-Base-AWQ-3bit-mixed-calib es una cuantizacion de 3 bits del modelo base Qwen/Qwen3-8B-Base, publicada por el usuario eigensmith. Se ha generado con AWQ (Activation-aware Weight Quantization) mediante GPTQModel 7.15.0, con group size 128, cuantizacion asimetrica y cabeza de salida tambien cuantizada. El objetivo es reducir el tamano del modelo (4,22 GB calculados a partir de los recuentos de bits) manteniendo un comportamiento util en tareas de razonamiento y contexto largo.

El checkpoint se distribuye en formato safetensors con licencia Apache 2.0 y esta etiquetado solo para ingles. Su relevancia radica en que permite ejecutar un modelo de escala 8B en entornos con memoria limitada usando un esquema de 3 bits poco habitual, aunque el propio autor advierte de una variabilidad alta entre semillas y de que las puntuaciones se midieron con los pesos expandidos de nuevo a 16 bits.

La ficha se basa unicamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican expresamente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B-Base; detalles de capas y atencion no disponibles) |
| Parametros totales | No disponible (el alcance del recuento no esta verificado; no se infiere del tamano de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion de perplejidad usa ventanas de 2048 tokens) |
| Tipos de cuantizacion | AWQ 3 bits, group size 128, asimetrica, con cabeza de salida cuantizada |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo base Qwen3 puede tener mas cobertura, pero no se declara aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (requiere GPTQModel 7.15.0 para la carga) |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion post-entrenamiento de Qwen/Qwen3-8B-Base, un transformer decoder-only de la familia Qwen3. La cuantizacion se realizo con AWQ usando GPTQModel 7.15.0 a 3 bits con group size 128, esquema asimetrico e incluyendo la cabeza de salida. La calibracion empleo texto mixto: la mitad de GSM8K y la mitad de WikiText, con 128 muestras de 2048 tokens cada una y semilla 0.

No se proporciona informacion sobre los datos de preentrenamiento del modelo base, el numero de tokens vistos, la composicion del corpus ni si hubo fases de RLHF o DPO. La innovacion declarada es el propio esquema de cuantizacion mixta de 3 bits con calibracion combinada de razonamiento matematico (GSM8K) y lenguaje general (WikiText). El tamano calculado a partir de los recuentos de bits es de 4,22 GB.

## Capacidades
- Generacion de texto autoregresiva y modelado de lenguaje en ingles.
- Razonamiento matematico de tipo escolar, evaluado con GSM8K (54,5 % en modo estricto y 55,4 % en modo flexible).
- Razonamiento de sentido comun, evaluado con ARC-easy (68,9 %), ARC-challenge (46,2 %) y PIQA (75,0 %).
- Modelado de lenguaje general, con perplejidad 14,55 en WikiText-2.
- No se declara soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.
- No se declara soporte multimodal (vision o audio).
- No se declara capacidad multilingue: la model card solo etiqueta ingles.

## Casos de uso
- Evaluacion de metodos de cuantizacion: el checkpoint sirve para reproducir y comparar un esquema AWQ de 3 bits con group size 128 frente a otras precisiones sobre el mismo modelo base, usando los scripts del autor en el repositorio bits-vs-brains.
- Despliegue en memoria limitada: con 4,22 GB de pesos, permite probar Qwen3-8B-Base en equipos donde una version de 16 bits no cabe, como estaciones de trabajo con 8 GB de VRAM.
- Experimentos de robustez frente a cuantizacion: al conocerse el desplazamiento de puntuaciones segun la semilla (hasta 4,8 puntos en GSM8K y 5,7 en la media zero-shot), es util para estudiar la estabilidad de evaluaciones con modelos cuantizados.
- Generacion de texto en ingles para prototipos: tareas de continuacion, resumen o respuesta a partir de contexto corto en pipelines de investigacion que no requieran maxima precision.
- Referencia para calibracion mixta: sirve como ejemplo practico de mezclar datos de un dataset de razonamiento (GSM8K) con corpus general (WikiText) durante la calibracion AWQ.
- Reproduccion de evaluaciones con lm_eval 0.4.13: util para validar entornos de evaluacion con la configuracion documentada (5 ejemplos en GSM8K, zero-shot en ARC y PIQA, normalizacion por opciones).

## Benchmarks y rendimiento
Resultados publicados en la model card, medidos con lm_eval 0.4.13 sobre los pesos expandidos a 16 bits. No se aportan resultados de modelos comparables.

| Medida | Valor |
|---|---|
| GSM8K, estricto | 54,5 % |
| GSM8K, flexible | 55,4 % |
| ARC-easy | 68,9 % |
| ARC-challenge | 46,2 % |
| PIQA | 75,0 % |
| Perplejidad WikiText-2 (menor es mejor) | 14,55 |
| Tamano en GB (calculado de los bits) | 4,22 |

Detalles de evaluacion: GSM8K con 5 ejemplos; ARC y PIQA sin ejemplos; precision normalizada sobre las opciones; perplejidad sobre el split de test de WikiText-2 en ventanas de 2048 tokens.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 4,22 GB en disco segun el recuento de bits; la VRAM de inferencia no esta publicada y depende del backend y de si se descuantiza a 16 bits.
- GPUs recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de pesos, es plausible en GPUs con 8 GB o mas, pero no hay mediciones publicadas.
- Opciones de despliegue: carga mediante GPTQModel 7.15.0 (`GPTQModel.load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota importante: las puntuaciones se midieron con los pesos expandidos a 16 bits, por lo que el rendimiento en memoria y velocidad del formato de 3 bits no esta caracterizado.

## Comparativa con modelos similares
No se han publicado comparativas en la informacion disponible. Los comparables naturales serian el modelo base Qwen/Qwen3-8B-Base en 16 bits y otras cuantizaciones AWQ/GPTQ del mismo modelo, pero no se aportan datos de ninguno de ellos.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen3-8B-Base-AWQ-3bit-mixed-calib | No disponible (recuento no verificado) | No disponible | Apache 2.0 | Publicado en Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-8B-Base | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (segun la model card) | Modelo base referenciado |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Variabilidad alta entre semillas: el autor indica que cambiar la semilla movio GSM8K hasta 4,8 puntos y la media zero-shot hasta 5,7 puntos, por lo que las cifras deben interpretarse con margen.
- Las puntuaciones se midieron con los pesos expandidos a 16 bits; el comportamiento real a 3 bits en produccion puede diferir.
- No se guardaron las respuestas por pregunta, de modo que verificar una puntuacion exige repetir la evaluacion.
- La calibracion con GSM8K usa el split de entrenamiento de GSM8K en el formato de las preguntas de test, lo que puede introducir solapamiento con la evaluacion de GSM8K.
- Contexto maximo no declarado; solo se documenta la evaluacion en ventanas de 2048 tokens.
- Solo se etiqueta ingles; el rendimiento en otros idiomas no esta caracterizado.
- El modelo base no ha pasado por un ajuste de instrucciones documentado en esta ficha (es un checkpoint "Base"); no se debe esperar seguimiento de instrucciones fiable.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen.
- Repositorio sin descargas ni likes en el momento de la consulta; el enlace al codigo de experimentos puede no estar operativo todavia.
- Requiere GPTQModel 7.15.0 para cargar los pesos.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-Base-AWQ-3bit-mixed-calib
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de experimentos: https://github.com/eigensmith/bits-vs-brains (en publicacion; puede no estar operativo)
- Dataset de calibracion/evaluacion: https://huggingface.co/datasets/openai/gsm8k
