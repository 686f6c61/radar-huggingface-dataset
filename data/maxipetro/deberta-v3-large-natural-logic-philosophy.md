# maxipetro/deberta-v3-large-natural-logic-philosophy

## Resumen

`maxipetro/deberta-v3-large-natural-logic-philosophy` es un cross-encoder basado en DeBERTa-v3-large (434,5 millones de parámetros) afinado para clasificar la relación de lógica natural entre dos tesis filosóficas. Desarrollado por el usuario maxipetro en el marco del artículo *Cross Encoders for Natural Logic: Data and Models*, el modelo asigna a un par de enunciados una de las siete relaciones de la lógica natural: equivalencia, inclusión directa, inclusión inversa, negación, alternancia, cobertura e independencia.

El problema que resuelve es específico: determinar si aceptar una tesis filosófica compromete a aceptar otra por significado y lógica únicamente (lectura doxástica), algo que los modelos de inferencia de lenguaje natural (NLI) estándar de tres clases no capturan. La aportación relevante es que un encoder de 434 millones de parámetros supera en este dominio a modelos propietarios de gran tamaño como Claude Opus 5.5 o GPT-6.2-astra en el conjunto de tesis terminológicas (90,2 % frente a 97,9 % y 100,0 %, respectivamente, aunque con menor varianza y a una fracción del coste).

