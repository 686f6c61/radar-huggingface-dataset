# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied` (abreviado SR2-T) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula. Se trata de un modelo de lenguaje conservativo (*conservative language model*) basado en mecánica lagrangiana y potenciales escalares, no en la arquitectura transformer: no usa atención y emplea un integrador exacto de dinámica física con fuerzas de par (*pair force*) y geometría riemanniana (métrica de Jacobi). El modelo tiene 57.273.422 parámetros y una dimensión de modelo de 384 con 2 capas, y fue entrenado desde cero sobre OpenWebText con embeddings de entrada y cabeza de salida atados (*tied embeddings*).

El modelo es relevante como pieza de un estudio de ablación pre-registrado ("ladder study") de la generación 3 del programa de productización de SemSimula. Concretamente, SR2-T es la cuarta esquina de la rejilla "pair force × tie", y su resultado principal es que la atadura de embeddings y la fuerza de par compiten: con embeddings atados, la fuerza de par empeora el modelo un 3,2 % en perplejidad. Su perplejidad de validación asentada en OpenWebText (bloque 512) es de 61,27, frente a 58,32 de SR2 (sin atar) y 49,81 del brazo de referencia emparejado con GPT-2.

Se trata de un modelo de investigación y no de un modelo listo para producción: su interés es científico (ablación de mecanismos en modelos no-transformer) más que de aplicación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atención, basado en potencial escalar lagrangiano, integrador exacto (BAOAB) y geometría riemanniana (métrica de Jacobi); dimensión d=384, 2 capas |
| Parametros totales | 57.273.422 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con bloques de 512 tokens; no se declara ventana de contexto de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); el repo ocupa 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un "conservative language model": en lugar de atención y capas transformer, modela la generación de tokens como la evolución de un sistema físico bajo un potencial escalar, con dinámica lagrangiana integrada de forma exacta mediante el esquema BAOAB (un integrador de dinámica molecular). Incorpora una "pair force" enrutada (*routed pair force*), un potencial gaussiano anisotrópico en espacio de Fock con múltiples canales xi, y una formulación geométrica riemanniana con geodésicas y métrica de Jacobi. La etiqueta `cfc` y `exact-integrator` aparecen en los tags del modelo. La innovación clave respecto a la variante SR2 es que los embeddings de entrada y la cabeza de salida están atados: una única matriz de 50.257 × 384 cumple ambas funciones, manteniendo el sesgo de salida.

El entrenamiento se realizó desde cero sobre OpenWebText (`Skylion007/openwebtext`), con exactamente 532.480.000 tokens vistos (32.500 pasos × 32 × 512 tokens), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. Se usó batch 16 × 2 acumulaciones, semilla y calendario idénticos a SR2. El entrenamiento no tuvo pasos saltados ni disparos de watchdog; la norma de gradiente global superó 1,0 en 52 de 650 pasos registrados (máximo 5,05 en el paso 17.300). El coste fue de 1,28 s por paso en una A100, con pico de memoria de 20,6 GB en entrenamiento y 25,0 GB con evaluación. Las predicciones del estudio se pre-registraron y confirmaron antes de la primera evaluación (cuatro llamadas ST1–ST4, todas falladas).

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con perplejidad de validación declarada en OpenWebText.
- Capacidad de investigación: ablación de mecanismos (efecto de la atadura de embeddings y de la fuerza de par) dentro de un estudio pre-registrado.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: solo inglés según la model card.
- No se declara cuantización, ni formatos GGUF, ni integración con frameworks de inferencia estándar.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de datos en estudios de ablación sobre modelos de lenguaje conservativos, permitiendo comparar el efecto de atar embeddings con y sin fuerza de par bajo presupuesto de tokens idéntico.
- Reproducción de experimentos pre-registrados: al compartir corpus, tokenizador, semilla y lotes de validación con SR2, SR2-NP y SR2-NP-T, permite replicar la rejilla "pair force × tie" y verificar los resultados declarados (perplejidad asentada de 61,27).
- Estudio de la interacción entre mecanismos: el hallazgo de que la fuerza de par empeora un 3,2 % la perplejidad cuando los embeddings están atados (interacción de 0,035 nats) es un caso de estudio concreto sobre cómo dos mecanismos individualmente útiles pueden competir.
- Referencia para dinámica molecular aplicada a NLP: el uso de BAOAB, potencial gaussiano anisotrópico y métrica de Jacobi lo convierte en un ejemplo reproducible de integración física exacta en un modelo de lenguaje.
- Análisis de salud de entrenamiento: los registros de norma de gradiente y memoria (1,28 s/paso en A100, pico de 20,6 GB) sirven como referencia para planificar experimentos similares en una sola GPU.
- Docencia y divulgación: como modelo pequeño (57 M de parámetros, repo de 0,5 GB) y de licencia CC-BY-4.0, es adecuado para ilustrar modelos basados en energía y mecánica lagrangiana en cursos o talleres.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada; media de las tres últimas evaluaciones de 500 pasos) | OpenWebText, split validation | 61,27 |

