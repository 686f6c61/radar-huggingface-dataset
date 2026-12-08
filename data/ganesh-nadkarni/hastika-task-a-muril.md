# Ganesh-Nadkarni/hastika-task-a-muril

## Resumen

hastika-task-a-muril es un modelo de clasificacion de texto obtenido mediante fine-tuning de google/muril-base-cased para la deteccion binaria de discurso de odio (Non-Hate / Hate) en comentarios de YouTube escritos en kanglish, la variante code-mixed de kannada e ingles. Lo desarrolla Ganesh-Nadkarni como componente del sistema presentado a la tarea A del shared task HASTIKA en ICON-2026, centrado en odio y identificacion de objetivos en texto code-mixed kannada-ingles.

El modelo parte de la arquitectura BERT de MuRIL (Multilingual Representations for Indian Languages), con 237.557.762 parametros y tokenizador adaptado a transliteraciones de lenguas indias, lo que lo hace adecuado para texto donde el kannada aparece escrito tanto en alfabeto nativo como en caracteres latinos. Se entrena sobre el split oficial de HASTIKA con una division estratificada 88/12 y alcanza un macro-F1 de 0,762 en su conjunto de validacion reservado.

Es relevante porque el code-mixing kannada-ingles esta infrarrepresentado en los sistemas de moderacion, y porque el autor publica tanto el checkpoint como los scripts de entrenamiento y advierte explicitamente de que este modelo es solo un componente de un ensemble mas amplio (MuRIL, XLM-RoBERTa y un SVM calibrado con TF-IDF) que obtuvo 0,8162 de macro-F1 en validacion y 0,7963 en el test oficial. La licencia Apache 2.0 facilita su reutilizacion, aunque el autor lo orienta a investigacion y a asistir a moderadores humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MuRIL-base) |
| Parametros totales | 237.557.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo arquitectonico de MuRIL-base); entrenado con max_length 160 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion dinamica de PyTorch, no documentada por el autor) |
| Idiomas soportados | kannada (kn) e ingles (en), incluido texto code-mixed kanglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (Non-Hate / Hate) |
| Etiquetas | 0 = Non-Hate, 1 = Hate |
| Modelo base | google/muril-base-cased |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT con la configuracion de MuRIL-base: 12 capas, atencion multi-cabeza y un tokenizador entrenado sobre corpus de lenguas indias que cubre tanto escritura nativa como transliteraciones en alfabeto latino. Sobre esta base se anade una cabeza de clasificacion para dos etiquetas. No hay innovaciones arquitectonicas propias: el valor esta en el ajuste fino sobre dominio y registro especificos.

El entrenamiento usa el split de entrenamiento de HASTIKA con una particion estratificada 88/12 entre entrenamiento y validacion reservada. La configuracion documentada incluye longitud maxima de 160 tokens, batch size 16, precision mixta, learning rate 2e-5 y early stopping sobre macro-F1 de validacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO, que no aplican a una tarea de clasificacion supervisada de este tipo.

## Capacidades

- Clasificacion binaria de discurso de odio frente a contenido no odioso en comentarios de YouTube en kanglish.
- Procesamiento de texto code-mixed kannada-ingles, incluyendo mezcla de alfabeto nativo y transliteracion latina.
- Manejo de entradas de hasta 160 tokens efectivos en entrenamiento (hasta 512 por arquitectura).
- Integracion directa con el pipeline text-classification de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es un clasificador discriminativo.
- Capacidad multilingue limitada a los dos idiomas de entrenamiento (kn, en); no se documenta generalizacion a otras lenguas indias.

## Casos de uso