El modelo se distribuye en formato safetensors con licencia MIT y requiere el código del autor (`natural_logic`) para cargar las dos cabezas de clasificación, ya que no es compatible con `transformers` de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (encoder transformer) con dos cabezas MLP sobre el estado `[CLS]` final: cabeza de relación (7 clases) y cabeza de primitivas (4 primitivas de lógica natural) |
| Parametros totales | 434.539.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens por par (truncado en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `tokenizer.json` y `tokenizer_config.json` |
| Pipeline | `text-classification` |
| Librería | PyTorch |
| Tamaño del repositorio | 5,2 GB |
| Modelo base | `maxipetro/deberta-v3-large-natural-logic` |
| Semillas incluidas | 13 (raíz), 42 y 7 (subcarpetas `seed13/`, `seed42/`, `seed7/`) |

## Arquitectura y entrenamiento

El modelo parte de `maxipetro/deberta-v3-large-natural-logic`, un cross-encoder de lógica natural entrenado sobre el corpus general, y se afina sobre las particiones de entrenamiento de `maxipetro/natural-logic-philosophy`. La arquitectura concreta es `natural_logic.model.architectures.DualHead`: el encoder DeBERTa-v3-large produce el estado `[CLS]` final, sobre el que se aplican dos cabezas MLP. La cabeza de relación predice directamente las siete relaciones de lógica natural; la cabeza de primitivas predice las cuatro primitivas (inclusión directa, inclusión inversa, exclusión y agotamiento), que se decodifican a las siete relaciones. La cabeza de primitivas se entrena junto a la de relación pero no se usa en la predicción final.

Los datos de afinado provienen de dos fuentes: tesis al estilo de datos NLI generadas por un LLM (`gpt-6-luna`) y tesis cortas cuyo relación depende del significado de términos técnicos, generadas por `gpt-6.1-sol`. Durante el afinado se reproduce una muestra del corpus general para evitar olvido catastrófico. La función de pérdida es la misma que la del modelo general, con tasa de aprendizaje de 5e-6 para encoder y cabezas, durante 3 épocas. Cada semilla parte del modelo general de la misma semilla. La inferencia promedia por defecto ambos órdenes del par, `p(r | A, B)` y `p(conversa de r | B, A)`, de modo que el resultado es simétrico respecto al orden de los enunciados.

## Capacidades

- Clasificación de pares de enunciados en las siete relaciones de lógica natural: equivalencia (≡), inclusión directa (⊏), inclusión inversa (⊐), negación (^), alternancia (|), cobertura (‿) e independencia (#).
- Predicción de las cuatro primitivas subyacentes (inclusión directa, inclusión inversa, exclusión, agotamiento) mediante la cabeza auxiliar.
- Inferencia simétrica respecto al orden del par cuando se activa el promedio de ambos órdenes (comportamiento por defecto).
- Clasificación por lotes desde Python (`natural_logic.classify.Classifier`) y desde línea de comandos (`python -m natural_logic.classify`).
- Afinado adicional sobre datos propios con el script `natural_logic.train` (filas `a`, `b`, `relation`, opcionalmente `relation_set`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, visión ni capacidades de agente: es un clasificador puro de pares.

## Casos de uso

- Clasificación de relaciones entre tesis filosóficas: dado un par de posiciones (por ejemplo, "Dios no existe" y "la mente es idéntica al cerebro"), el modelo devuelve la relación de lógica natural y las probabilidades por clase. Es el caso para el que se entrenó y donde rinde mejor (90,2 % en tesis terminológicas).
- Construcción de bases de conocimiento filosóficas: extraer automáticamente relaciones de inclusión, exclusión o independencia entre proposiciones de un corpus para poblar un grafo de dependencias lógicas.
- Detección de contradicciones y redundancias en documentación técnica o normativa: la clasificación en negación, alternancia o inclusión directa permite señalar pares de afirmaciones incompatibles o implicadas.
- Filtrado y curación de datasets de NLI: usar el modelo como anotador para revisar pares generados sintéticamente y detectar etiquetas incoherentes antes de entrenar otros modelos.
- Evaluación de consistencia de argumentarios: comprobar si un conjunto de tesis defendidas por un autor mantiene relaciones de coherencia (por ejemplo, ausencia de pares en negación o alternancia no declarados).
- Investigación en lógica natural computacional: reproducir los experimentos del artículo, comparar semillas (13, 42, 7) y analizar la calibración de las probabilidades por relación.
- Clasificación de pares en dominios cercanos con reentrenamiento: el script de entrenamiento permite afinar el modelo sobre pares propios con el mismo esquema de siete relaciones, partiendo de este checkpoint.

## Benchmarks y rendimiento

Resultados de precisión (%) en los dos conjuntos de test revisados manualmente de 140 pares cada uno (unos 20 por relación), según el artículo:

| Modelo | Tesis estilo NLI | Tesis terminológicas |
|---|---|---|
| Modelo general (sin afinado filosófico) | 88,1 ± 1,1 | 33,8 ± 2,9 |
| Este modelo (afinado en filosofía) | 96,7 ± 0,8 | 90,2 ± 0,8 |
| gpt-6-luna | 91,4 | 87,9 |
| gpt-6.1-terra | 85,7 | 92,1 |
| gpt-6.1-sol | 94,3 | 96,4 |
| gpt-6.2-sol | 92,9 | 95,7 |
| gpt-6.2-astra | 97,1 | 100,0 |
| Claude Haiku 5.5 | 97,1 | 85,7 |
| Claude Sonnet 5.5 | 84,3 | 68,6 |
| Claude Opus 5.5 | 99,3 | 97,9 |

Rendimiento en conjuntos de test generales (comparado con el modelo general y dos cross-encoders NLI de referencia):

| Modelo | MNLI-mm | ANLI | WANLI | LingNLI | FraCaS (1 premisa) | FraCaS (todas) | SICK-7 | MED | SICCK |
|---|---|---|---|---|---|---|---|---|---|
| Modelo general (media ± sd, 3 semillas) | 86,8 ± 0,1 | 65,1 ± 0,2 | 75,6 ± 0,1 | 81,8 ± 0,3 | 78,0 ± 1,1 | 74,9 ± 0,6 | 86,2 ± 0,3 | 75,8 ± 1,9 | 69,6 ± 0,5 |
| Este modelo | 85,2 ± 0,1 | 63,8 ± 0,4 | 74,8 ± 0,2 | 80,1 ± 0,2 | 77,0 ± 0,0 | 76,4 ± 0,9 | 86,6 ± 0,3 | 74,9 ± 1,0 | 70,1 ± 1,0 |
| cross-encoder/nli-deberta-v3-large | 90,4 | 42,8 | 65,5 | 84,6 | 67,2 | 62,9 | 49,5 | 47,4 | 54,5 |
| MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli | 90,7 | 67,9 | 77,0 | 88,1 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB solo para los pesos (434,5 M de parámetros), más el overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB con lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB de pesos, más overhead; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; para lotes grandes o entrenamiento, A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16.
- Opciones de despliegue: no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo requiere el código `natural_logic` para cargar las dos cabezas. El despliegue previsto es mediante la librería del autor (`pip install git+https://github.com/maxipetro/natural-logic-cross-encoders`) en Python o desde línea de comandos.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al truncar los pares a 96 tokens y ser un encoder de 434 M de parámetros, la inferencia por par es del orden de milisegundos en GPU consumer, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`deberta-v3-large-natural-logic-philosophy`) | 434,5 M | 96 tokens por par | 7 relaciones de lógica natural, dominio filosófico | MIT | Hugging Face, código del autor |
| `maxipetro/deberta-v3-large-natural-logic` (modelo general) | 434,5 M | 96 tokens por par | 7 relaciones de lógica natural, dominio general | MIT | Hugging Face |
| `cross-encoder/nli-deberta-v3-large` | ~435 M | 512 tokens (estándar DeBERTa-v3) | NLI de 3 clases (entailment, neutral, contradiction) | MIT | Hugging Face |
| `MoritzLaurer/DeBERTa-v3-large-mnli-fever-anli-ling-wanli` | ~435 M | 512 tokens (estándar DeBERTa-v3) | NLI de 3 clases | MIT | Hugging Face |
| Claude Opus 5.5 (referencia propietaria) | no disponible | no disponible | Clasificación de relaciones vía prompt | propietaria | API |

La diferencia clave frente a los cross-encoders NLI de referencia es el esquema de salida: siete relaciones de lógica natural con lectura doxástica frente a tres clases de NLI. En los conjuntos generales, este modelo queda por debajo de los cross-encoders NLI en MNLI-mm y LingNLI, pero supera ampliamente a `cross-encoder/nli-deberta-v3-large` en ANLI, WANLI, SICK-7, MED y SICCK.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento en otros idiomas.
- La ventana de contexto está limitada a 96 tokens por par, truncando enunciados más largos.
- El conjunto de test estilo NLI fue generado por el mismo LLM (`gpt-6-luna`) que los pares de entrenamiento, por lo que el modelo pudo aprender sus convenciones; el propio autor señala las tesis terminológicas como el test más estricto.
- El modelo requiere el código del autor para cargar las cabezas; no funciona con `transformers` de forma aislada, lo que complica su integración en pipelines estándar.
- La lectura de las relaciones es doxástica (aceptar una tesis compromete a aceptar la otra por significado y lógica), lo que puede diferir de intuiciones de otros dominios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en pares ambiguos o fuera del dominio filosófico entrenado.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los conjuntos del artículo.
- Licencia MIT: permite uso comercial sin restricciones, pero el código asociado debe verificarse por separado.
- El repositorio ocupa 5,2 GB porque incluye las tres semillas; para producción conviene descargar solo la semilla deseada.
- No se publican medidas de latencia ni throughput, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic-philosophy
- Modelo base general: https://huggingface.co/maxipetro/deberta-v3-large-natural-logic
- Código: https://github.com/maxipetro/natural-logic-cross-encoders
- Dataset de filosofía: https://huggingface.co/datasets/maxipetro/natural-logic-philosophy
- Dataset del corpus general: https://huggingface.co/datasets/maxipetro/natural-logic-corpus
