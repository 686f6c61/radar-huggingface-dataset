# Cat427/prismatic-beam

## Resumen

Prismatic Beam es un modelo de lenguaje de tipo decoder-only transformer de aproximadamente 105,4 millones de parametros, desarrollado por el usuario independiente Cat427 como parte de la familia "Prismatic". Se trata de un modelo entrenado desde cero sobre el corpus TinyStories, un conjunto de cuentos infantiles sinteticos en ingles generado con GPT-4, y su unico proposito es generar historias cortas coherentes a partir de una frase inicial. No es un asistente conversacional, no sigue instrucciones y carece de conocimiento general del mundo.

La relevancia del modelo es fundamentalmente experimental y educativa: demuestra que un transformer de escala reducida, entrenado en una unica GPU de consumo (una RTX 5070 Ti de 16 GB) durante aproximadamente 10.000 pasos, puede producir texto gramaticalmente correcto y narrativamente coherente en un dominio muy restringido. La version publicada es la v0.1.0, con una perdida de validacion de 1,181 tras haber procesado 328 millones de tokens.

El modelo emplea una arquitectura pre-norm con RMSNorm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU y embeddings de entrada y salida compartidos. Su ventana de contexto es de 512 tokens y su vocabulario de 8.192 tokens (BPE a nivel de byte, entrenado sobre el propio dataset). La licencia es CDLA-Sharing-1.0, heredada del conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 111.695.616 (segun safetensors); 105,4M indicados en la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors sin cuantizar) |
| Idiomas soportados | Ingles |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con normalizacion previa a cada subcapa (pre-norm), 14 capas, una anchura oculta de 768 y 12 cabezas de atencion. Utiliza RMSNorm en lugar de LayerNorm, embeddings posicionales rotatorios (RoPE) para codificar la posicion, una MLP con activacion SwiGLU y embeddings de entrada y salida compartidos (tied embeddings). El vocabulario es de 8.192 tokens, con un tokenizador BPE a nivel de byte entrenado especificamente sobre el corpus TinyStories.

El entrenamiento se realizo sobre el fichero `TinyStoriesV2-GPT4-train.txt` del dataset roneneldan/TinyStories, que con este tokenizador supone aproximadamente 540 millones de tokens; el 0,5% final se reservo para validacion. Se uso el optimizador AdamW (beta 0,9/0,95, weight decay 0,1), una tasa de aprendizaje maxima de 0,0004 con warmup y decaimiento coseno hasta el 10%, recorte de gradiente de 1,0 y autocast en bf16. El lote era de 64 secuencias de 512 tokens (32.768 tokens por paso) y se planificaron 30.000 pasos, de los cuales la version publicada corresponde al paso 10.000. Todo el entrenamiento se ejecuto en una unica NVIDIA RTX 5070 Ti de 16 GB. No se menciona el uso de RLHF, DPO ni ningun tipo de ajuste por preferencias.

## Capacidades

- Generacion de texto narrativo corto en ingles: cuentos infantiles sencillos con personajes, dialogos y una estructura narrativa basica.
- Continuacion de texto a partir de un prompt breve (por ejemplo, "Once upon a time" o "Tom was sad because").
- Coherencia local a nivel de frase y parrafo dentro de un dominio muy acotado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision o audio.
- Multilingue: solo ingles; no se ha entrenado con otros idiomas.
- No sigue instrucciones ni mantiene conversaciones: es un modelo de continuacion de texto, no un asistente.

## Casos de uso

- Experimentacion educativa sobre entrenamiento de LLM: sirve para estudiar el comportamiento de un transformer pequeno entrenado desde cero, con codigo de entrenamiento incluido en el propio repositorio (`prismatic.py` con funciones `prep`, `train` y `chat`).
- Generacion de cuentos infantiles sinteticos: el modelo produce historias cortas y sencillas en ingles adecuadas como material de prueba o para generar datos sinteticos de dominio restringido.
- Pruebas de pipelines de inferencia: por su tamano reducido (0,4 GB de pesos), es util para validar flujos de carga de safetensors, tokenizacion y muestreo en entornos de desarrollo.
- Reproduccion de experimentos de scaling en TinyStories: permite comparar curvas de perdida y calidad de generacion frente a otros modelos entrenados con el mismo corpus.
- Generacion de datos de aumento para tareas de NLP sencillas: puede producir texto de dominio infantil para pruebas de clasificacion o etiquetado en entornos controlados.
- Demostracion de entrenamiento en hardware de consumo: sirve como referencia de que un modelo de ~100M de parametros puede entrenarse en una GPU de 16 GB, util para talleres y cursos practicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de validacion de la version v0.1.0 (1,181 en el paso 10.000, tras 328 millones de tokens vistos), medida sobre 128 ventanas fijas de texto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) los 111,7M de parametros ocupan aproximadamente 0,45 GB; en bf16/fp16, unos 0,22 GB. Con overhead de activaciones y contexto de 512 tokens, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; el modelo se entreno en una RTX 5070 Ti de 16 GB, pero para inferencia basta con hardware mucho mas modesto (GTX 1650, RTX 3050, etc.).
- Cabe en cualquier GPU de consumo actual e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el repositorio proporciona codigo PyTorch propio (`prismatic.py`) con carga via `safetensors` y `huggingface_hub`. No se proporcionan pesos en formato GGUF, por lo que no hay soporte directo para llama.cpp u Ollama sin conversion previa. Tampoco se documenta integracion con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prismatic Beam (v0.1.0) | ~105-112M | 512 | TinyStories desde cero | CDLA-Sharing-1.0 | Hugging Face (Cat427/prismatic-beam) |
| Modelos TinyStories de referencia (p. ej. variantes de ~1M-30M) | Variable | Variable | TinyStories | Variable | Repositorios academicos |
| GPT-2 small | 124M | 1.024 | WebText | MIT (pesos OpenAI) | Hugging Face |
| SmolLM-135M | 135M | 2.048 | FineWeb-Edu y otros | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de rendimiento con estos modelos. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con cuentos infantiles sinteticos: su vocabulario y conocimiento del mundo estan limitados a ese dominio.
- No es un asistente: no sigue instrucciones, no responde preguntas y no mantiene conversaciones.
- Riesgo alto de incoherencia narrativa: puede perder el hilo de los personajes, contradecirse o repetirse, tal como advierte el propio autor.
- No apto para uso en produccion ni para aplicaciones del mundo real mas alla de la experimentacion.
- Solo ingles; no hay soporte multilingue.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos.
- La licencia CDLA-Sharing-1.0 impone condiciones de comparticion; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- No se han publicado evaluaciones de sesgos ni de seguridad; al entrenarse con datos sinteticos generados por GPT-4, puede heredar sesgos presentes en ese corpus.
- Posible riesgo de alucinacion narrativa (hechos inventados dentro de las historias), aunque en este dominio es esperable y no constituye un fallo funcional.
- La model card indica 105,4M de parametros mientras que los safetensors reportan 111.695.616; la discrepancia no se explica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cat427/prismatic-beam
- Dataset de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Codigo de entrenamiento e inferencia: `prismatic.py` incluido en el repositorio del modelo.
