# AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP4

## Resumen

AX-EmbeddingGemma-2-MLX-AXQ-MXFP4 es un checkpoint de embeddings multimodal cuantizado en formato MLX, desarrollado por AutomatosX a partir de google/embeddinggemma-2. Emplea la herramienta propietaria AXQuant 2.1.0 para aplicar cuantizacion de precision mixta orientada a Apple Silicon, conservando la torre de vision y la torre de audio en BF16 mientras optimiza la ruta de texto. El modelo cuenta con 744,37 millones de parametros logicos y genera un unico vector de embedding de 768 dimensiones compartido entre texto, imagen, video y audio.

La relevancia de este pack reside en su enfoque de empaquetado: no aplica una precision uniforme, sino que distribuye 4 bits, 8 bits y BF16 segun prioridades arquitectonicas, alcanzando un BPW medido de 12,6059. Esto lo situa como una alternativa practica para busqueda semantica y recuperacion multimodal en hardware Apple, aunque el propio autor lo etiqueta explicitamente como evidencia de desarrollo y no como certificado de calidad. No publica resultados de MTEB ni de velocidad de kernel.

El checkpoint declara una longitud de contexto configurada de 262.144 tokens y soporta anchos Matryoshka de 768, 512, 256 y 128 dimensiones. La licencia es Apache 2.0 y el formato de pesos es exclusivamente MLX Safetensors, sin versiones en PyTorch ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (densa); ruta de texto optimizada, torres de vision y audio en BF16 |
| Parametros totales | 744.371.512 (744,37 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | Precision mixta AXQ: 4 bits (15,78 % de parametros), 8 bits (20,57 %), BF16 (63,66 %); metodos affine, bf16 y mxfp4; tamanos de grupo 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (1,17 GB de pesos; ~1,21 GB de descarga completa) |
| BPW medido | 12,6059 (clase de presupuesto MXFP4, base 16p0bpw) |
| Dimension del embedding | 768; anchos Matryoshka 768, 512, 256, 128 |
| Vision | Si (pesos BF16 protegidos en shards principales) |
| Audio | Si (pesos BF16 protegidos en shards principales) |
| MTP | No incluido |
| Runtime MLX registrado | 0.32.3 |
| Version AX Engine registrada | 7.6.3 (sin manifest nativo validado) |

## Arquitectura y entrenamiento

El modelo base es EmbeddingGemma2Model, una arquitectura densa de tipo transformer disenada para producir embeddings, no para generacion de texto. La ruta de texto ha sido el objeto de la optimizacion de cuantizacion, mientras que las torres de vision y audio se mantienen en BF16 dentro de los shards principales para preservar su fidelidad. El checkpoint no incluye sidecars de vision ni de MTP, y el autor indica que la presencia de sidecars BF16 no implica por si misma aceleracion MTP ni calidad vision-lenguaje.

La cuantizacion se realizo con AXQuant 2.1.0 sin calibracion: la asignacion de precision se basa en priors de arquitectura (evidencia de planificacion `architecture_prior`). Se registraron 218 de 218 conversiones de modulo exitosas, sin fallbacks. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el pack es una conversion del modelo base y no documenta su entrenamiento. Tampoco se detalla ninguna innovacion de decodificacion especulativa; el modelo es de extraccion de caracteristicas y no genera tokens.

## Capacidades

- Generacion de embeddings de 768 dimensiones compartidos entre texto, imagen, video y audio.
- Similitud semantica y sentence-similarity mediante prefijos de tarea definidos en `config_sentence_transformers.json`.
- Recuperacion multimodal: un unico espacio vectorial permite buscar imagenes o audio a partir de consultas de texto.
- Embeddings Matryoshka truncables a 512, 256 y 128 dimensiones, con renormallizacion posterior obligatoria.
- Procesamiento de contexto largo: hasta 262.144 tokens configurados, sujeto a memoria unificada.
- Extraccion de caracteristicas (feature-extraction) como pipeline principal.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio integrados en el mismo vector, con torres preservadas en BF16.

## Casos de uso

- Busqueda semantica en corpus documentales: el modelo genera vectores de 768 dimensiones que permiten indexar y recuperar pasajes por similitud, con la ventaja de que el contexto configurado de 262.144 tokens admite documentos muy largos sin truncar.
- Recuperacion multimodal en bibliotecas de medios: al compartir espacio de embedding entre texto, imagen, video y audio, se pueden construir indices unificados donde una consulta textual recupera clips de video o fragmentos de audio relevantes.
- Sistemas RAG en hardware Apple: al estar en formato MLX y ocupar aproximadamente 1,21 GB, puede desplegarse en un Mac con memoria unificada para generar embeddings de consultas y pasajes en pipelines de generacion aumentada.
- Deduplicacion y agrupamiento de contenido: los embeddings permiten detectar near-duplicates en grandes colecciones de texto e imagenes mediante distancia coseno, usando las dimensiones truncadas a 128 o 256 para acelerar el calculo.
- Clasificacion zero-shot por similitud: comparando el embedding de un elemento con embeddings de etiquetas descriptivas se pueden construir clasificadores sin entrenamiento adicional, util para moderacion o triaje de contenido.
- Motores de recomendacion basados en contenido: los vectores de items (texto, imagen, audio) permiten calcular afinidades y generar recomendaciones sin depender de senales colaborativas.
- Indexacion de archivos personales en macOS: integrable en aplicaciones locales que necesiten busqueda semantica sobre fotos, notas de voz y documentos, aprovechando la aceleracion MLX en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el pack no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark. Tampoco se trata de un resultado MTEB.

## Requisitos de hardware

- VRAM/memoria: el checkpoint completo ocupa aproximadamente 1,21 GB en disco; en inferencia, la memoria necesaria depende de la longitud de secuencia y del lote, y el autor senala que los limites practicos de contexto dependen de la memoria unificada del sistema.
- GPU recomendadas: hardware Apple Silicon con soporte MLX; no se documentan requisitos para A100, H100 ni RTX 4090, ya que el formato es MLX y no CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; el tamano del artefacto (1,21 GB) es compatible con configuraciones modestas de Mac.
- Despliegue: runtime de embeddings MLX, cargado mediante `mlx_vlm.embedding_loader.load_embedding_model` con una build de mlx-vlm que incluya `embedding_gemma2`. No se soportan vLLM, llama.cpp, Ollama ni TGI con estos pesos. AX Engine no esta establecido por falta de manifest nativo validado.
- Precision de activaciones: mantener en BF16 o FP32; no convertir el modelo a float16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-EmbeddingGemma-2-MLX-AXQ-MXFP4 | 744,37 M | 262.144 tokens | MLX Safetensors (BPW 12,61) | Apache 2.0 | Cuantizacion mixta AXQ; vision y audio en BF16; solo Apple Silicon |
| AX-EmbeddingGemma-2-MLX-AXQ-MXFP8 (hermano) | 744,37 M | 262.144 tokens | MLX Safetensors | Apache 2.0 | Misma politica de roles AXQ en el otro formato de bloque MLX; vision y audio en BF16 |
| google/embeddinggemma-2 (base) | 744,37 M | 262.144 tokens | BF16 (formato original) | Apache 2.0 | Modelo de referencia sin cuantizar; sirve para comparar fidelidad |

No se dispone de datos de rendimiento comparado (MTEB u otros) en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- El autor etiqueta el pack como evidencia de desarrollo, no como certificado de calidad; no publica evidencia de calidad medida, contexto largo, velocidad de kernel ni velocidad MTP.
- No incluye manifest nativo validado de AX Engine, por lo que la ejecucion en AX Engine no esta establecida; los campos de AX Engine en `axquant_runtime.json` describen un contrato de compatibilidad previsto, no evidencia observada.
- Los vectores generados no son intercambiables con los de otra precision: es necesario reconstruir los indices de recuperacion con este checkpoint.
- No convertir el modelo a float16; usar BF16 o FP32 en activaciones.
- Tras truncar embeddings Matryoshka hay que renormallizar.
- El pack sera reconstruido con una version mejorada de AXQuant y reemplazado como nueva revision; se recomienda fijar un commit concreto en despliegues reproducibles.
- No contiene pesos PyTorch ni GGUF, lo que limita su uso fuera del ecosistema MLX/Apple Silicon.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calidad de recuperacion depende de la fidelidad de los embeddings y no hay benchmarks publicados que la cuantifiquen.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un pack de desarrollo sin evidencia de calidad, se recomienda evaluacion propia antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/google/embeddinggemma-2/tree/914f7f89142e33e77833254d9c9b90c3cef7303b
- Hermano MXFP8: https://huggingface.co/AutomatosX/AX-EmbeddingGemma-2-MLX-AXQ-MXFP8
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog
