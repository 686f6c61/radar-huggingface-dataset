# mallika123/dice-nest-crf-genia

## Resumen

DICE-NEST-CRF-GENIA es un modelo de reconocimiento de entidades nombradas (NER) orientado a la investigación, publicado por el usuario mallika123 en Hugging Face. Su particularidad es que aborda el problema del NER anidado (nested NER), es decir, la identificación de entidades que aparecen contenidas dentro de otras entidades, un escenario frecuente en texto biomédico donde, por ejemplo, una proteína puede formar parte de un complejo mayor. El modelo combina representaciones contextuales basadas en transformer con una capa de Conditional Random Field (CRF) para la predicción estructurada de secuencias.

El modelo se entrena y evalúa sobre el corpus GENIA, un conjunto de referencia en procesamiento de lenguaje natural biomédico. La arquitectura propuesta encadena procesamiento de texto de entrada, tokenización, un encoder transformer, extracción de características contextuales, representación de entidades anidadas, predicción de secuencias mediante CRF y clasificación final de entidades. El repositorio ocupa 0,9 GB e incluye un directorio de encoder, un tokenizer, un `config.json`, un `model_state.pt` y un `test_metrics.json`.

Se trata de una contribución de carácter académico y experimental, no de un modelo de propósito general. Su relevancia radica en el enfoque híbrido transformer + CRF aplicado a NER anidado en el dominio biomédico, un área donde los sistemas NER planos suelen fallar. La información pública disponible es limitada: no se detallan parámetros, longitud de contexto, licencia ni idiomas soportados más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa CRF para predicción de secuencias (NER anidado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `model_state.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre corpus GENIA, de dominio biomédico en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors y `model_state.pt` (PyTorch) |
| Pipeline | token-classification |
| Tamano del repositorio | 0,9 GB |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card sigue un pipeline de siete etapas: procesamiento del texto de entrada, tokenización, encoder basado en transformer, extracción de características contextuales, representación de entidades anidadas, predicción de secuencias mediante CRF y clasificación de entidades. La combinación de un encoder transformer con una capa CRF permite modelar dependencias entre etiquetas consecutivas, algo especialmente útil en NER donde las etiquetas de tokens adyacentes están correlacionadas. El componente específico de representación de entidades anidadas es el que diferencia a este modelo de un NER plano convencional.

El entrenamiento se realiza sobre el corpus GENIA, un conjunto de referencia de texto biomédico ampliamente utilizado en la literatura de NER. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el tamaño del encoder transformer subyacente ni si se parte de un modelo preentrenado (por ejemplo, BioBERT o similares) o se entrena desde cero. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de entidades nombradas en texto biomédico, con soporte específico para entidades anidadas.
- Clasificación de entidades según el esquema de anotación del corpus GENIA.
- Predicción estructurada de secuencias mediante capa CRF, que modela dependencias entre etiquetas.
- Procesamiento de texto científico y literatura biomédica.
- Tarea de token-classification, adecuada para pipelines de extracción de información.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el dominio es el inglés biomédico según el corpus GENIA.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Extracción de entidades biomédicas en literatura científica: el modelo puede procesar artículos y abstracts para identificar y clasificar entidades como proteínas, células, tejidos o compuestos, aprovechando su entrenamiento sobre GENIA y su capacidad para manejar entidades anidadas.
- Minería de literatura para revisión sistemática: integrado en un pipeline de procesamiento por lotes, permite etiquetar grandes volúmenes de publicaciones y facilitar la búsqueda y el filtrado por tipo de entidad.
- Anotación asistida de corpus biomédicos: el modelo puede generar preanotaciones que revisores humanos corrigen, reduciendo el coste de construir nuevos conjuntos de datos etiquetados en el dominio biomédico.
- Investigación en NER anidado: sirve como línea base o punto de comparación para experimentos sobre representación de entidades anidadas y modelado CRF.
- Extracción de relaciones como paso previo: las entidades detectadas pueden alimentar etapas posteriores de extracción de relaciones o construcción de grafos de conocimiento biomédicos.
- Análisis de texto clínico o biológico con estructura de entidades solapadas: útil en escenarios donde una entidad contiene a otra y los enfoques de NER plano no capturan la estructura completa.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test de GENIA:

| Metrica | Valor |
|---|---:|
| Precision | 91,67 % |
| Recall | 91,67 % |
| F1-score | 91,67 % |
| Entidades gold | 5.029 |
| Entidades predichas | 4.928 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni desgloses por tipo de entidad. Los valores de precisión, recall y F1 coinciden exactamente, lo que conviene interpretar con cautela hasta disponer de una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del encoder transformer, que no se especifica. El repositorio de 0,9 GB sugiere un modelo de tamaño moderado, pero no permite calcular la VRAM con precisión.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, es probable que quepa en GPU de consumo, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors y `model_state.pt`, puede cargarse con PyTorch y potencialmente con la librería Transformers si el encoder es compatible; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos suficientes para establecer una comparativa rigurosa con otros modelos de NER biomédico o NER anidado (parámetros, contexto, rendimiento verificado, licencia). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- El rendimiento depende del dataset de entrenamiento, del esquema de anotación y de las categorías de etiquetas soportadas; fuera de la distribución de GENIA requiere evaluación adicional.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados; el dominio es el inglés biomédico, por lo que su uso en castellano u otros dominios no está validado.
- No se especifican el tamaño del modelo ni la longitud de contexto, lo que dificulta planificar el despliegue y estimar costes.
- Los resultados de benchmark provienen únicamente de la model card y no han sido verificados de forma independiente; la coincidencia exacta de precisión, recall y F1 aconseja prudencia.
- Riesgo de alucinación y de etiquetado incorrecto en textos fuera del dominio biomédico o con esquemas de anotación distintos.
- No se documentan sesgos conocidos; al entrenarse sobre un corpus científico concreto, puede heredar los sesgos de anotación de dicho corpus.
- Modelo de carácter investigador: no se documenta un proceso de validación para producción ni garantías de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/mallika123/dice-nest-crf-genia
