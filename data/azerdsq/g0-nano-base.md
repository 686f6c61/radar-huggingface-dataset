# AZERDSQ/G0-nano-base

## Resumen

G0-nano-base es un modelo de lenguaje causal de 62,1 millones de parámetros desarrollado por AZERDSQ, entrenado desde cero y pensado como punto de partida para experimentación en generación de texto. Su principal particularidad es el entorno de entrenamiento: se ha completado de extremo a extremo en un único NVIDIA Jetson con 8 GB de memoria unificada, sin GPU en la nube ni configuraciones multi-GPU, lo que lo convierte en una referencia práctica para proyectos de bajo presupuesto y para validar que arquitecturas modernas pueden entrenarse en hardware de borde.

Arquitectura decoder-only estilo Llama, con 12 capas, dimensión oculta de 640, atención GQA (10 cabezas de consulta y 2 de clave/valor, head_dim 64), RoPE con theta 10000, SwiGLU y RMSNorm. La longitud de contexto es de 1024 tokens y el vocabulario es de 16 384 tokens con tokenizador SentencePiece. Es un checkpoint base: predice el siguiente token y completa texto, pero no está ajustado a instrucciones ni tiene formato de chat.

La relevancia actual radica en que el autor publica también el stack de entrenamiento (repositorio AZERDSQ131/G0-nano), algo inusual en modelos de este tamaño, y ofrece un hermano ajustado a instrucciones (G0-nano-instruct). El modelo está publicado con licencia Apache 2.0 y se distribuye en safetensors, además de estar disponible en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA + RoPE + SwiGLU + RMSNorm) |
| Parametros totales | 62,1 M (embeddings compartidos con la cabeza de LM) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible en la ficha; el repositorio en Ollama sugiere formatos compatibles con GGUF, sin detalle de cuantizaciones publicadas |
| Idiomas soportados | ingles (no disponible en metadatos del Hub; la model card indica "English only") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code); tag GGUF/Ollama en el repositorio de Ollama |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only con las decisiones habituales de la familia Llama: 12 capas, tamaño oculto de 640, red feed-forward SwiGLU con dimensión intermedia de 1728, normalización RMSNorm y codificación posicional RoPE con theta igual a 10000. La atención usa Grouped-Query Attention con 10 cabezas de consulta y 2 cabezas de clave/valor (head_dim 64), lo que reduce el coste de memoria en la caché KV. Los embeddings están compartidos con la cabeza de salida del modelo de lenguaje, una decisión que ahorra parámetros en un presupuesto muy ajustado. El vocabulario es de 16 384 tokens con SentencePiece.

El entrenamiento se ha realizado con objetivo de predicción causal del siguiente token sobre texto en inglés de web y libros, en un único NVIDIA Jetson con 8 GB de memoria unificada. La model card no detalla el número total de tokens ni la composición exacta del dataset, ni indica si hubo fases de aprendizaje por refuerzo o preferencias; al ser un checkpoint base, no incluye ajuste supervisado a instrucciones ni formato de chat. La implementación es personalizada (código custom en el repositorio) y el autor publica el stack de entrenamiento completo solo para la línea G0.

## Capacidades

- Generacion de texto autoregresiva y completado de texto en ingles (next-token prediction).
- Inferencia sobre textos de hasta 1024 tokens de contexto.
- Generacion de una unica secuencia; no soporta inferencia por lotes con padding segun la propia model card.
- No soporta tool calling ni function calling: no hay formato de herramientas ni ajuste para ello.
- No soporta agentes ni razonamiento multi-paso: el modelo no esta alineado para seguir instrucciones.
- Idioma: solo ingles; no hay cobertura multilingue declarada.
- Sin capacidades especiales de vision, audio, modo pensamiento ni etiquetas think.

## Casos de uso

- Experimentacion y docencia en entrenamiento desde cero: el modelo sirve como referencia reproducible para medir costes y tiempos reales de entrenar una arquitectura Llama en un Jetson de 8 GB, con el stack de entrenamiento publicado en GitHub.
- Completado de texto en aplicaciones controladas: dado un prefijo, el modelo continua frases o parrafos con fines de demostracion, prototipado o generacion de texto de relleno, donde la coherencia a largo plazo no es critica.
- Investigacion sobre atencion GQA y bajo parametraje: con 62,1 M de parametros y 2 cabezas KV, es un banco de pruebas barato para comparar decisiones de arquitectura (RoPE, SwiGLU, embeddings compartidos) frente a variantes propias.
- Pruebas de despliegue en entornos con memoria limitada: permite validar pipelines de transformers con trust_remote_code, y de Ollama mediante `ollama run azerdsq/g0-nano-base`, en hardware de borde como Jetson o mini-PCs ARM.
- Base para ajuste fino posterior: al ser un checkpoint preentrenado en ingles y con licencia Apache 2.0, puede servir como inicializacion para SFT o LoRA en tareas de dominio concreto (por ejemplo, clasificacion o generacion interna), aprovechando su bajo coste de fine-tuning.
- Evaluacion de benchmarks con lm-evaluation-harness: el propio autor publica resultados zero-shot, por lo que es util como caso de estudio de evaluacion de modelos diminutos y para reproducir la metodologia de medicion como piso de comparacion.
- Generacion de datos sinteticos cortos y escaneo de corpus: para tareas de baja exigencia de coherencia, como pre etiquetado o generacion de texto de muestra con contexto acotado a 1024 tokens.

