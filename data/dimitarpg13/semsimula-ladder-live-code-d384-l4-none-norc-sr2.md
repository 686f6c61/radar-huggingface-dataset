# dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2

## Resumen

semsimula-ladder-live-code-d384-l4-none-norc-sr2 (L4-CODE) es un modelo de lenguaje de investigación de 76,6 millones de parámetros publicado por el usuario dimitarpg13 dentro de la familia SemSimula. No es un transformer: es un modelo de lenguaje conservativo basado en un potencial escalar aprendido, cuyos estados de token avanzan mediante una integración numérica de segundo orden (BAOAB) de un flujo amortiguado con mecánica lagrangiana y geometría riemanniana (métrica de Jacobi). Está entrenado específicamente sobre código Python del corpus CodeParrot.

Su relevancia es experimental, no de producto. Este checkpoint forma parte de un estudio pre-registrado en escalera («ladder study») que mantiene fijo el tiempo total de integración T = L · Δt = 8 y reparte ese tiempo en más pasos, más cortos, de modo que la única variable que cambia entre modelos es la profundidad. Con 4 capas y Δt = 2, L4-CODE obtiene una perplejidad de validación asentada de 5,4847, un 8,5 % mejor que el modelo base SO-CODE de 2 capas, y cierra aproximadamente el 47 % de la brecha frente a un GPT-2 emparejado por presupuesto de tokens (4,96 de perplejidad).

El modelo se creó el 1 de noviembre de 2026, ocupa 0,3 GB en el repositorio, acumula 677 descargas y se distribuye bajo licencia CC-BY-4.0. Su interés yace en la ablación de mecanismos y en la hipótesis de si la profundidad ayuda a arquitecturas no transformer en la misma medida que en los transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo con potencial escalar aprendido, flujo amortiguado de segundo orden e integrador BAOAB, geometría riemanniana (geodésicas, métrica de Jacobi), espacio de Fock (parflm) |
| Parametros totales | 76.625.361 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Bloque de 512 tokens en entrenamiento y evaluación; ventana máxima soportada no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

Cada capa del modelo avanza los estados de token un paso Δt de un flujo de segundo orden amortiguado dentro de un potencial aprendido. L4-CODE usa 4 capas con Δt = 2, mientras que el modelo de referencia SO-CODE usa 2 capas con Δt = 4; el tiempo total de integración T = L · Δt = 8 se mantiene constante, de forma que la profundidad añade pasos de integración, no capacidad. Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto. Los 53.252 parámetros adicionales respecto a SO-CODE corresponden al código de profundidad de las dos capas nuevas para el banco (3.840), a sus escalas V_φ (2) y a sus compuertas de destrucción de registro (49.410), que no tienen camino hacia los tokens en esta variante estrictamente conservativa. El modelo emplea un potencial gaussiano anisotrópico y elimina por completo el bloque de atención.

El entrenamiento consumió exactamente 315.392.000 tokens de CodeParrot clean en Python (19.250 pasos × 32 × 512), con un esquema de aprendizaje WSD durante 16.250 pasos seguido de 3.000 pasos al aprendizaje mínimo. SO-CODE y L4-CODE parten del paso 0 con semilla 0 y los mismos lotes, por lo que las evaluaciones están emparejadas paso a paso. La evaluación se realizó sobre los primeros 2 millones de tokens del split de validación de CodeParrot clean, con partición a nivel de fichero. El entrenamiento completo corrió en una sesión de 10,9 horas (2,04 s por paso), sin puntos de control por capas durante el entrenamiento y con 0 activaciones del watchdog; el monitor de fuga SCAF quedó limpio en las 4 auditorías. La hipótesis de que la profundidad mejoraría la perplejidad más de un 5 % (por debajo de 5,70) estaba pre-registrada el 27 de octubre de 2026 y se cumplió con un 5,48. No se indica uso de RLHF ni de DPO.

## Capacidades

- Generación de texto autoregresiva en inglés sobre código Python y, presumiblemente, texto general en inglés.
- Modelado del lenguaje y cálculo de perplejidad sobre tokens de código.
- Ventana de contexto de 512 tokens en las condiciones evaluadas.
- Capacidad de copia de nombre y tokens a larga distancia (hasta 512 tokens atrás) explícitamente evaluada en el estudio de ablación.
- No dispone de tool calling, function calling ni soporte de agentes.
- Sin modo de razonamiento (thinking), visión, audio ni capacidades multimodales.
- No hay soporte multilingüe declarado más allá del inglés.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación reproducible para medir si la profundidad compra rendimiento en flujos conservativos con el tiempo de integración fijado.
- Ablación de mecanismos con controles pre-registrados: su entrenamiento paso a paso con semilla y lotes compartidos con SO-CODE permite comparaciones de perplejidad apareadas con desviación estándar conocida.
- Estudio de modelos del lenguaje basados en energía: permite analizar cómo se comporta un modelo estrictamente conservativo frente a variantes con registro de Fock o con flujos de primer orden (FO-b-CODE, con 6,55 de perplejidad).
- Evaluación del efecto de la longitud de paso Δt: comparando L4-CODE (Δt = 2) con L8-CODE (Δt = 1, perplejidad 5,35) se puede estudiar el compromiso entre número de capas y precisión de integración.
- Prototipado de autocompletado de Python a nivel de laboratorio: con 76,6 millones de parámetros y 0,3 GB en disco, puede ejecutarse en hardware modesto para estudiar el comportamiento del modelo sobre código real.
- Reproducción de experimentos científicos: los detalles de ejecución (2,04 s por paso, 10,9 h en una sesión) y la escritura del protocolo en `Code_Depth_Runs.md` facilitan replicar el experimento en el mismo entorno.
- Análisis de copia a larga distancia: el estudio desglosa el impacto por distancia de token, lo que permite investigar cómo la profundidad afecta a la copia en distintos rangos de distancia (1–16 tokens frente a 65–512 tokens).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Métrica | Valor |
|---|---|
| Perplejidad de validación (CodeParrot clean, bloque 512, asentada: media de las tres evaluaciones de 500 pasos en el bloque 512) | 5,4847 |

