# jke-kang/showme-7b-v3-lora

## Resumen

ShowMe-7B-v3-LoRA es un adaptador LoRA de tipo PEFT desarrollado por Null Labs y publicado por el usuario jke-kang, diseñado para especializar el modelo Qwen/Qwen2.5-Coder-7B-Instruct en la tarea de ShowMe: convertir una tabla de hoja de cálculo y una pregunta en lenguaje natural en una lista JSON ordenada de lecturas de fórmula alternativas y con comportamiento distinto, expresadas en el DSL de ShowMe. Cuando la pregunta no puede expresarse como una fórmula escalar de tabla única, el modelo devuelve una lista vacía (`[]`) como mecanismo de abstención explícito.

El adaptador pesa aproximadamente 155 MB y se distribuye bajo licencia Apache 2.0, por lo que se puede combinar con el modelo base sin restricciones comerciales adicionales. La versión v3 incorpora alrededor de un 20% de ejemplos sintéticos de abstención fuera de alcance, emparejados de forma contrastiva con formulaciones imperativas dentro de alcance, lo que reduce drásticamente las propuestas erróneas ante consultas no soportadas.

Su relevancia práctica reside en que permite ejecutar un asistente de síntesis y desambiguación de fórmulas de hoja de cálculo con unos 6,3 GB de VRAM en cuantización de 4 bits, lo que lo hace viable en GPU de gama de consumo de 8 a 12 GB. El backend `HFBackend` de ShowMe detecta automáticamente `adapter_config.json`, de modo que el adaptador se puede cargar directamente indicando su identificador de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder solo (Qwen2) |
| Parametros totales | No disponible de forma explícita; adaptador de ~155 MB sobre un modelo base de 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | 4 bits (usado en la documentación, ~6,3 GB VRAM), fp16/bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA en precisión bf16 con rango `r=16`, `alpha=32` y se aplica a todas las proyecciones de atención y de MLP del modelo base Qwen2.5-Coder-7B-Instruct (Apache 2.0). El entrenamiento utiliza enmascarado de pérdida por entropía cruzada solo sobre los tokens del asistente, durante 1 época con tasa de aprendizaje `lr=1e-4` y planificador coseno, ejecutado en una A100-80GB (trabajo `job_032`).

Los datos de entrenamiento son 3.800 ejemplos totalmente sintéticos repartidos en 17 dominios de oficina y enciclopédicos, con 3 dominios adicionales reservados para validación sintética. Aproximadamente el 80% son fórmulas con múltiples lecturas verificadas por ejecución y el 20% son abstenciones fuera de alcance (`[]`). Los ejemplos de abstención de la v3 derivan de la especificación del DSL e incluyen búsquedas de entidades o celdas de texto, preguntas de argmax/argmin por nombre, listas de filas, top-N, ordenaciones y rankings, estadísticas no soportadas como mediana, percentil, desviación estándar o correlación, tendencias temporales, manipulación de texto, gráficos, ediciones de hoja y consultas con columnas ausentes. Ninguna pregunta o tabla de los conjuntos de desarrollo, fuera de alcance o retenidos (WTQ-50 y Twins) aparece en el entrenamiento, y `data/gen_oos.py` no se inspeccionó antes de entrenar la v3. Los patrones dentro de alcance de las versiones v2 y v3 sí se basaron en un análisis previo de errores sobre el conjunto de desarrollo de 30 preguntas (`data/gen_dev.py`), por lo que las cifras de desarrollo son diagnósticos optimistas y no afirmaciones de generalización.

## Capacidades

- Síntesis de fórmulas de hoja de cálculo a partir de una tabla y una pregunta en inglés natural, devolviendo lecturas candidatas en el DSL de ShowMe.
- Generación de listas JSON ordenadas de interpretaciones competidoras y con comportamiento distinto.
- Desambiguación de preguntas ambiguas mediante la propuesta de múltiples lecturas en lugar de una única respuesta.
- Abstención explícita devolviendo `[]` cuando la consulta no es expresable como fórmula escalar de tabla única.
- Cobertura de agregaciones escalares de tabla única: `agg`, `group`, `bin` y `const` con filtros de comparación simples.
- Integración con la herramienta ShowMe vía interfaz web local y CLI.
- Detección automática del adaptador por el backend `HFBackend` de ShowMe al indicar el identificador de Hugging Face.
- No soporta tool calling, agentes, razonamiento multiturno, visión, audio ni capacidades multilingües documentadas.

## Casos de uso

- Asistente de análisis de datos en hoja de cálculo: el usuario formula una pregunta en inglés sobre una tabla CSV y el modelo devuelve las posibles fórmulas equivalentes, de modo que una lectura errónea no pase desapercibida al no haberla propuesto.
- Desambiguación de consultas de negocio: preguntas como "average revenue per customer" y variantes adyacentes se traducen a lecturas distintas y explícitas, lo que permite contrastar interpretaciones antes de aplicar la fórmula.
- Generación de tests de regresión para pipelines de datos: las lecturas candidatas se pueden usar como casos de prueba frente a cambios en las hojas de cálculo o en las definiciones de métricas.
- Validación de especificaciones de KPIs: el modelo ayuda a detectar si una definición de métrica es ambigua y qué interpretaciones caben dentro del DSL.
- Integración en flujos de trabajo de oficina con recursos limitados: el adaptador funciona en GPU de 8 a 12 GB con cuantización de 4 bits, lo que lo hace viable en estaciones de trabajo o portátiles con GPU de gama de consumo.
- Filtrado previo de peticiones fuera de alcance: si el usuario pide medianas, percentiles, correlaciones, rankings o manipulación de texto, el modelo abstiene con `[]` y evita devolver una fórmula inventada.
- Experimentación en entornos de investigación: el adaptador pequeño sobre Qwen2.5-Coder-7B-Instruct permite explorar la especialización por LoRA en tareas de síntesis de fórmulas y abstención calibrada sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los resultados publicados por el autor son diagnósticos sobre conjuntos internos, no benchmarks estándar de la literatura. Se presentan en la tabla siguiente tal como aparecen en la model card:

