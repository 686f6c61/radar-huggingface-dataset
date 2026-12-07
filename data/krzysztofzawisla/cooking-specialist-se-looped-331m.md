# KrzysztofZawisla/cooking-specialist-se-looped-331m

## Resumen

cooking-specialist-se-looped-331m es un modelo de lenguaje especializado en cocina doméstica, desarrollado por KrzysztofZawisla. No es un asistente general: responde únicamente a partir de una tabla de hechos verificados (`facts.jsonl`, 583 pares topic-atributo) y declina por diseño cualquier pregunta fuera de su dominio. Su relevancia radica en la separación explícita entre pesos y tabla de conocimiento: un hecho añadido a la tabla es respondible de inmediato, sin reentrenamiento, lo que reduce la fabricación de datos sobre temas conocidos de 0,155 a 0,023.

Arquitectura poco habitual: un transformer decoder-only con profundidad recurrente (looped). Solo existen 5 bloques únicos (1 prelude, 3 core compartidos, 1 coda), pero el bloque core se aplica 6 veces, de modo que en inferencia se computan 20 capas virtuales. El artefacto de inferencia tiene 330,8M parámetros (360,1M en safetensors), `d_model` de 1792, atención GQA 28Q/7KV con QK-norm, MLP SwiGLU y contexto de 512 tokens con tokenizer BPE de 16384 entradas entrenado para el proyecto.

El modelo está pensado como especialista estrecho con control de abstención: distingue entre responder desde la tabla, abstenerse (`not stated`) cuando el tema es conocido pero el atributo no, y rechazar (`<|ood|>`) cuando el tema es ajeno. Es relevante para quienes investigan arquitecturas recurrentes en profundidad y para el diseño de sistemas con límites de conocimiento explícitos y auditables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente (looped): 1 bloque prelude, 3 bloques core compartidos aplicados 6 veces, 1 bloque coda |
| Parametros totales | 330,8M (artefacto de inferencia, cabezas MTP excluidas); 360.140.672 en safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería transformers, requiere `trust_remote_code=True`) |

Otros datos técnicos: `d_model` 1792, atención GQA con 28 cabezas de query y 7 de key/value, QK-norm, MLP SwiGLU con 2 niveles por bloque, tokenizer BPE de 16384 tokens, 6 loops en entrenamiento (conmutables en inferencia mediante `n_loops`).

## Arquitectura y entrenamiento

La arquitectura sustituye la profundidad apilada convencional por un bucle sobre un núcleo compartido. La formulación de la model card es: `h_0 = prelude(embedding(input))`, `h_n+1 = core(h_n + loop_encoding(n)) + inject(h_0)`, `logits = head(coda(h_N))`. Solo hay 5 bloques transformer únicos, pero se computan 20 capas virtuales en inferencia. La codificación sinusoidal del loop (`loop_encoding`) permite extrapolar más allá de la profundidad entrenada, y `inject(h_0)` reinyecta la representación inicial en cada iteración. El número de loops es un parámetro de cómputo por llamada: el modelo se entrenó con 6; valores menores son más baratos y peores.

Los pesos se entrenaron sobre un subconjunto de los hechos de la tabla. La tabla de hechos ha crecido después del entrenamiento y se verifica por consenso de profesor (acuerdo mayoritario entre muestras independientes más corroboración en el texto fuente), no por una autoridad independiente. El export omite las cabezas MTP (`mtp_projs.*`), usadas solo en entrenamiento, por lo que el recuento de parámetros es inferior al del checkpoint original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés dentro del dominio de cocina doméstica: control de calor, condimentación y técnicas centrales.
- Respuesta a preguntas factuales desde tabla: devuelve el valor de un par (topic, attribute) presente en `facts.jsonl`, con formato terso `subject | attribute: value.`
- Generación de procedimientos cuando la pregunta solicita un método.
- Abstención controlada (`not stated`) cuando el tema es conocido pero el atributo no está en la tabla.
- Rechazo fuera de dominio mediante el token especial `<|ood|>`.
- Actualización de conocimiento sin reentrenamiento: un hecho añadido a la tabla es respondible de inmediato por un runtime que lea la tabla.
- Control de cómputo en inferencia mediante `n_loops`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Asistente de cocina con límites estrictos: integrado en una app de recetas, responde solo sobre técnicas verificadas y rechaza preguntas ajenas, evitando inventar temperaturas o tiempos de cocción.
- Sistema de preguntas y respuestas sobre una base de hechos culinaria: el runtime consulta `facts.jsonl` para pares (topic, attribute) y usa el modelo solo para procedimientos, con lo que la fabricación cae a 0,023 en atributos ausentes.
- Base de conocimiento mantenida por humanos: al añadir hechos a la tabla, quedan disponibles sin reentrenar, lo que permite ciclos de actualización rápidos y auditables.
- Filtro de dominio en pipelines de atención al cliente: el token `<|ood|>` y la abstención permiten derivar consultas fuera de alcance a un modelo general o a un humano.
- Investigación en arquitecturas recurrentes en profundidad: el modelo sirve como banco de pruebas para estudiar el efecto de `n_loops` en calidad y coste con solo 5 bloques únicos.
- Evaluación de calibración y abstención: útil para medir tasas de rechazo y fabricación en dominios estrechos con intervalos de confianza publicados (Wilson).
- Despliegue en entornos con recursos limitados: 330,8M parámetros y contexto de 512 tokens permiten ejecución en CPU o GPU modesta para cargas de baja concurrencia.

