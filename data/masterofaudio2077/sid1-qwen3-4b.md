# masterofaudio2077/sid1-qwen3-4b

## Resumen

sid1-qwen3-4b es un ajuste fino por aprendizaje por refuerzo (GRPO) sobre Qwen/Qwen3-4B, desarrollado por el usuario masterofaudio2077. No es un modelo conversacional ni un generador de respuestas: su tarea es actuar como agente de busqueda documental para preguntas multi-salto, es decir, recibe una pregunta y devuelve una lista ordenada de identificadores de documentos necesarios para responderla, encadenando busquedas densas y por palabras clave salto a salto.

El modelo parte de los 4.022.468.096 parametros de Qwen3-4B, todos ellos entrenados, y conserva la misma arquitectura y nombres de tensores que el modelo base, por lo que se carga con AutoModelForCausalLM en formato bf16 safetensors. Se entreno exclusivamente con RL, sin ajuste supervisado, usando como recompensa el NDCG de la lista reportada frente a los parrafos de apoyo anotados en MuSiQue, HotpotQA y 2WikiMultiHopQA.

Es relevante como artefacto de investigacion: replica a escala reducida (un solo GPU, tres datasets publicos, 175 de 400 pasos previstos) la receta del informe tecnico SID-1. Su interes practico esta en estudiar el paso de recuperacion agentica y en integrarlo como componente de un sistema de QA, no como modelo autonomo. La licencia Apache 2.0 y el soporte de tool calling lo hacen desplegable, pero su parada temprana y su evaluacion exclusivamente in-domain limitan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), sin cambios estructurales respecto al base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B: un transformer decoder-only denso de 4.022 millones de parametros, sin modificaciones en la topologia ni en los nombres de tensores, lo que permite cargarlo directamente con AutoModelForCausalLM. No se trata de un MoE ni de una arquitectura hibrida SSM; el ajuste no altera la estructura, solo los pesos.

El entrenamiento es exclusivamente por aprendizaje por refuerzo con GRPO, sin fase de ajuste supervisado, porque no existe texto objetivo que imitar. La recompensa es el NDCG de la lista de documentos reportada frente a los parrafos de apoyo anotados en los tres datasets. El modelo aprende a encadenar llamadas a cuatro herramientas (search_dense, search_bm25, read y report) sobre una coleccion de parrafos de Wikipedia. El entrenamiento se detuvo en el paso 175 de los 400 previstos, antes de que comenzara la fase de decaimiento de la tasa de aprendizaje; en los checkpoints de 96 preguntas la puntuacion se habia estancado en torno a 0,66 desde el paso 100. No se reportan datos sobre numero de tokens de entrenamiento ni composicion detallada del dataset mas alla de los tres benchmarks citados.

## Capacidades

- Recuperacion documental multi-salto: dada una pregunta, ejecuta busquedas encadenadas y devuelve una lista ordenada de ids de documentos relevantes.
- Uso de herramientas con esquema fijo: search_dense (busqueda semantica por embeddings), search_bm25 (busqueda por palabras clave), read (lectura de documento completo) y report (cierre y entrega de la lista).
- Razonamiento multi-paso orientado a recuperacion: planifica que buscar en cada salto segun los resultados previos.
- Fusión de muestras: admite ejecucion con 1 o 4 muestras por pregunta, combinando resultados mediante Reciprocal Rank Fusion (RRF).
- Soporte de function calling segun el esquema exacto con el que fue entrenado.
- Capacidad multilingue: no disponible; solo ingles.
- No genera respuestas finales, no es conversacional y no soporta modos de pensamiento explicitos mas alla del bucle de herramientas.

## Casos de uso

