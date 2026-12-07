# lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo se entrena sobre 2.000 preguntas multi-salto (multi-hop) del dataset MuSiQue, con 2 y 3 saltos de razonamiento, cuyas soluciones del profesor (generadas por GPT-OSS-120B) fueron reescritas por el propio modelo estudiante. Cuando el estudiante no produjo una reescritura válida, se conservó la solución original del profesor.

El objetivo es mejorar la capacidad de razonamiento multi-salto y de reescritura de consultas en un modelo pequeño de 1.500 millones de parámetros, un escenario relevante para pipelines de recuperación aumentada (RAG) donde se necesita descomponer preguntas complejas en subpreguntas. La relevancia actual radica en que demuestra una técnica de destilación auto-generada (self-rewrite) sobre un modelo compacto que cabe en hardware de consumo.

El modelo mantiene la arquitectura transformer de Qwen2.5, con licencia Apache 2.0 y formato safetensors, entrenado únicamente en inglés. Es un experimento de investigación más que un modelo de propósito general, con descargas moderadas (129) y sin likes, lo que sugiere un uso académico o exploratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543 millones de parametros con atencion causal estandar. El ajuste fino se realiza sobre 2.000 preguntas de MuSiQue (2 y 3 saltos), un dataset de razonamiento multi-salto que requiere encadenar evidencia de multiples pasajes. La innovacion principal es el esquema "self-rewrite": las soluciones del profesor (GPT-OSS-120B) fueron reescritas por el propio estudiante Qwen2.5-1.5B; cuando el estudiante no genero una reescritura valida, se uso la solucion del profesor. Esto produce un dataset de destilacion parcialmente auto-generado, con semilla de entrenamiento 3407.

El dataset de entrenamiento es `lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuracion `self-rewrite`. El entrenamiento duro tres epocas; las ramas `epoch-1` y `epoch-2` contienen los pesos tras la primera y segunda epoca. No se especifica si hubo RLHF o DPO adicional, ni el numero total de tokens de entrenamiento. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-salto (2 y 3 saltos) sobre preguntas de MuSiQue.
- Reescritura de consultas (query rewriting) para descomposicion de preguntas complejas.
- Razonamiento matematico basico (MATH accuracy 42,1 %).
- Generacion de codigo (MBPP pass rate 42,7 %).
- Seguimiento de instrucciones (IFEval accuracy 34,4 %).
- Razonamiento cientifico (ARC-Challenge accuracy 69,9 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a multi-hop de QA.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Descomposicion de preguntas en pipelines RAG: el modelo reescribe una pregunta multi-salto en subpreguntas, lo que permite recuperar pasajes independientes y encadenar respuestas; su entrenamiento especifico en MuSiQue lo hace adecuado para esta tarea.
- Investigacion academica sobre destilacion auto-generada: sirve como referencia para estudiar el esquema self-rewrite con un profesor grande (GPT-OSS-120B) y un estudiante de 1,5B.
- Evaluacion de razonamiento multi-salto en entornos con recursos limitados: al caber en GPU de consumo, permite reproducir experimentos de MuSiQue sin infraestructura de datacenter.
- Generacion de codigo en prototipos: con un pass rate de 42,7 % en MBPP, es util para tareas de autocompletado sencillas, no para produccion critica.
- Filtrado y anotacion de datasets de QA: puede generar reescrituras de preguntas para aumentar datos de entrenamiento de otros modelos.
- Educacion y tutoria automatizada en ingles: responde preguntas de matematicas y ciencia con una accuracy moderada (42,1 % en MATH, 69,9 % en ARC-Challenge), adecuado para ejercicios de nivel basico-medio.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje.

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 39,0 |
| MuSiQue (exact match) | 30,2 |
| MATH (accuracy) | 42,1 |
| IFEval (accuracy) | 34,4 |
| ARC-Challenge (accuracy) | 69,9 |
| MBPP (pass rate) | 42,7 |

No se proporcionan resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1.543 M parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 1,6 GB; en 4 bits: aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060 6GB, RTX 4060 8GB, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (requiere conversion a GGUF), Ollama (requiere conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT | 1.543 M | No disponible | Apache 2.0 | Ajuste fino especifico en MuSiQue |
| Qwen2.5-1.5B-Instruct | 1.543 M | No disponible | Apache 2.0 | Modelo base, uso general |
| Qwen2.5-1.5B | 1.543 M | No disponible | Apache 2.0 | Modelo preentrenado base |

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada para una comparativa cuantitativa. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Especializado en MuSiQue y razonamiento multi-salto; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a modelos de 1,5B, especialmente en matematicas y codigo (accuracy 42,1 % en MATH, 42,7 % en MBPP).
- IFEval bajo (34,4 %), lo que indica seguimiento de instrucciones limitado.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos de Qwen2.5-1.5B-Instruct y de los datos de MuSiQue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un experimento de investigacion sin garantias de calidad en produccion.
- El esquema self-rewrite puede introducir errores propagados del estudiante en el dataset de entrenamiento.
- No se documentan restricciones adicionales de uso ni caveats de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
