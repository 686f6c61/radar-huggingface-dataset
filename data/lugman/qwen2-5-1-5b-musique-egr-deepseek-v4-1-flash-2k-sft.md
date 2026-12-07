# lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Qwen2 de 1.500 millones de parametros y se ha entrenado sobre 2.000 preguntas de razonamiento multi-salto del dataset MuSiQue (2 y 3 saltos), cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solucion en el estilo de las respuestas propias del estudiante a la misma tarea.

El objetivo es especializar un modelo pequeno en razonamiento multi-hop sobre texto: responder preguntas que requieren encadenar evidencias de varios pasajes. Es relevante para quienes investigan destilacion de modelos grandes a pequenos y para quienes necesitan un modelo ligero de 1,5B con licencia Apache 2.0 desplegable en hardware modesto. El contexto nativo de la familia Qwen2.5 es de 32.768 tokens, aunque la model card no documenta cambios en este aspecto.

El repositorio ocupa 9,3 GB e incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres epocas de entrenamiento. La semilla de entrenamiento fue 3407. Solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no modificada segun la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en el repo) |
| Idiomas soportados | ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1.543.714.304 parametros, heredado de Qwen2.5-1.5B-Instruct. No se documentan cambios arquitectonicos respecto al modelo base. El entrenamiento es un ajuste fino supervisado (SFT) sobre 2.000 preguntas de MuSiQue (2 y 3 saltos) con soluciones reescritas por DeepSeek v4.1 Flash aplicando Exemplar-Guided Rewriting: cada solucion docente se reescribe imitando el estilo de las respuestas del propio estudiante a la misma tarea, una variante de destilacion con ejemplos guia. Se realizaron tres epocas (semilla 3407) y se publican los checkpoints intermedios de las epocas 1 y 2. No se menciona RLHF ni DPO, ni el numero de tokens de entrenamiento mas alla de las 2.000 preguntas. El dataset de entrenamiento es `lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites`, configuracion `egr`.

## Capacidades

- Generacion de texto y respuestas conversacionales (pipeline text-generation, tag conversational).
- Razonamiento multi-hop: especializado en encadenar evidencias de varios pasajes para responder preguntas de 2 y 3 saltos.
- Razonamiento matematico basico (evaluado en MATH).
- Generacion de codigo (evaluado en MBPP).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento de sentido comun y cientifico basico (evaluado en ARC-Challenge).
- Soporte multilingue: limitado al ingles segun la model card.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente o multi-step tool use: no documentadas.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Preguntas y respuestas sobre documentacion tecnica: el modelo puede encadenar informacion de varias secciones de un manual para responder consultas que requieren combinar dos o tres fragmentos, aprovechando su entrenamiento especifico en multi-hop.
- Investigacion sobre destilacion de modelos: util como referencia reproducible para estudiar el efecto de Exemplar-Guided Rewriting al transferir soluciones de un modelo grande (DeepSeek v4.1 Flash) a uno pequeno.
- Extraccion de respuestas en pipelines RAG ligeros: con 1,5B de parametros cabe en GPUs de consumo, por lo que sirve como generador final en sistemas de recuperacion aumentada donde el coste por consulta es critico.
- Evaluacion comparativa de checkpoints: las ramas `epoch-1` y `epoch-2` permiten analizar la evolucion del rendimiento entre epocas en tareas de razonamiento.
- Filtrado y anotacion de datasets: el modelo puede responder preguntas de verificacion sobre pares de pasajes para preetiquetar datos de entrenamiento de mayor tamano.
- Prototipado rapido en entornos con recursos limitados: al ser Apache 2.0 y de 1,5B, se puede desplegar en una unica GPU consumer para demos y pruebas de concepto de asistentes documentales en ingles.
- Educacion y tutoria automatizada: responder preguntas de comprension lectora que exigen sintetizar varias fuentes, con la advertencia de que la precision es limitada (F1 de 43,5 en MuSiQue).

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 43,5 |
| MuSiQue (exact match) | 35,1 |
| MATH (accuracy) | 36,3 |
| IFEval (accuracy) | 33,3 |
| ARC-Challenge (accuracy) | 65,4 |
| MBPP (pass rate) | 37,9 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en los mismos benchmarks dentro de la informacion disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 3,1 GB solo para pesos (1,54B x 2 bytes), mas overhead de activaciones y cache KV; en la practica unos 4-5 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); tambien cabe en llama.cpp, Ollama o vLLM si se generan pesos GGUF o se usa el modelo base convertido, aunque el repo solo publica safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT | 1,54B | 32.768 | Apache 2.0 | Especializado en multi-hop; MuSiQue F1 43,5 |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | 32.768 | Apache 2.0 | Uso general; resultados en MuSiQue no disponibles en esta ficha |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Mayor capacidad general, requiere mas VRAM |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 | Apache 2.0 | Alternativa ligera de uso general, contexto menor |

Los datos de Qwen2.5-3B-Instruct y SmolLM2 se incluyen como referencia de categoria; no se dispone de resultados comparables en los benchmarks de esta ficha para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Rendimiento limitado: exact match de 35,1 y F1 de 43,5 en MuSiQue, y 33,3 en IFEval, lo que indica margen de error considerable en produccion.
- Riesgo de alucinacion: como todo modelo generativo de 1,5B, puede inventar hechos al encadenar evidencias, especialmente en preguntas de 3 saltos.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de los datos de destilacion de DeepSeek v4.1 Flash.
- Idioma: solo declara ingles; su uso en castellano no esta validado y probablemente degrade.
- Contexto: aunque la familia soporta 32.768 tokens, el entrenamiento se limita a 2.000 preguntas de MuSiQue y no se documenta el uso de contextos largos durante el SFT.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del modelo base y de los datos de destilacion.
- Checkpoints intermedios: las ramas `epoch-1` y `epoch-2` no son el checkpoint final; hay que asegurarse de cargar la revision correcta.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek-V4.1-Flash-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MuSiQue (referencia del benchmark): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