- Componente de recuperacion en sistemas de QA multi-salto: se le pasa la pregunta del usuario y devuelve los ids de los documentos que un generador posterior usara para redactar la respuesta; encaja porque su salida es precisamente la lista ordenada de evidencias.
- Investigacion sobre recuperacion agentica: sirve para reproducir y estudiar la receta SID-1 a escala de 4B y un solo GPU, comparando el comportamiento del agente con busqueda vectorial plana.
- Busqueda sobre corpus de Wikipedia o documentacion interna con estructura similar: al haberse entrenado sobre parrafos de Wikipedia, funciona mejor en colecciones de pasajes cortos con titulo y extracto.
- Pipelines de RAG con etapa de reordenacion: la fusion de 4 muestras mediante RRF (NDCG 0,729) puede usarse como re-ranker sobre los candidatos de un retriever clasico.
- Evaluacion de tecnicas de RL para agentes: su entrenamiento sin SFT y con recompensa NDCG lo convierte en banco de pruebas para estudiar senales de recompensa y estabilidad del entrenamiento.
- Demostraciones y docencia sobre agentes con herramientas: el Space de demostracion permite reproducir ejecuciones grabadas o lanzar el modelo en vivo junto a busqueda vectorial simple.
- Analisis de errores en recuperacion multi-salto: al reportar hasta 20 documentos, permite estudiar el equilibrio entre recall y precision en la etapa de recuperacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre un pool de 600 preguntas de desarrollo (200 por dataset) de MuSiQue, HotpotQA y 2WikiMultiHopQA.

| Metrica | Valor |
|---|---|
| NDCG, 1 muestra | 0,684 |
| NDCG, 4 muestras fusionadas (RRF) | 0,729 |
| Recall, 1 muestra | 0,699 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB solo para pesos, mas overhead de contexto y cache KV; el repo ocupa 8,1 GB.
- GPU recomendadas: A100 o H100 para mayor throughput; tambien cabe en RTX 4090 (24 GB) y en GPUs consumer de 12-16 GB en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y tarjetas de 12 GB o mas en bf16; no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: transformers (AutoModelForCausalLM), text-generation-inference (tag text-generation-inference y endpoints_compatible); no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El coste se multiplica por cuatro si se usa la configuracion de 4 muestras fusionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sid1-qwen3-4b | 4.022 millones | no disponible | Recuperacion agentica multi-salto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.022 millones | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| SID-1 (informe tecnico) | no disponible | no disponible | Recuperacion agentica multi-salto | no disponible | Referencia de investigacion |

No se dispone de datos numericos comparativos con el modelo base ni con SID-1 en la informacion proporcionada; el autor solo senala cualitativamente que el ajuste reporta mas documentos que el base (hasta 20), con mayor recall y NDCG pero menor precision.

## Limitaciones y advertencias

- Evaluacion exclusivamente in-domain: entrenamiento y evaluacion provienen de los mismos tres benchmarks sobre parrafos de Wikipedia; no hay evidencia de generalizacion a otros estilos de pregunta o colecciones.
- Parada temprana: 175 de 400 pasos, sin fase de decaimiento de la tasa de aprendizaje; la puntuacion se estanco en torno a 0,66 desde el paso 100.
- Nunca usa la herramienta read: se registro 0,0 llamadas por trayectoria durante el entrenamiento; se apoya en extractos de 160 caracteres devueltos por las busquedas.
- Menor precision: reporta hasta 20 documentos, lo que eleva recall y NDCG a costa de precision.
- Una sola ejecucion y una sola semilla: sin intervalos de confianza; los checkpoints de 96 preguntas son ruidosos.
- Coste de la configuracion de 4 muestras: requiere cuatro ejecuciones completas por pregunta.
- Dependencia estricta del esquema de herramientas y del system prompt de entrenamiento; otros esquemas pueden no funcionar.
- No es un modelo de chat ni responde preguntas; no se entreno sobre web abierta ni otros idiomas.
- Hereda sesgos y fallos del modelo base Qwen3 y del texto de Wikipedia que indexa.
- Riesgo de alucinacion en los ids reportados si la coleccion no coincide con la esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/sid1-qwen3-4b
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Demo (Agentic Search, Trained with RL): https://huggingface.co/spaces/masterofaudio2077/sid1-agentic-search
- Codigo del bucle de agente y notebook de entrenamiento: https://huggingface.co/spaces/masterofaudio2077/sid1-agentic-search/tree/main
- Informe tecnico SID-1: https://www.sid.ai/research/sid-1-technical-report
- Dataset MuSiQue: https://huggingface.co/datasets/dgslibisey/MuSiQue
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset 2WikiMultihopQA: https://huggingface.co/datasets/framolfese/2WikiMultihopQA
