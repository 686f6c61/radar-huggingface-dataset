# lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS-Seed42 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El modelo se ha entrenado sobre 2.000 preguntas multi-salto (multi-hop) del conjunto MuSiQue, con 2 y 3 saltos, cuyas soluciones del profesor fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada por Claude Opus 5.5 mediante una tecnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras a lo que el propio estudiante base escribiria. La semilla de entrenamiento es 42.

El objetivo del modelo es mejorar la capacidad de razonamiento multi-salto de un modelo pequeno (1.235.814.400 parametros) mediante destilacion de un profesor grande con reescrituras guiadas por sorpresa. Es relevante porque explora si un modelo de 1B puede adquirir habilidades de razonamiento compuesto a partir de datos sinteticos de alta calidad, manteniendo un coste de inferencia muy bajo.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 y la licencia Llama 3.2. Solo soporta ingles segun la model card. El repositorio ocupa 7,4 GB e incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres epocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only de 1.235.814.400 parametros. El ajuste fino se realizo sobre 2.000 preguntas multi-salto de MuSiQue (2 y 3 saltos) cuyas soluciones del profesor fueron reescritas por gpt-oss-120b bajo una instruccion afinada por Claude Opus 5.5 con Surprisal-Guided Rewriting (SGR). Esta tecnica busca que las reescrituras se aproximen a lo que el estudiante base escribiria, reduciendo la discrepancia entre la distribucion del profesor y la del estudiante.

El entrenamiento se ejecuto con semilla 42 y consta de tres epocas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. El dataset de entrenamiento es `lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites`, configuracion `sgr`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento multi-salto sobre preguntas compuestas de 2 y 3 saltos, gracias al entrenamiento especifico en MuSiQue.
- Resolucion de problemas matematicos basicos (evaluado en MATH con 2,5% de precision).
- Seguimiento de instrucciones (evaluado en IFEval con 41,5% de precision).
- Razonamiento cientifico elemental (evaluado en ARC-Challenge con 40,2% de precision).
- Generacion de codigo (evaluado en MBPP con 33,6% de pass rate).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a multi-hop QA, no a agentes autonomos.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Responder preguntas multi-salto en ingles: el modelo esta ajustado especificamente para combinar informacion de 2 o 3 pasajes, por lo que es adecuado para tareas de QA compuesto donde la respuesta requiere encadenar hechos.
- Prototipado rapido de sistemas de QA sobre documentos: con 1B de parametros puede desplegarse en una sola GPU consumer para iterar sobre pipelines de recuperacion y generacion sin coste elevado.
- Evaluacion de tecnicas de destilacion: sirve como referencia para estudiar el efecto de Surprisal-Guided Rewriting frente a destilacion clasica en modelos pequenos.
- Filtrado y clasificacion de respuestas en ingles: su capacidad de seguir instrucciones (IFEval 41,5%) permite usarlo en tareas de formato y extraccion simple dentro de pipelines.
- Generacion de codigo asistida en entornos con recursos limitados: con un pass rate de 33,6% en MBPP puede emplearse para autocompletado basico o generacion de fragmentos en herramientas de desarrollo.
- Educacion y tutoria en ingles: puede responder preguntas encadenadas de comprension lectora y explicar razonamientos paso a paso en contextos de estudio.
- Investigacion sobre alineacion de modelos pequenos: util para experimentar con semillas y epocas intermedias (ramas `epoch-1`, `epoch-2`) y medir el impacto en benchmarks.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card:

| Benchmark | Score |
|---|---|
| MuSiQue (F1) | 43,8 |
| MuSiQue (exact match) | 35,9 |
| MATH (accuracy) | 2,5 |
| IFEval (accuracy) | 41,5 |
| ARC-Challenge (accuracy) | 40,2 |
| MBPP (pass rate) | 33,6 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 1,2B en fp16 se estiman aproximadamente 2,5 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,7-1 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100 y H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS-Seed42 | 1.235.814.400 | no disponible | llama3.2 | Hugging Face (200 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | no disponible | llama3.2 | Hugging Face (modelo base) |
| Otros fine-tunes de Llama-3.2-1B | no disponible | no disponible | llama3.2 | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El ajuste fino se limita a 2.000 preguntas de MuSiQue, lo que puede provocar sobreajuste a ese dominio y escasa generalizacion fuera de tareas multi-hop.
- Riesgo de alucinacion inherente a modelos de 1B, especialmente en razonamiento complejo y matematicas (MATH 2,5%).
- Rendimiento bajo en generacion de codigo (MBPP 33,6%) y en seguimiento de instrucciones (IFEval 41,5%), poco adecuado para produccion exigente.
- Licencia Llama 3.2 con restricciones de uso comercial y requisitos de atribucion; es necesario revisar los terminos de la licencia antes de un despliegue comercial.
- El repositorio incluye ramas intermedias (`epoch-1`, `epoch-2`) que pueden confundir sobre cual es la version final; verificar la rama principal antes de usar.
- No hay informacion sobre cuantizaciones oficiales ni sobre soporte de tool calling, lo que limita su integracion en pipelines de agentes.
- Fecha de creacion del repositorio (2026-12-03) posterior a la fecha actual de referencia; conviene verificar la integridad y procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
