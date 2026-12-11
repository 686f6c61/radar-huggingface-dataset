# ExtraX1/TinyCyclic-0.4B-Base

## Resumen

TinyCyclic-0.4B-Base es un modelo de lenguaje experimental de aproximadamente 0,4 mil millones de parámetros desarrollado por el usuario independiente ExtraX1. Su rasgo distintivo es el uso de una arquitectura de transformer con capas repetidas (looped transformer): en lugar de apilar más capas, reutiliza un conjunto reducido de 14 capas únicas que se recorren 3 veces, alcanzando una profundidad efectiva de 30 capas con un coste de parámetros mucho menor. El modelo se distribuye como base, sin ajuste fino supervisado ni alineación, y se encuentra en estado de desarrollo activo según su propia model card.

El modelo se entrena sobre una mezcla de 5.300 millones de tokens repartidos en cuatro dominios (inglés, ruso, código y lógica/matemáticas, más una porción menor de chino), tokenizados con un BPE propio de 64.000 tokens. La ventana de contexto declarada es de 4.096 tokens, limitada explícitamente a la fase de prueba de concepto. Los idiomas principales son inglés, ruso y chino, aunque el ruso concentra una parte sustancial del corpus.

Su relevancia es fundamentalmente de investigación: sirve como banco de pruebas para estudiar si la profundidad efectiva obtenida por recurrencia de capas compensa la falta de parámetros brutos en modelos pequeños. No obstante, conviene subrayar que el repositorio ocupa 63,2 GB, no tiene descargas ni valoraciones, no publica benchmarks y su licencia es personalizada, lo que lo aleja de un uso en producción sin una evaluación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (14 capas únicas, 3 ciclos, profundidad efectiva de 30 capas) |
| Parametros totales | ~0,4 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (fase PoC) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, ruso, chino |
| Licencia | ExtraLODL v1.1 (ExtraX0 Liberal Open Development License) LM Edition |
| Formato de pesos | No disponible (el repositorio contiene chunkos `.bin` de tokens en `prepared_tokens/`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas recurrentes o "looped": el modelo define 14 capas únicas y las ejecuta en tres pasadas sucesivas, de modo que la información se refina a lo largo de una profundidad efectiva de 30 capas sin incrementar el número de matrices de pesos. Este enfoque busca un equilibrio entre capacidad de representación y eficiencia de parámetros, un área de investigación activa en modelos pequeños. El tokenizador es un BPE personalizado de 64.000 tokens, publicado de forma independiente en el repositorio ExtraX1/TinyCyclic-Tokenizer.

El preentrenamiento se realiza sobre una mezcla de 5.300 millones de tokens: 2.400 millones en inglés (2.100 de FineWeb-Edu y 0,3 de un corpus de filosofía), 1.400 millones en ruso (Wikipedia en ruso y configuraciones `habr`, `textbook` y `philosophy` de DaruLM), 750 millones de código de The Stack v3, 500 millones de lógica y matemáticas de OpenMathInstruct-2 con cadenas de razonamiento, y 250 millones de chino de FineWeb-Edu-Chinese-V2.2. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna otra fase de alineación; la model card indica que el SFT con un "carácter cínico" está planificado pero no completado.

## Capacidades

- Generación de texto autoregresiva en inglés, ruso y chino, con vocabulario BPE propio de 64.000 tokens.
- Razonamiento matemático básico, apoyado en el corpus OpenMathInstruct-2 con soluciones paso a paso.
- Generación de código, gracias a los 750 millones de tokens de The Stack v3.
- Comprensión de textos filosóficos y abstractos por la inclusión del Philosophy Corpus y de configuraciones filosóficas de DaruLM.
- Conocimiento enciclopédico multilingüe procedente de Wikipedia en ruso y de corpus educativos en inglés y chino.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de las cadenas de pensamiento presentes en los datos.
- No se documenta modo de pensamiento explícito ni capacidades de visión o audio.
- El modelo es una base sin instrucciones: no está ajustado para seguir órdenes ni para conversar de forma alineada.

## Casos de uso

- Investigación sobre arquitecturas eficientes: el modelo permite comparar el rendimiento de un transformer con capas repetidas frente a uno denso de profundidad equivalente, midiendo perplejidad y calidad de generación con el mismo presupuesto de parámetros.
- Generación de texto en ruso para prototipos internos: con 1.400 millones de tokens en ruso, es adecuado para experimentar con completado de texto enciclopédico y técnico antes de invertir en modelos mayores.
- Experimentos de continuación de código en entornos controlados: los 750 millones de tokens de The Stack v3 permiten probar autocompletado y generación de fragmentos, siempre con revisión humana y sin exponerlo a producción.
- Fine-tuning académico sobre dominios concretos: al ser un modelo base pequeño, se puede ajustar con recursos modestos para tareas de clasificación, resumen o extracción en inglés o ruso.
- Estudio de currículos de datos multilingües: la mezcla documentada por dominio facilita analizar cómo afecta la proporción de cada lengua al rendimiento cruzado entre inglés, ruso y chino.
- Reproducción de experimentos de tokenización: al publicar el tokenizador y los tokens preparados en `.bin`, permite reproducir el preprocesado y estudiar el impacto del vocabulario BPE en el entrenamiento.
- Docencia y divulgación: sirve para ilustrar en cursos el funcionamiento de transformers recurrentes y el proceso completo de preentrenamiento desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~0,4 mil millones de parámetros, en FP16 el modelo ocuparía del orden de 0,8 GB de pesos; en cuantizaciones de 8 bits o 4 bits bajaría a aproximadamente 0,4 GB y 0,2 GB respectivamente. Estas cifras son estimaciones por tamaño y no están confirmadas por el autor.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB de VRAM debería poder alojar el modelo en FP16; para entrenamiento o ajuste fino conviene una RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que existan pesos en un formato compatible.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura personalizada, es probable que requiera código propio del autor y no funcione con los runners estándar sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCyclic-0.4B-Base | ~0,4B | 4.096 | Looped transformer (14 capas x 3 ciclos) | ExtraLODL v1.1 | Hugging Face, sin descargas |
| Qwen2.5-0.5B | ~0,5B | 32.768 | Transformer denso | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-360M | ~0,36B | 8.192 | Transformer denso | Apache 2.0 | Hugging Face, con benchmarks publicados |
| TinyLlama-1.1B | ~1,1B | 2.048 | Transformer denso | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparación es orientativa: los tres alternativos son transformers densos convencionales con licencias permisivas, benchmarks publicados y soporte en herramientas estándar, mientras que TinyCyclic apuesta por una arquitectura experimental sin métricas públicas ni ecosistema de despliegue.

## Limitaciones y advertencias

- Modelo en estado de desarrollo: la propia model card lo marca como "under construction" y el preentrenamiento a gran escala figura como pendiente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que cualquier evaluación debe hacerla el usuario.
- Sin alineación: al ser un modelo base, no sigue instrucciones y puede generar contenido inapropiado o incoherente.
- Riesgo de alucinación alto, agravado por el tamaño reducido y por la falta de ajuste fino.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a inglés, ruso y chino; el español no figura entre los idiomas soportados.
- Licencia personalizada ExtraLODL v1.1: es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia estándar reconocida.
- Arquitectura no estándar: la integración con frameworks de inferencia habituales puede requerir código específico.
- Repositorio de 63,2 GB con chunkos de tokens: conviene verificar qué contiene antes de descargarlo completo.
- Sin descargas ni valoraciones: no hay comunidad que haya validado el modelo.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExtraX1/TinyCyclic-0.4B-Base
- Tokenizador: https://huggingface.co/ExtraX1/TinyCyclic-Tokenizer
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset DaruLM: https://huggingface.co/datasets/dichspace/darulm
- Dataset The Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Philosophy Corpus: https://huggingface.co/datasets/LisaMegaWatts/philosophy-corpus
- Dataset FineWeb-Edu-Chinese-V2.2: https://huggingface.co/datasets/opencsg/Fineweb-Edu-Chinese-V2.2
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
