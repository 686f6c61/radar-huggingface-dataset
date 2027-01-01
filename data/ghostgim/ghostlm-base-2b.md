# Ghostgim/GhostLM-base-2b

## Resumen

GhostLM base-2b es un modelo de lenguaje causal decoder-only entrenado desde cero en PyTorch por el desarrollador Ghostgim (GitHub: joemunene-by). Se trata del checkpoint base del proyecto GhostLM, orientado al ambito de la ciberseguridad, aunque esta version concreta se preentreno sobre texto general de web, matematicas y conocimiento. No ha recibido ajuste por instrucciones, ajuste conversacional ni alineamiento: solo predice el siguiente token.

A pesar del sufijo "2b" del nombre del repositorio, el modelo tiene 348,8 millones de parametros entrenables (397,5 millones contando los pesos del Hub), segun los metadatos de la model card. Emplea una arquitectura transformer moderna con atencion de consulta agrupada (GQA), RoPE, SwiGLU, RMSNorm con QK-norm, una compuerta sigmoide de atencion por cabeza, residual de valor en la primera capa y mascara de atencion intradocumento. La longitud de contexto es de 1024 tokens.

Su relevancia es fundamentalmente investigadora: demuestra el entrenamiento completo de un modelo desde cero en una unica GPU Tesla T4 gratuita, en fragmentos aprovechando los limites de sesion, con unos 7,9 mil millones de tokens procesados. Es un recurso de referencia para estudiar arquitecturas pequenas y como base para ajuste posterior, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GQA, RoPE, SwiGLU, RMSNorm + QK-norm) |
| Parametros totales | 348,8 M entrenables (397,5 M segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

Detalles adicionales de arquitectura: 30 capas, dimension del modelo 960, 15 cabezas de consulta y 5 de clave/valor, dimension de feed-forward 3936, vocabulario 50264, RoPE con base 10000, dropout 0,0 y uso de bias. El tokenizador es BPE de GPT-2 via tiktoken (50257 tokens) mas 7 tokens especiales: `<|ghost_bos|>`, `<|ghost_eos|>`, `<|ghost_pad|>`, `<|ghost_unk|>`, `<|ghost_user|>`, `<|ghost_assistant|>` y `<|ghost_end|>`.

## Arquitectura y entrenamiento

El modelo es un transformer causal de 30 capas y dimension 960 con atencion de consulta agrupada (15 cabezas de query, 5 de key/value), RoPE como codificacion posicional, activacion SwiGLU en el bloque feed-forward (dimension 3936) y normalizacion RMSNorm complementada con QK-norm sobre queries y keys por cabeza. Incorpora tres innovaciones tecnicas: una compuerta sigmoide de atencion por cabeza, un residual de valor en la primera capa y enmascaramiento de atencion intradocumento para evitar la contaminacion entre documentos durante el preentrenamiento.

El entrenamiento consistio en modelado de lenguaje causal (prediccion del siguiente token) durante 30000 pasos con un tamano de lote efectivo de 262144 tokens por paso (lote 4, acumulacion de gradiente 64, contexto 1024), lo que supone unos 7,9 mil millones de tokens vistos. El corpus fue una mezcla curricular de aproximadamente 2 mil millones de tokens de web general, web diversa, matematicas y conocimiento, por lo que se recorrio varias veces bajo ponderacion curricular. Se uso el optimizador normuon (Muon con normalizacion por neurona en matrices ocultas y AdamW en embeddings, normalizaciones y biases), con tasa de aprendizaje 3e-4, weight decay 0,1 y recorte de gradiente 1,0. El calendario fue warmup-stable-decay (2000 pasos de warmup y decaimiento lineal final del 20 por ciento hasta 1e-5), con precision float16, gradient scaler y gradient checkpointing activado. Todo el computo se ejecuto en una unica GPU Tesla T4.

## Capacidades

- Generacion de texto en ingles mediante predicion autoregresiva del siguiente token (modelo base, sin instrucciones).
- Razonamiento y conocimiento elemental: obtiene precision por encima del azar en conjuntos de opcion multiple (OpenBookQA, ARC-Challenge, SecQA), aunque con margenes modestos.
- Conocimiento de ciberseguridad basico: 52,4 por ciento de precision en SecQA sin ajuste especifico, la mejor marca de sus benchmarks.
- Codigo y matematicas: solo capacidades muy basicas; la numerancia matematica templada queda por debajo del azar.
- Multilingue: no; el modelo es solo en ingles.
- Tool calling / function calling: no soportado (no hay ajuste por instrucciones ni plantilla de herramientas).
- Agentes y razonamiento multi-paso: no disponible; al ser un modelo base sin alineamiento, no es adecuado para flujos agenticos.
- Tokens especiales de conversacion definidos en el tokenizador (`<|ghost_user|>`, `<|ghost_assistant|>`, etc.), aunque el modelo no esta ajustado para seguirlos como formato de chat.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision y audio: no soportados (modelo de texto puro).

## Casos de uso

- Investigacion de modelos pequenos entrenados desde cero: el modelo sirve como referencia reproducible para estudiar el impacto de GQA, QK-norm, compuerta de atencion y mascara intradocumento en modelos de ~350 M de parametros; el codigo y las recetas (optimizador normuon, warmup-stable-decay) estan publicos.
- Punto de partida para ajuste fino en ciberseguridad: al tener una base preentrenada y una licencia Apache 2.0 permisiva, se puede continuar el entrenamiento con corpus de seguridad (CVEs, documentacion de vulnerabilidades) para evaluar en SecQA y tareas similares; los 52,4 por ciento base ofrecen una referencia inicial.
- Experimentos academicos de cuantizacion y eficiencia: con 348,8 M de parametros y pesos en float32, es un banco de pruebas manejable para medir cuantizacion a FP16/BF16/INT8, latencia en hardware modesto y consumo de memoria.
- Docencia y formacion en LLM: el codigo minimo de carga (configuracion explicita y `load_state_dict`) y el tokenizador offline permiten ilustrar como se construye, entrena y despliega un transformer causal completo en una sola GPU T4.
- Generacion de texto en exploracion offline: el tokenizador BPE de GPT-2 incluido en el repositorio permite cargar el modelo sin conexion, util para demos locales de generacion y para comparar decodificacion (greedy, top-k, top-p) con un modelo pequeno.
- Base para estudios de alineamiento comparado: al no estar ajustado, permite aplicar tecnicas de SFT/RLHF/DPO y medir la ganancia frente a un modelo base controlado, partiendo de una perplexidad de validacion conocida (47,7).
- Evaluacion de agentes y tool calling solo como linea base: se puede documentar la degradacion de un modelo sin ajuste por instrucciones en tareas agenticas, algo util para estudios comparativos.

## Benchmarks y rendimiento

Perplexidad en validacion mantenida en el paso final: 3,8658, aproximadamente 47,7 de perplexidad.

Precision zero-shot en opcion multiple con puntuacion de texto sin sesgo (log-probabilidad del texto de cada opcion promediada sobre 4 permutaciones del orden de respuestas; 25 por ciento equivale a azar):

| Benchmark | Preguntas | Precision | IC 95% |
|---|---:|---:|---:|
| ARC-Easy | 2365 | 25,6% | 24,0-27,1 |
| ARC-Challenge | 1165 | 28,2% | 26,0-30,5 |
| OpenBookQA | 500 | 30,9% | 27,4-34,6 |
| SecQA (ciberseguridad) | 210 | 52,4% | 46,5-58,1 |
| Numerancia matematica (plantillada) | 150 | 22,5% | 16,2-29,3 |

ARC-Challenge, OpenBookQA y SecQA superan el azar; ARC-Easy y la prueba de matematicas no. La generacion libre es fluida pero frecuentemente carece de exactitud factual y tiende a repetirse, tal como corresponde a un modelo base sin ajuste. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 348,8 M de parametros en float32, los pesos ocupan unos 1,4 GB (el repositorio pesa 1,6 GB); la KV cache con contexto 1024 es pequena (5 cabezas KV, 30 capas, dimension por cabeza 64), del orden de decenas de MB. En FP16 los pesos rondarian los 0,7 GB.
- GPU recomendadas: el modelo se entreno en una Tesla T4, por lo que cualquier GPU con al menos 4 GB de VRAM deberia cargarlo en float32 y bastante menos en FP16. GPUs de gama alta (A100, H100, RTX 4090) no son necesarias; sobran para este tamano.
- Compatibilidad con consumer GPU: si cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 (relativo a memoria), e incluso en integradas con suficiente memoria si se cuantiza o se usa FP16.
- Opciones de despliegue: al ser una arquitectura propia, no se carga con `transformers` AutoModel; se usa el paquete `ghostlm` del repositorio de GitHub junto con `safetensors`. Para decodificacion rapida se puede activar `use_flash_attention=True` si hay soporte de FlashAttention. La cuantizacion a GGUF/llama.cpp no esta disponible de serie.
- Latencia y throughput estimados: no disponible en la informacion publicada; el entrenamiento se ejecuto en T4 en fragmentos, lo que da una referencia cualitativa de que el modelo es ligero, pero no hay cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GhostLM base-2b | 348,8 M | 1024 | Base preentrenado desde cero, orientado a ciberseguridad | Apache 2.0 | Hugging Face + codigo en GitHub |
| GPT-2 small (referencia clasica) | 124 M | 1024 | Base preentrenado (web) | MIT (segun publicacion) | Hugging Face |
| Pythia-410M | 410 M | 2048 | Base preentrenado (The Pile) | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 | Base/instruido | Apache 2.0 | Hugging Face |

Los modelos comparables de la misma categoria (modelos base pequenos de ~100-400 M) son plenamente conocidos y disponibles, con contextos mayores (2048) y datos de entrenamiento mas amplios en el caso de Pythia y SmolLM; no se dispone de cifras de benchmark de esos modelos en la informacion proporcionada para hacer una comparativa cuantitativa, por lo que solo se indica la diferencia en parametros y contexto. GhostLM destaca por su enfoque de ciberseguridad y su receta de entrenamiento reproducible en hardware gratuito.

## Limitaciones y advertencias

- No es un modelo alineado: no tiene ajuste por instrucciones, ajuste conversacional ni seguridad. Puede generar texto incorrecto, sesgado o inseguro.
- La exactitud factual es limitada: preentrenado con unos 7,9 mil millones de tokens y corpus de ~2 mil millones, con un modelo de 348,8 M, la generacion libre es fluida pero frecuentemente erratica y propensa a la repeticion.
- Solo ingles: no soporta otros idiomas, incluido el castellano.
- Contexto corto: 1024 tokens maximos, suficiente para tareas pequenas pero insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion alto en generacion libre, tal como reconoce la propia model card.
- Licencia Apache 2.0 con condiciones: permite uso comercial y modificacion, pero conviene verificar la exigencia de atribucion y conservar el aviso de licencia; no obstante, la model card desaconseja explicitamente su uso en produccion, en decisiones que afecten a personas o como fuente de consejos de seguridad sin revision experta.
- Carga fuera del ecosistema estandar: al ser una arquitectura custom, requiere el paquete `ghostlm` y no funciona con AutoModel de `transformers`; la integracion con servidores de inferencia tipo vLLM, TGI, Ollama o llama.cpp no esta garantizada de serie.
- Pesos en float32: el repo ocupa 1,6 GB, mas peso del necesario frente a una version FP16, y el tokenizador depende de tiktoken con cache local.
- Los benchmarks muestran rendimiento debil (cercano al azar en ARC-Easy y matematicas), lo que limita su utilidad fuera de investigacion y ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ghostgim/GhostLM-base-2b
- Codigo del modelo en GitHub: https://github.com/joemunene-by/GhostLM
- No se han encontrado papers, blogs, demos ni otros enlaces adicionales en la informacion proporcionada.
