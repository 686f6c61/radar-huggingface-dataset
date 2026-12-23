# aiqlick-ab/vega-sonata-2.4

## Resumen

Vega Sonata 2.4 es un modelo de lenguaje de 9.650 millones de parámetros desarrollado por AIQLick, especializado en tareas de recursos humanos y reclutamiento en sueco e inglés. Deriva de Qwen3.5-9B-Base mediante preentrenamiento continuado sobre texto de RR. HH. (ofertas de empleo, CV, taxonomías, estatutos laborales suecos y actos de la UE) y varias fases de postentrenamiento con LoRA, culminando en dos rondas de aprendizaje por refuerzo GRPO sobre tareas evaluables por programa o modelo juez.

El modelo emplea una arquitectura híbrida de atención (capas Gated DeltaNet y capas de atención completa), con torre de visión presente pero no entrenada en esta versión. Su modo de operación es "thinking first": razona antes de responder, y está entrenado contra 74 herramientas de plataforma cuyas llamadas se emiten como propuestas sujetas a aprobación humana. La versión 2.4 se publica bajo licencia Apache-2.0 con pesos en safetensors BF16 y una build cuantizada AWQ de 4 bits.

Su relevancia radica en que es un ejemplo de ajuste de dominio estrecho y auditable: la model card documenta de forma inusualmente honesta las limitaciones de la evaluación (dos tercios de los prompts de la segunda ronda GRPO proceden de un benchmark interno retirado como test; IFEval e IFBench no se ejecutaron).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas Gated DeltaNet y capas de atención completa; torre de visión presente pero no entrenada |
| Parametros totales | 9.409.813.744 (metadatos del Hub); la model card indica 9,65B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | La segunda ronda GRPO usó prompts de hasta 40.960 tokens y respuestas de hasta 32.768; el ejemplo de vLLM sirve 32.768 |
| Tipos de cuantizacion | BF16 (pesos publicados); build AWQ de 4 bits en vega-sonata-2.4-awq |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards BF16), model.safetensors.index.json, tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base, un transformer híbrido que combina capas Gated DeltaNet con capas de atención completa. El entrenamiento se organiza en cuatro fases documentadas:

1. **Preentrenamiento continuado** de Qwen3.5-9B-Base (LoRA de rango 256, fusionada) sobre 930.992 documentos (2,49B de caracteres) de ofertas de empleo, CV y taxonomías en sueco e inglés, junto con estatutos laborales suecos y actos de la UE sobre RR. HH.
2. **Postentrenamiento** (LoRA rango 256) sobre aproximadamente 296.000 filas con razonamiento en cada una: diálogos de agente con scripts y usuarios simulados contra esquemas de herramientas reales, conocimiento de RR. HH., planes de entrevista, redacción, ranking, seguimiento de instrucciones, uso de herramientas multiturno a partir de datos públicos (NVIDIA Nemotron-Agentic-v1, CC BY 4.0; Toucan, Apache-2.0) y matemáticas. Los modelos maestros fueron modelos de pesos abiertos (Qwen3.8-27B, gpt-oss-120b).
3. **Sonata 2.1**: una pasada adicional (LoRA rango 256, tasa de aprendizaje 5e-5, 1.075 pasos, 8x A100 80 GB, 4,2 horas) sobre 87.325 filas (170M tokens) de seguimiento de instrucciones con formato IFBench e IFEval, filas con formato HR-Bench y filas de habilidad de entrevista. Los tipos de restricción de test nunca se usaron y se descartaron prompts que compartían una secuencia de 8 palabras con un prompt de test.
4. **Sonata 2.2** (27 de noviembre de 2026): una pasada de 3.295 pasos desde los pesos 2.1 (LoRA rango 256 fusionada a escala 1; tasa de aprendizaje 1e-4 con decaimiento coseno hasta 1e-5; 8x H100) sobre un conjunto depurado de 354.133 filas de entrenamiento.

