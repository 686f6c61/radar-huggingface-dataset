# Lapqka88/Stad-AI-200M-V5

## Resumen

Stad AI 200M V5 es un checkpoint de investigación de pesos abiertos con 198.236.736 parámetros, desarrollado por Lapqka88 y entrenado localmente en una RTX 3080 de 10 GB. Se construye mediante expansión progresiva del modelo SmolLM2-135M-Instruct: se copiaron los 30 bloques originales y se insertaron 18 bloques nuevos con proyecciones de atención y MLP inicializadas a cero, siguiendo el enfoque de LLaMA Pro. El resultado es un decoder Llama de 48 capas con anchura 576, 9 cabezas de atención, 3 cabezas KV, vocabulario de 49.152 tokens y contexto de 8.192 tokens.

El modelo resuelve el problema de escalar un modelo pequeño preservando el conocimiento del checkpoint original: antes del entrenamiento, los logits coincidían con el modelo menor en tres pruebas FP32. La etapa de ajuste publicada procesó 121.039 tokens de entrada en entrenamiento de elección contrastiva con destilación de puntuaciones desde Stad V3, sobre 1.280 preguntas etiquetadas, actualizando únicamente los 18 bloques insertados mientras los 30 originales permanecían congelados.

Es relevante ahora como ejemplo reproducible de expansión de arquitectura en hardware de consumo y como banco de pruebas para evaluaciones de modelos por debajo de 200M de parámetros. No obstante, sus resultados en tareas de razonamiento y conocimiento son propios de un modelo de este tamaño: ARC-Challenge 31,06%, CommonsenseQA 19,49% y BoolQ 37,98%, con un diagnóstico en ruso de 0/48 coincidencias exactas estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (48 capas, anchura 576, 9 cabezas de atención, 3 cabezas KV) |
| Parametros totales | 198.236.736 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF: F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | Inglés y ruso (declarados); rendimiento en ruso muy limitado según la propia model card |
| Licencia | other: upstream-apache-2.0-and-project-attribution |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura Llama, ampliado de 30 a 48 capas mediante expansión progresiva. Los 18 bloques nuevos se insertaron con proyecciones de salida de atención y MLP inicializadas a cero, lo que garantiza que la función representada al inicio del entrenamiento sea idéntica a la del modelo base; la model card reporta que los logits coincidieron con el modelo menor en tres pruebas FP32 antes de entrenar. El vocabulario es de 49.152 tokens, heredado del tokenizador de Stad AI 135M Science V3, y el formato de chat es ChatML.

El entrenamiento publicado consistió en elección contrastiva con destilación de puntuaciones desde Stad V3, sobre 1.280 preguntas etiquetadas y 121.039 tokens de entrada, actualizando solo los 18 bloques insertados. Los experimentos también incluyeron SFT solo de asistente. El checkpoint se seleccionó por puntuaciones de desarrollo, reservando las respuestas oficiales de test para evaluación. La model card advierte que los filtros exactos y léxicos no descartan contaminación heredada ni solapamiento semántico, y que el corpus completo de entrenamiento del checkpoint intermedio histórico no está disponible.

## Capacidades

- Generación de texto conversacional en inglés, con formato ChatML.
- Razonamiento básico de sentido común y respuesta a preguntas de opción múltiple, limitado por su tamaño.
- Comprensión lectora elemental (ARC-Easy 62,79% acc_norm).
- Inferencia en CPU mediante pipeline de Transformers o en llama.cpp con los GGUF incluidos.
- Soporte de cuantización a 4 bits (Q4_K_M, Q4_0) para despliegue con huella de memoria mínima.
- No se reporta soporte de tool calling, function calling ni comportamiento agéntico.
- No se reporta modo de razonamiento extendido, visión ni audio.
- Capacidad multilingüe declarada para inglés y ruso, pero el diagnóstico en ruso registró 0/48 coincidencias exactas estrictas y errores de autoidentificación en pruebas de chat.

## Casos de uso

