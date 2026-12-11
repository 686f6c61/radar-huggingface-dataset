# koiralasmn/askdafa-qwen3-8b-lora

## Resumen

AskDafa es un adaptador LoRA para el modelo Qwen3-8B, desarrollado por el usuario koiralasmn, orientado a responder preguntas de la ciudadanía nepalí sobre impuesto sobre la renta, TDS (retención en la fuente), impuesto salarial y VAT (IVA nepalí). El adaptador no está pensado para funcionar de forma autónoma, sino como componente de un sistema de generación aumentada por recuperación (RAG) en el que una búsqueda selecciona ocho fragmentos de una biblioteca de leyes fiscales nepalesas y el modelo redacta la respuesta a partir de ellos, con un estilo que el autor denomina "work first, answer last" (primero el cálculo, después la respuesta).

Se trata de una publicación de investigación, no de un producto listo para producción. El propio autor advierte de que el adaptador no supera de forma clara al modelo base: con búsqueda activa pasa 69 de 100 preguntas públicas frente a 63 del Qwen3-8B sin adaptar, una diferencia de +6 que queda por debajo del umbral de +8 fijado antes de la prueba. En un conjunto más difícil de nivel de examen de contador público (CA), la diferencia es de 56 frente a 54 sobre 140 preguntas, también sin significación estadística. La mayor parte de la calidad del sistema proviene de la biblioteca legal, la búsqueda y el prompt, no del entrenamiento del adaptador.

El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parámetros con modo de razonamiento (thinking mode) y ventana de contexto larga; el adaptador añade únicamente pesos LoRA de bajo rango sobre él. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de bajo rango (rango no disponible) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Q4_K_M GGUF (usada en las evaluaciones del autor); otras no disponibles |
| Idiomas soportados | ingles (en), nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M para las pruebas en Ollama |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT/LoRA sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros. No se especifican en la información disponible el rango del adaptador, el número de módulos adaptados, la tasa de aprendizaje ni el número de pasos de entrenamiento. El conjunto de datos de entrenamiento es koiralasmn/askdafa-nepal-tax-law, una biblioteca de leyes fiscales nepalesas con pasajes citables y un conjunto de preguntas públicas, pero no se detalla el volumen de tokens ni la composición exacta del corpus de entrenamiento.

El autor indica explícitamente que el entrenamiento no enseñó la ley al modelo: sin pasajes de recuperación, el adaptador inventó legislación en 84 de 100 respuestas y solo aprobó 1 pregunta. Lo que aprendió fue un patrón de respuesta condicionado a los pasajes recuperados. No se menciona el uso de RLHF ni DPO. Las evaluaciones se realizaron con modo de razonamiento activado (etiquetas think) y también con él desactivado en el conjunto de examen CA, donde el adaptador pasó 42 de 140 (30 %) frente a los 56 de 140 (40 %) con razonamiento activo.

## Capacidades

- Generación de texto y respuesta a preguntas sobre legislación fiscal nepalesa (renta, TDS, salario, VAT) a partir de pasajes recuperados.
- Citación de secciones legales concretas cuando la recuperación le proporciona el texto relevante.
- Razonamiento multi-paso moderado en modo thinking, con mejora limitada en preguntas de cálculo.
- Capacidad de aplicar tipos impositivos y calcular importes retenidos en casos simples (por ejemplo, retención del 20 % sobre comisiones a agentes de seguros).
- Soporte bilingüe inglés-nepalí en la formulación de preguntas y respuestas.
- Integración en pipelines RAG: el adaptador asume que recibe ocho pasajes de contexto por consulta.
- No dispone de tool calling ni function calling documentado en la información disponible.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Asistencia fiscal de primera línea en Nepal: el adaptador, integrado en el sistema AskDafa con búsqueda sobre la biblioteca legal, puede responder consultas de ciudadanos sobre retenciones salariales o TDS citando la sección aplicable, siempre que un profesional revise la respuesta final.
- Búsqueda y explicación de normativa: dado un pasaje legal recuperado, el modelo localiza la sección y explica su contenido en lenguaje llano, una tarea en la que rinde mejor (39 de 50 aciertos en preguntas de tipo lookup).
- Formación de contadores y estudiantes: como herramienta de práctica sobre preguntas de nivel CA, con la advertencia de que solo acierta en torno al 40 % en ese nivel de dificultad.
- Investigación sobre RAG en dominios legales de bajos recursos: el adaptador y su conjunto de datos público permiten reproducir y contrastar los resultados del autor, que publica el código, el paper y el test.
- Prototipado de asistentes fiscales multilingües inglés-nepalí: sirve como base para experimentar con prompts, recuperación y cuantización en un contexto de idioma de bajos recursos.
- Evaluación comparativa de adaptadores LoRA frente a modelos base: el diseño del test (ciego, con criterios escritos y umbral predefinido) es reutilizable para medir si un ajuste fino aporta valor real sobre RAG.

