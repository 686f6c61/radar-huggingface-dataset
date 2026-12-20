# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied` (abreviado SR2-NP-T) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo (energy-based) formulado con mecánica lagrangiana, un potencial escalar y geometría riemanniana, sin atención ni fuerzas de par. La variante concreta de esta ficha es el brazo con embeddings de entrada y cabeza de salida atados (tied embeddings), que reduce el número de parámetros en un 25 % respecto a su modelo hermano SR2-NP.

El modelo tiene 57.135.619 parámetros y se entrenó desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens, en inglés y con vocabulario de 50.257 tipos. Su relevancia es metodológica: forma parte de un estudio escalonado (ladder study) con predicciones pre-registradas y controles de ablación que evalúan si la cabeza de salida separada es realmente necesaria en el núcleo conservativo de tercera generación. El resultado es que sí lo es: atar los embeddings cuesta un 1,4 % de perplejidad.

La ficha corresponde a un artefacto de investigación, no a un modelo listo para producción: la licencia es CC-BY-4.0, el pipeline declarado es text-generation y el autor no publica datos de cuantización ni de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención (attention-free); modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, integrador exacto BAOAB y geometría riemanniana (métrica de Jacobi); sin fuerza de par enrutada |
| Parametros totales | 57.135.619 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`); no se declara safetensors ni GGUF |

Datos adicionales del repositorio: tamaño del repo 0,5 GB, 449 descargas, 0 likes, creado el 22 de noviembre de 2026 y actualizado el 19 de diciembre de 2026.

## Arquitectura y entrenamiento

La arquitectura es una alternativa no transformer al modelo de lenguaje habitual. En lugar de atención, el modelo define un potencial escalar sobre el espacio de estados y evoluciona la representación mediante dinámica lagrangiana conservativa, integrada con el esquema BAOAB (integrador exacto) y con una formulación geométrica basada en geodésicas riemannianas y métrica de Jacobi. El modelo incorpora un potencial gaussiano anisotrópico, multi-canal en la variable xi, y espacio de Fock. La variante de esta ficha ("none-norc-nophi", "sr2", "tied") elimina la fuerza de par enrutada, no usa normalización de recompensa ni phi, y ata la matriz de embeddings de entrada con la cabeza de salida: una única matriz de 50.257 × 384 cumple ambas funciones, conservando el sesgo de salida.

El entrenamiento se realizó desde cero sobre el split de entrenamiento de OpenWebText, con exactamente 532.480.000 tokens vistos (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. El run se ejecutó en una A100 de 40 GB a 0,72 s por paso, con pico de memoria de entrenamiento de 14,7 GB (19,0 GB con evaluación), sin pasos saltados ni disparos de watchdog; la norma global del gradiente superó 1,0 en 13 de 650 pasos registrados (máximo 2,16 en el paso 450, durante el warm-up). El estudio es pre-registrado: el autor confirmó antes del run las predicciones TE1, TE2 y TE3, con una tolerancia del 1 % en TE1 y una enmienda posterior de TE2 al prior unigrama.

## Capacidades

- Generación de texto autoregresiva en inglés, con pipeline declarado `text-generation`.
- Modelado de lenguaje y evaluación por perplejidad sobre OpenWebText (validación, bloque de 512).
- Modelado de tokens raros: el diagnóstico por quintiles de frecuencia muestra que la pérdida media de cada quintil queda por debajo del prior unigrama (entre 2,84 y 5,03 nats), y el quintil más raro alcanza 11,115 nats frente a 11,473 de SR2-NP.
- Integración numérica exacta de la dinámica (BAOAB) como parte del mecanismo de inferencia.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación controlado frente a transformers de tamaño similar, porque comparte corpus, tokenizador, presupuesto de tokens y lotes de validación con el resto de la escalera experimental.
- Estudios de ablación de mecanismos: la variante atada permite aislar el efecto de compartir la matriz de embeddings y la cabeza de salida, con una diferencia medida de 19.298.688 parámetros (25 %) y +1,4 % de perplejidad.
- Validación de modelos energy-based y físicamente informados: el potencial gaussiano anisotrópico, la métrica de Jacobi y el integrador BAOAB se pueden reproducir y analizar sobre este checkpoint para verificar la estabilidad del entrenamiento (norma de gradiente, ausencia de colapso de tokens raros).
- Análisis de frecuencia de vocabulario: los diagnósticos por quintiles de frecuencia permiten estudiar el comportamiento del modelo en tokens raros, útil para investigar colapsos de distribución en modelos conservativos.
- Reproducción de estudios pre-registrados: las predicciones TE1, TE2 y TE3 y sus resultados (MISS, HIT, HIT) documentan un protocolo de evaluación replicable para experimentos de modelado de lenguaje a pequeña escala.
- Evaluación comparativa de eficiencia de parámetros: con 57,1 M de parámetros y una perplejidad de 59,35, el modelo sirve como referencia para medir el coste de atar embeddings en arquitecturas no basadas en atención.
- Docencia y formación en mecánica lagrangiana aplicada al aprendizaje automático: el checkpoint y sus notas de etapa ilustran cómo se formula un modelo generativo como sistema conservativo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation, bloque 512) | Perplejidad asentada (media de las tres últimas evaluaciones de 500 pasos) | 59,35 |

Comparativa interna publicada por el autor:

| Modelo | Cabeza de salida | Parametros | Perplejidad asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-T) | atada | 57.135.619 | 59,35 | — | 1,192× |
| SR2-NP (Gen 3) | separada | 76.434.307 | 58,51 | +1,4 % | 1,175× |
| SR2 (Gen 3, con fuerza de par) | separada | 76.572.110 | 58,32 | +1,8 % | 1,171× |
| Brazo gpt2-matched | atada | No disponible | 49,81 | +19,2 % | 1,000× |

Detalles adicionales: la perplejidad asentada es la media de las tres últimas evaluaciones (59,42; 59,44; 59,20); el mejor valor fue 57,22 en el paso 31.000 (SR2-NP: 56,71, también en el paso 31.000). Evolución de la brecha frente a SR2-NP: en la fase estable la diferencia media es de −0,003 nats (desviación estándar 0,028 sobre 39 evaluaciones), mientras que en la fase de decaimiento se abre a +0,015 nats de media (desviación estándar 0,003) sobre las 14 últimas evaluaciones; la media emparejada es +1,49 % en perplejidad con error estándar de 0,09 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de 14,7 GB en una A100 de 40 GB (19,0 GB con evaluación), por lo que la inferencia en precisión completa debería ser holgada en GPU de 16 GB o más.
- GPU recomendadas: el autor reporta entrenamiento en una A100 de 40 GB a 0,72 s por paso; no se indican recomendaciones de inferencia.
- GPU de consumo: no disponible; con 57,1 M de parámetros el tamaño del repositorio es de 0,5 GB, lo que sugiere que cabe en GPU de consumo, pero no hay datos de despliegue publicados.
- Opciones de despliegue: no disponible. El modelo usa pesos PyTorch y no declara soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura no transformer y sin atención, las herramientas estándar de inferencia no son aplicables sin código propio.
- Latencia y throughput: no disponible en inferencia; en entrenamiento, 0,72 s por paso en A100 40 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-T (este modelo) | 57.135.619 | No disponible (evaluación a 512) | 59,35 | CC-BY-4.0 | Hugging Face, pesos PyTorch |
| SR2-NP | 76.434.307 | No disponible (evaluación a 512) | 58,51 | No disponible | Hugging Face |
| SR2 | 76.572.110 | No disponible (evaluación a 512) | 58,32 | No disponible | Hugging Face |
| Brazo gpt2-matched | No disponible | No disponible (evaluación a 512) | 49,81 | No disponible | Hugging Face |

Los tres primeros comparten arquitectura conservativa, corpus, tokenizador y presupuesto de tokens; la única diferencia relevante es la cabeza de salida y la presencia o ausencia de la fuerza de par. El brazo gpt2-matched es el control de referencia con el mismo presupuesto de tokens. No se dispone de comparativas con modelos de la misma categoría fuera del proyecto semsimula.

## Limitaciones y advertencias

- Modelo de investigación con predicciones pre-registradas: uno de los tres criterios (TE1) resultó MISS (59,35 frente al umbral de 59,10), lo que confirma que la cabeza de salida separada es un requisito medido del núcleo Gen 3.
- Solo inglés: no hay capacidades multilingües declaradas.
- Sin datos de cuantización ni de despliegue en herramientas estándar; al ser una arquitectura no transformer y sin atención, la integración en pipelines existentes requiere código específico.
- Riesgo de alucinación no evaluado: no se publican benchmarks de razonamiento, código, matemáticas ni fidelidad factual.
- Longitud de contexto no declarada: las evaluaciones usan bloques de 512 tokens, por lo que el comportamiento con contextos más largos no está documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no se presenta como producto; no hay garantías de calidad ni soporte.
- Sesgos: no se publica análisis de sesgos; el corpus OpenWebText es texto web en inglés, con la distribución y los sesgos propios de esa fuente.
- La perplejidad declarada es `verified: false` y procede del propio autor.
- El estudio se declara como generación 3 de un programa de productización en curso; los artefactos y conclusiones pueden cambiar en generaciones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2-tied
- SR2-NP (modelo hermano, cabeza separada): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2 (con fuerza de par): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de etapa 3b (configuración y puntuación): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/productization/Stage3b_SR2_NP_Tied_Embeddings.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
