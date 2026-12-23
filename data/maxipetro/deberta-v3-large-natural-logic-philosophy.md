# maxipetro/deberta-v3-large-natural-logic-philosophy

## Resumen

`maxipetro/deberta-v3-large-natural-logic-philosophy` es un cross-encoder basado en DeBERTa-v3-large (434,5 M de parámetros) afinado para clasificar la relación de lógica natural entre dos tesis filosóficas. Desarrollado por el usuario maxipetro, el modelo recibe un par de enunciados (A, B) y predice una de las siete relaciones de la lógica natural: equivalencia, inclusión directa, inclusión inversa, negación, alternancia, cobertura e independencia. La lectura de las relaciones es doxástica: A implica B si aceptar A compromete a aceptar B por significado y lógica únicamente.

El modelo parte de `maxipetro/deberta-v3-large-natural-logic`, un cross-encoder general de la misma familia, y se afina sobre el dataset `maxipetro/natural-logic-philosophy`, compuesto por tesis generadas por LLM y tesis terminológicas escritas a mano. Su relevancia radica en que demuestra que un encoder de 434 M de parámetros puede igualar o superar a LLM de frontera (GPT-6.x, Claude 5.5) en una tarea de razonamiento simbólico muy específica, con un coste de inferencia muy inferior.

La ventana de contexto efectiva es de 96 tokens por par, lo que limita su uso a enunciados cortos. Es un modelo de clasificación, no generativo: no produce texto, solo distribuciones de probabilidad sobre las siete relaciones. La licencia es MIT y los pesos están en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large con dos cabezas MLP sobre el estado `[CLS]` final (cabeza de relación y cabeza de primitivas) |
| Parámetros totales | 434.539.787 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens por par (truncado en entrenamiento e inferencia) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de `natural_logic.model.architectures.DualHead`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: el encoder DeBERTa-v3-large procesa el par (A, B) conjuntamente y sobre el estado `[CLS]` final se aplican dos cabezas MLP. La cabeza de relación predice directamente las siete relaciones de lógica natural. La cabeza de primitivas predice las cuatro primitivas (inclusión directa, inclusión inversa, exclusión y agotamiento), que se decodifican en las siete relaciones; se entrena junto a la cabeza de relación pero no se usa en la predicción final. El orden de las frases importa: por defecto el clasificador promedia ambos órdenes, p(r | A, B) y p(conversa de r | B, A), de modo que (A, B) y (B, A) reciben siempre relaciones conversas (forward y reverse se intercambian, las demás se mantienen).

El afinado parte del modelo general `maxipetro/deberta-v3-large-natural-logic` de la misma semilla y se realiza sobre las particiones de entrenamiento de `maxipetro/natural-logic-philosophy`: tesis al estilo de datos NLI generadas por gpt-6-luna y tesis cortas cuyo relación depende del significado de términos técnicos, generadas por gpt-6.1-sol. Durante el afinado se reproduce una muestra del corpus general para evitar olvido catastrófico. Se usa la misma pérdida que el modelo general, tasa de aprendizaje de 5e-6 para encoder y cabezas, y 3 épocas. El repositorio incluye tres semillas (13 en la raíz, más `seed13/`, `seed42/` y `seed7/`); el paper reporta la media sobre las tres.

## Capacidades

