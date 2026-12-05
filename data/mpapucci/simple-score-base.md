# mpapucci/simple-score-base

## Resumen

SIMPLE Score (SImplicity Metric via Preference LEarning) es una métrica aprendida y sin referencia para evaluar la simplificación de textos en inglés. A diferencia de métricas clásicas como SARI o BLEU, no requiere una simplificación de referencia: basta con la frase original y la candidata generada por un sistema o modelo. Devuelve una puntuación `mu` en el rango (-1, 1) y una incertidumbre `sigma` mayor que 0.05, lo que permite filtrar predicciones poco fiables en pipelines de evaluación automática.

El modelo lo desarrolla Michele Papucci (usuario `mpapucci`) y se publica bajo licencia MIT. Se construye como un cross-encoder sobre `microsoft/deberta-v3-base`, con 183.833.090 parámetros totales y pesos en formato safetensors. La versión aquí descrita es la variante `base`; el autor indica que existen también versiones `small` y `large`.

Su relevancia actual radica en que la evaluación de simplificación de textos sigue dependiendo en gran medida de anotaciones humanas costosas. SIMPLE ofrece una alternativa automática, entrenada con aprendizaje de preferencias sobre pares de oraciones, que correlaciona de forma moderada con juicios humanos y presenta una tasa de acierto muy alta frente a candidatos adversariales (copias literales, truncamientos, barajados o eliminaciones excesivas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (DeBERTa-v3-base) con dos cabezas lineales |
| Parametros totales | 183.833.090 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Tarea | text-ranking (evaluación de simplificación) |
| Tamaño del repositorio | 0,7 GB |
| Librería | simple-score |

## Arquitectura y entrenamiento

El modelo es un cross-encoder que recibe la concatenación `[CLS] source [SEP] candidate [SEP]` y produce dos salidas mediante cabezas lineales: `mu = tanh(W h)` y `sigma = softplus(W' h) + 0.05`. La primera representa la calidad de la simplificación y la segunda la incertidumbre asociada. La longitud máxima de entrada es de 512 tokens.

El entrenamiento combina dos objetivos. Por un lado, una pérdida pairwise de Thurstone (Case III), `-log Phi((mu_pos - mu_neg - m) / sqrt(sigma_pos^2 + sigma_neg^2))`, aplicada sobre 507.940 pares de preferencia construidos a partir de ASSET, OneStopEnglish, Newsela y SimpEval PAST. Estos pares cubren original frente a simplificación, más frente a menos simplificado, preferido frente a no preferido por anotadores humanos (con margen de puntuación `m`) y simplificación frente a oración no relacionada. Por otro lado, una log-verosimilitud gaussiana negativa con peso 0,7 sobre 2.400 valoraciones humanas de SimpEval PAST más anclas sintéticas (copias = 0, reescrituras degeneradas < 0, texto no relacionado = -1). Los hiperparámetros son AdamW, tasa de aprendizaje 1e-5, batch de 16, 5 épocas sobre la mitad aleatoria de los pares en cada época, warmup lineal sobre el 6% de los pasos y longitud máxima de 512.

## Capacidades

- Puntuación de simplificación de oraciones en inglés sin necesidad de referencia.
- Salida doble: puntuación `mu` en (-1, 1) e incertidumbre `sigma` (> 0,05) como señal de confianza.
- Detección de simplificaciones fallidas: copias literales (puntuación cercana a 0), complejificaciones (puntuación negativa) y texto no relacionado o degenerado (puntuación cercana a -1).
- Ranking de candidatos de simplificación mediante comparación de puntuaciones.
- Integración con la librería `evaluate` de Hugging Face.
- Uso por línea de comandos (`simple-score score --model base --sources src.txt --candidates sys.txt`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación automática de sistemas de simplificación de textos: dado un conjunto de frases originales y sus simplificaciones generadas, el modelo puntúa cada par sin necesidad de referencias humanas, lo que abarata la comparación de múltiples sistemas en fase de desarrollo.
- Filtrado de calidad en pipelines de generación: usar `mu` como umbral para descartar simplificaciones fallidas antes de publicarlas o enviarlas a revisión humana, y usar `sigma` para derivar a revisión los casos de baja confianza.
- Selección de candidatos en decodificación o reranking: cuando un generador produce varias simplificaciones por frase, SIMPLE puede ordenarlas y elegir la mejor según la puntuación aprendida.
- Investigación en métricas de evaluación: el par (`mu`, `sigma`) permite estudiar calibración de incertidumbre en métricas aprendidas y comparar contra métricas clásicas como SARI o BLEU.
- Control de regresiones en modelos de PLN: integrar SIMPLE en un pipeline de CI para detectar si una nueva versión de un modelo de simplificación empeora respecto a la anterior sobre un conjunto fijo de frases.
- Evaluación de adaptación de textos para lectores con dificultades: en proyectos de accesibilidad cognitiva, puntuar automáticamente versiones simplificadas de noticias o textos divulgativos antes de su validación por expertos.
- Docencia y experimentación: al ser un modelo pequeño (0,7 GB) con licencia MIT, puede desplegarse en entornos docentes o de prototipado sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre SimpEval 2022 (Maddela et al., 2023):

| Metrica | Valor |
|---|---|
| Precisión pairwise | 0,781 |
| Kendall tau | 0,562 |
| Pearson | 0,427 |
| Spearman | 0,448 |
| Beat-rate adversarial | 0,989 |

Correlación de Pearson con valoraciones humanas en Simplicity-DA (Alva-Manchego et al., 2021) y Structural Simplicity (Sulem et al., 2018):

| SDA fluency | SDA meaning | SDA simplicity | SS grammaticality | SS meaning | SS simplicity | SS structural |
|---|---|---|---|---|---|---|
| 0,624 | 0,584 | 0,680 | 0,439 | 0,009 | 0,483 | 0,396 |

Puntuación media (desviación típica) en SimpEval 2022: simplificaciones genuinas +0,64 (0,26), complejificaciones (intercambiando origen y simplificación) -0,67 (0,20) y candidatos adversariales -0,54 (0,36).

El autor advierte que el checkpoint se seleccionó por precisión pairwise en SimpEval 2022, el mismo conjunto de la primera tabla, por lo que esas cifras son optimistas; el resto de benchmarks no se usaron para la selección.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 183,8 millones de parámetros, en precisión completa (fp32) ocuparía aproximadamente 0,7 GB de pesos; en fp16 alrededor de 0,37 GB. Con overhead de activaciones para secuencias de hasta 512 tokens, se puede ejecutar con comodidad en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: la librería propia `simple-score` (con API Python y CLI), integración con Hugging Face `evaluate`, y carga directa mediante `transformers` al ser un modelo safetensors basado en DeBERTa-v3. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIMPLE-base (este modelo) | 183,8 M | 512 | Métrica aprendida sin referencia, cross-encoder | MIT | Hugging Face, librería propia |
| SARI (métrica clásica) | no aplica | no aplica | Métrica basada en n-gramas contra referencias | no aplica | Implementaciones en evaluate, etc. |
| BLEU / ROUGE | no aplica | no aplica | Solapamiento léxico contra referencias | no aplica | Ampliamente disponible |
| LENS (métrica aprendida) | no disponible | no disponible | Métrica neuronal entrenada con juicios humanos | no disponible | Disponible como investigación |

La comparación con métricas clásicas es cualitativa: SIMPLE no requiere referencias y devuelve incertidumbre, mientras que SARI, BLEU y ROUGE dependen de una o varias simplificaciones de referencia y no modelan confianza. No se dispone de datos comparativos directos de rendimiento entre SIMPLE y otras métricas aprendidas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido a oraciones individuales en inglés, principalmente dominios de noticias y Wikipedia; el comportamiento puede diferir en otros dominios o para otras poblaciones de lectores.
- Las simplificaciones con muchas inserciones o elaboraciones son raras en los datos de entrenamiento, por lo que tanto `mu` como `sigma` son menos fiables en esos casos.
- `sigma` está razonablemente calibrada pero no de forma perfecta; el autor indica que el escalado por temperatura ayuda.
- Riesgo de alucinación no aplica en el sentido generativo (el modelo no genera texto), pero sí existe riesgo de puntuaciones erróneas en dominios alejados de los datos de entrenamiento.
- Las cifras de precisión pairwise en SimpEval 2022 son optimistas porque ese conjunto se usó para seleccionar el checkpoint.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; conviene revisar los términos de los datasets de entrenamiento (ASSET, OneStopEnglish, Newsela, SimpEval) si se redistribuyen datos derivados.
- No se han documentado sesgos específicos más allá de los derivados del dominio y el idioma de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpapucci/simple-score-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mpapucci/simple-score
- Repositorio de código y receta de datos: https://github.com/michelepapucci/simple-score
- Pre-print en arXiv: https://arxiv.org/abs/2612.06254
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
