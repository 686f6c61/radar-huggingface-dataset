# maishatahseen/g13-banglabert-sentnob

## Resumen

`g13-banglabert-sentnob` es un ajuste fino (fine-tuning) de BanglaBERT —un modelo tipo ELECTRA preentrenado por CSEBUETNLP para bengalí— orientado a clasificación de sentimiento en tres clases (negativo, neutro y positivo) sobre la variante SentNoB del corpus SentNoB. Lo publica el usuario `maishatahseen` como proyecto de curso de la asignatura CSC 4233 Natural Language Processing (AIUB, Sección B, Grupo G13), no como un lanzamiento de una组织 de investigación. El repositorio tiene 66 descargas y 0 «likes» a fecha de la consulta.

El modelo resuelve la tarea de clasificar comentarios de redes sociales en bengalí en negativo, neutro o positivo. Su relevancia práctica es acotada: aporta un punto de partida reproducible para análisis agregado de opinión en bengalí, pero con una métrica de referencia modesta (macro-F1 0,6814 en test) y un conjunto de datos limitado a una única fuente de comentarios públicos.

Los pesos ocupan 110.619.651 parámetros y unos 0,9 GB en el repositorio del Hub, en formato safetensors y con arquitectura ELECTRA (encoder). No se especifica la longitud máxima de contexto en los metadatos, aunque el entrenamiento usó `max_length` 88 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, base model `csebuetnlp/banglabert`) |
| Parametros totales | 110.619.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `max_length` 88) |
| Tipos de cuantizacion | no disponible en la información proporcionada; depende de conversiones posteriores (safetensors nativo en fp16/bf16) |
| Idiomas soportados | bengalí (`bn`) según la model card; metadatos del Hub sin idiomas declarados |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `csebuetnlp/banglabert`, un ELECTRA preentrenado para bengalí, y se ajusta como clasificador de secuencias con tres etiquetas: negative, neutral y positive. El corpus SentNoB (Islam et al., 2021) se agrupó, se deduplicó eliminando comentarios con etiquetas conflictivas y se repartió una sola vez de forma estratificada 70/15/15 con semilla 42, resultando en 8.989 comentarios de entrenamiento, 1.926 de validación y 1.927 de test.

El preprocesado consistió en limpieza ligera (normalización NFC, eliminación de caracteres de anchura cero y de URL) seguida del normalizador de BanglaBERT, con truncado a 88 tokens. El entrenamiento usó AdamW con tasa de aprendizaje 2e-05 (seleccionada en validación entre 5e-06, 1e-05, 2e-05, 3e-05 y 5e-05), tamaño de lote 32, hasta 5 épocas conservando el checkpoint de mejor macro-F1 en validación (época 5), entropía cruzada ponderada por clase y precisión mixta fp16. Los pesos publicados corresponden a la semilla 42.

## Capacidades

- Clasificación de texto en bengalí en tres clases de sentimiento: negativo, neutro y positivo.
- Manejo de comentarios de redes sociales con limpieza ligera (NFC, eliminación de caracteres de anchura cero y URL) antes de la inferencia.
- Pipeline de Hugging Face `text-classification`, compatible con la librería `transformers`.
- No se reporta soporte de tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se reporta capacidad multilingüe fuera del bengalí.

## Casos de uso

- Análisis agregado de opinión en redes sociales en bengalí: el modelo se aplica lote a lote sobre comentarios limpios para estimar la proporción de comentarios positivos, neutros y negativos sobre un tema o producto; su métrica de test (accuracy 0,7089) es suficiente para informes de tendencia agregada, no para decisiones individuales.
- Monitorización de la percepción de marca o de una entidad pública: se clasifican comentarios recogidos de una fuente concreta y se agregan por día o por canal, usando la clase neutra como categoría de comentarios informativos.
- Investigación académica sobre NLP en bengalí: el checkpoint sirve como línea base reproducible (semilla 42, partición documentada) para comparar frente a otros ajustes de BanglaBERT o modelos multilingües.
- Educación y proyectos de asignatura: el modelo y su model card documentan el pipeline completo (deduplicación, estratificación, búsqueda de hiperparámetros y evaluación por semillas) y sirven como plantilla de laboratorio.
- Filtrado de comentarios tóxicos o críticos para revisión humana: se priorizan los comentarios clasificados como negativos para que una persona los revise, sin tomar decisiones automáticas sobre usuarios.
- Análisis de opinión sobre contenidos locales (noticias, eventos) en bengalí: se etiquetan respuestas de una fuente concreta para resumir la distribución de sentimiento antes de una lectura cualitativa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (test, checkpoint publicado, semilla 42) | 0,6814 |
| Accuracy (test, checkpoint publicado, semilla 42) | 0,7089 |
| Macro-F1 medio en semillas [42, 43, 44] | 0,6858 ± 0,0053 |

No se han publicado resultados adicionales de benchmarks (MLU, HumanEval, GSM8K y similares no aplican a este modelo) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 0,22 GB solo para los pesos (110,6 M de parámetros a 2 bytes), más activaciones y buffers; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090) o incluso CPU para lotes pequeños; no requiere A100 ni H100.
- Cabe en GPU de consumo y en CPU; el cuello de botella será el tamaño de lote y la longitud de secuencia (88 tokens), no la memoria.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), exportación a ONNX; no se documentan configuraciones específicas para vLLM, llama.cpp, Ollama ni TGI (los tres últimos están orientados a modelos generativos, no a clasificadores ELECTRA).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `g13-banglabert-sentnob` (este) | 110,6 M | no disponible (entrenado con 88 tokens) | Macro-F1 0,6814, accuracy 0,7089 en SentNoB | no disponible | Hugging Face, 66 descargas |
| `csebuetnlp/banglabert` (modelo base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Modelos multilingües tipo XLM-R o mBERT | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El propio autor advierte de que el entrenamiento usa un único conjunto de comentarios de redes sociales (SentNoB), lo que limita la generalización a otros dominios o fuentes.
- La clase neutra es la más débil; el sarcasmo, las opiniones mixtas, los dialectos y los comentarios muy cortos se clasifican mal con frecuencia.
- El modelo está pensado para apoyar la lectura humana de opinión agregada, no para tomar decisiones sobre comentarios o personas individuales.
- Licencia no disponible: sin una licencia explícita no se puede asumir uso comercial ni redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- No se declaran idiomas en los metadatos del Hub; la model card indica `bn` (bengalí), por lo que no debe esperarse buen rendimiento en otras lenguas.
- La partición de datos se hizo una sola vez con semilla 42; la variabilidad entre semillas reportada (macro-F1 0,6858 ± 0,0053) es pequeña pero debe tenerse en cuenta al comparar con otros ajustes.
- Los metadatos del Hub no indican longitud de contexto; el valor de 88 tokens corresponde al `max_length` de entrenamiento y no a una especificación de contexto nativa.
- Proyecto de curso sin proceso de revisión por pares documentado; 66 descargas y 0 «likes» reflejan una adopción muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/maishatahseen/g13-banglabert-sentnob
- Modelo base: https://huggingface.co/csebuetnlp/banglabert
- Referencia del corpus SentNoB: Islam et al., 2021 (no se proporciona URL en la información disponible)
