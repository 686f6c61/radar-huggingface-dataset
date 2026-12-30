# eigensmith/Qwen3-8B-GSM8K-finetuned

## Resumen

Qwen3-8B-GSM8K-finetuned es un ajuste fino del modelo base Qwen/Qwen3-8B-Base, publicado por el usuario eigensmith en Hugging Face. El fine-tuning se ha realizado sobre el conjunto de datos openai/gsm8k (problemas de matematicas de primaria) mediante LoRA de rango 16, fusionado posteriormente en los pesos finales, con 2 epocas, tasa de aprendizaje 1e-4, longitud maxima de 512 tokens y semilla 0. Los pesos no estan cuantizados y el repositorio ocupa 16,4 GB.

El modelo cuenta con 8.190.735.360 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que sirve como referencia empirica de hasta que punto un ajuste fino ligero sobre un dataset de razonamiento matematico mejora el rendimiento en GSM8K (84,7 % en modo estricto) y como afecta a capacidades generales medidas con ARC-easy, ARC-challenge y PIQA.

No hay informacion publicada sobre longitud de contexto nativa, tipos de cuantizacion, soporte de tool calling ni datos de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B-Base); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max length 512; contexto nativo del base no indicado) |
| Tipos de cuantizacion | No disponible (el modelo publicado no esta cuantizado; pesos en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, sin cuantizar) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base y aplica un ajuste fino supervisado con LoRA de rango 16 sobre el split de entrenamiento de openai/gsm8k, con los ejemplos maquetados en el formato de las preguntas de test. La adaptacion se fusiona en los pesos base, de modo que la inferencia no requiere cargar adaptadores LoRA por separado. Hiperparametros documentados: 2 epocas, learning rate 1e-4, longitud maxima 512 tokens y semilla 0. No se indica si hubo RLHF, DPO u otras etapas de alineamiento posteriores.

La evaluacion se realizo con lm_eval 0.4.13: GSM8K con 5 ejemplos (few-shot), ARC y PIQA sin ejemplos (zero-shot) y precision normalizada sobre las opciones. La perplejidad se calcula sobre el split de test de WikiText-2 en ventanas de 2048 tokens. El autor advierte que la mayor parte de configuraciones se ejecutaron con una sola semilla y que la calibracion de GSM8K (y el entrenamiento de NanoQuant sobre el) emplea el split de entrenamiento de GSM8K.

## Capacidades

- Generacion de texto en ingles con un modelo causal de 8,19 mil millones de parametros.
- Razonamiento matematico de tipo escolar: resolucion de problemas de varios pasos del estilo GSM8K.
- Evaluacion de conocimiento general y sentido comun (ARC-easy, ARC-challenge, PIQA) como capacidades preservadas tras el ajuste.
- Modelado de lenguaje general medido por perplejidad en WikiText-2 (7,05).
- No hay informacion disponible sobre tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino: el modelo sirve como punto de comparacion reproducible (semilla 0, LoRA r16, 2 epocas) para medir cuanto aporta el fine-tuning sobre GSM8K frente al base.
- Investigacion sobre olvido catastrofico: al incluir ARC-easy, ARC-challenge y PIQA se puede analizar si el ajuste en matematicas degrada capacidades generales.
- Benchmarking de cuantizacion: al publicarse sin cuantizar en bfloat16, es una referencia limpia para comparar precision tras aplicar GPTQ, AWQ o cuantizacion de 8 y 4 bits.
- Generacion de problemas resueltos de aritmetica multietapa para conjuntos de datos sinteticos en ingles.
- Tutoria basica de matematicas en entornos de investigacion con preguntas de enunciado corto (el entrenamiento limita a 512 tokens).
- Calibracion de metodos de compresion: el autor menciona el uso del split de entrenamiento de GSM8K para calibracion (NanoQuant), por lo que el modelo encaja en estudios de compresion consciente de la tarea.

## Benchmarks y rendimiento

| Medida | Valor | Configuracion |
|---|---|---|
| GSM8K (strict) | 84,7 % | 5 ejemplos |
| GSM8K (flexible) | 84,8 % | 5 ejemplos |
| ARC-easy | 75,8 % | zero-shot |
| ARC-challenge | 53,0 % | zero-shot |
| PIQA | 80,4 % | zero-shot |
| Perplejidad WikiText-2 (menor es mejor) | 7,05 | ventanas de 2048 tokens, split de test |
| Tamano en GB (calculado por bits) | 16,38 | pesos sin cuantizar |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo de pesos, mas la cache KV y overhead; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto corto.
- En GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion de 8 o 4 bits, en tarjetas de 16 GB o menos, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y device_map="auto"); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible, aunque al ser una arquitectura Qwen3 y pesos safetensors son compatibles en principio con transformers y servidores tipo vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigensmith/Qwen3-8B-GSM8K-finetuned | 8,19 B | no disponible | 84,7 % (strict) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (modelo base) | ~8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-8B (instruct) | ~8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Variabilidad por semilla: el autor indica que repetir una configuracion con otra semilla desplazo GSM8K hasta 4,8 puntos y el promedio zero-shot hasta 5,7 puntos; los valores publicados deben tratarse con ese margen.
- No se guardaron las respuestas por pregunta, por lo que verificar una puntuacion exige volver a ejecutar la evaluacion.
- Posible contaminacion del split de entrenamiento de GSM8K en la calibracion y en el entrenamiento de NanoQuant, que usan el split de entrenamiento con el formato de las preguntas de test.
- Soporte unicamente en ingles; no hay datos de rendimiento en castellano u otros idiomas.
- Longitud de entrenamiento limitada a 512 tokens, lo que condiciona el rendimiento en enunciados largos.
- Riesgo de alucinacion en razonamientos aritmeticos fuera de la distribucion de GSM8K; no hay datos publicados sobre robustez adversarial.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y los terminos del modelo base Qwen/Qwen3-8B-Base.
- 0 descargas y 0 likes en el momento de la consulta: el modelo carece de validacion por parte de la comunidad.
- El codigo experimental (repositorio bits-vs-brains) estaba aun en publicacion y el enlace podia no funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eigensmith/Qwen3-8B-GSM8K-finetuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Codigo experimental: https://github.com/eigensmith/bits-vs-brains (en publicacion; puede no estar disponible)
