# mouadOJ/gersnis-tiny

## Resumen

GERSNIS tiny es un codificador de recuperación semántica de tamano muy reducido, entrenado desde cero con PyTorch por el autor mouadOJ y publicado bajo licencia MIT. No emplea embeddings preentrenados ni transformadores de terceros: la arquitectura completa es un embedding de tokens entrenable seguido de masked mean pooling, una proyección lineal y normalización L2. El resultado son vectores de frase de 128 dimensiones y longitud unitaria que se comparan mediante similitud coseno con centrado de medias.

El modelo resuelve un problema acotado: dada una pregunta de estudiante, recuperar las tres explicaciones más parecidas de una base de conocimiento de 70 entradas sobre IA, machine learning, deep learning, redes neuronales, Python, matemáticas, ciencias de la computación y bases de datos. Su vocabulario es de tan solo 951 tokens, construido exclusivamente a partir del split de entrenamiento, y la longitud máxima de secuencia es de 32 tokens.

Es relevante como material didáctico y como referencia reproducible: incluye script de generación de dataset determinista (semilla 1234), evaluación medida con Recall@1, Recall@3 y MRR, y una comparación explícita contra una línea base TF-IDF. Con 138.112 parámetros entrenables y un repositorio de 0,0 GB, es un ejemplo mínimo de pipeline contrastivo de recuperación, no un modelo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embedding de tokens entrenable → masked mean pooling → proyección lineal → normalización L2 |
| Parámetros totales | 138.112 entrenables |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | no disponible (el uso indicado descarga `model.pt`, junto a `vocab.json` y `model_config.json`) |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente simple: una tabla de embeddings de tokens de vocabulario 951 (`[PAD]=0`, `[UNK]=1`) y dimensión 128, un masked mean pooling sobre la secuencia, una proyección lineal a 128 dimensiones y una normalización L2 final. No hay capas de atención ni mecanismo transformer; el modelo carece por completo de conocimiento lingüístico preentrenado y el pooling por media ignora el orden de las palabras.

El entrenamiento usa Multiple Negatives Ranking Loss con negativos en lote y negativos duros explícitos, temperatura 0,07 y un 10 % de token dropout aleatorio como regularización. El dataset consta de 560 tripletas `(anchor, paráfrasis positiva, pregunta negativa)` generadas de forma determinista (semilla 1234) a partir de 70 conceptos escritos a mano; las 70 paráfrasis de evaluación quedan reservadas y nunca se usan en entrenamiento. El entrenamiento se ejecutó en CPU durante 60 épocas con semilla 42, con una pérdida que descendió de 6,8666 a 0,6339.

## Capacidades

- Recuperación semántica de frases: genera vectores de 128 dimensiones comparables por similitud coseno con centrado de medias.
- Búsqueda top-k sobre una base de conocimiento incluida de 70 entradas sobre temas técnicos y científicos.
- Distinción entre preguntas relacionadas y no relacionadas dentro del dominio cubierto, gracias a los negativos duros del entrenamiento.
- Capacidad de recuperación muy superior a una línea base de palabras clave TF-IDF en el conjunto de evaluación reservado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Demostración didáctica de recuperación semántica: el modelo sirve para explicar en un curso o tutorial cómo se construye un codificador contrastivo desde cero, con dataset, pérdida y evaluación reproducibles mediante `evaluate.py`.
- Comparación de enfoques de búsqueda en clase: permite contrastar empíricamente un codificador neuronal mínimo (Recall@1 de 0,4857) frente a TF-IDF (0,1571) sobre el mismo conjunto de evaluación.
- Prototipado de un motor de búsqueda interno sobre una base de conocimiento pequeña y cerrada, usando la clase `SemanticSearchEngine` con `model.pt`, `vocab.json` y `knowledge_base.json`.
- Banco de pruebas de pipelines de embeddings: al tener solo 138.112 parámetros, se puede ejecutar en CPU y usar como caso base para validar infraestructura de indexación vectorial antes de pasar a modelos mayores.
- Ejercicio de análisis de sesgos y limitaciones: el modelo ilustra de forma controlada problemas como la ausencia de abstención, la similitud no calibrada y el sesgo optimista por seleccionar hiperparámetros sobre el mismo split de evaluación.
- Generación de material de evaluación: sus scripts deterministas permiten reproducir experimentos con semillas fijas y verificar resultados de forma auditable en entornos educativos.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre las 70 paráfrasis de evaluación reservadas:

| Sistema | Recall@1 | Recall@3 | MRR |
|---|---|---|---|
| GERSNIS tiny (desde cero) | 0,4857 | 0,7286 | 0,6153 |
| Línea base TF-IDF | 0,1571 | 0,2571 | 0,2549 |
| Expectativa aleatoria | 0,0143 | 0,0429 | 0,0690 |

Pérdida de entrenamiento: 6,8666 → 0,6339 en 60 épocas, semilla 42, CPU. El autor advierte que el dataset es diminuto y que los hiperparámetros se seleccionaron sobre el mismo split reservado, por lo que las cifras están sesgadas de forma optimista.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 138.112 parámetros y vectores de 128 dimensiones, el checkpoint ocupa del orden de centenares de kilobytes.
- GPU recomendadas: ninguna en particular; el autor reporta entrenamiento completo en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: el paquete propio `gersnis_tiny` con la clase `SemanticSearchEngine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GERSNIS tiny | 138.112 | 32 tokens | Embedding + mean pooling, entrenado desde cero | MIT | Hugging Face |
| Codificadores tipo Sentence-BERT (p. ej. all-MiniLM) | decenas de millones | 256-512 tokens | Transformer preentrenado y ajustado | Apache 2.0 / MIT (según variante) | Hugging Face |
| TF-IDF (línea base incluida) | no aplica | no aplica | Recuperación léxica por palabras clave | no aplica | Implementación local |

La comparación con codificadores transformer preentrenados se ofrece solo como referencia de categoría; no se dispone de resultados de benchmarks comunes en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- Las puntuaciones de similitud no son probabilidades ni confianza factual.
- No hay abstención: una pregunta fuera de dominio siempre devuelve la entrada más cercana; el aviso de baja confianza es una heurística burda.
- El mean pooling ignora el orden de las palabras y el modelo no tiene conocimiento lingüístico preentrenado.
- Solo inglés, vocabulario de 951 tokens y cobertura temática limitada a 70 conceptos.
- Puede recuperar entradas plausibles pero no relacionadas ante preguntas fuera de dominio.
- Las métricas están sesgadas de forma optimista porque los hiperparámetros se eligieron sobre el mismo split de evaluación.
- Fuera de alcance declarado: búsqueda en producción, respuesta factual a preguntas, confianza calibrada, recuperación multilingüe y decisiones educativas de alto impacto.
- La licencia MIT permite uso comercial, pero las limitaciones técnicas hacen desaconsejable cualquier despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouadOJ/gersnis-tiny
