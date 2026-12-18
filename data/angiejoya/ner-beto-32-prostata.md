# AngieJoya/NER-BETO-32-prostata

## Resumen

NER-BETO-32-prostata es un modelo de reconocimiento de entidades nombradas (NER) publicado en Hugging Face por el usuario AngieJoya. Está construido sobre una arquitectura BERT y se distribuye en formato safetensors dentro del ecosistema `transformers`, con pipeline `token-classification`. El nombre sugiere un ajuste fino orientado al dominio clínico de próstata, probablemente derivado de BETO (el modelo BERT preentrenado en español), aunque la model card no aporta confirmación explícita de ello.

El modelo cuenta con 109.277.975 parámetros de pesos completos y un tamaño de repositorio de 0,4 GB, lo que encaja con un BERT-base en precisión de 32 bits o mixta. La model card está generada automáticamente con la plantilla estándar de Hugging Face y no contiene información sustantiva sobre datos de entrenamiento, licencia, idiomas ni evaluación.

Su relevancia actual es limitada: se trata de un checkpoint sin descargas ni likes, sin documentación técnica y sin resultados publicados. Resulta útil únicamente como punto de partida para quien necesite un extractor de entidades en textos clínicos en español, siempre que valide su comportamiento antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.277.975 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es BERT, un transformer encoder bidireccional. El pipeline asociado es `token-classification`, lo que indica que la cabeza de salida es una capa de clasificación por token orientada a etiquetado de secuencias (típicamente esquema BIO para entidades). El número de parámetros (109,3 M) es consistente con BERT-base, aunque no se especifica la configuración exacta de capas, dimensiones ocultas ni número de cabezas de atención.

No hay información disponible sobre el dataset de entrenamiento, el número de tokens, la composición del corpus, el procedimiento de ajuste fino, hiperparámetros ni si se aplicó algún tipo de regularización o aumento de datos. Tampoco se documenta el conjunto de etiquetas NER utilizadas ni el esquema de anotación. La referencia al paper arXiv:1910.09700 en los tags corresponde al artículo de Lacoste et al. sobre impacto ambiental del aprendizaje automático, citado en la plantilla de la model card, y no a un paper propio del modelo.

## Capacidades

- Reconocimiento de entidades nombradas a nivel de token (pipeline `token-classification`).
- Extracción de entidades en textos, presumiblemente en español y en el dominio clínico de próstata según el nombre del checkpoint.
- Integración directa con la librería `transformers` mediante `AutoModelForTokenClassification` y `AutoTokenizer`.
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Extracción de entidades en informes clínicos de urología: el modelo podría etiquetar términos como localizaciones anatómicas, hallazgos, procedimientos o valores de PSA en historiales de próstata, siempre que se valide el esquema de etiquetas real.
- Preanotación en pipelines de etiquetado humano: usar el modelo como primer paso para sugerir entidades y reducir el tiempo de anotación manual en corpus clínicos en español.
- Indexación semántica de registros médicos: alimentar un motor de búsqueda con entidades extraídas (diagnósticos, tratamientos, biomarcadores) para facilitar consultas estructuradas sobre texto libre.
- Construcción de bases de datos estructuradas a partir de notas clínicas: transformar texto no estructurado en registros tabulares de entidades para análisis retrospectivo.
- Filtrado y enrutado de documentación sanitaria: detectar menciones a patologías o procedimientos concretos para clasificar y dirigir documentos al equipo correspondiente.
- Investigación en PLN clínico en español: servir como baseline ajustado al dominio para comparar con otros modelos NER en tareas de extracción de entidades urológicas.
- Prototipado rápido con `transformers`: al ser un checkpoint pequeño (0,4 GB) y compatible con la API estándar, permite experimentar en local sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción de bajo volumen: T4, L4 o cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: `transformers` con PyTorch, `text-embeddings-inference` no aplica, `vLLM` no aplica (no es un modelo generativo), `llama.cpp` no aplica, `Ollama` no aplica, `TGI` no soporta modelos de token-classification de forma nativa. Para serving se recomienda `FastAPI` + `transformers`, o bien los endpoints de inferencia del Hub.
- Latencia y throughput estimados: no disponibles. En una GPU moderna se espera latencia de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AngieJoya/NER-BETO-32-prostata | 109,3 M | no disponible | no disponible | Hugging Face, 0 descargas |
| BETO (BERT-base español) | ~110 M | 512 tokens | MIT (según repo original) | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-biomedical-roberta-base | ~125 M | 512 tokens | Apache 2.0 | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | ~110 M | 512 tokens | no disponible | Hugging Face |

La comparativa se ofrece a título orientativo: no hay datos de rendimiento del modelo evaluado que permitan establecer una comparación cuantitativa. BETO y los modelos biomédicos del BSC son alternativas consolidadas con documentación y evaluación pública, mientras que este checkpoint carece de ambas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no es posible verificar su calidad.
- No se especifica la licencia, por lo que el uso comercial queda en un limbo legal y no debería asumirse permitido.
- No se declaran los idiomas soportados; aunque el nombre sugiere español, no hay confirmación.
- Riesgo de alucinación y de falsos positivos/negativos en la extracción de entidades: sin métricas publicadas (F1, precisión, recall) no se puede acotar su fiabilidad.
- El dominio declarado (próstata) sugiere un alcance muy estrecho; su uso fuera de ese dominio probablemente degrade el rendimiento.
- No se documenta el esquema de etiquetas, por lo que la integración con pipelines existentes requiere inspeccionar la configuración del modelo.
- Cero descargas y cero likes indican que el checkpoint no ha sido validado por la comunidad.
- No se recomienda su uso en producción sin una evaluación propia sobre un conjunto de test representativo.

## Enlaces

- Hugging Face: https://huggingface.co/AngieJoya/NER-BETO-32-prostata
- Paper citado en la plantilla (impacto ambiental, no del modelo): https://arxiv.org/abs/1910.09700
- BETO (referencia del posible modelo base): https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
