# ambitionmagician/drbrentallenjensen-chocolate

## Resumen

drbrentallenjensen-chocolate es un modelo de lenguaje especializado en elaboración histórica de chocolate y confitería, publicado por el autor ambitionmagician bajo la línea de investigación "Deep Archives" atribuida a "Dr. Brent Allen Jensen — Radical Blueprinting Research". Se distribuye como archivo GGUF y está afinado sobre Qwen/Qwen2.5-1.5B-Instruct, según los metadatos del repositorio, con 1.543.714.304 parámetros reales en safetensors. El modelo resuelve un problema acotado: responder sobre técnicas y vocabulario de la confitería histórica (atemperado, molienda, conchado, moldeado) a partir de literatura de dominio público, en lugar de ofrecer resúmenes modernos.

La model card declara resultados de un "examen sellado" de 50 preguntas retenidas: F1 de 0,133 en el modelo base frente a 0,310 tras el ajuste fino, y victoria en 39 de 50 comparaciones directas contra su propio modelo base. Estos datos proceden exclusivamente del autor y no están verificados de forma independiente. Conviene señalar una inconsistencia documental relevante: la model card describe el modelo base como "Granite 3.1 1B class (MoE)" con un ajuste LoRA, mientras que los metadatos de Hugging Face indican Qwen/Qwen2.5-1.5B-Instruct como base. Esa discrepancia debe tenerse en cuenta antes de cualquier uso en producción.

El interés del modelo es, por tanto, limitado y muy específico: sirve como experimento de especialización en un dominio histórico concreto y como ejemplo de ajuste fino ligero sobre un modelo pequeño. No es un modelo generalista ni compite en razonamiento, código o matemáticas con modelos de su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la del modelo base; la model card menciona "Granite 3.1 1B class (MoE)", los metadatos indican Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | no disponible (la model card sugiere MoE, pero no se aportan cifras de expertos ni de parámetros activos) |
| Longitud de contexto | no disponible (no se declara en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | GGUF (no se detallan los niveles de cuantización publicados) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de aproximadamente 1,5 mil millones de parámetros. La model card describe un ajuste fino mediante LoRA sobre las matrices q/v con rango 8 y alpha 16, con el router congelado, lo que sugiere una arquitectura de mezcla de expertos en el modelo base declarado. Sin embargo, los metadatos de Hugging Face apuntan a Qwen/Qwen2.5-1.5B-Instruct, que es un transformer denso. Esta contradicción no se resuelve en la información disponible y afecta a la interpretación de la arquitectura real.

Los datos de entrenamiento declarados son exclusivamente textos de confitería de dominio público, con la indicación de que el último 15 % de cada libro fuente se reservó antes de iniciar el entrenamiento para construir un examen sellado de 50 preguntas. No se especifica el número de tokens, la composición exacta del corpus ni si hubo etapas de RLHF o DPO. Tampoco se detalla ninguna innovación técnica más allá del propio ajuste LoRA y de la metodología de evaluación con datos retenidos.

## Capacidades

- Generación de texto conversacional en inglés sobre elaboración tradicional de chocolate y confitería.
- Respuesta con vocabulario y terminología de época (atemperado, conchado, molienda, moldeado, medidas históricas).
- Recuperación de métodos descritos en literatura de dominio público, en lugar de resúmenes modernos.
- Conversación multi-turno básica heredada del modelo base.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Consulta histórica de técnicas de chocolate: un investigador o divulgador puede preguntar cómo se atemperaba el chocolate en el siglo XIX y obtener respuestas con la terminología y los métodos de las fuentes originales, que es exactamente el dominio sobre el que se ajustó.
- Reconstrucción de recetas de época: el modelo puede ayudar a interpretar recetas antiguas de confitería y aclarar medidas y procesos, gracias al vocabulario histórico incluido en el corpus de entrenamiento.
- Apoyo a museos y archivos gastronómicos: para redactar fichas explicativas o responder preguntas del público sobre procesos de elaboración tradicional, con la advertencia de que toda salida debe verificarse contra las fuentes.
- Asistencia a artesanos y chocolateros aficionados: como ayuda para entender descripciones históricas de conchado o molienda antes de adaptarlas a un proceso actual.
- Docencia y talleres de historia de la alimentación: para generar material de discusión sobre cómo evolucionaron las técnicas de confitería, siempre con revisión humana.
- Prototipado de asistentes temáticos: al ser un GGUF de 1 GB, puede desplegarse en local con Ollama para demos de un asistente especializado en historia del chocolate sin infraestructura dedicada.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y corresponden a un examen propio de 50 preguntas retenidas, no a benchmarks estándar:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 en examen sellado (50 preguntas) | 0,133 | 0,310 |
| Comparaciones directas ganadas (de 50) | — | 39 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y las cifras anteriores no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB para cuantizaciones de 4 bits de un modelo de 1,5 mil millones de parámetros; el repositorio ocupa 1,0 GB en GGUF.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en equipos con GPU integrada mediante cuantizaciones agresivas.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-chocolate | 1,54 mil millones | no disponible | Confitería histórica | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base declarada) | 1,54 mil millones | 32.768 tokens | Generalista | apache-2.0 | Safetensors y GGUF |
| drbrentallenjensen-candy (misma línea) | no disponible | no disponible | Confitería histórica | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Inconsistencia documental sobre el modelo base: la model card cita "Granite 3.1 1B class (MoE)" y los metadatos indican Qwen2.5-1.5B-Instruct; conviene verificar la arquitectura real antes de desplegarlo.
- Los resultados del examen sellado proceden del propio autor y no han sido replicados de forma independiente.
- Riesgo elevado de alucinación en detalles históricos concretos, medidas y proporciones, dado el tamaño reducido del modelo y la naturaleza del ajuste.
- Dominio muy restringido: fuera de la confitería histórica, su calidad degrada hacia la del modelo base.
- Solo inglés; no se garantiza un comportamiento correcto en castellano.
- Ventana de contexto no declarada; no debe asumirse la del modelo base sin verificación.
- Aunque la licencia es apache-2.0, la model card incluye atribuciones de autoría y marcas de la línea "Deep Archives" que conviene revisar si se redistribuye.
- No apto para uso en producción sin validación humana y sin contraste con fuentes primarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-chocolate
- Modelo base declarado en metadatos: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelos relacionados de la misma línea: https://huggingface.co/ambitionmagician/drbrentallenjensen-candy, https://huggingface.co/ambitionmagician/drbrentallenjensen-old-recipes, https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