- Moderacion asistida de comentarios en YouTube: el modelo puntua cada comentario como Hate o Non-Hate y permite priorizar la revision humana en colas de moderacion de canales con audiencia kannada.
- Filtrado previo en comunidades y foros: integrado como paso de triaje antes de un moderador humano o de un modelo mayor, reduce el volumen de comentarios que requieren revision manual.
- Investigacion en NLP code-mixed: sirve como baseline reproducible para experimentos sobre deteccion de odio en kanglish, con scripts de entrenamiento publicados en el repositorio del autor.
- Monitorizacion de toxicidad en redes sociales regionales: analisis por lotes de comentarios recogidos de plataformas para estudios de prevalencia de discurso de odio en comunidades kannada-ingles.
- Componente de ensemble en produccion: combinado con XLM-RoBERTa y un SVM calibrado con TF-IDF, como en el sistema original, mejora el macro-F1 frente al uso aislado (0,8162 en validacion del ensemble).
- Anotacion asistida de datasets: preetiquetado de grandes volumenes de comentarios para acelerar la creacion de corpus anotados por humanos, con revision posterior de los casos dudosos.
- Evaluacion de politicas de contenido: comparar la tasa de discurso de odio detectada antes y despues de cambios en las normas de una comunidad o plataforma.

## Benchmarks y rendimiento

| Metrica | Este modelo | Ensemble del autor |
|---|---|---|
| Macro-F1 en split reservado (88/12) | 0,762 | no disponible |
| Macro-F1 en validacion gold | no disponible | 0,8162 |
| Macro-F1 en test oficial | no disponible | 0,7963 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de este tipo. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (237,5 M de parametros) mas overhead de activaciones, en torno a 1,5-2 GB en total con batch pequeno.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, asi como en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Funciona en CPU para inferencia de baja concurrencia; el throughput depende del numero de nucleos y del batch.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (segun tags del repositorio), ONNX Runtime y exportacion a TorchScript; no se documenta soporte especifico de vLLM, llama.cpp ni Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hastika-task-a-muril | 237,5 M | 512 (entrenado a 160) | Odio binario en kanglish | Apache 2.0 | Hugging Face |
| google/muril-base-cased | 237,5 M | 512 | Modelo base multilingue indio | Apache 2.0 | Hugging Face |
| xlm-roberta-base | 278 M | 512 | Modelo base multilingue | MIT | Hugging Face |

La comparacion con alternativas especificas de deteccion de odio en kannada-ingles no esta disponible en la informacion proporcionada. Frente a los modelos base, la diferencia es el ajuste fino sobre HASTIKA; frente a XLM-RoBERTa, MuRIL incorpora un tokenizador mas adecuado para transliteraciones indias, si bien el sistema del autor combina ambos en ensemble.

## Limitaciones y advertencias

- El propio autor advierte de que este checkpoint es un componente de un ensemble y que por si solo es mas debil (0,762 frente a 0,8162 del ensemble en validacion).
- Entrenado con un dataset pequeno: se esperan errores en variantes dialectales, sarcasmo, lenguaje reclamado por la comunidad y transliteraciones no vistas en entrenamiento.
- Riesgo de falsos positivos y falsos negativos en contextos ambiguos; no debe usarse como unico criterio para sancionar o eliminar contenido.
- Orientado a uso en investigacion y como asistencia a moderadores humanos, no como sustituto de estos.
- Sesgos no documentados: no se detalla la distribucion demografica ni tematica del dataset HASTIKA, por lo que pueden existir sesgos hacia ciertos temas, comunidades o formas de expresion.
- Cobertura linguistica limitada a kannada e ingles code-mixed; el rendimiento fuera de ese registro no esta garantizado.
- El dataset no se incluye en el repositorio; cualquier uso adicional debe respetar los terminos del dataset HASTIKA.
- Licencia Apache 2.0 permite uso comercial del checkpoint, pero conviene verificar los terminos del dataset de entrenamiento antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ganesh-Nadkarni/hastika-task-a-muril
- Codigo y scripts de entrenamiento: https://github.com/GANESH-NADKARNI/HASTIKA-ICON-2026
- Modelo base: https://huggingface.co/google/muril-base-cased
- Referencia del dataset y shared task: Kavatagi, S. and Rachh, R. (2025). HASTIKA: hate speech and target identification in Kannada-English code-mixed text. Language Resources and Evaluation, 59(3):2811-2856.
