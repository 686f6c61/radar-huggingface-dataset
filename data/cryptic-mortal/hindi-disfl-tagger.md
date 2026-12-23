# cryptic-mortal/Hindi-disfl-tagger

## Resumen

Hindi-disfl-tagger es un etiquetador de disfluencias a nivel de palabra para hindi, desarrollado por el usuario cryptic-mortal y construido como componente del pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam). Parte del encoder multilingüe google/muril-base-cased y añade una cabeza lineal multi-etiqueta que predice, en una sola pasada, cinco etiquetas independientes por palabra: FILLER, REP, COR, FS y EDIT.

El modelo resuelve un problema concreto de los pipelines de ASR: detectar y clasificar las disfluencias del habla espontánea (pausas llenas, repeticiones, correcciones, falsos arranques y términos de edición) antes de normalizar o entrenar modelos de lenguaje sobre transcripciones. Con 237,6 M de parámetros y una ventana máxima de 160 subpalabras, es un modelo ligero de token-classification pensado para filtrar y anotar corpus de habla hindi a escala.

Su relevancia es doble: por un lado, reporta un F1 de 0,84 en un benchmark real de hindi, frente al mejor publicado de 0,85; por otro, el autor advierte explícitamente de que los pesos no están publicados en el repositorio, por lo que el artefacto disponible es únicamente código de entrenamiento y model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MuRIL (base, tipo BERT) con una cabeza lineal multi-etiqueta |
| Parametros totales | 237.560.069 (encoder 237.556.224, cabeza 3.845) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 subpalabras máximo de entrada |
| Tipos de cuantizacion | No disponible (pesos en float32; 950 MB en model.safetensors) |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (float32) y head.pt; los pesos no están publicados en el repositorio |

Detalles adicionales del encoder: 12 capas, tamaño oculto 768, 12 cabezas de atención, feed-forward de 3.072 y vocabulario de 197.285 tokens. La salida son cinco puntuaciones sigmoideas por palabra, y las etiquetas de una palabra se leen desde su primer subtoken, sin necesidad de decodificación de spans.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/muril-base-cased, un encoder transformer tipo BERT-base preentrenado para lenguas índicas. Sobre la representación del encoder se añade una cabeza lineal de 3.845 parámetros que produce cinco salidas independientes con activación sigmoidea (multi-etiqueta), de modo que una misma palabra puede recibir más de una etiqueta simultáneamente. Las etiquetas son FILLER (pausa llena o muletilla), REP (primera copia de una repetición), COR (reparandum de una corrección, incluidos fragmentos de palabra), FS (palabras abandonadas de un falso arranque) y EDIT (término de edición entre reparandum y reparación).

El entrenamiento combina transcripciones de habla hindi con etiquetado plateado (silver labels), frases sintéticas con disfluencias totalmente etiquetadas y el corpus DISCO Hindi. El autor aplica un esquema de validación cruzada por hablante: cinco modelos (carpetas 0 a 4), cada uno entrenado excluyendo un pliegue de hablantes, más un modelo full entrenado con todos los pliegues. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se empleó RLHF o DPO (no aplica en un modelo de clasificación de tokens). Como innovación destacable, el diseño multi-etiqueta evita la decodificación de spans y permite leer las etiquetas directamente desde el primer subtoken de cada palabra.

## Capacidades

- Etiquetado de disfluencias a nivel de palabra en hindi con cinco etiquetas independientes por token: FILLER, REP, COR, FS y EDIT.
- Salida multi-etiqueta mediante sigmoide, permitiendo que una palabra acumule varias etiquetas en una sola pasada.
- Procesamiento de transcripciones de ASR y de texto escrito en hindi.
- Evaluación específica en habla real y en datos sintéticos, con métricas separadas para FILLER y REP.
- Capacidad de análisis agregado: el autor lo aplicó sobre nueve fuentes de habla hindi (55.892 clips, 194,5 h) para cuantificar tasas de disfluencia por fuente.
- No dispone de tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente: es un clasificador de tokens puro.
- Capacidad multilingüe limitada al hindi; no se declaran otros idiomas.

## Casos de uso

