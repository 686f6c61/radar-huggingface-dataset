# Jadro-ML/Nejtron-1-50M-Base-GGUF

## Resumen

Nejtron-1-50M-Base-GGUF es la version cuantizada en formato GGUF del modelo Nejtron-1-50M-Base, un modelo de lenguaje de 51,9 millones de parametros entrenado desde cero por Jadro ML sobre el dataset TinyStories (cuentos infantiles simples en ingles). Se trata de un modelo base, no ajustado para instrucciones ni para conversacion: su unica funcion es continuar texto a partir de un inicio de historia.

El modelo esta pensado para entornos con recursos muy limitados y para experimentacion educativa con modelos de lenguaje pequenos. Su relevancia practica radica en que cabe en cualquier CPU o GPU consumer y permite ejecutarse con llama.cpp, LM Studio, Ollama y otras aplicaciones construidas sobre llama.cpp, con tamanos de archivo que van desde 10,4 MB en cuantizacion de 1 bit hasta 104,1 MB en F16.

La ficha se centra en la distribucion GGUF; los detalles de arquitectura y entrenamiento del modelo original no estan recogidos en la model card de esta version y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), segun el modelo base; detalles no disponibles |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | Jadro-ML/Nejtron-1-50M-Base |
| Dataset de entrenamiento | TinyStories (CDLA-Sharing-1.0) |

## Arquitectura y entrenamiento

La model card de la version GGUF no describe la arquitectura interna del modelo base. Se sabe que Nejtron-1-50M-Base fue entrenado desde cero por Jadro ML sobre TinyStories, un dataset de cuentos infantiles simples en ingles, y que se distribuye como modelo base sin ajuste por instrucciones. Los detalles de arquitectura, numero de tokens de entrenamiento, composicion del dataset y si hubo fases de RLHF o DPO no estan disponibles en la informacion proporcionada.

Las cuantizaciones, excepto F16 y Q8_0, se generaron con una importance matrix calculada sobre texto de entrenamiento de TinyStories. La tabla de tokens se mantiene en mayor precision en todas las variantes, lo que en un modelo tan pequeno hace que los bits por peso reales sean superiores a los que sugiere el nombre de cada tipo de cuantizacion. La conversion se realizo con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp.

## Capacidades

- Generacion de texto en ingles mediante continuacion de prompts: el modelo escribe el resto de una historia a partir de un inicio.
- Modelo base sin instrucciones: no soporta chat, no sigue ordenes ni mantiene conversaciones multi-turno.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; el entrenamiento se realizo sobre TinyStories en ingles.
- No hay capacidades de vision, audio ni modo de razonamiento extendido.
- Los archivos generados terminan la historia con el token `<|endoftext|>` y no anaden `<s>` al inicio del prompt, tal como se entreno el modelo.

## Casos de uso

- Generacion de cuentos infantiles en ingles: dado un prompt como "Once upon a time", el modelo completa una historia corta coherente con el estilo de TinyStories, gracias a su entrenamiento especifico en ese dominio.
- Experimentacion educativa con modelos de lenguaje: su tamano de 51,9M parametros y sus archivos de entre 10 y 104 MB permiten estudiar el funcionamiento de un LLM, la tokenizacion y el efecto de las cuantizaciones en un portatil o incluso en un movil.
- Pruebas de cuantizacion en llama.cpp: el repositorio incluye todas las variantes que ofrece llama.cpp, desde F16 hasta 1 bit, lo que lo convierte en un banco de pruebas ideal para comparar calidad frente a bits por peso en un modelo pequeno.
- Prototipado de pipelines de generacion de texto: sirve para validar integraciones con llama.cpp, LM Studio u Ollama antes de migrar a modelos mayores, con un coste computacional minimo.
- Demostraciones de inferencia en CPU: al caber en memoria muy reducida, permite ejecutar generacion de texto en entornos sin GPU, como Raspberry Pi o contenedores ligeros.
- Investigacion sobre modelos de juguete: util para estudiar fenomenos como el sobreajuste al dominio, la repeticion en cuantizaciones extremas (Q1_0) o el comportamiento de modelos base frente a modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,4 MB (Q1_0) y 104,1 MB (F16) solo para los pesos; con el contexto y las estructuras de llama.cpp, el consumo total es de decenas a unos pocos cientos de MB, dependiendo de la cuantizacion y de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe en tarjetas integradas y en GPUs de gama baja. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y aceleradores de bajo consumo.
- Opciones de despliegue: llama.cpp (comando `llama-completion` con `-no-cnv`), LM Studio, Ollama y cualquier aplicacion construida sobre llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida incluso en CPU, pero no hay cifras publicadas.
- Cuantizaciones recomendadas por el autor: F16 (104,1 MB), Q8_0 (55,4 MB), Q5_K_M (37,3 MB) y Q4_K_M (32,2 MB). Q1_0 (10,4 MB) se marca como rota porque repite una palabra continuamente.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. A modo de referencia estructural, se puede comparar con otros modelos pequenos entrenados sobre TinyStories, pero no hay cifras verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-1-50M-Base-GGUF | 51,9M | No disponible | Apache-2.0 | Hugging Face (GGUF) |
| Modelos TinyStories de referencia | No disponible | No disponible | No disponible | No disponible |
| Modelos base de menos de 100M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no debe usarse como asistente.
- Entrenado exclusivamente con TinyStories en ingles: su vocabulario, estilo y conocimiento estan limitados a cuentos infantiles simples; fuera de ese dominio la calidad cae drasticamente.
- Riesgo alto de alucinacion y de texto incoherente fuera del dominio de entrenamiento.
- La cuantizacion Q1_0 esta rota (repite una palabra continuamente); el autor recomienda evitar las cuantizaciones mas agresivas si se busca calidad.
- No dispone de soporte multilingue ni de contexto largo documentado.
- La licencia Apache-2.0 permite uso comercial, pero el dataset TinyStories esta bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo o se usa en productos derivados.
- No hay datos publicados de benchmarks, contexto maximo ni comportamiento en produccion; cualquier uso en produccion requeriria evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
- llama.cpp: https://github.com/ggml-org/llama.cpp