La versión 2.4 añade dos rondas consecutivas de GRPO de 127 y 105 pasos de optimizador sobre tareas calificadas por programa o por modelo juez. La model card corrige una afirmación de la etiqueta original v2.4.0 sobre la calibración del juez g4c; los pesos no cambian y la tarjeta corregida está en la etiqueta v2.4.0-cardfix.

## Capacidades

- Generación de texto con razonamiento previo a la respuesta ("thinking first"), con presupuesto de pensamiento configurable en el servidor.
- Uso de herramientas (tool calling) con el formato de llamadas de Qwen3.5, entrenado contra 74 herramientas de plataforma; las llamadas se emiten como propuestas para aprobación humana.
- Seguimiento de instrucciones sobre formato y longitud, entrenado con filas de estilo IFBench e IFEval.
- Redacción y revisión de texto de RR. HH.: ofertas de empleo, planes de entrevista, feedback a candidatos y mensajes bajo restricciones.
- Explicación de rankings de candidatos a partir de datos suministrados.
- Respuesta basada en documentos proporcionados (grounded QA).
- Capacidades multilingües limitadas a sueco e inglés.
- Modo conversacional multiturno con uso de herramientas en varios pasos.
- Matemáticas (incluidas en los datos de postentrenamiento).
- Capacidad de visión: la torre existe en la arquitectura, pero no está entrenada en esta versión.

## Casos de uso

- **Asistente de conocimiento de RR. HH. dentro de software de gestión de personal**: el modelo responde preguntas sobre normativa laboral sueca y actos de la UE gracias al preentrenamiento continuado sobre estatutos y textos legales, con la ventana de 32.768 tokens permitiendo incluir documentación extensa en el contexto.
- **Redacción de ofertas de empleo bajo restricciones**: genera y reescribe anuncios respetando límites de longitud y formato, aprovechando el entrenamiento específico en seguimiento de instrucciones con verificadores IFEval.
- **Planificación de entrevistas**: produce planes con un número fijo de preguntas (por ejemplo, seis preguntas para un jefe de almacén) combinando el modo de razonamiento previo con el conocimiento de dominio.
- **Ranking y explicación de candidatos**: ordena candidatos a partir de datos suministrados y justifica la ordenación; útil en herramientas de selección donde la decisión final recae en una persona.
- **Generación de feedback a candidatos**: redacta comunicaciones personalizadas a partir de notas de entrevista, con control de tono y longitud.
- **Agente con aprobación humana en flujos de RR. HH.**: emite llamadas a herramientas (crear vacante, programar entrevista, actualizar estado de candidato) como propuestas que un reclutador aprueba antes de ejecutarse, lo que reduce el riesgo de acciones no supervisadas.
- **Respuesta sobre documentos internos**: contesta preguntas a partir de políticas de empresa o convenios aportados en el contexto, con la advertencia de validar identificadores largos copiados de resultados de herramientas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión. Los únicos datos de rendimiento disponibles son internos:

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de acierto en prompts nuevos de las familias de tarea de entrenamiento | 61,6% -> 68,9% | Entre la primera y las tres últimas generaciones de la segunda ronda GRPO; aproximadamente +7 puntos corregidos por dificultad (intervalo del 95%: +3,5 a +10,5) |
| Benchmark interno tras la primera ronda GRPO | 22 de 50 partes de tarea claramente superiores, 2 claramente inferiores | El ranking de candidatos bajó unos 9 puntos y no se volvió a medir |
| Índice HR de seis carriles (benchmark interno) | Sin cambio claro | Tras la primera ronda GRPO |
| IFEval / IFBench | No ejecutados en esta versión | No se usaron para entrenamiento |

Advertencia de la propia model card: dos tercios de los prompts de la segunda ronda GRPO (2.105 de 3.150) son ítems del benchmark interno, retirado como test para este modelo, por lo que ese benchmark no puede medirlo.

## Requisitos de hardware

