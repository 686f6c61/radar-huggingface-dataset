# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura transformer decoder-only de Qwen2.5 y se ha especializado en razonamiento multi-salto (multi-hop) mediante entrenamiento sobre 2.000 preguntas del conjunto MuSiQue, con respuestas del profesor gpt-oss-120b reescritas bajo una instruccion afinada por Claude Opus 5.5 con una tecnica denominada Surprisal-Guided Rewriting (SGR).

La propuesta central es mejorar la capacidad de un modelo pequeno (1.500 millones de parametros) para resolver preguntas que requieren encadenar varios pasos de razonamiento y combinar informacion de distintas fuentes. La reescritura SGR busca acercar las soluciones del profesor al estilo que el propio modelo base generaria, lo que facilita la destilacion y reduce la brecha de distribucion entre profesor y alumno.

El modelo es relevante para quienes investigan destilacion de conocimiento, razonamiento multi-hop y tecnicas de curacion de datos, ya que documenta un pipeline concreto (dataset, semilla de entrenamiento, checkpoints por epoca) sobre una base pequena y de licencia permisiva. Su tamano reducido lo hace viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a GGUF/AWQ con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por query/key/value, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No se trata de un modelo de mezcla de expertos ni hibrido, sino de un denso de 1.500 millones de parametros.

El ajuste fino se realizo sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos. Las soluciones del profesor gpt-oss-120b se reescribieron con una instruccion afinada por Claude Opus 5.5 aplicando Surprisal-Guided Rewriting (SGR), que orienta la reescritura hacia las secuencias que el propio alumno (Qwen2.5-1.5B) encontraria mas probables, reduciendo el desajuste entre las distribuciones del profesor y del estudiante. El entrenamiento se ejecuto durante tres epocas con semilla 3407; el repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda epoca. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-hop: encadenar varios pasos para responder preguntas que combinan informacion de distintas fuentes.
- Razonamiento matematico basico (evaluado en MATH).
- Generacion de codigo (evaluado en MBPP).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de sentido comun y cientifico (evaluado en ARC-Challenge).
- Capacidades heredadas de Qwen2.5-1.5B-Instruct: tool calling y function calling, aunque no se documenta explicitamente su conservacion tras el fine-tune.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Preguntas y respuestas multi-hop sobre documentacion tecnica: el modelo puede encadenar la busqueda de varios fragmentos y sintetizar una respuesta combinando hechos de distintas secciones, aprovechando su especializacion en MuSiQue.
- Destilacion de conocimiento en investigacion: sirve como alumno de referencia para estudiar el impacto de tecnicas de reescritura (SGR) sobre el rendimiento de modelos pequenos.
- Prototipado de pipelines RAG en local: con 1.500 millones de parametros cabe en GPUs de consumo, lo que permite iterar rapidamente sobre sistemas de recuperacion aumentada sin coste de API.
- Evaluacion de tecnicas de curacion de datos: el repositorio incluye checkpoints por epoca y el dataset de reescrituras, lo que facilita reproducir y comparar experimentos.
- Tareas de razonamiento matematico de nivel escolar en ingles: util para asistentes educativos que resuelven problemas paso a paso.
- Generacion de codigo en entornos con recursos limitados: puede integrarse en editores o scripts locales para autocompletado y resolucion de problemas sencillos (MBPP).
- Clasificacion y respuesta a instrucciones en ingles dentro de agentes ligeros: su tamano permite desplegarlo en el borde o en contenedores pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 47,4 |
| MuSiQue (exact match) | 38,3 |
| MATH (accuracy) | 34,7 |
| IFEval (accuracy) | 33,9 |
| ARC-Challenge (accuracy) | 68,0 |
| MBPP (pass rate) | 40,1 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 4-5 GB en total).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para FP16; A100, H100 o L40S para despliegue por lotes de alta concurrencia.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4070 y superiores, e incluso en GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), Text Generation Inference (TGI).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS | 1.543 M | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.543 M | no disponible | apache-2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.240 M | no disponible | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | 2.600 M | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- El ajuste fino se limita a 2.000 preguntas de MuSiQue, por lo que puede sobreajustarse al formato y dominio de ese conjunto y degradar capacidades generales del modelo base.
- Riesgo de alucinacion en preguntas multi-hop cuando la informacion no esta en el contexto o requiere conocimiento externo no visto en entrenamiento.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio pesa 9,3 GB e incluye multiples checkpoints (epocas 1 y 2), lo que puede complicar el despliegue si solo se necesita un conjunto de pesos.
- No se especifican la longitud de contexto efectiva ni el soporte de tool calling tras el fine-tune; conviene validarlos antes de usarlo en produccion.
- La fecha de creacion indicada (2026) debe tratarse con cautela; verificar la procedencia y reproducibilidad del pipeline antes de confiar en los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MuSiQue (referencia): no disponible en la informacion proporcionada
- Paper de MuSiQue: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