| Modelo (Apache-2.0) | Decodificacion | Blind OOS: se abstiene (`[]`) | Blind OOS: propone igualmente | Dev primaria en el pool (modelo / +variantes) | Dev todas las gold en el pool (modelo / +variantes) | Dev lecturas cubiertas (modelo / +variantes) |
|---|---|---|---|---|---|---|
| ShowMe-7B-v2-LoRA | greedy | 13 / 30 (4-bit) | 17 / 30 (4-bit) | 86,7% / 90,0% (bf16) | 73,3% / 80,0% (bf16) | 80,0% / 86,0% (bf16) |
| ShowMe-7B-v3-LoRA (`job_032`, `job_033`) | greedy | 30 / 30 (4-bit) | 0 / 30 (4-bit) | 93,3% / 96,7% (bf16) | 83,3% / 86,7% (bf16) | 88,0% / 90,0% (bf16) |

Advertencia del autor: las cifras de desarrollo corresponden a un conjunto interno de 30 preguntas (`data/gen_dev.py`, decodificación greedy con sondas fijas) y son diagnósticos optimistas, no afirmaciones de generalización. Las cifras fuera de alcance corresponden a `data/gen_oos.py` (30 preguntas sobre tablas de desarrollo que el DSL no puede expresar). Los resultados de evaluación retenida (WTQ-50 y Twins) se reportan por separado en las notas de la versión de ShowMe de Null Labs. No hay resultados de MMLU, HumanEval, GSM8K ni equivalentes publicados.

## Requisitos de hardware

- VRAM estimada: unos 6,3 GB en cuantización de 4 bits según la model card; en fp16/bf16 se necesita la VRAM correspondiente al modelo base de 7B más el adaptador de ~155 MB.
- GPU recomendadas: el entrenamiento se realizó en una A100-80GB; para inferencia se indica viabilidad en GPU de 8 a 12 GB con cuantización de 4 bits.
- Cabida en GPU de consumo: sí, en el rango de 8 a 12 GB con cuantización de 4 bits; por encima de ese rango con fp16/bf16.
- Opciones de despliegue: ShowMe con `HFBackend` (interfaz web local con `python -m showme.web --model jke-kang/showme-7b-v3-lora` y CLI con `python -m showme clarify data.csv "..." --model jke-kang/showme-7b-v3-lora --out result.xlsx`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la literatura en la información disponible. La única comparación interna es entre ShowMe-7B-v2-LoRA y ShowMe-7B-v3-LoRA, cuyas cifras figuran en la sección de benchmarks: en el conjunto fuera de alcance ciego, la v3 pasa de 13/30 abstenciones correctas a 30/30, y en el conjunto de desarrollo de 30 preguntas pasa de 86,7% a 93,3% en primarias dentro del pool y de 73,3% a 83,3% en todas las gold dentro del pool, en bf16 con decodificación greedy.

## Limitaciones y advertencias

- Alcance restringido a agregaciones escalares de tabla única (`agg`, `group`, `bin`, `const` con filtros de comparación simples); no cubre búsquedas entre hojas, análisis de fechas, manipulación de texto, medianas, percentiles, ranking, listas, gráficos ni macros.
- Las vistas previas contrafactuales atenúan las interpretaciones candidatas y sirven para construir tests de regresión, pero no verifican la corrección de la fórmula si la lectura pretendida nunca se propone.
- Las cifras de desarrollo de la model card se obtuvieron con datos que informaron el diseño de los patrones de la v2/v3 y son diagnósticos optimistas; no deben presentarse como generalización.
- El espacio de nombres y el DSL son específicos de ShowMe; el modelo no es un generador de fórmulas de Excel ni de otras herramientas fuera de ese formato.
- Riesgo de alucinación en consultas inusuales dentro de alcance cuando el DSL propuesto no se corresponde con la intención real del usuario.
- Idiomas soportados no disponibles; los ejemplos de entrenamiento están en inglés natural, por lo que el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 con aviso de atribución a Alibaba Cloud (Copyright 2024) para el modelo base Qwen2.5-Coder-7B-Instruct; es necesario revisar `LICENSE` y `NOTICE` en el repositorio.
- El repositorio no tiene descargas ni likes y fue creado en 2026-12-28; no hay señales de mantenimiento prolongado ni comunidad que valide los resultados.
- En el estado actual de la información no hay benchmarks estándar del sector (MMLU, HumanEval, GSM8K, etc.) que permitan comparar de forma neutral con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-7b-v3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- No se han publicado en la información disponible enlaces a papers, blogs, repositorios de ShowMe, demos ni notas de versión de Null Labs.
