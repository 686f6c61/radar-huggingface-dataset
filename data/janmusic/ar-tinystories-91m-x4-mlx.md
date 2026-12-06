# janmusic/ar-tinystories-91m-x4-mlx

## Resumen

AR-TinyStories-91M-MLX es un modelo de lenguaje autoregresivo de estilo GPT, con 91,3 millones de parametros, desarrollado por el autor independiente janmusic y publicado en Hugging Face. No es un modelo de proposito general ni un producto: se trata de un baseline de investigacion construido especificamente para compararse con NCM-TinyStories-87M-MLX, el generador basado en Next-Concept Modeling (NCM) del mismo autor. Ambos comparten los mismos bloques transformer (12 bloques, anchura 768, 12 cabezas) y se entrenaron sobre exactamente las mismas 3.840.000 ventanas de 128 tokens del dataset TinyStories.

La relevancia del modelo es metodologica. El autor lo publica para cuantificar la diferencia entre generacion autoregresiva clasica (un token por llamada al modelo) y generacion por niveles de concepto (NCM), que produce los 128 tokens de una historia en 11 llamadas. En la metrica de perplejidad generativa medida con GPT-2-large, este baseline obtiene 11,484 frente a 24,404 del NCM (ratio 2,13), es decir, el modelo autoregresivo es claramente mejor en calidad de texto por token, mientras que el NCM es mucho mas eficiente en numero de llamadas. Esta tensión es el objeto de estudio del paper asociado.

