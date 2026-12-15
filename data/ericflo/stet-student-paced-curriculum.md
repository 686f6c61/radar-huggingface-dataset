# ericflo/stet-student-paced-curriculum

## Resumen

Stet Student-Paced Curriculum es un modelo compacto de gradient boosting publicado por el usuario ericflo en Hugging Face, diseñado como curador de dificultad de lectura para un estudiante temprano de Stet (un sistema de aprendizaje de modelos de lenguaje) en relación con un estudiante completamente entrenado. No es un modelo generativo de lenguaje, sino un modelo de learning-to-rank que puntúa pasajes de 112 tokens procedentes de rastreos web (Common Crawl) según su dificultad de lectura, comparando pasajes dentro del mismo idioma y forma.

El modelo se entrenó con 1.710 pasajes de entrenamiento y 210 de desarrollo procedentes de dos muestras públicas de práctica de Common Crawl, con 570 pasajes adicionales reservados para evaluación. Las etiquetas provienen de dos estudiantes estándar de Stet a 768 pasos y de los checkpoints completamente entrenados correspondientes. Su relevancia radica en que permite construir currículos de aprendizaje adaptados al ritmo del estudiante, seleccionando pasajes de dificultad adecuada sin necesidad de reentrenar el modelo principal.

En la muestra reservada, el modelo alcanzó una correlación de Spearman macro de 0,525 y coincidió con ambos profesores en el 69,6 % de 5.549 comparaciones del mismo idioma y forma donde los profesores coincidían y la brecha media era de al menos 0,17 bits por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (modelo de scoring/ranking, no generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 112 tokens por pasaje evaluado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo compara pasajes dentro del mismo idioma) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un gradient-boosted model compacto orientado a learning-to-rank. Su tarea es puntuar la dificultad de lectura de pasajes de 112 tokens para un estudiante temprano de Stet frente a un estudiante completamente entrenado. El curador compara pasajes dentro del mismo idioma y forma, intercambiando pasajes completos de igual anchura en tokens mientras preserva el número de veces que se ve cada fuente.

Las etiquetas de entrenamiento se generaron a partir de dos estudiantes estándar de Stet a 768 pasos y de los checkpoints completamente entrenados correspondientes. El conjunto de entrenamiento incluyó 1.710 pasajes y 210 de desarrollo procedentes de dos muestras públicas de práctica de Common Crawl, excluyendo las URL de ambos corpus de profesores. Los datos no contenían pasajes de exámenes publicados de Stet. Se reservó una muestra de práctica separada con 570 pasajes para evaluación.

## Capacidades

- Puntuación de dificultad de lectura de pasajes de 112 tokens para un estudiante temprano de Stet.
- Comparación de pasajes dentro del mismo idioma y forma (learning-to-rank).
- Selección de currículos adaptados al ritmo del estudiante (student-paced curriculum).
- Intercambio de pasajes completos de igual anchura en tokens preservando la frecuencia de cada fuente.
- Evaluación mediante correlación de Spearman macro y acuerdo con profesores.
- No es un modelo generativo: no produce texto, código ni razonamiento.

## Casos de uso

- Construcción de currículos de aprendizaje adaptados: el modelo puntúa pasajes de 112 tokens para ordenarlos por dificultad y alimentar un plan de estudio progresivo para un estudiante temprano de Stet, ajustándose a su ritmo.
- Selección de datos de preentrenamiento: permite filtrar y ordenar pasajes de Common Crawl según su dificultad relativa, priorizando material adecuado para las etapas iniciales del entrenamiento.
- Comparación de curadores: sirve para contrastar directamente dos estrategias de curaduría (por ejemplo, frente a Multilingual Structure Mix o GLiDE Exact Replay) sobre el mismo examen y con el mismo scoring en CPU.
- Evaluación de ganancias en bits por byte: los resultados del modelo permiten medir mejoras de +0,07252 y +0,07213 bits por byte en los exámenes primary y fresh del corpus s2-p00000.
- Control de mezcla de fuentes: al intercambiar pasajes de igual anchura en tokens, el modelo ayuda a mantener la proporción de veces que se ve cada fuente en el corpus de entrenamiento.
- Investigación en curriculum learning: proporciona una señal cuantitativa (correlación de Spearman de 0,525) para estudiar cómo el orden de los datos afecta al aprendizaje de un modelo pequeño.
- Validación cruzada entre corpus: el modelo se evaluó en un tercer corpus separado (s2-p00002), mostrando ganancias de +0,00169 y +0,00433 bits por byte frente a Multilingual Structure Mix en los exámenes primary y fresh.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Correlacion de Spearman macro (muestra reservada) | 0,525 |
| Acuerdo con ambos profesores | 69,6 % de 5.549 comparaciones |
| Brecha media en comparaciones evaluadas | al menos 0,17 bits por token |

Ganancias en bits por byte de las ejecuciones estándar emparejadas:

| Corpus estandar | Examen | Ganancia | vs. Multilingual Structure Mix | vs. GLiDE Exact Replay |
|---|---|---:|---:|---:|
| s2-p00000 | primary | +0,07252 | +0,00436 | +0,00040 |
| s2-p00000 | fresh | +0,07213 | +0,00386 | +0,00074 |
| s2-p00001 | primary | +0,06988 | +0,00311 | +0,00225 |
| s2-p00001 | fresh | +0,06703 | +0,00280 | +0,00535 |

Comparación directa de curadores en el tercer corpus (s2-p00002), con el mismo examen y scoring en CPU:

| Examen | vs. Multilingual Structure Mix, bits por byte |
|---|---:|
| Primary | +0,00169 |
| Fresh | +0,00433 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (modelo de gradient boosting compacto; el scoring se realizó en CPU según la model card).
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en CPU.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU consumer o incluso en CPU, dado su carácter compacto; no se especifican requisitos concretos.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el scoring se hace en CPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet Student-Paced Curriculum | Gradient boosting (ranking) | 112 tokens | Spearman macro 0,525; +0,07252 bits/byte en s2-p00000 primary | MIT | Hugging Face |
| Multilingual Structure Mix | Curador (baseline) | no disponible | Referencia comparativa; el modelo lo supera en +0,00436 bits/byte (s2-p00000 primary) | no disponible | no disponible |
| GLiDE Exact Replay | Curador (baseline) | no disponible | Referencia comparativa; el modelo lo supera en +0,00040 bits/byte (s2-p00000 primary) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo puntúa dificultad de lectura.
- La correlación de Spearman macro de 0,525 indica un acuerdo moderado con los profesores, no perfecto.
- El acuerdo con ambos profesores se limita al 69,6 % de las comparaciones evaluadas.
- El modelo está especializado en pasajes de 112 tokens; no se ha validado para longitudes distintas.
- Los datos de entrenamiento excluyeron las URL de ambos corpus de profesores y no contenían pasajes de exámenes publicados de Stet, lo que puede limitar la generalización a dominios no representados.
- Los idiomas soportados no están especificados; el modelo compara pasajes dentro del mismo idioma, pero no se detalla la cobertura lingüística.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los corpus de Common Crawl subyacentes.
- No se han publicado requisitos de hardware, formatos de pesos ni opciones de despliegue, lo que dificulta su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ericflo/stet-student-paced-curriculum