- **VRAM estimada en BF16**: aproximadamente 19 GB solo para pesos (9,41B parámetros x 2 bytes), más caché KV y activaciones; en la práctica se recomienda una GPU de 24 GB o más para contexto moderado y 40-80 GB para contextos largos de hasta 32.768 tokens.
- **Build AWQ de 4 bits**: reduce los pesos a aproximadamente 5-6 GB, lo que permite inferencia en GPUs de consumo de 8-12 GB con contexto limitado.
- **GPU recomendadas**: el entrenamiento se realizó en 8x A100 80 GB (fase 2.1) y 8x H100 (fase 2.2). Para inferencia, A100 80 GB o H100 para contextos largos y despliegue en producción; RTX 4090 (24 GB) es viable en BF16 con contexto moderado o en AWQ con contexto amplio.
- **Opciones de despliegue**: vLLM 0.28 o superior (`vllm serve aiqlick-ab/vega-sonata-2.4 --max-model-len 32768`), transformers con `device_map="auto"` y `dtype="bfloat16"`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Parámetros de muestreo recomendados**: temperatura 0,6, top_p 0,95, top_k 20; conviene reservar margen para el razonamiento y aplicar un presupuesto de pensamiento en el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Vega Sonata 2.4 | 9,41B (9,65B segun model card) | Hasta 40.960 en entrenamiento; 32.768 servidos | sv, en | Apache-2.0 | RR. HH. y reclutamiento, agente con herramientas |
| Qwen3.5-9B-Base (modelo base) | 9B | no disponible | multilingüe | Apache-2.0 | Base generalista sin ajuste de dominio |
| vega-sonata-base-2.0 (misma familia) | 9B | no disponible | sv, en | Apache-2.0 | Preentrenamiento continuado en RR. HH., sin postentrenamiento |
| vega-sonata-2.4-awq (misma familia) | 9,41B en 4 bits | 32.768 | sv, en | Apache-2.0 | Misma versión cuantizada para menor VRAM |

No se dispone de comparativas publicadas frente a otros modelos de dominio HR en la información proporcionada.

## Limitaciones y advertencias

- **Evaluación incompleta**: IFEval e IFBench no se ejecutaron en esta versión; el benchmark interno se retiró como test porque dos tercios de los prompts de la segunda ronda GRPO proceden de él.
- **Regresión no remedida**: el ranking de candidatos bajó aproximadamente 9 puntos tras la primera ronda GRPO y no se volvió a medir.
- **Extracción de datos de entrenamiento**: el modelo no se probó para extracción de datos de entrenamiento.
- **Modos de fallo heredados**: los modos de fallo del modelo de partida listados en la model card original no se volvieron a medir.
- **Identificadores largos**: el modelo copia identificadores largos de resultados de herramientas y a veces comete errores; es obligatorio validarlos antes de usarlos.
- **Alcance restringido**: fuera de alcance el uso en decisiones automatizadas sobre personas, asesoramiento legal o médico, idiomas distintos de sueco e inglés, y chat público sin supervisión.
- **Visión no entrenada**: la torre de visión está presente en la arquitectura pero no se entrenó para esta versión.
- **Sesgos**: no se documentan análisis de sesgo en la información disponible.
- **Riesgo de alucinación**: no cuantificado en la model card; el modo de razonamiento previo no elimina el riesgo en tareas de conocimiento normativo.
- **Licencia**: Apache-2.0 permite uso comercial, pero los pesos derivan de Qwen3.5 (Apache-2.0); la model card remite a una nota sobre modelos maestros en la sección de datos de entrenamiento, no incluida en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Build AWQ de 4 bits: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Modelo base de preentrenamiento continuado: https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset NVIDIA Nemotron-Agentic-v1 (mencionado en entrenamiento): CC BY 4.0, sin URL en la información proporcionada
- Dataset Toucan (mencionado en entrenamiento): Apache-2.0, sin URL en la información proporcionada
