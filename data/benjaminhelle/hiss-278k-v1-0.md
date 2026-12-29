# BenjaminHelle/HISS-278K-V1.0

## Resumen

HISS-278K-V1.0 es un modelo de lenguaje causal de tipo base (no ajustado a instrucciones) de tan solo 277.957 parametros, desarrollado por Benjamin Helle dentro de la familia HISS (High Intelligence Small Size). Se entrenó desde cero sobre 400 millones de tokens con una arquitectura Transformer decodificador-only personalizada con bloques recurrentes ("looped"), pensada para experimentacion con modelos por debajo del millon de parametros.

El modelo resuelve un nicho muy concreto: servir como banco de pruebas reproducible para investigacion en escalas minimas, fine-tuning educativo y despliegue en dispositivos de borde (el autor menciona incluso ESP32). Con 512 tokens de contexto, vocabulario BPE byte-level de 1.984 tokens y pesos en float32, ocupa apenas unos cientos de KB y se ejecuta en CPU sin GPU.

Su relevancia actual es metodologica mas que de rendimiento: documenta de forma transparente el pipeline completo (datos, hiperparametros, checkpoint, paridad del codigo remoto) y sirve como referencia de como entrenar y exportar un modelo funcional con hardware de consumo (una unica AMD RX 7600).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador-only personalizado con bloques recurrentes (1 preludio + 2x2 core en bucle + 1 coda; 4 bloques unicos, 6 capas efectivas) |
| Parametros totales | 277.957 (~278K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, float32 |
| Tamano de hidden | 64 |
| Cabezas de atencion | 2 query / 1 key-value (MQA, dimension de cabeza 32) |
| Tamano feed-forward | 128 |
| Vocabulario | 1.984 tokens, BPE byte-level con digitos aislados |
| Paso de entrenamiento | 12.200 (loss de validacion 3.3834) |

## Arquitectura y entrenamiento

El modelo emplea un Transformer decodificador-only con una innovacion principal: un nucleo recurrente de bloques compartidos. La pila tiene 6 capas efectivas pero solo 4 bloques unicos: uno de preludio, dos bloques de nucleo aplicados dos veces cada uno en bucle y uno de coda. Ademas usa Multi-Query Attention (2 cabezas query, 1 key-value) con QK-Norm y RoPE, SwiGLU en el feed-forward, RMSNorm, un kernel de mezcla depthwise causal y embeddings de entrada y salida atados (weight tying).

El entrenamiento se realizo desde cero sobre 399.769.600 tokens: 35% DCLM-Baseline (140M), 25% Cosmopedia-v2 (100M), 20% FineWeb-Edu-Dedup (80M) y 20% Wikipedia curada mas texto sintetico de razonamiento/QA/lecciones (80M). El 15% final de los pasos se hizo con annealing sobre un split de 70M tokens (mitad web educativo limpio, mitad razonamiento/QA curado). El pipeline use AdamW con cosine schedule (5e-3 a 2.5e-4), bfloat16, 12.200 pasos en una unica AMD RX 7600. La implementacion exportada con codigo remoto se verifico para paridad exacta de forward pass con el modelo de entrenamiento; `export_metadata.json` incluye paso del checkpoint, loss, recuento de parametros y hash del tokenizer. No se aplicaron RLHF ni DPO.

## Capacidades

- Continuacion de texto libre en ingles (base model: completa prefijos, no sigue instrucciones conversacionales).
- Razonamiento muy limitado en formato de prompt especifico (`Q: ...\nReasoning:`).
- Respuestas basicas de QA estilo `Q: ...\nA:` sobre conocimiento sencillo (p. ej. preguntas de ciencias de nivel escolar, con baja fiabilidad).
- Generacion y autocompletado de texto educativo breve (lecciones, definiciones, frases de temas).
- No soporta tool calling ni function calling.
- No soporta comportamiento de agente ni razonamiento multi-paso fiable.
- Multilingue: no disponible; solo ingles.
- Capacidades especiales: ninguna (no hay modo "thinking", vision ni audio).

## Casos de uso

- Investigacion y docencia sobre escalas minimas: sirve para reproducir un entrenamiento completo de un LM en una GPU de consumo y estudiar el efecto de arquitecturas recurrentes o comparticion de bloques a ~278K parametros.
- Pruebas de pipelines de transformers con `trust_remote_code=True`: validar integracion, paridad de forward pass y exportacion de checkpoints personalizados en entornos de desarrollo.
- Fine-tuning educativo experimental: punto de partida para adaptar el modelo a un corpus pequeno (por ejemplo, un conjunto de preguntas-respuestas escolares) y medir cambios en loss con recursos minimos.
- Benchmarking de herramientas de evaluacion (`lm-eval` 0.4.13): utilizar el modelo como caso extremo de tamano para comparar tiempos y resultados de harnesses de evaluacion.
- Despliegue en hardware muy restringido o embebido (el autor menciona ESP32): demostrar inferencia en CPU/edge con 512 tokens de contexto y pesos de unos cientos de KB.
- Experimentos de prompting en modo completado: comparar prefijos QA, Reasoning y titulos para estudiar como un modelo base de baja capacidad responde a distintos formatos de prompt.
- Validacion de kernels y atenciones custom: al usar MQA, QK-Norm, RoPE y mezcla depthwise propia, es un banco de pruebas ligero para verificar implementaciones matematicas contra codigo de referencia.

## Benchmarks y rendimiento

Evaluacion zero-shot con metrica `acc_norm` sobre splits completos usando `lm-eval` 0.4.13.

| Benchmark | HISS-278K-V1.0 | Contexto |
|---|---:|---|
| ARC-Easy | 28,32% ± 0,92 | Azar ~25% |
| ARC-Challenge | 21,84% ± 1,21 | Azar ~25% |
| HellaSwag | 27,70% ± 0,45 | Azar ~25% |
| PIQA | 53,16% ± 1,16 | Azar ~50% |
| SciQ | 50,90% ± 1,58 | Azar ~25% |
| Media | 36,38% | - |

Interpretacion critica: los resultados estan muy cerca del azar en la mayoria de tareas, lo que es consistente con el tamano del modelo. No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: unos 0,3 MB en float32 (277.957 parametros x 4 bytes), mas el overhead del tokenizer y del framework; cabe en cualquier GPU, CPU o microcontrolador con memoria suficiente para el runtime.
- GPU recomendadas: ninguna en particular; el modelo se entreno en una AMD RX 7600 y se espera que funcione en cualquier GPU o CPU (probado conceptualmente por el autor en CPU).
- Cabe en tarjeta consumer: si, en cualquier RTX, GTX, GPU integrada o incluso CPU sola.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (la arquitectura es personalizada, por lo que no es trivial convertirlo a GGUF/llama.cpp sin portar el codigo). vLLM, TGI, Ollama y llama.cpp no estan documentados como soportados.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos de comparativas publicados en la informacion disponible. Como referencia general de la categoria de modelos ultra pequenos, el propio autor indica que HISS-278K-V1.0 comparte corpus con HISS-1M-V1.0 (de Benjamin Helle), pero no se han proporcionado las metricas de ese modelo para comparar de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---:|---:|---|---|
| HISS-278K-V1.0 | 277.957 | 512 | Apache 2.0 | Publicado en HF, 0 descargas, 0 likes |
| HISS-1M-V1.0 | ~1M (no confirmado exacto) | No disponible | No disponible | Mencionado por el autor |
| Modelos tipo TinyStories / TinyLM | Variable (tipicamente <10M) | Variable | Variable | No comparados en la info disponible |

## Limitaciones y advertencias

- Capacidad muy limitada: con ~278K parametros se esperan respuestas incorrectas, repeticiones y continuaciones incoherentes.
- Es un modelo base, no un asistente conversacional; no sigue instrucciones de chat.
- Ventana de contexto corta de 512 tokens; no adecuado para tareas de contexto largo.
- Solo ingles; no soporta otros idiomas de forma fiable.
- Riesgo alto de alucinacion; no debe usarse para consulta factual ni tareas donde la correccion sea critica.
- Los datos de entrenamiento pueden heredar errores, sesgos, contenido inseguro o material con derechos de autor de sus fuentes (DCLM, Cosmopedia, FineWeb-Edu, Wikipedia).
- Requiere `trust_remote_code=True` al cargar con transformers, lo que implica ejecutar codigo del autor; revisar previamente el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero la fiabilidad tecnica del modelo es insuficiente para produccion real.
- Cualquier cifra de benchmark debe interpretarse como cercana al azar en la mayoria de tareas; no presentar resultados como rendimiento practico.

## Enlaces

- Hugging Face: https://huggingface.co/BenjaminHelle/HISS-278K-V1.0
- No se han proporcionado otros enlaces en la informacion disponible (paper, blog, repositorio del pipeline, demos).