Comparación con modelos del mismo estudio (perplejidad asentada en CodeParrot clean, bloque 512):

| Modelo | Capas | Δt | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (base) | 2 | 4 | 6,00 | — |
| **L4-CODE (este modelo)** | 4 | 2 | **5,48** | **−8,5 %** |
| L8-CODE | 8 | 1 | 5,35 | −10,7 % |
| GPT-2 emparejado (no en el Hub) | 8 | — | 4,96 | −17,3 % |
| FOCK-CODE (no en el Hub) | — | — | 5,66 | −5,6 % |
| FO-b-CODE | 2 | — | 6,55 | +9,2 % |

Diferencias emparejadas paso a paso (diferencia media de log perplejidad en nats):

| Pasos | L4-CODE − SO-CODE | L4-CODE − FOCK-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | −0,293 (DE 0,066), −25,4 % | −0,095 (DE 0,040), −9,1 % |
| 8.000–13.000 (11 evals) | −0,098 (DE 0,007), −9,3 % | −0,025 (DE 0,003), −2,5 % |
| 16.000–19.000 (7 evals) | −0,088 (DE 0,004), −8,4 % | −0,030 (DE 0,003), −3,0 % |

No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 76,6 millones de parámetros en FP32 se requiere aproximadamente 0,31 GB solo para pesos; en FP16 o BF16, aproximadamente 0,15 GB, más el estado de los lotes y las operaciones del integrador.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3090, RTX 4090) o incluso una GPU de gama media con 4–8 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU consumer: sí, por el tamaño del modelo; no se declara una GPU concreta en la documentación.
- Opciones de despliegue: el modelo usa la librería PyTorch y no es un transformer estándar, por lo que el soporte en vLLM, TGI, llama.cpp u Ollama no está confirmado ni disponible en la información proporcionada.
- Latencia y throughput: no disponibles como datos de inferencia. El entrenamiento se documenta a 2,04 s por paso con lote de 32 y bloque de 512 (16.384 tokens por paso), con 19.250 pasos en 10,9 horas en una sesión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| L4-CODE (este modelo) | 76.625.361 | 512 (evaluado) | 5,48 | CC-BY-4.0 | Hub de Hugging Face |
| SO-CODE (dimitarpg13) | 76.572.109 | 512 (evaluado) | 6,00 | CC-BY-4.0 (según el mismo autor; no verificado aquí) | Hub de Hugging Face |
| L8-CODE (dimitarpg13) | 76,6 M (no detallado) | 512 (evaluado) | 5,35 | CC-BY-4.0 (según el mismo autor; no verificado aquí) | Hub de Hugging Face |
| GPT-2 emparejado (8 capas, d = 384) | no disponible | no disponible | 4,96 | no disponible | No está en el Hub |
| FOCK-CODE | no disponible | no disponible | 5,66 | no disponible | No está en el Hub |
| FO-b-CODE | no disponible | no disponible | 6,55 | no disponible | Hub de Hugging Face |

## Limitaciones y advertencias

- Es un modelo de investigación en fase temprana, no un modelo de producción; su perplejidad sigue por detrás de un GPT-2 emparejado (5,48 frente a 4,96).
- No existe soporte declarado de tool calling, agentes, razonamiento estructurado ni capacidades multimodales.
- El contexto evaluado es de 512 tokens; no hay datos de longitud máxima de contexto ni de comportamiento más allá de esa ventana.
- El modelo solo declara inglés como idioma soportado; el rendimiento en otros idiomas es desconocido.
- Ausencia de bloques de atención (restricción de diseño) implica limitaciones estructurales para modelar dependencias arbitrarias a largo plazo; el autor reconoce una brecha frente a transformers.
- Riesgo de alucinación no medido en la información disponible; al ser un modelo de modelado del lenguaje, puede generar código sintácticamente plausible pero incorrecto.
- Sesgos no analizados; el entrenamiento se ha hecho exclusivamente con código Python de CodeParrot clean, lo que sesga su distribución hacia ese lenguaje y ese corpus.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo se publica para investigación y no se declara revisión de seguridad ni red-teaming.
- La evaluación de copia a larga distancia no fue estadísticamente distinguible de la ausencia de diferencia (intervalo del 95 % de −1,8 a +7,9 puntos), aunque la hipótesis se marcará como «HIT» por la letra del criterio; el autor lo señala explícitamente.
- No se han publicado datos sobre cuantización, aunque todas las métricas de entrenamiento y evaluación se obtuvieron en precisión original.
- La búsqueda web no devolvió enlaces relevantes (solo resultados de un servicio de streaming no relacionados), por lo que los enlaces disponibles se limitan a los presentes en el repositorio y la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Modelo de 8 capas L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección «depth on code»: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Nota de protocolo pre-registrado (repo GTIHub del autor): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Depth_Runs.md
- Dataset de entrenamiento CodeParrot clean train: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación CodeParrot clean valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
