# marcelo-earth/marcello-style-classifier

## Resumen

MarceLLo Style Classifier es un clasificador de texto desarrollado por marcelo-earth que puntúa en una escala de 0 a 1 cuánto se parece un texto al estilo de escritura personal de Marcelo Arias (1 = suena a Marcelo, 0 = suena genérico). Funciona en español e inglés y se construyó como modelo de recompensa para MarceLLo, un proyecto de investigación que intenta enseñar a un modelo de lenguaje un estilo de escritura personal mediante aprendizaje por refuerzo (GRPO).

El modelo parte de `microsoft/deberta-v3-small` con el backbone completamente congelado y una cabeza lineal entrenada sobre 292 textos del autor y 328 textos de otros autores. Es un artefacto de investigación: el propio autor indica que no supera la puerta de calidad del proyecto y no se ha publicado ningún modelo de lenguaje entrenado con este clasificador.

Su relevancia es limitada y experimental: sirve como ejemplo de diseño de modelos de recompensa de estilo, pero no es apto para producción ni para tomar decisiones sobre personas. El repositorio ocupa 0,3 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-small con backbone congelado, mean pooling, estandarización por dimensión y cabeza lineal |
| Parametros totales | No disponibles (base DeBERTa-v3-small, aproximadamente 44 M según el modelo base; el dato exacto no se indica) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado; textos más largos se recortan) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (checkpoint con cabeza de clasificación personalizada; no carga con `pipeline()` ni `AutoModelForSequenceClassification`) |

## Arquitectura y entrenamiento

El modelo utiliza `microsoft/deberta-v3-small` como backbone, completamente congelado. Sobre las representaciones aplica mean pooling, normalización por dimensión y una cabeza lineal entrenada; solo esa cabeza se actualiza. El contexto se limita a 512 tokens y los textos se puntúan como párrafos completos (los textos del autor tienen una mediana de unos 50 tokens), por lo que las puntuaciones de frases sueltas son menos fiables.

El corpus de entrenamiento incluye 292 textos del autor (poemas y entradas de blog, públicos en el repositorio) y 328 de otros autores (generaciones y reescrituras de modelos pequeños, verso español, Wikipedia, prosa de blog y textos en alemán, italiano, francés y portugués). Los textos en español e inglés se equilibraron por longitud, idioma y forma en verso para que el clasificador no pudiera acertar contando palabras o detectando saltos de línea. Los hiperparámetros fueron aprendizaje 1e-3, batch size 16, 20 épocas y weight decay 0,01. No se documenta uso de RLHF, DPO ni técnicas como decodificación especulativa. El uso de `pipeline()` requiere instalar el proyecto (`pip install git+https://github.com/marcelo-earth/marcello`) y emplear la clase `StyleClassifier`.

## Capacidades

- Clasificación de estilo de autoría de texto: devuelve una puntuación continua entre 0 y 1 por texto.
- Soporte bilingüe español e inglés.
- Funciona mejor con párrafos completos que con frases aisladas.
- Diseñado para entrenamiento por refuerzo con GRPO como modelo de recompensa experimental.
- Trazado de origen: el backbone congelado y la cabeza lineal limitan el coste de entrenamiento.
- No incluye generación de texto, tool calling, razonamiento interactivo, visión ni audio.

## Casos de uso

- Experimentación con modelos de recompensa de estilo: usar la puntuación como señal en un bucle de RL como el del proyecto MarceLLo para investigar cómo se transmite un estilo personal a un LM.
- Aprendizaje y formación en PLN: analizar un caso real de clasificador binario de estilo con backbone congelado, incluyendo el problema de sesgo por forma (verso rimado frente a prosa).
- Recopilación de dataset y estilometría: comparar textos del autor con textos de otros y revisar manualmente los falsos positivos del modelo.
- Evaluación de detección de estilo en español e inglés: probar el clasificador sobre textos generados por modelos pequeños para estudiar el solapamiento entre plantillas generativas y prosa personal.
- Investigación sobre calibración y validación: el modelo documenta validación con 6 particiones (0,805 ± 0,038 de accuracy), útil como estudio de caso de métricas y puertas de calidad.
- Educación sobre limitaciones de clasificadores pequeños: usar el fallo del poema de Rubén Darío (puntuación 0,79) como ejemplo de colapso de estilo en verso.

## Benchmarks y rendimiento

Resultados en el split de validación de 93 textos retenidos:

| Métrica | Valor |
|---|---|
| Accuracy | 0,774 |
| AUC-ROC | 0,920 |
| F1 | 0,759 |

El mismo split se usó para elegir la mejor época. Al reentrenar la misma configuración en 6 particiones distintas: accuracy 0,805 ± 0,038 y AUC 0,891 ± 0,035.

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u similares) porque no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: muy baja, por debajo de 1 GB en fp32 para un backbone DeBERTa-v3-small de ~44 M de parámetros (estimación orientativa).
- GPU recomendadas: no requiere GPU; funciona en CPU con latencia aceptable.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso integradas) y en CPU.
- Despliegue: no es compatible con `pipeline()` ni con `AutoModelForSequenceClassification`; requiere instalar el proyecto MarceLLo. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Metrica destacada | Licencia |
|---|---|---|---|---|---|
| marcelo-earth/marcello-style-classifier | Base DeBERTa-v3-small (~44 M) | 512 tokens | Clasificación de estilo (binaria) | Accuracy 0,805 ± 0,038 en 6 particiones | MIT |
| microsoft/deberta-v3-small (modelo base) | ~44 M | 512 tokens | Representaciones generales | Benchmark NLU general (no comparable directamente) | MIT |
| Clasificadores de autoría tipo forense | No disponible | No disponible | Autoría forense (multi-autor) | No disponible | No disponible |

No hay comparativas publicadas frente a clasificadores de autoría ni de estilo equivalentes; los datos de esta categoría son escasos en la información disponible.

## Limitaciones y advertencias

- **Fallan la sonda de cordura:** el poema de Rubén Darío puntúa 0,79 cuando el umbral exigido es ≤ 0,4; las 6 versiones reentrenadas fallan también. Confunde verso rimado existencial en español con el estilo del autor.
- **Falsos positivos en inglés en primera persona:** un texto generado por un LM base puntuó 0,98; es un caso difícil conocido y no se cuenta en la puerta de calidad.
- **Se pierden textos reales del autor:** de 6 textos retenidos como controles, 2 puntúan por debajo de 0,5.
- **Corpus muy pequeño:** 292 textos del autor y 328 de otros; el modelo abarca la idiosincrasia de una sola persona.
- **No usar para decidir autoría, detectar texto generado por IA ni tomar decisiones sobre personas.**
- **Dependencia de código externo:** el checkpoint no carga con APIs estándar de Transformers; hay que instalar el proyecto MarceLLo y usar `StyleClassifier`.
- **Contexto limitado a 512 tokens y fiabilidad reducida con frases sueltas.**
- Licencia MIT permite uso comercial conforme a la licencia, pero el propio autor advierte que el artefacto no cumple su puerta de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/marcelo-earth/marcello-style-classifier
- Proyecto MarceLLo: https://github.com/marcelo-earth/marcello
- Autor: https://github.com/marcelo-earth
- Datos raw: https://github.com/marcelo-earth/marcello/tree/main/data/raw
- Historico de experimentos: https://github.com/marcelo-earth/marcello/blob/main/PLAN.md
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