## Benchmarks y rendimiento

Datos publicados por el autor, con evaluación ciega por revisores de IA y criterios fijados por escrito. Todas las ejecuciones en Ollama con GGUF Q4_K_M, mismo prompt y misma búsqueda, modo thinking activado salvo donde se indique.

| Modelo | Aprobadas | Lookup (50) | Apply (50) | Ley inventada |
|---|---|---|---|---|
| Qwen3-8B solo, sin búsqueda | 0/100 | 0 | 0 | 99 |
| Adaptador solo, sin búsqueda | 1/100 | – | – | 84 |
| Qwen3-8B + búsqueda AskDafa | 63/100 | 39 | 24 | 11 |
| Adaptador + búsqueda AskDafa | 69/100 | 39 | 30 | 7 |

Conjunto de estrés de 140 preguntas de nivel CA (80 de exámenes profesionales recientes, 60 de una academia; privado, no publicado):

| Modelo | Aprobadas | Ley inventada |
|---|---|---|
| Qwen3-8B + búsqueda AskDafa | 54/140 (39 %) | 25 |
| Adaptador + búsqueda AskDafa | 56/140 (40 %) | 26 |
| Adaptador + búsqueda, sin thinking | 42/140 (30 %) | no disponible |

El adaptador ganó 14 preguntas y perdió 8 en el test principal (+6, por debajo del umbral de +8 fijado de antemano) y ganó 16 frente a 14 en el conjunto CA (+2, no significativo). En el split `everyday`, que reformula las 50 preguntas de lookup con lenguaje cotidiano, el modelo base con búsqueda pasó 29 de 50 frente a 39 de 50 con lenguaje jurídico; el adaptador no se evaluó en ese split.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, el modelo base de 8.000 millones de parámetros ocupa en torno a 5-6 GB de VRAM, más el adaptador LoRA (repositorio de 0,2 GB) y el contexto; en FP16 se requieren aproximadamente 16 GB solo para los pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; RTX 4090 (24 GB) para FP16 con contexto amplio; RTX 3090, RTX 4080 o RTX 4070 Ti (12-16 GB) para cuantización Q4_K_M o Q5.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más usando GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: Ollama (usado por el autor en las evaluaciones), llama.cpp con GGUF, vLLM o TGI con los pesos PEFT fusionados al modelo base; también es posible cargar el adaptador sobre Qwen3-8B con la librería PEFT en Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AskDafa LoRA (este) | 8.000 M (base) + LoRA | heredado del base | 69/100 con búsqueda; 56/140 en CA | Apache 2.0 | Hugging Face |
| Qwen3-8B sin adaptar | 8.000 M | heredado del base | 63/100 con búsqueda; 54/140 en CA | Apache 2.0 | Hugging Face |
| Qwen3-8B sin búsqueda | 8.000 M | heredado del base | 0/100; 99 respuestas con ley inventada | Apache 2.0 | Hugging Face |
| Adaptador sin búsqueda | 8.000 M (base) + LoRA | heredado del base | 1/100; 84 respuestas con ley inventada | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros adaptadores legales o modelos especializados en fiscalidad nepalesa en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no debe usarse sin la biblioteca legal y la búsqueda: solo, aprueba 1 de 100 preguntas e inventa legislación en 84 de 100 respuestas.
- La mejora sobre el modelo base no es estadísticamente significativa (+6 sobre un umbral de +8 en el test principal; +2 en el conjunto CA).
- Alrededor de 6 de cada 10 respuestas son correctas en preguntas públicas simples y 4 de cada 10 en preguntas de nivel CA; no es apto para decisiones fiscales reales sin revisión de un profesional cualificado.
- El autor declara explícitamente que no constituye asesoramiento fiscal ni legal.
- El conjunto de preguntas públicas fue generado por IA a partir de la misma biblioteca que lee la búsqueda, por lo que su redacción se aproxima a la ley; con lenguaje cotidiano el rendimiento cae (29 de 50 frente a 39 de 50 en el modelo base).
- El adaptador es más débil en la aplicación de la norma y el cálculo que en la localización y explicación de secciones.
- Idiomas limitados a inglés y nepalí; no se documenta soporte de otros idiomas.
- Riesgo de alucinación de secciones y tipos impositivos, documentado en los ejemplos del autor (por ejemplo, citar la sección 19, sobre depreciación, para una retención).
- No se han publicado análisis de sesgos en la información disponible.
- El conjunto de examen CA utilizado para el estrés es privado y no se ha publicado, lo que limita la reproducibilidad de esa parte de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koiralasmn/askdafa-qwen3-8b-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código: https://github.com/koiralasumann/askdafa
- Biblioteca legal y test público: https://huggingface.co/datasets/koiralasmn/askdafa-nepal-tax-law
- Paper: https://github.com/koiralasumann/askdafa/blob/main/paper/askdafa-paper.pdf