- Limpieza de transcripciones de ASR para entrenamiento de modelos de lenguaje: el tagger marca FILLER y REP en cada palabra, permitiendo eliminar o normalizar disfluencias antes de construir el corpus de preentrenamiento, algo crítico cuando se ingieren cientos de horas de habla espontánea.
- Análisis de calidad de datasets de habla: ejecutando el modelo sobre un corpus se obtienen tasas de disfluencia por 100 palabras y por fuente; el autor demostró así que las fuentes conversacionales (iv) y de descripción de imágenes (vaani) contienen 11,1 y 5,5 veces más fillers y repeticiones que el resto (p < 0,001).
- Selección de fuentes para curación de datos: el recuento por fuente permite descartar o ponderar corpus con alta densidad de disfluencias antes de entrenar modelos de ASR o de lenguaje.
- Preprocesado en pipelines de subtitulado y transcripción: al detectar repeticiones y falsos arranques se puede generar una versión limpia del texto para subtítulos o actas sin alterar el contenido semántico.
- Investigación lingüística sobre habla espontánea en hindi: el etiquetado fino de COR, FS y EDIT (aunque aprendidos principalmente de datos sintéticos) permite estudiar patrones de reparación y edición en corpus reales.
- Evaluación comparativa de sistemas ASR: usar el tagger como métrica auxiliar para medir cuánta disfluencia conserva o elimina cada sistema de reconocimiento de voz.
- Filtrado de datos en el pipeline Syrinx-3B: el modelo se diseñó explícitamente como componente de data_pipeline/models del proyecto Syrinx-3B, por lo que su uso previsto es la anotación automática dentro de ese flujo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| Typed benchmark (synthetic Hindi), test | Any-disfluency F1 | 0,93 |
| Real Hindi benchmark, test | Any-disfluency F1 | 0,84 |
| DISCO Hindi (held out), test | Any-disfluency F1 | 0,84 |
| Real speech, held-out speakers, test | Any-disfluency F1 | 0,57 |

Datos adicionales reportados en la model card: precisión de FILLER de 0,99 y recall de REP de 0,79 sobre habla real de hablantes no vistos (400 frases etiquetadas por un LLM a partir de sus transcripciones). El F1 de 0,84 en el benchmark real de hindi se compara con un mejor publicado de 0,85. En el análisis de nueve fuentes de habla hindi (55.892 clips, 194,5 h), las dos fuentes ricas en disfluencias presentan 11,1 y 5,5 veces la tasa de fillers y repeticiones del resto (prueba U de Mann-Whitney unilateral por clip, corregida por Holm, p < 0,001). El recuento basado en reglas de palabras de relleno coincide: iv es la más alta (3,54 por 100 palabras), seguida de vaani, la fuente generada y displace (1,4 a 1,8), y todas las demás por debajo de 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float32 (el checkpoint pesa 950 MB en model.safetensors); en cuantización de 8 bits o 16 bits bajaría a unos 250-500 MB, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, pero no necesita ninguna de las grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline token-classification), y en principio ONNX o TorchScript; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son adecuadas para un encoder de clasificación de 237 M).
- Latencia y throughput: no disponibles en la información proporcionada. Con 160 subtokens de entrada máxima y 12 capas, se espera una latencia de milisegundos por frase en GPU, pero es una estimación no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-disfl-tagger | 237,6 M | 160 subtokens | Etiquetado de disfluencias hindi (5 etiquetas) | CC-BY-4.0 | Pesos no publicados; solo código y model card |
| google/muril-base-cased | ~237 M | 512 tokens | Encoder multilingüe índico (base) | Apache 2.0 | Pesos públicos en Hugging Face |
| Modelos de disfluencia para inglés (p. ej. basados en BERT) | ~110-340 M | 512 tokens | Etiquetado de disfluencias en inglés | Variable | Variable; no disponible en la información proporcionada |

La comparación directa con alternativas específicas de etiquetado de disfluencias en hindi no está disponible en la información proporcionada. El referente más cercano es el propio encoder base google/muril-base-cased, del que hereda arquitectura y tamaño pero no la tarea. El autor cita un mejor publicado de 0,85 de F1 en el benchmark real de hindi, pero no identifica el modelo que lo obtiene.

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio: el código que carga cryptic-mortal/Hindi-disfl-tagger no funcionará sin ellos. Solo están disponibles code/ y la model card.
- El rendimiento cae notablemente en habla real de hablantes no vistos: F1 de 0,57 frente a 0,84-0,93 en los otros conjuntos, lo que limita su uso en producción con hablantes fuera de la distribución de entrenamiento.
- Las etiquetas COR, FS y EDIT se aprenden principalmente de ejemplos sintéticos; su fiabilidad en habla real es menor y el autor remite a las tablas completas del apéndice.
- Las métricas del model-index están marcadas como no verificadas (verified: false) y proceden del propio autor.
- El etiquetado de las 400 frases de habla real usadas para evaluar FILLER y REP se hizo con un LLM a partir de transcripciones, por lo que introduce ruido de referencia.
- Los recuentos por fuente son predicciones del modelo, no anotaciones humanas.
- Cobertura lingüística restringida al hindi; no se declara soporte para otras lenguas índicas ni para code-mixing hindi-inglés.
- Ventana de entrada de solo 160 subtokens: las frases largas deben trocearse, lo que puede partir disfluencias que cruzan el límite del segmento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de atribución y la ausencia de pesos públicos antes de planificar un despliegue.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la etiqueta FILLER y REP, especialmente en dominios de habla distintos de los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptic-mortal/Hindi-disfl-tagger
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
