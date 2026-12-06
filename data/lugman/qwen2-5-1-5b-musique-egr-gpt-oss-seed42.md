# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-Seed42

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-Seed42 es un ajuste fino supervisado de Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo parte de la base instructiva de 1.540 millones de parametros de Qwen y se entrena sobre 2.000 preguntas multi-salto del dataset MuSiQue (de 2 y 3 saltos), cuyas soluciones del profesor fueron reescritas por gpt-oss-120b mediante una tecnica denominada Exemplar-Guided Rewriting (EGR): cada solucion se reformula imitando el estilo de las respuestas propias del estudiante a la misma tarea.

La relevancia del modelo es experimental y metodologica: no busca competir como modelo generalista, sino medir si la reescritura guiada por ejemplos de las soluciones del profesor mejora el rendimiento del estudiante en razonamiento multi-salto. Se publica con semilla 42 y ramas `epoch-1` y `epoch-2` con los pesos intermedios de un entrenamiento de tres epocas, lo que facilita reproducir el estudio.

Arquitectura transformer decoder-only de Qwen2.5, 1.540 millones de parametros, licencia Apache 2.0 y ventana de contexto nativa de 32.768 tokens heredada de la base (no confirmada en la model card). El modelo esta etiquetado solo en ingles y su tamano reducido permite desplegarlo en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no se especifica si LoRA u otro esquema; la model card solo indica fine-tuning) de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion por causalidad estandar, RoPE y normalizacion RMSNorm, propio de la familia Qwen2.5. No incorpora innovaciones arquitectonicas respecto a la base: el interes esta en el procedimiento de datos.

El entrenamiento usa 2.000 preguntas de MuSiQue con 2 y 3 saltos de razonamiento. Las soluciones del profesor (generadas por gpt-oss-120b) se reescriben con Exemplar-Guided Rewriting: se toman respuestas del propio estudiante a la misma tarea como ejemplos de estilo y se reformulan las soluciones del profesor para que coincidan con ese registro. Se entrenan tres epocas con semilla 42, y se publican los pesos tras la primera y la segunda epoca en las ramas `epoch-1` y `epoch-2`. No se documentan datos de RLHF, DPO ni preferencias; es entrenamiento supervisado sobre pares pregunta-respuesta reescritos.

## Capacidades

- Generacion de texto y respuesta a preguntas, especialmente preguntas multi-salto que requieren encadenar evidencia de varios pasajes.
- Razonamiento multi-hop: el entrenamiento especifico en MuSiQue (2 y 3 saltos) orienta al modelo a descomponer preguntas y combinar hechos.
- Razonamiento matematico basico: se reporta una puntuacion de 34,3 en MATH, propia de un modelo de 1,5 B ajustado.
- Generacion de codigo limitada: 34,5 de pass rate en MBPP, coherente con el tamano del modelo.
- Seguimiento de instrucciones: 31,5 de accuracy en IFEval, moderado para su escala.
- Conocimiento general: 62,9 de accuracy en ARC-Challenge.
- Capacidades conversacionales heredadas de la base instructiva de Qwen2.5.
- Tool calling y function calling: no documentado en la model card; la base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento multi-hop, sin evaluacion especifica de agentes.
- Capacidades multilingues: limitadas al ingles declarado; el resto de idiomas de la base no se ha evaluado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Preguntas multi-salto sobre documentacion tecnica: el modelo puede encadenar informacion de varios fragmentos de un corpus (por ejemplo, manuales de API) para responder preguntas que requieren combinar dos o tres hechos, que es exactamente el regimen de entrenamiento.
- Extraccion de respuestas en pipelines RAG: con 1,54 B de parametros y contexto de 32.768 tokens, es viable como generador final en un sistema de recuperacion aumentada que necesite sintetizar evidencia de varios pasajes recuperados.
- Prototipado rapido de asistentes conversacionales en ingles: al caber en GPU de consumo, permite iterar sobre prompts y flujos conversacionales sin coste de infraestructura dedicada.
- Evaluacion de tecnicas de destilacion y reescritura de datos: el modelo sirve como referencia reproducible (semilla 42, ramas por epoca) para estudiar el efecto de EGR frente a ajuste fino estandar sobre los mismos datos.
- Clasificacion y respuesta extractiva en entornos con restricciones de latencia: su tamano permite inferencia por debajo de decenas de milisegundos por token en GPU modernas, adecuado para tareas de respuesta corta en lote.
- Filtrado y enriquecimiento de datasets: puede usarse para reformular pares pregunta-respuesta o generar variantes estilisticas en la construccion de corpus de entrenamiento, dado el enfasis del entrenamiento en reescritura de estilo.
- Educacion y tutoria automatizada en ingles: puede resolver problemas de varios pasos con explicaciones encadenadas, aunque con fiabilidad limitada por su escala.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 44,9 |
| MuSiQue | Exact match | 35,9 |
| MATH | Accuracy | 34,3 |
| IFEval | Accuracy | 31,5 |
| ARC-Challenge | Accuracy | 62,9 |
| MBPP | Pass rate | 34,5 |

No se han publicado resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otras variantes en la informacion disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste EGR.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: unos 3,1 GB solo para pesos; con cache KV para 32.768 tokens, entre 6 y 10 GB segun lote y longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, unos 0,9 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y servicio de baja concurrencia.
- GPU de consumo: cabe holgadamente en cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) en fp16; en cuantizacion 4 bits podria ejecutarse en GPUs con 4-6 GB, previa conversion a GGUF.
- Opciones de despliegue: transformers, vLLM, Text Generation Inference (el modelo lleva la etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en A100/H100 y suficiente para uso interactivo en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-Seed42 | 1,54 B | 32.768 (heredado, no confirmado) | Apache 2.0 | Ajuste fino especializado en MuSiQue con EGR |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | Modelo base; sin scores publicados en esta ficha para comparar |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 | Variante base no instructiva |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | Alternativa de escala similar con contexto mayor y licencia mas restrictiva |

No se dispone de datos de rendimiento del modelo base ni de las alternativas en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se limita a 2.000 preguntas de MuSiQue; puede degradar capacidades generales de la base fuera de ese dominio.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior al de la base.
- Riesgo de alucinacion: con 1,54 B de parametros y entrenamiento supervisado sin RLHF, la fiabilidad factual en preguntas abiertas es limitada; los scores de MuSiQue (35,9 de exact match) indican que falla en aproximadamente dos de cada tres preguntas.
- Seguimiento de instrucciones moderado (31,5 en IFEval): no es adecuado para tareas que exijan cumplimiento estricto de formatos complejos.
- Sin datos de sesgos: no se documenta ninguna evaluacion de sesgo, toxicidad o seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar los terminos de la base Qwen2.5 (tambien Apache 2.0).
- Riesgo de sobreajuste al estilo: la reescritura EGR puede hacer que el modelo reproduzca el registro de las respuestas del profesor en lugar de razonar de forma generalizable.
- Repositorio de 9,3 GB con ramas adicionales (`epoch-1`, `epoch-2`): conviene descargar solo la revision necesaria.
- Fecha de creacion futura (2026-12-03) en los metadatos: tratar con cautela la trazabilidad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MuSiQue (referencia del benchmark): no disponible en la informacion proporcionada
- Paper de MuSiQue: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