- Investigación sobre expansión de arquitecturas: sirve para reproducir el enfoque de inserción de bloques con inicialización a cero y medir la degradación o preservación de logits frente al modelo base, en una sola GPU de consumo.
- Evaluación comparativa de modelos pequeños: útil como línea base por debajo de 200M de parámetros en arneses como LM Evaluation Harness, con configuraciones y revisiones fijadas en la model card.
- Experimentos de destilación: el pipeline de destilación de puntuaciones desde un modelo mayor (Stad V3) puede replicarse para estudiar cómo transfiere conocimiento un profesor a un alumno de este tamaño.
- Despliegue educativo en CPU: el pipeline de Transformers con `device="cpu"` y los GGUF de 4 bits permiten ejecutar demostraciones de generación de texto en portátiles sin GPU.
- Pruebas de cuantización: los seis variantes GGUF (F16 a Q4_0) permiten medir el impacto de la cuantización en las respuestas generadas, algo que la propia model card señala como factor que altera la salida.
- Prototipado de chatbots con ChatML: adecuado para validar plantillas de conversación y flujos multi-turno en entornos de desarrollo antes de migrar a modelos mayores.
- Estudio de sesgos y contaminación: la advertencia sobre contaminación heredada y solapamiento semántico lo convierte en un caso práctico para auditar datasets de evaluación en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Métrica | Ejemplos | V5 | Stad V3 | GPT-2 Small |
|---|---|---:|---:|---:|---:|
| ARC-Easy | acc_norm | 2376 | 62,79% | 62,16% | 39,69% |
| ARC-Challenge | acc_norm | 1172 | 31,06% | 31,14% | 22,78% |
| OpenBookQA | acc_norm | 500 | 33,60% | 34,40% | 26,60% |
| HellaSwag | acc_norm | 10042 | 43,42% | no disponible | no disponible |
| PIQA | acc_norm | 1838 | 67,14% | no disponible | no disponible |
| WinoGrande | acc | 1267 | 51,22% | no disponible | no disponible |
| BoolQ | acc | 3270 | 37,98% | no disponible | no disponible |
| CommonsenseQA | acc | 1221 | 19,49% | no disponible | no disponible |

Resultados adicionales reportados: ArithMark 2.0 con 38,64% sobre 2.500 preguntas; diagnóstico en ruso con 0/48 coincidencias exactas estrictas. Las evaluaciones completas de IFEval, GSM8K, MMLU y ejecución de código no se han publicado. Los resultados se midieron con LM Evaluation Harness en la revisión d85f735223f11699765e2f5490ee526a3fe1b1e5 y Transformers 4.57.6.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,4 GB para los pesos (198M parámetros × 2 bytes), más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en Q4_K_M: en torno a 0,15 GB para los pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; RTX 3080, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y solo tendrían sentido para entrenamiento o evaluación por lotes.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas integradas con suficiente memoria compartida para las variantes cuantizadas.
- Opciones de despliegue: Transformers (pipeline), llama.cpp con los GGUF incluidos, y cualquier runtime compatible con safetensors y arquitectura Llama.
- Latencia y throughput: no disponible. El modelo fue entrenado en una RTX 3080 de 10 GB, pero no se publican cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stad AI 200M V5 | 198.236.736 | 8.192 | other (upstream Apache 2.0 + atribución) | Hugging Face, safetensors y GGUF |
| SmolLM2-135M-Instruct (base) | 135M | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| GPT-2 Small | 124M | 1.024 | MIT | Hugging Face |
| Stad AI 135M Science V3 (ancestro) | 135M | no disponible en la información proporcionada | no disponible | Hugging Face |

En rendimiento, V5 supera a GPT-2 Small en ARC-Easy (62,79% frente a 39,69%) y ARC-Challenge (31,06% frente a 22,78%), y se mantiene prácticamente igual a Stad V3 en ARC-Easy y ARC-Challenge, con ligera caída en OpenBookQA (33,60% frente a 34,40%). No se dispone de datos de benchmarks de SmolLM2-135M-Instruct en la información proporcionada para una comparación directa.

## Limitaciones y advertencias

- Modelo experimental de investigación: la model card indica explícitamente que el release es experimental y que los resultados varían por tarea.
- Riesgo alto de alucinación y respuestas incorrectas: CommonsenseQA 19,49% y BoolQ 37,98% reflejan un conocimiento factual y de sentido común muy limitado.
- Multilingüismo deficiente: el diagnóstico en ruso registró 0/48 coincidencias exactas estrictas y errores de autoidentificación en pruebas de chat, pese a declarar ruso como idioma soportado.
- Posible contaminación de datos: los filtros exactos y léxicos no descartan contaminación heredada ni solapamiento semántico en los conjuntos de evaluación.
- Corpus de entrenamiento incompleto: el corpus completo del checkpoint intermedio histórico no está disponible, lo que limita la reproducibilidad total.
- Licencia no estándar: "upstream-apache-2.0-and-project-attribution" combina la licencia Apache 2.0 del upstream con requisitos de atribución del proyecto; conviene revisar el archivo LICENSE antes de uso comercial.
- La cuantización altera las respuestas generadas, según advierte la propia model card.
- Sin evaluaciones publicadas de IFEval, GSM8K, MMLU ni ejecución de código, por lo que no hay evidencia de capacidades de instrucción, matemáticas o programación.
- No apto para producción en tareas que requieran fiabilidad factual, soporte multilingüe real o razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lapqka88/Stad-AI-200M-V5
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Paper de referencia LLaMA Pro: https://arxiv.org/abs/2401.02415
- Metadatos de procedencia: provenance.json (en el repositorio del modelo)
- Resultados y errores estándar: benchmarks.json (en el repositorio del modelo)
- Variantes GGUF: carpeta gguf del repositorio del modelo
