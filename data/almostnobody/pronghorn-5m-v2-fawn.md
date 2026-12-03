# AlmostNobody/Pronghorn-5M-v2-Fawn

## Resumen

Pronghorn-5M-v2-Fawn es un modelo de lenguaje causal de tipo decoder-only desarrollado por AlmostNobody, entrenado desde cero con aproximadamente 5,49 millones de parametros. Forma parte de la familia Pronghorn-5M-v2, donde "Fawn" identifica la variante de entrenamiento y no una arquitectura o recuento de parametros distinto. Su proposito es aprender la estructura y los patrones del ingles escrito a partir de relatos cortos y ficcion infantil, y se presenta explicitamente como un modelo experimental de investigacion y no como un asistente de proposito general.

El modelo emplea un Transformer compacto con dimension de modelo 192, 8 capas, 6 cabezas de atencion de 32 dimensiones cada una, normalizacion RMSNorm con pre-norm, activacion SwiGLU con dimension intermedia 768 y embeddings rotatorios (RoPE). La matriz de embeddings de tokens esta atada a la proyeccion de salida. El contexto maximo es de solo 256 tokens y el vocabulario es un tokenizador BPE a nivel de byte personalizado de 4.000 tokens.

Su relevancia es acotada pero clara: sirve como banco de pruebas reproducible para estudiar el entrenamiento de modelos de lenguaje a pequena escala, incluyendo tokenizacion, mezcla de datos y configuracion de optimizacion, con un coste de computo minimo (entrenado en una Tesla T4 en aproximadamente 1,1 horas). No compite con modelos de gran escala ni aspira a ello; su interes es didactico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal) |
| Parametros totales | 5.489.856 (~5,49 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB, libreria pytorch) |
| Dimension del modelo | 192 |
| Capas Transformer | 8 |
| Cabezas de atencion | 6 (dimension de cabeza 32) |
| Dimension intermedia SwiGLU | 768 |
| Normalizacion | Pre-norm RMSNorm |
| Codificacion posicional | RoPE (implementacion split-half) |
| Vocabulario | 4.000 tokens (BPE a nivel de byte personalizado) |
| Embeddings | Atados entre token embedding y proyeccion de salida |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con bloques residuales pre-normalizados. La dimension de modelo es 192 repartida en 6 cabezas de 32 dimensiones, con 8 capas. La subcapa feed-forward usa SwiGLU con dimension intermedia 768. La atencion es scaled dot-product causal implementada con `scaled_dot_product_attention` de PyTorch, y la informacion posicional se aporta mediante RoPE. La inicializacion usa desviacion estandar 0,02, con inicializacion escalada por profundidad en las proyecciones de salida residuales. Los pesos de embedding de tokens estan atados a la proyeccion de salida, lo que reduce el numero de parametros independientes.

El entrenamiento se realizo sobre una mezcla 50/50 de dos datasets orientados a relatos: `roneneldan/TinyStories` y `ajibawa-2023/Children-Stories-Collection`, procesados y publicados como `AlmostNobody/taleweave-74m-4k`. El flujo de entrenamiento contiene aproximadamente 74 millones de tokens y el modelo dio dos pasadas sobre el, lo que supone unas 147.980.288 exposiciones de tokens (~148 M), que son exposiciones y no tokens unicos. La configuracion usa AdamW con betas (0,9, 0,95), learning rate pico de 1e-3 y minimo de 1e-4, warmup lineal de 300 pasos seguido de decaimiento coseno, weight decay de 0,1 para parametros de 2D o mas y 0 para los de 1D, y recorte de gradiente de 1,0. El lote es de 64 secuencias de 256 tokens (16.384 tokens por paso), con 4.516 pasos por epoca, 9.032 pasos totales y 2 epocas. El entrenamiento se ejecuto en una NVIDIA Tesla T4 (Google Colab) durante aproximadamente 1,1 horas. La model card menciona una nota de precision sobre la aritmetica efectiva en la T4, pero el texto proporcionado queda truncado en ese punto.