- Clasificación de la relación de lógica natural entre dos enunciados en una de siete clases: equivalencia (≡), forward (⊏), reverse (⊐), negación (^), alternancia (|), cobertura (‿) e independencia (#).
- Razonamiento simbólico sobre relaciones de implicación, exclusión y agotamiento entre proposiciones.
- Predicción de las cuatro primitivas de lógica natural (inclusión directa, inclusión inversa, exclusión, agotamiento) mediante la cabeza auxiliar.
- Manejo de pares en ambos órdenes con promediado de predicciones conversas.
- Clasificación por lotes vía línea de comandos (`python -m natural_logic.classify`) con ficheros JSONL.
- Afinado adicional sobre datos propios mediante `python -m natural_logic.train --arch dual-head`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador de pares.

## Casos de uso

- Análisis de argumentarios filosóficos: dado un corpus de tesis (por ejemplo, "Dios no existe" y "la mente es idéntica al cerebro"), el modelo clasifica automáticamente la relación lógica entre cada par, permitiendo construir grafos de implicación y detectar contradicciones o equivalencias en ontologías filosóficas.
- Verificación de consistencia en bases de conocimiento: al integrar tesis en una KB formal, el modelo señala pares con relación de negación (^) o alternancia (|) que no pueden ser ambos verdaderos, actuando como filtro de coherencia antes de la publicación.
- Detección de compromisos doxásticos en textos académicos: extraer tesis de artículos y clasificar qué pares mantienen relación forward o reverse, para mapear qué posiciones comprometen a qué otras por significado y lógica.
- Etiquetado asistido de datasets NLI: el modelo sirve como preanotador de pares (A, B) con una de las siete relaciones, reduciendo el coste de anotación humana en proyectos de lógica natural.
- Filtrado de datos de entrenamiento para LLM: clasificar pares de enunciados generados sintéticamente y descartar los que caen en independencia (#) cuando se busca material con relación lógica explícita.
- Evaluación comparativa de sistemas de razonamiento: usar el modelo como referencia rápida (96 tokens de contexto, 434 M de parámetros) para medir si un LLM de frontera acierta las relaciones en pares terminológicos, donde los LLM sufren más.
- Clasificación por lotes en pipelines de investigación: procesar ficheros JSONL con miles de pares mediante `python -m natural_logic.classify`, con truncado a 96 tokens y salida en JSONL con probabilidades por relación.

## Benchmarks y rendimiento

Precisión en % sobre los dos conjuntos de test verificados a mano (140 pares cada uno, unos 20 por relación), del paper. Los pares NLI provienen del split de test con áreas de filosofía no vistas en entrenamiento; las tesis terminológicas fueron escritas a mano.

| Modelo | Tesis NLI | Tesis terminológicas |
|---|---|---|
| Modelo general | 88,1 ± 1,1 | 33,8 ± 2,9 |
| Este modelo (finetune filosofía) | 96,7 ± 0,8 | 90,2 ± 0,8 |
| gpt-6-luna | 91,4 | 87,9 |
| gpt-6.1-terra | 85,7 | 92,1 |
| gpt-6.1-sol | 94,3 | 96,4 |
| gpt-6.2-sol | 92,9 | 95,7 |
| gpt-6.2-astra | 97,1 | 100,0 |
| Claude Haiku 5.5 | 97,1 | 85,7 |
| Claude Sonnet 5.5 | 84,3 | 68,6 |
| Claude Opus 5.5 | 99,3 | 97,9 |

Sobre los conjuntos de test generales, el afinado se mantiene cerca del modelo general:

| Modelo | MNLI-mm | ANLI | WANLI | LingNLI | FraCaS (1 premisa) | FraCaS (todas) | SICK-7 | MED | SICCK |
|---|---|---|---|---|---|---|---|---|---|
| Modelo general (media ± sd, 3 semillas) | 86,8 ± 0,1 | 65,1 ± 0,2 | 75,6 ± 0,1 | 81,8 ± 0,3 | 78,0 ± 1,1 | 74,9 ± 0,6 | 86,2 ± 0,3 | 75,8 ± 1,9 | 69,6 ± 0,5 |
| Este modelo | 85,2 ± 0,1 | 63,8 ± 0,4 | 74,8 ± 0,2 | 80,1 ± 0,2 | 77,0 ± 0,0 | 76,4 ± 0,9 | 86,6 ± 0,3 | 74,9 ± 1,0 | 70,1 ± 1,0 |
| cross-encoder/nli-deberta-v3-large | 90,4 | 42,8 | 65,5 | 84,6 | 67,2 | 62,9 | 49,5 | 47,4 | 54,5 |

El resto de filas de la tabla de comparación (MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-lin...) aparece truncado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 1,7 GB de pesos (434,5 M × 4 bytes) más memoria de activaciones; el repositorio ocupa 5,2 GB por incluir las tres semillas.
- VRAM estimada en fp16/bf16: unos 0,9 GB de pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para fp16; cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM en fp16 (o 4 GB en fp32).
- Opciones de despliegue: el modelo se carga con el código del paper (`pip install git+https://github.com/maxipetro/natural-logic-cross-encoders`), no con `transformers` solo, porque tiene sus propias cabezas. El repositorio no documenta exportación a ONNX, GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tesis NLI | Tesis terminológicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| maxipetro/deberta-v3-large-natural-logic-philosophy | 434,5 M | 96 tokens | 96,7 ± 0,8 | 90,2 ± 0,8 | MIT | Hugging Face |
| maxipetro/deberta-v3-large-natural-logic (general) | 434,5 M (misma base) | 96 tokens | 88,1 ± 1,1 | 33,8 ± 2,9 | no disponible | Hugging Face |
| cross-encoder/nli-deberta-v3-large | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | 99,3 | 97,9 | propietaria | API |
| gpt-6.2-astra | no disponible | no disponible | 97,1 | 100,0 | propietaria | API |

Frente a los LLM de frontera, el modelo de 434 M de parámetros queda por debajo en tesis NLI (96,7 frente a 99,3 de Claude Opus 5.5) y en tesis terminológicas (90,2 frente a 97,9), pero supera a Claude Haiku 5.5 en terminológicas (90,2 frente a 85,7) y a Claude Sonnet 5.5 en ambas (84,3 y 68,6). Frente al modelo general del que parte, la mejora en tesis terminológicas es de 56,4 puntos (33,8 a 90,2).

## Limitaciones y advertencias

- Sesgo de convenciones: los pares NLI del test fueron generados por gpt-6-luna, el mismo LLM que generó los pares de entrenamiento, por lo que el modelo aprendió sus convenciones; la model card señala que las tesis terminológicas son el test más estricto.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero el modelo puede asignar relaciones con alta confianza a pares ambiguos o fuera de dominio.
- Limitación de contexto: los pares se truncan a 96 tokens; enunciados más largos pierden información y la clasificación puede degradarse.
- Limitación de idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Dependencia de código externo: no se carga con `transformers` solo; requiere el paquete `natural-logic-cross-encoders` del repositorio de GitHub, lo que añade una dependencia de mantenimiento.
- Orden de las frases: la predicción depende del orden (A, B); el promediado de ambos órdenes es el modo por defecto, pero `both_orders=False` o `--one-order` usan solo (A, B) y pueden dar resultados distintos.
- Repositorio de 5,2 GB: incluye tres semillas (`seed13/`, `seed42/`, `seed7/`), lo que multiplica el espacio en disco frente a un único checkpoint.
- Datos de benchmarks generales parciales: la tabla de comparación con `MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-lin...` aparece truncada en la model card, por lo que no se puede completar la comparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic-philosophy
- Modelo base general: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic
- Dataset de filosofía: https://huggingface.co/datasets/maxipetro/natural-logic-philosophy
- Dataset general: https://huggingface.co/datasets/maxipetro/natural-logic-corpus
- Paper: https://arxiv.org/abs/2612.30435
- Código: https://github.com/maxipetro/natural-logic-cross-encoders
