# colllllab-collab/castagna-bge-small-en-lora

## Resumen

`castagna-bge-small-en-lora` es un adaptador LoRA publicado por el usuario `colllllab-collab` sobre el modelo de embeddings `BAAI/bge-small-en-v1.5`. Su objetivo es mejorar la sensibilidad del encoder a cambios mínimos de significado en inglés: una negación, un número incorrecto o dos roles intercambiados. Se entrenó sobre las filas en inglés del dataset abierto Castagna, formado por pares mínimos de negativos duros en 21 idiomas.

El adaptador no modifica la arquitectura del modelo base: mantiene el encoder transformer de `bge-small-en-v1.5` y añade capas LoRA de rango 32 sobre todas las capas, con un escalado configurable (α) que permite aplicar la mitad o la totalidad de la actualización. El autor lo describe explícitamente como un modelo de demostración, liberado para poder verificar las cifras del dataset card, entrenado con una sola semilla y no ajustado para producción.

Su relevancia es metodológica: muestra con números reproducibles cuánto puede ganar un encoder pequeño de 33 millones de parámetros en tareas de negación y pares mínimos mediante fine-tuning con negativos duros, y a qué coste en rendimiento general de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-small) con adaptador LoRA sobre el modelo base `BAAI/bge-small-en-v1.5` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base `bge-small-en-v1.5` tiene del orden de 33 millones; el adaptador LoRA es de rango 32, alpha 64, dropout 0.05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 32, alpha 64, dropout 0.05) aplicado a todas las capas de `BAAI/bge-small-en-v1.5`, un encoder transformer de tipo BERT-small con pooling y prompt de consulta propios del modelo base. El adaptador se carga con PEFT sobre el SentenceTransformer original, de modo que pooling, instrucciones y resto de capas permanecen intactos. El escalado α permite interpolar entre el modelo base (α = 0) y la actualización completa (α = 1).

Los datos de entrenamiento son 11.337 filas en inglés del dataset Castagna (construcción previa a la limpieza final; la versión pública tiene un 1,6 % menos de filas de entrenamiento), más 48 pares de texto web general de FineWeb-Edu (ODC-By 1.0) por cada lote de 128, en los que el modelo debía conservar las similitudes del modelo base. El entrenamiento duró 8 épocas (564 pasos), con tasa de aprendizaje 1,5e-4, longitud máxima de 512 tokens, weight decay 0,03 y media exponencial de pesos (EMA 0,99). La función de pérdida combina una pérdida contrastiva in-batch entre ancla y positivo (temperatura 0,05), un margen acotado entre el positivo de cada fila y su negativo propio, y términos que mantienen los embeddings cerca de los del modelo base. Se entrenó en una única RTX 3060 en 20 minutos.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés para similitud semántica y recuperación.
- Discriminación de pares mínimos: negaciones, cambios numéricos y permutaciones de roles.
- Recuperación densa (dense retrieval) con instrucción de consulta de bge aplicada solo a las consultas.
- Escalado configurable de la actualización LoRA mediante α (0,5 o 1,0 recomendados).
- Compatible con el ecosistema `sentence-transformers` y PEFT.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.
- Monolingüe en inglés, igual que su modelo base.

## Casos de uso

- Búsqueda semántica en inglés con matices: el adaptador mejora la separación entre una consulta y documentos que difieren solo en una negación o una cifra, útil en bases documentales donde ese matiz cambia la respuesta.
- Verificación de duplicados y paráfrasis en pipelines de deduplicación de contenidos: con α = 0,5 el modelo mantiene el rendimiento general y mejora la detección de pares mínimos frente al base.
- Filtrado de respuestas en sistemas RAG: usar el encoder para descartar pasajes recuperados que contradicen la consulta por una negación, aunque el autor advierte de que no debe confiarse en él para detectar negación de forma fiable.
- Clasificación de similitud de pares en evaluación de calidad de traducciones o resúmenes en inglés, donde cambios de número o de rol son errores críticos.
- Investigación en representaciones: el adaptador sirve como referencia reproducible para estudiar el efecto del fine-tuning con negativos duros en encoders pequeños.
- Prototipado de sistemas de recuperación con SentenceTransformers: se carga el base y luego el adaptador, sin cambiar el resto del pipeline.
- Evaluación comparativa de modelos de embeddings: el dataset Castagna y este adaptador permiten medir la sensibilidad a pares mínimos de otros encoders.

## Benchmarks y rendimiento

Puntuaciones MTEB main × 100 (subconjunto inglés para XNLI y PAWS-X), comparando el modelo base con el adaptador a α = 0,5 y α = 1:

| Benchmark | Base | α = 0,5 | α = 1 |
|---|---:|---:|---:|
| NevIR | 15,33 | 19,52 | 23,43 |
| XNLI | 82,47 | 83,77 | 82,82 |
| PAWS-X | 56,75 | 57,22 | 57,49 |
| STS-B | 85,86 | 85,72 | 84,26 |
| AskUbuntu | 61,75 | 61,47 | 61,38 |
| SciFact | 71,18 | 70,97 | 71,01 |
| NFCorpus | 34,26 | 34,20 | 34,25 |
| ArguAna | 60,35 | 60,16 | 58,17 |
| NanoFEVER | 94,20 | 93,59 | 93,79 |
| Castagna test (706 triples en inglés), % | 54,1 | 63,0 | 69,7 |
| Castagna test, `gold_hard` only, % | 14,1 | 21,7 | 44,4 |

Con la actualización completa, NevIR (ranking de dos documentos que difieren solo en una negación; el azar obtiene 25) sube de 15,3 a 23,4, todavía por debajo del azar. A α = 1 se pierde en ArguAna (−2,2) y STS-B (−1,6); a α = 0,5 ninguna tarea pierde más de un punto. El autor advierte de que los benchmarks guiaron la elección de la mezcla de datos y de la receta, por lo que deben leerse como resultados de desarrollo, y que diferencias de 1-2 puntos están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un encoder de tipo BERT-small con adaptador LoRA; no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una única RTX 3060 en 20 minutos.
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` con PEFT (procedimiento documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de embeddings.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `castagna-bge-small-en-lora` | Base de ~33 M + LoRA rango 32 | 512 tokens | MIT | Adaptador de demostración, solo inglés, mejora pares mínimos |
| `BAAI/bge-small-en-v1.5` (base) | ~33 M | 512 tokens | MIT | Modelo base sin adaptador; referencia de todas las métricas |
| Otros modelos del dataset Castagna | No disponible | No disponible | No disponible | El dataset card incluye otros modelos y sus advertencias, no detallados aquí |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una sola semilla y sin búsqueda del mejor checkpoint ni de α.
- Sigue por debajo del azar en NevIR: no debe usarse para detectar negación de forma fiable.
- Solo inglés, igual que su modelo base.
- Las puntuaciones de distintos modelos en el test Castagna no constituyen un ranking: el test se construyó para ser difícil para algunos encoders.
- Los nueve benchmarks no se comprobaron por solapamiento con los datos de entrenamiento, salvo NevIR (sin frases compartidas ni secuencias de 8 palabras compartidas).
- Modelo de demostración, no ajustado para producción.
- La instrucción de consulta de bge debe aplicarse solo a las consultas y nunca a los documentos.
- La licencia MIT exige mantener el aviso de atribución del dataset Castagna (ODC-By).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colllllab-collab/castagna-bge-small-en-lora
- Dataset Castagna: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives
- Dataset card con mediciones y advertencias: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives#measured-impact
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Imagen del proyecto: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives/resolve/main/assets/castagna_banner.png
