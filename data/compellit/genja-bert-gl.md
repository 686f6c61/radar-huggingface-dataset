# compellit/genja-bert-gl

## Resumen

Genja (Galician Enjambment Analyzer) es un modelo BERT especializado en el análisis del encabalgamiento en verso gallego. Lo desarrolla el equipo de compellit y se construye a partir de `marcosgg/bert-base-gl-cased`, un BERT base en gallego con cased activado, afinado como clasificador de pares de secuencias. El modelo recibe dos versos consecutivos y devuelve una etiqueta de la jerarquía de fronteras gramaticales de Wesling, siguiendo la formulación de Haider et al. (2026).

El problema que resuelve es concreto y poco cubierto: determinar si el salto de línea entre dos versos interrumpe una frase, coincide con una frontera de sintagma, de oración o de cláusula. Es una tarea central en el análisis computacional de poesía, donde el encabalgamiento condiciona la métrica, la sintaxis y la interpretación del texto. El modelo se entrena en dos etapas, primero sobre versos en español y después sobre versos adyacentes en gallego.

Con 177,8 millones de parámetros, arquitectura BERT base y un repositorio de 0,7 GB, es un modelo ligero pensado para integrarse en pipelines de humanidades digitales. Su relevancia actual radica en que forma parte del sistema O GalAPAgoS (Galician Automatic Poetry Analysis System) y en que publica resultados reproducibles sobre 25 ejecuciones, con un macro-F1 medio de 0,796 en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional), clasificador de pares de secuencias |
| Parametros totales | 177.856.516 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | gallego (gl) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base cased adaptado al gallego (`marcosgg/bert-base-gl-cased`) y reutilizado como clasificador de pares de secuencias. La entrada son dos versos consecutivos; para el último verso de un poema se emplea la etiqueta `EOT` como segunda línea. La salida es una etiqueta discreta de la jerarquía de Wesling según Haider et al. (2026): `2` cuando el salto de línea interrumpe un sintagma, `3` cuando coincide con una frontera de sintagma, `4` cuando coincide con una frontera de cláusula y `5` cuando coincide con una frontera de oración (sin encabalgamiento).

El entrenamiento es en dos fases: primero se afina sobre versos en español y después sobre versos adyacentes en gallego. La configuración que inicializa BERT-GL desde un modelo entrenado en español es la mejor en promedio en los experimentos de Genja, con un macro-F1 medio en test de 0,796 ± 0,018 sobre 25 ejecuciones (cinco particiones de origen en español por cinco particiones en gallego, rango 0,762-0,833). El checkpoint publicado corresponde a la mejor ejecución de esa configuración (partición española 2, después partición gallega 4), con macro-F1 de 0,833 y accuracy de 0,830 en el conjunto de test de la partición gallega 4. No se documentan en la model card detalles sobre volumen de tokens, composición exacta del corpus ni uso de RLHF o DPO.

## Capacidades

- Clasificación de encabalgamiento en verso gallego: asigna una de cuatro etiquetas (2, 3, 4, 5) a cada par de versos consecutivos.
- Procesamiento de pares de secuencias: maneja dos líneas de texto como entrada conjunta.
- Manejo del final de poema mediante la etiqueta especial `EOT` como segunda línea.
- Análisis sintáctico a nivel de frontera: distingue interrupción de sintagma, frontera de sintagma, frontera de cláusula y frontera de oración.
- Especialización monolingüe en gallego, con transferencia desde un afinado previo en español.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.

## Casos de uso