Comparativa declarada por el autor en la model card:

| Modelo | Pair force | Cabeza de salida | Parametros | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---|---:|---:|---:|---:|
| Este modelo (SR2-T) | sí | atada | 57.273.422 | 61,27 | — | 1,230× |
| SR2 | sí | separada | 76.572.110 | 58,32 | +5,1 % | 1,171× |
| SR2-NP | no | separada | 76.434.307 | 58,51 | +4,7 % | 1,175× |
| SR2-NP-T | no | atada | 57.135.619 | 59,35 | +3,2 % | 1,192× |
| Brazo gpt2-matched | — | atada | no disponible | 49,81 | +23,0 % | 1,000× |

Notas del autor: la perplejidad asentada es la media de las tres últimas evaluaciones (61,38; 61,31; 61,13); el mejor valor fue 59,24 en el paso 31.000, una caída de evaluación que comparten las cuatro esquinas de la rejilla. La interacción pair force × tie es de 0,035 nats (positiva, 3,6 % por encima de lo aditivo). Con embeddings atados, la fuerza de par empeora el modelo un 3,2 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 57,3 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,23 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta entrenamiento en una sola A100 (1,28 s/paso, pico de 20,6 GB en entrenamiento y 25,0 GB con evaluación). Para inferencia no se declaran requisitos.
- Cabe en GPU consumer: sí, por tamaño de parámetros (57 M), aunque no se ha verificado el soporte de despliegue.
- Opciones de despliegue: no disponible; la model card solo indica `pytorch` y no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-T (este modelo) | 57.273.422 | no disponible | 61,27 | CC-BY-4.0 | Hugging Face |
| SR2 | 76.572.110 | no disponible | 58,32 | no disponible en la información | Hugging Face |
| SR2-NP | 76.434.307 | no disponible | 58,51 | no disponible en la información | Hugging Face |
| SR2-NP-T | 57.135.619 | no disponible | 59,35 | no disponible en la información | Hugging Face |
| gpt2-matched (brazo de referencia) | no disponible | no disponible | 49,81 | no disponible en la información | Hugging Face |

Los cuatro modelos SR2 y SR2-NP comparten corpus, tokenizador, presupuesto de 532,48 M de tokens y lotes de validación, por lo que la comparación es directa. El brazo gpt2-matched es la referencia emparejada frente a GPT-2 (1,000×).

## Limitaciones y advertencias

- Modelo de investigación: no está pensado ni validado para uso en producción.
- Solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible; al ser un modelo de 57 M de parámetros entrenado con 532 M de tokens, su calidad de generación es limitada (perplejidad 61,27 frente a 49,81 del brazo gpt2-matched).
- La fuerza de par, que ayuda en la variante sin atar (SR2), empeora este modelo un 3,2 %; el autor recomienda que los modelos con embeddings atados prescindan de ella.
- Las cuatro predicciones pre-registradas (ST1–ST4) fallaron, lo que indica que el comportamiento observado se desvía de las hipótesis del propio autor.
- No se declaran métodos de cuantización ni formatos de despliegue estándar (GGUF, etc.), lo que dificulta su integración en pipelines convencionales.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no tiene garantías de calidad para aplicaciones reales.
- Longitud de contexto de inferencia no declarada; el entrenamiento usó bloques de 512 tokens.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-tied
- Modelo SR2 (referencia sin atar): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Modelo SR2-NP-T: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de etapa 3d (setup y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3d_SR2_Tied_With_Pair_Force.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