El modelo es monoproposito: genera cuentos infantiles sinteticos en ingles, sin condicionamiento (generacion incondicional tras un token de inicio de historia), con un tokenizador BPE de 8.192 tokens y una longitud fija de 128 posiciones. No es compatible con Transformers ni con mlx_lm; requiere la libreria propia ncm-mlx y ejecucion en Apple Silicon sobre Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (GPT-style), 12 bloques, anchura 768, 12 cabezas, embeddings atados, RoPE |
| Parametros totales | 91.348.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 posiciones |
| Tipos de cuantizacion | no disponible (pesos publicados en float32 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors float32, cargado mediante ncm_mlx; no es un checkpoint de Transformers ni de mlx_lm |

## Arquitectura y entrenamiento

La arquitectura es un transformer autoregresivo convencional de tipo GPT: 12 bloques con anchura 768, 12 cabezas de atencion, embeddings atados y codificacion posicional rotatoria (RoPE), con un vocabulario de 8.192 tokens BPE y 128 posiciones de contexto. El modelo es incondicional: tras un token de inicio de historia genera tokens uno a uno sin prompt ni condicionamiento adicional. Comparte tokenizador (el mismo fichero `bpe.json`) y bloques con el generador NCM de referencia, lo que permite una comparacion controlada.

El entrenamiento consistio en 30.000 actualizaciones con batch de 128, lo que equivale a 3.840.000 ventanas de 128 tokens, exactamente las mismas que vio el modelo NCM. Se uso bf16 con pesos maestros en fp32 y semilla 0. No se menciona en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; el objetivo de entrenamiento es el estandar de modelado de lenguaje autoregresivo sobre TinyStories (dataset roneneldan/TinyStories). Las dimensiones del modelo se leen en tiempo de carga desde `spec.json`, el fichero de especificacion de exportacion de la ejecucion NCM a la que pertenece este baseline.

## Capacidades

- Generacion de texto incondicional de cuentos infantiles sinteticos en ingles, con vocabulario y sintaxis simples propios de TinyStories.
- Generacion token a token con cache de clave/valor (key/value cache), lo que reduce el coste computacional de cada llamada individual.
- Decodificacion forzada (forced decoding) de secuencias dadas, util para reproducir muestras del modelo NCM llamada a llamada.
- Muestreo con temperatura y semilla controladas (por ejemplo, temperatura 1,0 sin top-k ni top-p en los ejemplos de la model card).
- Ejecucion en Apple Silicon sobre Metal mediante la libreria ncm-mlx (version 0.4.0, Python 3.12).
- No soporta tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito ni capacidades multilingues.

## Casos de uso

- Baseline de investigacion en eficiencia de generacion: sirve para medir el coste en llamadas al modelo (128 frente a 11 del NCM) y la calidad resultante por token, en el marco del estudio comparativo del paper NCM.
- Reproduccion de experimentos academicos: al compartir ventanas de entrenamiento, tokenizador y bloques con el NCM, permite aislar la variable del paradigma de generacion en estudios controlados.
- Analisis de perplejidad generativa: se puede usar como referencia para calibrar el scorer GPT-2-large sobre texto sintetico de TinyStories (perplejidad 11,484 frente a 8,529 de texto real retenido).
- Desarrollo y validacion de la libreria ncm-mlx: el modelo ejerce de caso de prueba de la API `TextAR` y de la carga de pesos safetensors con `strict=True`.
- Docencia sobre modelos de lenguaje: su tamano reducido (91 M de parametros, repo de 0,4 GB) y su naturaleza incondicional lo hacen adecuado para explicar el funcionamiento de un transformer autoregresivo en un entorno local de Apple Silicon.
- Estudio de decodificacion forzada: permite comparar, para una misma salida, el coste de reproducirla token a token frente a la generacion por niveles del NCM.
- Generacion de datos sinteticos de cuentos simples para pruebas de pipelines de tokenizacion o de evaluacion de perplejidad, siempre en ingles y con expectativas de calidad limitadas.

## Benchmarks y rendimiento

| Metrica | NCM-TinyStories-87M-MLX | AR-TinyStories-91M-MLX (este modelo) |
|---|---:|---:|
| Parametros | 87.426.059 (generador) | 91.348.992 |
| Perplejidad generativa GPT-2-large, media (SD) sobre 5 semillas, menor es mejor | 24,404 (0,848) | 11,484 (0,341) |
| Ratio NCM / AR | 2,13 | — |
| Perdida teacher-forced limpia | 1,51620 nats por codigo | 1,01081 nats por token BPE |
| Llamadas al modelo por muestra de 128 tokens | 11 (mas el unigrama de nivel 0 almacenado) | 128 |

Referencias del mismo scorer: texto real retenido 8,529; checkpoint TinyStories publicado por Kumbong et al. 16,259. La perplejidad generativa se calcula con 1.280 muestras incondicionales por modelo (5 semillas de muestreo × 256), temperatura 1, sin top-k ni top-p, evaluadas por GPT-2-large (`openai-community/gpt2-large@32b71b1`) sin token BOS y hasta 1.024 tokens. El autor advierte que la perdida por codigo y la perdida por token BPE son objetivos distintos y no deben compararse entre si.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos en float32 ocupan aproximadamente 365 MB (91,3 M de parametros × 4 bytes), coherente con el tamano del repo de 0,4 GB; el pico de memoria en inferencia es bajo y dominado por los pesos y la cache de clave/valor de 128 posiciones.
- Plataforma recomendada: Apple Silicon con Metal, ya que la libreria ncm-mlx esta pensada para macOS y Python 3.12. No se documenta soporte para CUDA ni ROCm.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en el chip integrado de un Mac, no en GPU discretas NVIDIA o AMD.
- Cabe holgadamente en cualquier Mac con Apple Silicon; el cuello de botella no es la memoria sino el numero de llamadas al modelo (128 por historia de 128 tokens).
- Opciones de despliegue: unicamente la libreria `ncm-mlx==0.4.0` junto con `huggingface-hub`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `mlx_lm`.
- Latencia y throughput: no disponible. La model card advierte que el contador de llamadas mide llamadas al modelo, no tiempo, y que una llamada autoregresiva con cache de clave/valor es mucho mas pequena que una llamada NCM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad generativa (GPT-2-large) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AR-TinyStories-91M-MLX (este modelo) | 91,3 M | 128 | 11,484 | MIT | Hugging Face, libreria ncm-mlx |
| NCM-TinyStories-87M-MLX | 87,4 M (generador) | 128 | 24,404 | no disponible en la informacion | Hugging Face, libreria ncm-mlx |
| Checkpoint TinyStories de Kumbong et al. | no disponible | no disponible | 16,259 | no disponible | publicado por sus autores |

La comparacion principal es interna al proyecto: el NCM sacrifica calidad por token (perplejidad 2,13 veces mayor) a cambio de reducir de 128 a 11 las llamadas al modelo. Frente al checkpoint de Kumbong et al., este baseline obtiene mejor perplejidad generativa bajo el mismo scorer (11,484 frente a 16,259), aunque se desconoce el tamano y las condiciones de entrenamiento de aquel.

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: el propio autor lo etiqueta como baseline y desaconseja tratarlo como producto.
- Generacion incondicional: no acepta prompts, instrucciones ni condicionamiento; solo genera a partir de un token de inicio de historia.
- Contexto muy corto (128 posiciones) y vocabulario limitado (8.192 tokens BPE), suficientes para cuentos de TinyStories pero insuficientes para texto general.
- Solo ingles; no hay capacidades multilingues.
- Rendimiento pobre en perplejidad generativa en terminos absolutos (11,484 frente a 8,529 de texto real retenido), con riesgo alto de incoherencia y alucinacion fuera del dominio de cuentos infantiles.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre TinyStories, hereda el estilo y las limitaciones tematicas de ese corpus sintetico.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, la calidad del modelo hace inviable su uso comercial real.
- Incompatibilidad de ecosistema: no funciona con Transformers, mlx_lm, vLLM, llama.cpp ni Ollama; requiere ncm-mlx y Apple Silicon.
- Las metricas de perdida por codigo (NCM) y por token BPE (AR) no son comparables entre si, segun advierte el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janmusic/ar-tinystories-91m-x4-mlx
- Modelo NCM de referencia: https://huggingface.co/janmusic/NCM-TinyStories-87M-MLX
- Repositorio GitHub de ncm-mlx: https://github.com/janmus1c/ncm-mlx
- Documentacion: https://janmus1c.github.io/ncm-mlx/
- Working paper (Zenodo): https://doi.org/10.5281/zenodo.23953213
- Paper NCM (arXiv): https://arxiv.org/abs/2610.14162
- Demo de replay en Hugging Face Spaces: https://huggingface.co/spaces/janmusic/NCM-Refinement-Replay
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Scorer GPT-2-large: https://huggingface.co/openai-community/gpt2-large
