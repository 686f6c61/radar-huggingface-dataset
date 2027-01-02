# MUmairAB/bert-ner

## Resumen
`MUmairAB/bert-ner` es un modelo de reconocimiento de entidades nombradas (NER) en inglés, obtenido mediante ajuste fino de `google-bert/bert-base-cased` sobre el corpus CoNLL-2003. Lo publica el usuario MUmairAB en Hugging Face y clasifica cada token en cuatro categorías: personas (PER), organizaciones (ORG), lugares (LOC) y otras entidades (MISC), como nacionalidades o eventos.

El modelo resuelve la extracción automática de entidades en texto informativo en inglés con una arquitectura transformer encoder de 107,7 millones de parámetros y un contexto máximo de 512 tokens, el estándar de BERT. Con un F1 de 0,914 en el conjunto de test de CoNLL-2003, se sitúa en el rango habitual de los modelos BERT ajustados para esta tarea, aunque el propio autor advierte de sobreentrenamiento y de una fuerte dependencia de las mayúsculas.

Su relevancia es práctica: es un modelo pequeño, con licencia Apache 2.0, distribuido en safetensors y GGUF-compatible mediante conversión, que puede ejecutarse en CPU o en GPU de consumo para tareas de etiquetado de entidades en pipelines de procesamiento de texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bert-base-cased) con cabeza de clasificación de tokens |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base) |
| Tipos de cuantizacion | no disponible en la información proporcionada; al ser safetensors/transformers admite cuantización dinámica en PyTorch y conversión a GGUF para llama.cpp/Ollama |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), tf_model.h5 (TensorFlow, legado) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-cased`, un transformer encoder de 12 capas y 107,7 millones de parámetros, y se ajusta para token classification sobre `eriktks/conll2003`. El entrenamiento usó 14.041 frases de entrenamiento y 3.250 de validación, con 20 épocas, lotes de 16, optimizador AdamW con weight decay de 0,01 y una tasa de aprendizaje que decae desde 2e-5 hasta 0. La conversión a `safetensors` se hizo desde el archivo original `tf_model.h5`, y ambos formatos producen las mismas etiquetas en cinco frases de ejemplo.

El autor reconoce que el modelo se entrenó en exceso: la pérdida de validación mínima se alcanzó en la época 2 (0,056) y ascendió a 0,088 en la época 20, que es la versión publicada. No se describe uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste fino supervisado convencional sobre etiquetas BIO de CoNLL-2003.

## Capacidades
- Reconocimiento de entidades nombradas en inglés: personas (PER), organizaciones (ORG), lugares (LOC) y otras entidades (MISC).
- Etiquetado a nivel de token con agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline de Transformers.
- Procesamiento de texto en inglés con sensibilidad a mayúsculas y minúsculas (el modelo base es cased).
- Integración directa con la librería `transformers` mediante `pipeline("token-classification")`.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso
- Extracción de entidades en titulares y noticias en inglés: el modelo identifica personas, organizaciones y lugares en artículos periodísticos, el dominio de entrenamiento (CoNLL-2003), con un F1 de 0,914 en test.
- Enriquecimiento de bases de datos documentales: etiquetar automáticamente nombres propios en corpus de noticias archivadas para construir índices de entidades y facilitar búsquedas por persona u organización.
- Preprocesamiento para sistemas de recuperación de información: detectar entidades antes de indexar documentos y mejorar consultas facetadas por organización o localización.
- Anonimización y moderación básica de contenidos: localizar nombres de personas y organizaciones en textos en inglés para su revisión o sustitución, teniendo en cuenta la advertencia sobre falsos positivos en MISC.
- Análisis de medios y seguimiento de menciones: monitorizar la aparición de organizaciones y lugares en flujos de noticias en inglés para detectar tendencias o cobertura mediática.
- Etiquetado de datos para entrenamiento de modelos mayores: usar el modelo como etiquetador débil en corpus en inglés para preanotar entidades y reducir el coste de anotación manual.
- Extracción de entidades en documentos legales o médicos en inglés: aplicable como punto de partida, aunque el propio autor advierte de que el rendimiento cae fuera del dominio periodístico.

## Benchmarks y rendimiento
Resultados declarados por el autor en el conjunto de test de CoNLL-2003 (3.453 frases, 5.648 entidades), no verificados por un tercero:

| Entidad | Precision | Recall | F1 | Entidades en test |
|---|---|---|---|---|
| Personas (PER) | 0,966 | 0,963 | 0,964 | 1.617 |
| Lugares (LOC) | 0,931 | 0,928 | 0,930 | 1.668 |
| Organizaciones (ORG) | 0,883 | 0,909 | 0,896 | 1.661 |
| Otras (MISC) | 0,789 | 0,836 | 0,812 | 702 |
| **Total** | **0,908** | **0,921** | **0,914** | **5.648** |

En el conjunto de validación el F1 declarado es 0,953 (una versión anterior de la model card indicaba 0,945 por contar cada pieza de palabra). El autor recomienda usar la puntuación de test como referencia para texto nuevo.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 430 MB de pesos (107,7 millones de parámetros) más el overhead de activaciones, alrededor de 1-2 GB en total para lotes pequeños.
- En FP16/BF16: alrededor de 215 MB de pesos, con un consumo total inferior a 2 GB en GPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, servidores de inferencia basados en Transformers (TGI, FastAPI con `optimum`), y conversión a GGUF para llama.cpp/Ollama si se necesita un runtime no-PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; para un BERT base de este tamaño en GPU moderna se espera del orden de milisegundos por frase corta, pero no hay datos medidos publicados.
- Nota: el repositorio ocupa 9,1 GB porque incluye el archivo TensorFlow legado `tf_model.h5`, no porque el modelo requiera más memoria.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia | Notas |
|---|---|---|---|---|---|
| MUmairAB/bert-ner | 107,7 M | 512 tokens | 0,914 (declarado por el autor) | Apache 2.0 | Ajuste fino de bert-base-cased, 20 épocas, sobreentrenado |
| google-bert/bert-base-cased | 108 M | 512 tokens | no disponible como NER sin ajuste | Apache 2.0 | Modelo base sin cabeza NER; requiere ajuste |
| dbmdz/bert-large-cased-finetuned-conll03-english | ~340 M | 512 tokens | no disponible en esta ficha | MIT/Apache 2.0 según modelo | Alternativa clásica de BERT large para NER en inglés |
| dslim/bert-base-NER | 108 M | 512 tokens | no disponible en esta ficha | MIT | Ajuste de bert-base-cased sobre CoNLL-2003, referente habitual en la tarea |

Los valores de los modelos comparables no se han verificado en esta búsqueda y se indican como referencia de categoría; la comparación rigurosa debería hacerse con los datos publicados en cada model card.

## Limitaciones y advertencias
- Dominio restringido: entrenado con noticias en inglés de 1996 (CoNLL-2003); el rendimiento cae en mensajes de chat, notas médicas o documentos legales.
- Sensibilidad a mayúsculas: según el autor, al evaluar en minúsculas el F1 cae de 0,914 a 0,374, por lo que no es adecuado para texto sin capitalización.
- La categoría MISC es la más débil: aproximadamente una de cada cinco predicciones de esa clase es incorrecta (F1 0,812).
- Sobreentrenamiento: la pérdida de validación mínima se alcanzó en la época 2 (0,056) y la versión publicada corresponde a la época 20 (0,088), lo que sugiere sobreajuste.
- Calibración deficiente: el autor advierte de que el modelo suele asignar puntuaciones superiores a 0,99 incluso cuando la etiqueta es incorrecta, por lo que no debe confiarse en la confianza de salida sin validación adicional.
- Riesgo de alucinación: como clasificador de tokens no genera texto libre, pero puede etiquetar como entidad fragmentos que no lo son, especialmente en MISC y ORG.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; no hay restricciones adicionales documentadas.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 512 tokens: los documentos largos deben segmentarse, lo que puede romper entidades a caballo entre fragmentos.
- El repositorio incluye un archivo TensorFlow de gran tamaño (9,1 GB en total) que no es necesario para la inferencia con PyTorch.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MUmairAB/bert-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset CoNLL-2003: https://huggingface.co/datasets/eriktks/conll2003
- Código en GitHub: https://github.com/MUmairAB/BERT-based-NER-using-HuggingFace-Transformers
