# nassimjp/Nazo-LFM3-1.7B-GGUF

## Resumen

Nazo-LFM3-1.7B-GGUF es la conversión al formato GGUF del modelo Nazo-LFM3-1.7B, un ajuste fino con instrucciones centrado en pastún (ps) construido sobre LiquidAI/LFM3-1.7B. Lo desarrolla el usuario independiente nassimjp y está pensado como asistente de redacción y explicación para vocabulario, terminología, semántica y razonamiento lingüístico en pastún, un idioma de bajos recursos. La conversión a GGUF se realizó con Unsloth y permite inferencia local y offline mediante llama.cpp en CPU o GPU de consumo.

El modelo conserva la arquitectura del LFM3-1.7B original (transformer de aproximadamente 1.730 millones de parámetros) y se ha afinado únicamente con muestras de un solo turno del dataset nassimjp/nazo-istadlal-beta. Esa decisión de diseño explica su comportamiento: rinde bien en preguntas autocontenidas de definición y explicación, pero carece de política aprendida para corrección multi-turno y autoevaluación consistente.

Su relevancia actual reside en dos factores: cubre una laguna práctica en NLP de bajos recursos para pastún con un modelo pequeño que cabe en hardware modesto, y su licencia Apache 2.0 facilita su reutilización comercial y su integración en pipelines de investigación. El repositorio incluye por ahora una única conversión en FP16 (F16), sin cuantizaciones de menor precisión publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea n_ctx=4096 |
| Tipos de cuantización | F16 (única publicada); Q8_0, Q5_K_M y Q4_K_M anunciadas como posibles en revisiones futuras |
| Idiomas soportados | pastún (ps), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de aproximadamente 1.730 millones de parámetros. Sobre esa base se aplicó un ajuste fino con instrucciones (instruction tuning) empleando el dataset nassimjp/nazo-istadlal-beta, restringido a muestras de un solo turno. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles.

La innovación técnica destacable no está en la arquitectura, sino en el enfoque de especialización: el ajuste se orienta a razonamiento lingüístico en pastún (definiciones, colocaciones, semántica léxica y terminología gramatical). La conversión a GGUF se realizó con Unsloth. Los datos de entrenamiento de origen incluyen secciones con etiquetas think, por lo que la salida puede incluir ocasionalmente texto con estilo de razonamiento. No se documentan mecanismos como decodificación especulativa ni atención lineal específicos de este ajuste.

## Capacidades

- Generación de texto y explicación en pastún e inglés, con respuestas estructuradas en secciones, encabezados y listas.
- Definición y explicación de palabras y términos en pastún, incluida la consulta de vocabulario y colocaciones con ejemplos contextuales.
- Razonamiento lingüístico sobre gramática pastún: caso directo frente a oblicuo (څوک / چا), interrogativos de cantidad frente a masa (څو / څومره) y adverbios de lugar, tiempo, causa y modo (چېرې / کله / ولې / څنګه), con recuerdo correcto cuando la regla está en contexto o se le proporciona.
- Redacción de explicaciones de términos en pastún adaptadas a un público infantil.
- Seguimiento de instrucciones en pastún en preguntas bien delimitadas y autocontenidas.
- Aceptación de correcciones y revisión de terminología dentro de un mismo turno.
- Capacidad conversacional (etiqueta conversational en el repositorio) y compatibilidad con endpoints.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento es de un solo turno.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Consulta de vocabulario en pastún: un usuario pregunta por el significado de una palabra o término y el modelo devuelve una definición estructurada con matices; es adecuado porque el ajuste se entrenó específicamente con consultas de definición de un solo turno.
- Redacción de material divulgativo infantil: el modelo genera explicaciones sencillas de términos pastunes para docentes o editores, que después revisa un hablante nativo antes de publicar.
- Investigación en NLP de bajos recursos: sirve como punto de partida para experimentos de instruction tuning en pastún, con licencia Apache 2.0 y pesos GGUF fáciles de desplegar en entornos de laboratorio.
- Inferencia local y offline: despliegue con llama.cpp en un portátil o estación de trabajo sin conexión, útil en contextos con conectividad limitada o requisitos de privacidad.
- Asistencia a traductores y lexicógrafos: consulta rápida de colocaciones y terminología gramatical como borrador que el profesional contrasta con una gramática de referencia.
- Prototipado de asistentes conversacionales en pastún: integración vía llama-cpp-python en aplicaciones de chat para preguntas autocontenidas, manteniendo cada turno como una consulta independiente.
- Evaluación comparativa de cuantizaciones: al existir una versión F16, sirve para medir la degradación que introducen futuras cuantizaciones Q8_0 o Q4_K_M en tareas léxicas en pastún.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una evaluación cualitativa mediante una conversación multi-turno sobre gramática pastún y una consulta de un solo turno sobre la letra ښ, sin métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 ocupa aproximadamente 3,5 GB (tamaño del repositorio); con overhead de contexto y runtime, se recomienda al menos 4-5 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; una RTX 3060, RTX 4060 o superior es suficiente para el F16. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), llama-cpp-python, y cualquier runtime compatible con GGUF. Ollama, vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización empleada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nazo-LFM3-1.7B-GGUF | 1.728.801.600 | no disponible (ejemplo con 4096) | ps, en | Apache 2.0 | GGUF |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.600 | no disponible | no disponible | no disponible | safetensors |
| nassimjp/Nazo-LFM3-1.7B (fuente) | 1.728.801.600 | no disponible | ps, en | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Como alternativas de la misma categoría (modelos pequeños especializados en idiomas de bajos recursos) no se han identificado candidatos concretos en la información disponible.

## Limitaciones y advertencias

- Distribución de entrenamiento de un solo turno: no hay política aprendida para corrección multi-turno, eliminación de ejemplos erróneos ni consistencia entre turnos.
- Generación de ejemplos poco fiable: produce con frecuencia oraciones de ejemplo agramaticales o sin sentido y las etiqueta como correctas; deben verificarse con un hablante nativo antes de usarlas.
- Autocorrección contradictoria: en un mismo turno puede calificar una oración como incorrecta y correcta a la vez, e introducir nueva meta-comentario que contradice turnos anteriores bajo presión de corrección.
- Terminología inventada: genera términos no estándar que requieren corrección externa.
- Imprecisión fonética y ortográfica: la respuesta sobre la letra ښ es en general correcta pero imprecisa en la articulación y no señala la variación dialectal.
- Sin etiquetado dialectal: no distingue realizaciones del pastún meridional y septentrional (por ejemplo /ʂ/ ~ /ʃ/ ~ /x/ para ښ) y puede presentar una realización como universal.
- No es autoridad gramatical: los enunciados de reglas y la terminología deben contrastarse con una gramática pastún de referencia.
- Efectos de cuantización: las cuantizaciones de menor precisión pueden reducir fluidez y exactitud respecto al F16; para máxima calidad debe usarse LFM3-1.7B.F16.gguf.
- Trazas de razonamiento: los datos de entrenamiento incluyen secciones con etiquetas think, por lo que la salida puede incluir ocasionalmente texto con estilo de razonamiento.
- Licencia: Apache 2.0 permite uso comercial, pero la calidad en pastún exige verificación humana antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Nazo-LFM3-1.7B-GGUF
- Modelo fuente ajustado: https://huggingface.co/nassimjp/Nazo-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/nazo-istadlal-beta
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
