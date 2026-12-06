# lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite

## Resumen

Qwen2.5-1.5B-MuSiQue-Self-Rewrite es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman, orientado a mejorar el razonamiento multi-salto (multi-hop) en tareas de respuesta a preguntas. El modelo se entrena sobre 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos) cuyas soluciones del profesor (generadas por GPT-OSS-120B) fueron reescritas por el propio modelo estudiante; cuando este no produjo una reescritura valida, se empleo la solucion del profesor. La semilla de entrenamiento es 3407.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parametros totales y una ventana de contexto heredada del modelo base (32.768 tokens en la familia Qwen2.5). Su relevancia radica en explorar la tecnica de "auto-reescritura" (self-rewrite) como estrategia de destilacion: el estudiante reescribe las soluciones del profesor antes de entrenar, lo que puede alinear mejor la distribucion del texto de entrenamiento con la capacidad real del modelo pequeno.

Es un modelo de nicho, con 129 descargas y sin likes en el momento de la consulta, pensado para investigacion sobre razonamiento multi-hop y destilacion, no como un modelo de proposito general. La licencia Apache 2.0 permite uso comercial, aunque el rendimiento en tareas generales queda por debajo del modelo base en varios benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El entrenamiento se realizo sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos, usando soluciones generadas por GPT-OSS-120B como profesor. La innovacion principal es el proceso de auto-reescritura: el propio estudiante reescribe las soluciones del profesor y, cuando la reescritura no es valida, se conserva la del profesor. El dataset resultante esta publicado como `lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuracion `self-rewrite`. Se entrenaron tres epochs con semilla 3407; las ramas `epoch-1` y `epoch-2` contienen los pesos tras el primer y segundo epoch respectivamente.

No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de las 2.000 preguntas, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y respuesta a preguntas multi-salto (2 y 3 saltos) sobre documentos, especialidad del ajuste.
- Razonamiento encadenado para combinar informacion de multiples pasajes.
- Capacidades matematicas basicas e intermedias (MATH reportado en 42,1 %).
- Generacion de codigo (MBPP con 42,7 % de pass rate).
- Seguimiento de instrucciones (IFEval con 34,4 % de accuracy).
- Razonamiento cientifico y de sentido comun (ARC-Challenge con 69,9 %).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma en este ajuste).
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento multi-hop, sin garantias adicionales.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre destilacion con auto-reescritura: el modelo sirve como caso de estudio para medir si reescribir las soluciones del profesor con el propio estudiante mejora la transferencia en modelos pequenos; se compara el rendimiento frente al Qwen2.5-1.5B-Instruct original.
- Respuesta a preguntas multi-hop sobre corpus documentales: adecuado para escenarios donde la respuesta exige combinar dos o tres pasajes, como auditoria de contratos o analisis de informes encadenados.
- Evaluacion de pipelines RAG: util como modelo de referencia para medir la calidad de recuperacion en preguntas que requieren sintesis de varias fuentes, dado su entrenamiento especifico en MuSiQue.
- Prototipado de asistentes de lectura comprensiva: con 1.500 millones de parametros puede desplegarse en una sola GPU consumer para demos de comprension lectora multi-paso.
- Generacion de codigo en entornos con recursos limitados: su pass rate en MBPP (42,7 %) permite usarlo en tareas de autocompletado o generacion de scripts simples en hardware modesto.
- Filtrado y clasificacion de preguntas complejas: puede emplearse para determinar si una consulta requiere razonamiento multi-salto antes de derivarla a un modelo mayor.
- Experimentos de curriculum y semillas: las ramas `epoch-1` y `epoch-2` permiten estudiar la evolucion del rendimiento durante el entrenamiento y el sobreajuste.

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

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para FP16; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama y vLLM mediante conversion a GGUF o carga directa, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MuSiQue (EM) | MATH | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-Self-Rewrite | 1,54 B | no disponible | 30,2 | 42,1 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens (familia Qwen2.5) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | no disponible | no disponible | Llama 3.2 Community | Hugging Face |

Los datos de benchmarks de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializado en un unico dataset (MuSiQue) de 2.000 preguntas; riesgo alto de sobreajuste a ese formato y dominio.
- IFEval bajo (34,4 %) indica seguimiento de instrucciones debil comparado con el modelo base, lo que puede degradar su uso como asistente general.
- Riesgo de alucinacion en preguntas multi-hop cuando los pasajes no contienen la informacion necesaria; el F1 de 39,0 % deja margen amplio de error.
- El proceso de auto-reescritura puede introducir sesgos del profesor GPT-OSS-120B en el estilo de las respuestas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 129 descargas y ningun like, sin validacion externa.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Las ramas `epoch-1` y `epoch-2` pueden presentar sobreajuste; no se indica cual es la rama recomendada para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-Self-Rewrite
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MuSiQue (original): no disponible en la informacion proporcionada.