## Capacidades

- Generacion de texto causal en ingles, orientada a relatos cortos y ficcion infantil.
- Aprendizaje de estructura narrativa y patrones de escritura propios del corpus de cuentos.
- Generacion de texto a partir de un prompt dentro de una ventana de 256 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; el modelo declara unicamente `en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Uso educativo y de investigacion en entrenamiento de modelos a pequena escala.

## Casos de uso

- Generacion de microcuentos y relatos infantiles: el modelo puede producir textos breves coherentes con el estilo del corpus de entrenamiento, dado que fue entrenado especificamente sobre TinyStories y una coleccion de cuentos infantiles.
- Prototipado de pipelines de generacion de texto: sirve para validar extremo a extremo un flujo de inferencia (tokenizacion, generacion, detokenizacion) con un coste de computo minimo antes de migrar a modelos mayores.
- Docencia sobre arquitecturas Transformer: su tamano y su configuracion documentada permiten diseccionar un decoder-only completo (RMSNorm, RoPE, SwiGLU, embeddings atados) en un aula o taller.
- Experimentacion con tokenizadores: al incluir un BPE a nivel de byte de 4.000 tokens, permite estudiar el impacto del vocabulario en modelos pequenos y en dominios restringidos.
- Investigacion sobre mezcla de datos y repeticion de epocas: el autor documenta exposiciones de tokens frente a tokens unicos, lo que facilita reproducir estudios sobre sobreentrenamiento en corpus pequenos.
- Generacion de datos sinteticos de cuentos para pruebas: puede emplearse para producir texto de relleno en tests de interfaces, sistemas de almacenamiento o herramientas de analisis de texto, sin depender de APIs externas.
- Reproduccion de entrenamiento a bajo coste: la configuracion completa (AdamW, schedule, hardware) permite replicar el entrenamiento en una GPU de gama de consumo o en una T4 de Colab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,49 M de parametros, el modelo ocupa del orden de decenas de megabytes en pesos (por ejemplo, ~22 MB en fp32 y ~11 MB en fp16), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el propio entrenamiento se realizo en una NVIDIA Tesla T4. Una RTX 4090, A100 o H100 estarian sobredimensionadas para la inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: la model card declara `pytorch` como libreria; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al no publicarse formato GGUF, el despliegue requeriria cargar los pesos con PyTorch.
- Latencia y throughput estimados: no disponibles; con 256 tokens de contexto y 5,49 M de parametros, la latencia esperada es muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pronghorn-5M-v2-Fawn | ~5,49 M | 256 tokens | MIT | Hugging Face (repo del autor) |
| TinyStories (modelos del paper) | orden de 1 M a 33 M | no disponible | no disponible | publicaciones y repos del paper |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental de 5,49 M de parametros: no es un asistente de proposito general y su calidad de generacion es muy limitada fuera del dominio de cuentos.
- Ventana de contexto de solo 256 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Entrenado unicamente en ingles; no ofrece capacidades multilingues.
- Corpus de entrenamiento restringido a relatos infantiles y cuentos, lo que sesga el estilo y el contenido hacia ese dominio.
- Riesgo elevado de alucinacion y de incoherencia en prompts fuera de distribucion.
- Posibles sesgos heredados de los datasets TinyStories y Children-Stories-Collection, no evaluados en la model card.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- No se documentan formatos de pesos ni cuantizaciones, lo que complica el despliegue con herramientas estandar.
- El repo figura con un tamano de 0,0 GB, por lo que conviene verificar la disponibilidad real de los pesos antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Fawn
- Dataset de entrenamiento procesado: https://huggingface.co/datasets/AlmostNobody/taleweave-74m-4k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Children-Stories-Collection: https://huggingface.co/datasets/ajibawa-2023/Children-Stories-Collection
