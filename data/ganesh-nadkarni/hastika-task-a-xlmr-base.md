# Ganesh-Nadkarni/hastika-task-a-xlmr-base

## Resumen

hastika-task-a-xlmr-base es un modelo de clasificación de texto obtenido por fine-tuning de xlm-roberta-base sobre comentarios de YouTube en kanglish (kannada-inglés code-mixed). Lo desarrolla Ganesh-Nadkarni como componente del sistema presentado a la tarea Task A del shared task HASTIKA @ ICON-2026, centrada en la detección binaria de discurso de odio (Non-Hate / Hate). El modelo resuelve un problema concreto: la moderación de contenido en un registro lingüístico mixto que los clasificadores entrenados solo en inglés o solo en kannada nativo abordan con dificultad.

Arquitectónicamente es un transformer encoder XLM-RoBERTa con 278.045.186 parámetros, ventana de entrada efectiva de 160 tokens durante el entrenamiento y licencia MIT. Es relevante ahora porque el fenómeno del code-mixing en redes sociales indias está infrarepresentado en los sistemas de moderación comerciales, y este checkpoint publica una referencia reproducible (con repositorio de entrenamiento) para una tarea de seguridad de contenido en un par de idiomas poco cubierto.

Conviene subrayar que el checkpoint no es un sistema de moderación autónomo: el autor lo describe explícitamente como un componente de un ensemble junto con MuRIL, XLM-RoBERTa y un SVM calibrado con TF-IDF, que alcanzó 0,8162 de macro-F1 en validación y 0,7963 en el conjunto de test oficial. El modelo por sí solo obtiene 0,791 de macro-F1 en su split reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), fine-tuning para clasificación de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 160 tokens de longitud máxima durante el entrenamiento; el modelo base XLM-RoBERTa soporta hasta 512 posiciones |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión completa; admite cuantización estándar vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | kannada (kn) e inglés (en), en registro code-mixed kanglish |
| Licencia | MIT |
| Formato de pesos | safetensors (también compatible con text-embeddings-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer con tokenizador SentencePiece entrenado sobre 100 idiomas, y se ajusta con una cabeza de clasificación de dos etiquetas (0 = Non-Hate, 1 = Hate). El entrenamiento usa el split de entrenamiento de HASTIKA con una partición estratificada 88/12 entre entrenamiento y conjunto reservado, longitud máxima de 160 tokens, batch size 16, precisión mixta, learning rate 2e-5 y parada temprana guiada por macro-F1 en validación.

No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (improcedentes en un encoder de clasificación) o aumentación de datos. La innovación relevante no es arquitectónica sino de dominio: el ajuste sobre texto code-mixed kannada-inglés, un registro con transliteraciones y alternancias de código que rara vez aparece en los corpus de moderación estándar.

## Capacidades

- Clasificación binaria de discurso de odio en comentarios kanglish (kannada-inglés code-mixed).
- Salida de etiqueta y puntuación de confianza mediante el pipeline `text-classification` de transformers.
- Procesamiento de entradas de hasta 160 tokens, suficiente para comentarios de YouTube de longitud típica.
- Manejo de texto con transliteración latina del kannada (kanglish), aunque con errores esperables en variantes no vistas.
- Integración directa con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada a los dos idiomas declarados; no se garantiza comportamiento en otros pares de idiomas.

## Casos de uso

- Moderación asistida de comentarios en YouTube: el modelo puntúa cada comentario como Hate o Non-Hate y se usa como señal de triaje para que revisores humanos prioricen la cola, gracias a su ventana de 160 tokens adaptada a la longitud típica de un comentario.
- Filtrado previo en comunidades kannada-inglés: desplegado como primer paso de un pipeline que descarta casos claros de Non-Hate y escala los positivos a un ensemble mayor (MuRIL + XLM-R + SVM), replicando la configuración del autor que alcanzó 0,7963 de macro-F1 en test.
- Investigación en NLP de code-mixing: sirve como baseline reproducible para comparar estrategias de preprocesado, transliteración o aumentación en tareas de detección de odio en kanglish.
- Anotación semiautomática de corpus: genera etiquetas preliminares sobre grandes volúmenes de comentarios que luego se validan manualmente, reduciendo el coste de anotación en un dominio con pocos anotadores cualificados.
- Monitorización de toxicidad en plataformas de vídeo regionales: integrado en un servicio de inferencia con text-embeddings-inference para calcular tasas de incidencia por canal o por vídeo y detectar picos.
- Evaluación de seguridad de contenido en productos dirigidos al mercado de Karnataka: permite añadir una capa de detección específica para el registro lingüístico real de los usuarios, que los clasificadores solo en inglés no capturan.
- Docencia y experimentación: por su licencia MIT y su tamaño contenido (278 M de parámetros), es viable para prácticas de fine-tuning y evaluación de clasificadores en entornos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (split reservado del autor) | 0,791 | Modelo individual, split 12 % del entrenamiento |
| Macro-F1 (validación gold) | 0,8162 | Ensemble completo (MuRIL + XLM-R + SVM TF-IDF calibrado) |
| Macro-F1 (test oficial) | 0,7963 | Ensemble completo sobre el test set de HASTIKA |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible, ni comparaciones directas con otros clasificadores en el mismo test set más allá del ensemble descrito.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más activaciones; en fp16, en torno a 0,6 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU de datacenter; funciona en RTX 3060, RTX 4090, T4, L4 o incluso en CPU para volúmenes moderados. Para lotes grandes, A10G o L4 son suficientes.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM; también en CPU con latencias aceptables para clasificación de textos cortos.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (soportado según los tags), endpoints de Hugging Face, ONNX Runtime y TorchScript tras exportación. No se documenta soporte nativo de vLLM o llama.cpp, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 278 M de parámetros con entradas de 160 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hastika-task-a-xlmr-base | 278 M | 160 tokens (entrenamiento) | Clasificación de odio kanglish, fine-tuning de XLM-R | MIT | Hugging Face |
| xlm-roberta-base (base) | 278 M | 512 tokens | Encoder multilingüe sin ajuste específico | MIT | Hugging Face |
| MuRIL (mencionado en el ensemble del autor) | ~236 M | 512 tokens | Encoder multilingüe para lenguas indias | Apache 2.0 (según su model card) | Hugging Face |
| SVM TF-IDF calibrado (componente del ensemble) | no aplica | no aplica | Clasificador lineal sobre n-gramas | según implementación | Repositorio del autor |

No se dispone de resultados de benchmarks comparativos entre estos modelos en el test set de HASTIKA más allá de la contribución agregada del ensemble; el autor no publica el desglose por componente.

## Limitaciones y advertencias

- El propio autor advierte de errores esperables en dialectos, sarcasmo, lenguaje reclamado y variantes de transliteración no vistas durante el entrenamiento.
- Entrenado sobre un dataset pequeño; el rendimiento fuera de la distribución de HASTIKA puede degradarse de forma significativa.
- Es un componente de un ensemble: usarlo de forma aislada ofrece un rendimiento inferior (0,791 de macro-F1 en el split reservado) al del sistema completo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación, con impacto directo en moderación.
- Sesgos potenciales derivados de la distribución del corpus de YouTube y de la anotación humana; no se documenta un análisis de sesgo en la información disponible.
- Licencia MIT permite uso comercial, pero el autor restringe el uso a investigación y señala que debe asistir a moderadores humanos, no sustituirlos; además, el dataset HASTIKA tiene sus propios términos que deben consultarse antes de cualquier otro uso.
- Ventana de 160 tokens: comentarios más largos se truncan, lo que puede perder contexto relevante.
- Solo cubre kannada-inglés code-mixed; no debe emplearse como moderador general multilingüe.
- No hay garantías de calibración de las probabilidades para umbrales de producción; se recomienda calibrar sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ganesh-Nadkarni/hastika-task-a-xlmr-base
- Repositorio de código y scripts de entrenamiento: https://github.com/GANESH-NADKARNI/HASTIKA-ICON-2026
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Referencia del dataset: Kavatagi, S. and Rachh, R. (2025). HASTIKA: hate speech and target identification in Kannada-English code-mixed text. Language Resources and Evaluation, 59(3):2811-2856.