- Análisis métrico y estilístico de corpus poéticos gallegos: el modelo etiqueta cada par de versos de un poema y permite calcular la distribución de tipos de encabalgamiento por autor, época o forma métrica.
- Edición digital anotada: integrado en pipelines de humanidades digitales, genera anotaciones sintácticas automáticas sobre ediciones críticas de poesía gallega, reduciendo el trabajo manual de anotadores.
- Estudios comparados gallego-español: al haberse entrenado primero en español y después en gallego, sirve como base para experimentos de transferencia entre ambas tradiciones poéticas.
- Filtrado y curación de corpus: en la construcción de corpus poéticos, el modelo ayuda a detectar y clasificar saltos de línea relevantes sintácticamente, útil para tareas posteriores de segmentación o alineación.
- Docencia e investigación en lingüística computacional: permite ilustrar de forma automatizada fenómenos de sintaxis y verso en asignaturas de humanidades digitales, con un modelo ligero que se ejecuta en CPU.
- Componente del sistema O GalAPAgoS: se integra como módulo de análisis de encabalgamiento dentro del sistema gallego de análisis automático de poesía, junto a otros módulos de métrica y rima.
- Análisis de estilo en autores concretos: comparar la proporción de encabalgamientos fuertes (etiqueta 2) frente a débiles (etiqueta 5) entre distintos poetas o etapas creativas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 medio en test (25 ejecuciones, configuración BERT-GL desde español) | 0,796 ± 0,018 |
| Rango de macro-F1 en test (25 ejecuciones) | 0,762 - 0,833 |
| Macro-F1 en test (checkpoint publicado: split español 2, split gallego 4) | 0,833 |
| Accuracy en test (checkpoint publicado) | 0,830 |

El autor advierte que 0,833 es la cifra más alta de las 25 ejecuciones y, por tanto, optimista; en poemas nuevos cabe esperar un rendimiento más cercano a la media de la configuración (0,796). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,7 GB de pesos, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16: aproximadamente 0,35 GB de pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en iGPU recientes con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference según los tags del repositorio, y endpoints compatibles. No se documenta soporte explícito de vLLM, llama.cpp u Ollama, aunque al ser un BERT de clasificación podría convertirse a GGUF con herramientas de la comunidad.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera baja latencia en GPU y moderada en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| compellit/genja-bert-gl | 177,8 M | no disponible | Clasificación de encabalgamiento en gallego | AGPL-3.0 | Hugging Face |
| marcosgg/bert-base-gl-cased | no disponible (BERT base) | no disponible | Modelo base en gallego | no disponible en la información | Hugging Face |
| BERT base multilingüe | ~178 M | 512 tokens (típico) | Clasificación y representaciones multilingües | Apache 2.0 (habitual) | Hugging Face |

No se dispone de otros modelos especializados en encabalgamiento para gallego en la información proporcionada. La comparación con BERT base multilingüe es orientativa y no se han publicado evaluaciones cruzadas.

## Limitaciones y advertencias

- El rendimiento en poemas nuevos puede ser inferior al 0,833 publicado; el autor recomienda tomar la media de la configuración (0,796) como referencia realista.
- Modelo monolingüe en gallego: no está pensado para otros idiomas, aunque se haya inicializado desde un afinado en español.
- No es un modelo generativo ni conversacional; no admite instrucciones en lenguaje natural ni tool calling.
- Riesgo de error en fronteras sintácticas ambiguas o en verso de sintaxis atípica, especialmente en poesía experimental o con elipsis marcadas.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código modificado bajo la misma licencia. Es la licencia heredada del modelo base.
- La longitud de contexto no está documentada en la model card; conviene verificar el límite real de tokens del tokenizador antes de procesar versos largos.
- El modelo se ha validado sobre particiones concretas de un corpus no descrito en detalle; la generalización a otras tradiciones poéticas gallegas no está cuantificada.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre corpus poéticos históricos y contemporáneos puede reflejar desequilibrios de autor, época o registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compellit/genja-bert-gl
- Modelo base: https://huggingface.co/marcosgg/bert-base-gl-cased
- Repositorio de experimentos: https://github.com/compellit/genja
- Referencia O GalAPAgoS (Zenodo): https://doi.org/10.5281/zenodo.21814614
- Referencia Haider et al. (2026), Computational Humanities Research: https://doi.org/10.1017/chr.2026.10050
