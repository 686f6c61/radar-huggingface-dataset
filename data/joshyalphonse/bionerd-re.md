# joshyalphonse/bionerd-re

## Resumen

bionerd-re es un modelo de extracción de relaciones biomédicas tipadas publicado por el desarrollador joshyalphonse dentro del proyecto BioNERD. Se trata de un ajuste fino de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` sobre el conjunto de entrenamiento de BioRED, el corpus de referencia para relación entre entidades biomédicas. El modelo resuelve la tarea de clasificar la relación existente entre dos entidades (fármacos, genes, enfermedades, variantes) previamente delimitadas en el texto mediante marcadores.

Arquitectónicamente es un transformer encoder de tipo BERT con 109.492.233 parámetros, utilizado como clasificador de secuencias de 9 clases (una clase `None` más ocho tipos de relación de BioRED). El contexto máximo de entrada es de 512 tokens, coherente con el modelo base.

Su relevancia es práctica: ofrece un artefacto pequeño, con licencia MIT y pesos publicados con hashes de verificación, que permite reproducir un paso concreto de un pipeline de extracción de información biomédica (NER seguido de RE) sin depender de APIs propietarias. No se reclama ninguna métrica de precisión en la model card; el autor remite a las etiquetas medidas en el catálogo de la aplicación BioNERD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BiomedBERT base) como clasificador de secuencias |
| Parametros totales | 109.492.233 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | safetensors (fp32/fp16 según pesos) y GGUF (tag declarado en el repo) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés biomédico) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |
| Pipeline | text-classification |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Dataset de ajuste | BioRED, split Train |
| Clases de salida | 9 (None + 8 tipos BioRED) |
| Tamano del repo | 1.6 GB |

## Arquitectura y entrenamiento

El modelo parte de BiomedBERT base, un encoder transformer de 12 capas y dimensión oculta 768 preentrenado sobre literatura biomédica (resúmenes y texto completo de PubMed). Sobre esa base se añade una cabeza de clasificación de secuencias con 9 etiquetas: `None`, `Association`, `Positive_Correlation`, `Negative_Correlation`, `Bind`, `Cotreatment`, `Comparison`, `Drug_Interaction` y `Conversion`, en ese orden.

El ajuste se realizó sobre el split Train de BioRED con semilla 13, learning rate 2e-5, batch de 16, hasta 5 épocas y longitud máxima 512, con una proporción de 2 negativos por cada positivo. Se conservó la época con mejor F1 tipado en el split Dev de BioRED. La entrada esperada es texto con las dos entidades delimitadas por los marcadores `[E1] … [/E1]` y `[E2] … [/E2]`, cuyos cuatro tokens están incorporados al tokenizador. No se documentan etapas de RLHF ni DPO, algo esperable en un encoder de clasificación. La model card incluye hashes SHA-256 de `config.json`, `model.safetensors`, `tokenizer_config.json` y `tokenizer.json` para verificación de integridad.

## Capacidades

- Clasificación de relaciones tipadas entre pares de entidades biomédicas en texto en inglés.
- Detección de la clase `None` para pares sin relación declarada.
- Distinción entre ocho tipos de relación de BioRED, incluyendo asociación, correlación positiva y negativa, unión, cotratamiento, comparación, interacción farmacológica y conversión.
- Procesamiento de entradas con marcadores de entidad explícitos insertados en el texto.
- Integración con la librería transformers y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador discriminativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.

## Casos de uso

- Extracción de relaciones en literatura biomédica: dado un par de entidades detectadas por un NER previo, el modelo clasifica el tipo de relación y permite construir grafos de conocimiento fármaco-gen-enfermedad a partir de PubMed.
- Curado de bases de datos de interacciones farmacológicas: clasificar pares de fármacos como `Drug_Interaction` o `Cotreatment` para priorizar revisiones manuales por parte de farmacólogos.
- Análisis de asociaciones gen-enfermedad: usar la clase `Association` y las correlaciones para enriquecer pipelines de descubrimiento de dianas terapéuticas.
- Procesamiento por lotes de resúmenes y textos completos: al ser un encoder de 109 M de parámetros con contexto de 512 tokens, permite clasificar miles de pares de entidades en GPU de consumo con bajo coste por inferencia.
- Componente de un pipeline BioNERD: encadenar NER biomédico con este modelo de RE para reproducir la extracción completa de relaciones tipadas descrita en el proyecto.
- Evaluación y benchmarking de sistemas de RE: servir como referencia reproducible (pesos con hash, licencia MIT) para comparar nuevas aproximaciones sobre BioRED.
- Despliegue en entornos con requisitos de soberanía del dato: al ser un modelo pequeño y local, se puede ejecutar on-premise sin enviar textos clínicos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna métrica de precisión y que las etiquetas medidas se muestran en el catálogo de la aplicación BioNERD, no en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,45 GB en fp32 (109 M de parámetros) y unos 0,22 GB en fp16; en GGUF cuantizado a 8 bits o 4 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4 o T4 son sobredimensionadas para este modelo pero válidas para alto throughput.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, así como en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference, llama.cpp u Ollama para los pesos GGUF, y servidores de inferencia estándar compatibles con `text-classification`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bionerd-re | 109,5 M | 512 | RE tipada BioRED (9 clases) | MIT | Hugging Face |
| BioBERT base | ~110 M | 512 | Encoder biomédico general | Apache 2.0 (según versión) | Hugging Face |
| BiomedBERT base | ~110 M | 512 | Encoder biomédico general | MIT | Hugging Face |
| PubMedBERT | ~110 M | 512 | Encoder biomédico general | MIT | Hugging Face |

La comparación se limita a los modelos base de la misma familia, ya que no se dispone de datos de rendimiento de bionerd-re ni de otros clasificadores de RE BioRED en la información proporcionada. La diferencia principal frente a los encoders base es que bionerd-re incorpora una cabeza de clasificación específica para relaciones tipadas de BioRED y marcadores de entidad en el tokenizador.

## Limitaciones y advertencias

- No se publican métricas de rendimiento en la model card; no es posible afirmar su calidad sin evaluarla sobre el split de test de BioRED.
- El modelo está entrenado sobre el split Train de BioRED y puede presentar sobreajuste a las convenciones de anotación de ese corpus.
- Requiere que el texto de entrada incluya los marcadores `[E1]`/`[/E1]` y `[E2]`/`[/E2]`; sin ellos, la clasificación no es fiable.
- Contexto máximo de 512 tokens: documentos más largos deben dividirse en fragmentos, lo que puede perder relaciones de largo alcance.
- Idioma: no se declaran idiomas soportados; el modelo base está orientado a inglés biomédico y el rendimiento en castellano no está documentado.
- Riesgo de falsos negativos y de clasificación errónea en relaciones poco representadas en BioRED.
- Sesgos heredados del corpus de entrenamiento (literatura publicada, sesgo de publicación hacia resultados positivos).
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de BioRED y del modelo base en despliegues de producción.
- El tag GGUF aparece en el repositorio, pero no se documenta la procedencia ni la calidad de esas cuantizaciones; conviene validarlas antes de usarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joshyalphonse/bionerd-re
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Corpus BioRED (referencia del dataset): https://huggingface.co/datasets/ncbi/biored