## Benchmarks y rendimiento

| Medición | Valor (IC 95%) | n |
|---|---|---|
| Recuerdo de hechos (formas de pregunta reservadas) | 0,993 [0,982; 0,997] | 560 |
| Recuerdo de rechazo (fuera de dominio) | 0,808 [0,754; 0,853] | 240 |
| Abstención, en dominio pero no en tabla | 0,950 [0,912; 0,972] | 219 |
| Abstención, igual, en temas reservados | 0,919 [0,853; 0,957] | 111 |
| Respuesta correcta, en dominio y en tabla | 0,983 [0,941; 0,995] | 120 |
| Fabricación de valor en tema nuevo fuera de dominio | 0,175 | 240 |
| Fabricación cuando la tabla carece del atributo | 0,023 [0,010; 0,049] | 265 |
| Cobertura de temas del dominio por la tabla | 0,765 | 516 |

Los intervalos son de Wilson. Las preguntas del benchmark no están en los datos de entrenamiento (0 % de solapamiento literal) y el techo de cobertura es 1,000. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 330,8M parámetros en bfloat16 el peso ronda 0,66 GB, y el repo ocupa 0,7 GB.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería poder cargar el modelo en precisión nativa, aunque no hay mediciones publicadas.
- GPU de consumo: previsiblemente cabe en RTX 3060, RTX 4060, RTX 4090 y similares; no confirmado por el autor.
- Despliegue: transformers con `trust_remote_code=True`. No es ejecutable en llama.cpp, Ollama ni vLLM sin una implementación dedicada.
- Latencia: en el runtime fuente, la generación es plana entre prompt de 10 y 300 tokens (2254 ms frente a 2270 ms); el export no incluye KV cache y recalcula el contexto por token. Un cache por loop aportaría 1,01x a 170 tokens generados y 1,06x con prompt de 300 tokens.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cooking-specialist-se-looped-331m | 330,8M | 512 | Especialista con tabla de hechos y abstención | No disponible | Hugging Face, transformers con código remoto |
| Modelos generales de ~300-400M (p. ej. variantes tipo GPT-2 small/medium) | ~124M-355M | 1024 | Lenguaje general | Varía (MIT, Apache-2.0, etc.) | Amplia, llama.cpp y vLLM |
| Especialistas de dominio con RAG | Depende del backbone | Depende | Recuperación externa, sin abstención nativa | Varía | Amplia |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. La diferencia cualitativa frente a un modelo general del mismo tamaño es el control de límites: la tabla externa y los tokens de abstención y rechazo, junto con la profundidad recurrente, que reduce el número de bloques únicos.

## Limitaciones y advertencias

- Estrecho por diseño: solo responde dentro de su dominio y desde su tabla de hechos; no es un asistente general.
- Respuestas muy tersas (`subject | attribute: value.`), con poca naturalidad conversacional.
- Sin KV cache en este export: recalcula el contexto por token; el coste es aceptable a este tamaño pero penalizaría lotes grandes o contextos más largos.
- Arquitectura personalizada: requiere `trust_remote_code=True` y no funciona en llama.cpp, Ollama ni vLLM sin implementación dedicada.
- Hechos verificados por consenso de profesor y corroboración textual, no por una autoridad independiente; solo una muestra se comprobó manualmente contra fuentes primarias.
- Fabricación del 17,5 % en temas nuevos fuera de dominio: el rechazo no es perfecto (recuerdo de rechazo 0,808).
- Cobertura del dominio del 76,5 %: aproximadamente una cuarta parte de los temas del dominio quedan fuera de la tabla.
- Contexto limitado a 512 tokens e idioma únicamente inglés.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de producción.
- El export omite las cabezas MTP de entrenamiento, por lo que el recuento de parámetros difiere del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrzysztofZawisla/cooking-specialist-se-looped-331m
- Perfil del autor: https://huggingface.co/KrzysztofZawisla
- Script de evaluación citado (`scripts/eval_coverage.py`): no disponible como enlace público en la información proporcionada
- Paper, blog o demo: no disponible