## Benchmarks y rendimiento

Resultados publicados por el autor, zero-shot sobre los conjuntos de test completos, con `lm-evaluation-harness` 0.4.11 y metrica `acc`:

| Tarea | G0-nano-base | G0-nano-instruct |
|---|---:|---:|
| LAMBADA (OpenAI) | 19,39 % | 18,34 % |
| PIQA | 58,98 % | 59,09 % |
| WinoGrande | 52,17 % | 51,70 % |
| ARC-Easy | 45,66 % | 43,31 % |
| ARC-Challenge | 18,17 % | 20,99 % |
| HellaSwag | 27,21 % | 27,21 % |
| SciQ | 66,70 % | 66,80 % |
| Media | 41,18 % | 41,06 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 248 MB; en fp16/bf16 unos 124 MB. Con cuantizacion de 8 bits o 4 bits el footprint de pesos baja a decenas de megabytes, aunque la model card no publica cuantizaciones concretas.
- Cabe ampliamente en cualquier GPU de consumo, incluso en tarjetas con 4 GB de VRAM o en CPU: la model card confirma que se ha entrenado en un Jetson de 8 GB de memoria unificada.
- GPU recomendadas: no es necesario hardware de centro de datos (A100/H100). Cualquier RTX 3060 o superior, Jetson Orin Nano o incluso CPU moderna son suficientes.
- Opciones de despliegue: Hugging Face Transformers (con trust_remote_code=True), Ollama (`ollama run azerdsq/g0-nano-base`) y utilidades compatibles con GGUF si el autor publica esa conversion. No hay detalles publicados de integracion con vLLM o TGI.
- Latencia y throughput: no se han publicado mediciones. Por el tamano del modelo (62,1 M) y el contexto de 1024 tokens, la generacion en CPU y en GPU de consumo es viable, pero sin cifras oficiales.
- Restriccion practica: la model card indica generacion de una unica secuencia (sin inferencia por lotes con padding), lo que limita el throughput agregado en escenarios de alta concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en los benchmarks del autor |
|---|---|---|---|---|---|
| G0-nano-base | 62,1 M | 1024 | Apache 2.0 | HF, Ollama, GitHub | media 41,18 % en harness 0.4.11 |
| G0-nano-instruct | 62,1 M | 1024 | Apache 2.0 | HF | media 41,06 % en los mismos benchmarks |
| Modelos de 60-70 M de la familia Pythia/GPT-Neo | ~70 M | 2048 (en Pythia) | MIT / Apache (segun variante) | HF | no disponible en la informacion proporcionada |
| RNN diminutas del estilo RWKV-一个小 tamano | no disponible | no disponible | no disponible | HF | no disponible en la informacion proporcionada |

Nota: las comparativas con terceros no aportan numeros porque la informacion proporcionada solo incluye resultados del propio autor. La comparacion directa mas relevante es frente a su hermano ajustado a instrucciones, G0-nano-instruct, cuyos resultados son practicamente identicos en tareas zero-shot.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: 62,1 M de parametros restringen el contenido aprendido; el modelo puede generar completados fluidos pero incorrectos, con riesgo alto de alucinacion.
- Contexto corto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no se declara soporte multilingue ni se garantiza calidad en castellano.
- No es un modelo de chat ni de instrucciones: responde con completado de texto, no con respuestas a preguntas ni con seguimiento de tareas.
- Sin tool calling ni capacidad de agentes.
- Inferencia de una sola secuencia: no admite generacion por lotes con padding segun el autor, lo que limita su uso en servicios concurrentes.
- Requiere trust_remote_code=True: se ejecuta codigo personalizado del repositorio, lo que introduce un riesgo de seguridad que debe evaluarse antes de integrarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye los datos de entrenamiento ni los checkpoints intermedios, lo que dificulta la trazabilidad y la auditoria de sesgos.
- La model card desaconseja explicitamente el uso en decisiones de alto impacto, verificacion factual, asesoramiento medico o legal y acciones autonomos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G0-nano-base
- Version ajustada a instrucciones: https://huggingface.co/AZERDSQ/G0-nano-instruct
- Repositorio de entrenamiento (G0): https://github.com/AZERDSQ131/G0-nano
- Pagina del autor en Hugging Face: https://huggingface.co/AZERDSQ
- Ollama: https://ollama.com/azerdsq/g0-nano-base
