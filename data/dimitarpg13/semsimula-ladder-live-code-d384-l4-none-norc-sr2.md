# dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2

## Resumen

semsimula-ladder-live-code-d384-l4-none-norc-sr2 (L4-CODE) es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo ("conservative-language-model") que avanza los estados de los tokens mediante pasos de un flujo amortiguado de segundo orden sobre un potencial escalar aprendido, con inferencia de memoria constante y sin mecanismo de atención. El modelo está entrenado exclusivamente sobre código Python del dataset CodeParrot y su propósito es experimental: medir el efecto de la profundidad en un esquema de integración de tiempo total fijo.

La variante L4-CODE es un punto de una escalera de ablación pre-registrada: mantiene el tiempo total de integración T = L · Δt = 8 constante y lo reparte en cuatro capas con Δt = 2, frente a las dos capas con Δt = 4 del modelo base SO-CODE. El resultado declarado es una perplejidad de validación de 5,48 frente a 6,00 del baseline, una mejora del 8,5 %, la mayor de cualquier cambio probado sobre código en esta colección.

Es relevante ahora porque documenta, con protocolo pre-registrado y comparaciones emparejadas por paso, que añadir profundidad a un modelo no transformer basado en dinámica física reduce la brecha frente a un GPT-2 de 8 capas y d = 384 emparejado en presupuesto de tokens (4,96), cerrando aproximadamente el 47 % de esa diferencia. El modelo tiene 76.625.361 parámetros y un repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención: flujo amortiguado de segundo orden (BAOAB) sobre un potencial escalar aprendido, con integración en espacio de Fock y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 76.625.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado y evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (librería pytorch; el repositorio no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

L4-CODE pertenece a la generación 3 de SemSimula. Cada capa avanza los estados de los tokens un paso Δt de un flujo de segundo orden amortiguado en un potencial aprendido, con integración BAOAB y un potencial gaussiano anisotrópico. El modelo es completamente conservativo ("fully-conservative", etiqueta "none-norc"): las compuertas de destrucción de registros existen como parámetros pero no tienen camino hacia los tokens en esta variante. Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; la profundidad añade pasos de integración, no capacidad. Los 53.252 parámetros adicionales respecto a SO-CODE corresponden al código de profundidad del banco (3.840), las escalas V_φ (2) y las compuertas de destrucción de registros (49.410).

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre CodeParrot clean con un split a nivel de fichero, con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate mínimo. La ejecución completa duró 10,9 horas en una sola sesión desde el paso 0, a 2,04 s por paso, sin checkpointing de capas en entrenamiento. La norma del gradiente tuvo mediana 0,38 tras el paso 2.000 y máximo 2,06 en el paso 550 (warmup); el monitor de fuga SCAF se reportó limpio en las cuatro auditorías. El protocolo fue pre-registrado el 2026-10-27, antes de la ejecución, con dos predicciones: L4a (perplejidad por debajo de 5,70) acertada, y L4b (mayor ganancia en el tramo de copia de largo alcance) acertada en la letra pero no distinguible de cero (intervalo del 95 %: −1,8 a +7,9 puntos).

## Capacidades

- Generación de texto y código Python: el modelo está entrenado únicamente sobre código y su uso previsto es la modelización de lenguaje de código.
- Modelización de dependencias de largo alcance en código: la evaluación por tramos de copia muestra ganancias sobre tokens vistos hasta 512 posiciones atrás.
- Inferencia de memoria constante: al no usar atención, el coste de memoria no crece con la longitud de la secuencia (etiqueta "constant-memory-inference").
- Razonamiento multi-paso implícito: la profundidad se implementa como pasos adicionales de integración de una dinámica física, no como capas de atención apiladas.
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas no transformer: sirve como punto de comparación controlado para estudiar si la profundidad de integración sustituye a la profundidad de atención en modelos de lenguaje; el protocolo pre-registrado y las evaluaciones emparejadas por paso lo hacen adecuado para replicaciones.
- Estudio de eficiencia de memoria en secuencias largas: al tener inferencia de memoria constante, es un banco de pruebas para medir el coste de contexto largo sin el crecimiento cuadrático de la atención, aunque la longitud de contexto efectiva no está documentada.
- Ablación de mecanismos en modelos físicos: la colección ofrece las mismas condiciones con 2, 4 y 8 capas y con la ruta de registro Fock activada o desactivada, lo que permite aislar el efecto de cada mecanismo sobre la perplejidad en código.
- Modelización de código Python para análisis de perplejidad: útil para detectar anomalías o medir la distribución de código en pipelines de investigación, con la referencia de 5,48 en el bloque 512 sobre los primeros 2M tokens de validación de CodeParrot.
- Docencia y divulgación sobre modelos energéticos: el modelo ilustra de forma concreta cómo un potencial escalar y una dinámica lagrangiana pueden sustituir a la atención en la generación de texto.
- Reproducción de experimentos pre-registrados: las notas del repositorio (Code_Depth_Runs.md) y el schedule detallado permiten reproducir el entrenamiento de 315M de tokens en una sola sesión de 10,9 horas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo | Capas | Δt | Perplejidad de validación (bloque 512) | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| GPT-2 emparejado (transformer, 8 capas, d = 384) | 8 | — | 4,96 | −17,3 % |
| L8-CODE | 8 | 1 | 5,35 | −10,7 % |
| FOCK-CODE | — | — | 5,66 | −5,6 % |
| **L4-CODE (este modelo)** | 4 | 2 | **5,48** | **−8,5 %** |
| SO-CODE (baseline) | 2 | 4 | 6,00 | — |
| FO-b-CODE (flujo de gradiente de primer orden) | 2 | — | 6,55 | +9,2 % |

El valor de 5,48 es la media de las perplejidades logarítmicas de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,37, 5,50 y 5,59); el mejor valor fue 5,37 en el paso 18.000. La comparación emparejada por paso frente a SO-CODE da diferencias medias de −0,293 (SD 0,066, −25,4 %) en los pasos 2.000–4.000, −0,098 (SD 0,007, −9,3 %) en 8.000–13.000 y −0,088 (SD 0,004, −8,4 %) en 16.000–19.000. Frente a FOCK-CODE las diferencias son −0,095, −0,025 y −0,030 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 76,6M de parámetros, en fp32 serían aproximadamente 0,3 GB de pesos y en fp16 unos 0,15 GB, más los estados de integración, cuyo coste no está documentado.
- GPU recomendadas: no disponible. El autor reporta el entrenamiento en una sola sesión de 10,9 horas a 2,04 s por paso, sin especificar la GPU utilizada.
- GPU de consumo: por tamaño de parámetros el modelo cabría en cualquier GPU de consumo moderna, pero no hay confirmación oficial ni instrucciones de despliegue.
- Opciones de despliegue: no disponible; la librería es pytorch y no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles más allá del dato de entrenamiento (2,04 s por paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| L4-CODE | 76.625.361 | no disponible | 5,48 | cc-by-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | no disponible | 6,00 | cc-by-4.0 | Hugging Face |
| L8-CODE | no disponible | no disponible | 5,35 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado | no disponible (8 capas, d = 384) | no disponible | 4,96 | no disponible | no disponible en el Hub |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para generación de código fiable; su finalidad es la ablación controlada de mecanismos.
- Idiomas: solo inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada; el entrenamiento y la evaluación usan bloques de 512 tokens.
- Rendimiento: sigue por detrás del GPT-2 emparejado (5,48 frente a 4,96), por lo que no es competitivo con transformers de tamaño similar en modelización de código.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento sobre CodeParrot clean puede heredar sesgos de ese corpus.
- Alucinación: no hay evaluación de generación ni de fidelidad; la única métrica publicada es la perplejidad.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- Verificación: los resultados del model-index están marcados como no verificados y proceden del propio autor; las predicciones pre-registradas L4b no alcanzaron significación estadística.
- Despliegue: no se documentan formatos de pesos ni herramientas de inferencia, lo que dificulta su uso fuera del código de investigación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Modelo L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante de primer orden FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de pre-registro del experimento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Depth_Runs.md
- Dataset CodeParrot clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
