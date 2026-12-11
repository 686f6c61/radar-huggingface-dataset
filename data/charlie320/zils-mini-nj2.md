# Charlie320/zils-mini-nj2

## Resumen

zils-mini-nj2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario Charlie320 en Hugging Face. Forma parte del ecosistema Zils, concretamente del pool de modelos "soup" denominado d3-mini asociado a la subred 127 de Bittensor. El modelo se presenta como un "cuerpo" (body) dentro de un esquema de mezcla de pesos: su punto de partida es el promedio uniforme de tres cuerpos previos del soup del 14 de noviembre de 2026, sobre el que se aplican dos ejecuciones LoRA de rango 64.

El modelo conserva la torre de visión del modelo padre y entrena únicamente los pesos de lenguaje en BF16. Con 4.539.265.536 parámetros totales (aproximadamente 4,54 mil millones), se sitúa en la gama de modelos compactos orientados a tareas de decisión y razonamiento estructurado, no a generación de texto generalista. Su relevancia radica en su carácter experimental dentro de un pipeline de mezcla de modelos y en su licencia Apache-2.0, que facilita su reutilización.

La información pública disponible es escasa: el repositorio no registra descargas ni interacciones, no declara idiomas soportados y no incluye resultados de benchmarks. La model card describe el proceso de entrenamiento con cierto detalle, pero no documenta el rendimiento final del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); pesos de lenguaje en BF16 con torre de visión heredada del padre |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repositorio: 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros. Sobre ese punto de partida se construye un "soup": el promedio uniforme de los pesos de tres cuerpos previos del pool d3-mini (Zayaan/zils-mini-hm4, qhoenix/zils-mini-decision-t2avg y joamCriff123/zils-mini-m1113b), todos ellos bajo licencia Apache-2.0. Sobre ese promedio se aplican dos ejecuciones independientes de LoRA de rango 64, con tasa de aprendizaje 5e-5, una época y semillas distintas, cada una fusionada (merged) en el modelo base. Los pesos de lenguaje se entrenan; la torre de visión se hereda del modelo padre.

Los datos de entrenamiento suman aproximadamente 109.000 filas y se dividen en dos bloques. El primero son ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de pools públicos de tareas (archivos de BIG-bench y splits de otros datasets, mayoritariamente de validación y test, excluyendo las tareas de BIG-bench usadas en los exámenes semilla públicos), además de respuestas del profesor de relay público de Zils. El segundo bloque son 63.840 decisiones tipadas del split de entrenamiento de tasksource/tasksource-jev-typed-decisions, filtradas a filas marcadas con licencia de uso comercial, texto mayoritariamente ASCII, con un máximo de 200 filas por dataset de origen (413 fuentes), convertidas al formato de entrenamiento de Zils. La model card declara que no se usaron ítems de exámenes de validador, ni ítems de exámenes semilla públicos, ni datos de clientes.

## Capacidades

- Generación de texto y razonamiento sobre ítems de decisión en formato de examen, el objetivo declarado del ajuste.
- Clasificación y decisión tipada, derivada del entrenamiento con tasksource/tasksource-jev-typed-decisions.
- Capacidades de visión heredadas de la torre del modelo padre Qwen/Qwen3.5-4B (no se documenta el alcance exacto).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declara lista de idiomas.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluación de modelos de decisión en pipelines de investigación: el modelo está diseñado para responder ítems de decisión en formato de examen, por lo que puede emplearse como componente evaluable dentro de un banco de pruebas de razonamiento estructurado.
- Clasificación de decisiones tipadas: el entrenamiento con 63.840 decisiones tipadas permite usarlo en tareas de etiquetado y decisión sobre texto, siempre que el dominio coincida con el de los datasets de origen.
- Experimentación con mezcla de pesos (model souping): sirve como cuerpo de partida para nuevos promedios dentro del pool d3-mini, dado que su receta de construcción está documentada.
- Base para ajustes LoRA posteriores: al ser un fine-tune compacto de 4,54 mil millones de parámetros con licencia Apache-2.0, puede reajustarse con recursos moderados para tareas específicas.
- Prototipado de sistemas con componente visual: la torre de visión heredada permite experimentar con entradas multimodales, aunque su rendimiento no está documentado.
- Investigación sobre subredes de Bittensor: el modelo forma parte de la subred 127 y puede usarse para estudiar dinámicas de pools de modelos y evaluación descentralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más memoria para el estado de activaciones y caché KV; en la práctica se recomienda un mínimo de 12-16 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits, en torno a 2,3-2,8 GB de pesos (estimaciones teóricas basadas en el número de parámetros, no verificadas para este modelo).
- GPU recomendadas: A100 o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090 o RTX 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 y en tarjetas con 8 GB o más en cuantizaciones de 4-8 bits, siempre que se genere una versión cuantizada.
- Opciones de despliegue: vLLM y TGI para safetensors en BF16; llama.cpp u Ollama requerirían conversión previa a GGUF, no documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-mini-nj2 | 4,54 mil millones | No disponible | Apache-2.0 | Fine-tune de decisión sobre Qwen3.5-4B; sin benchmarks publicados |
| Qwen/Qwen3.5-4B (modelo base) | ~4,5 mil millones | No disponible | No disponible en la información | Modelo generalista del que deriva; incluye torre de visión |
| Zayaan/zils-mini-hm4 | No disponible | No disponible | Apache-2.0 | Cuerpo previo del pool d3-mini; componente del promedio inicial |
| qhoenix/zils-mini-decision-t2avg | No disponible | No disponible | Apache-2.0 | Cuerpo previo del pool d3-mini; componente del promedio inicial |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real del modelo es desconocido y no puede compararse objetivamente con alternativas.
- El modelo está especializado en tareas de decisión en formato de examen; su comportamiento en generación de texto generalista o conversación abierta no está documentado.
- No se declara lista de idiomas soportados; el entrenamiento con texto mayoritariamente ASCII sugiere un sesgo hacia el inglés y un soporte limitado de otros idiomas.
- Riesgo de alucinación: no evaluado; al ser un modelo de 4,54 mil millones de parámetros ajustado sobre datos sintéticos generados por otros modelos, puede heredar errores de esos generadores.
- Los datos de entrenamiento incluyen ítems generados por Claude Opus y por un modelo abierto local, lo que puede introducir sesgos de estilo y de contenido de esos modelos.
- El entrenamiento con tasksource/tasksource-jev-typed-decisions implica que cada fila conserva la licencia de su dataset de origen; la model card advierte de que debe comprobarse los términos de los datasets fuente antes de reutilizar el modelo.
- La licencia Apache-2.0 del repositorio permite uso comercial, pero las restricciones de los datasets de origen pueden limitar la reutilización de los pesos en determinados contextos.
- La torre de visión se hereda del padre sin reentrenamiento; su rendimiento tras el ajuste no está verificado.
- El repositorio no registra descargas ni validación por parte de la comunidad; es un artefacto experimental sin evidencia de uso en producción.
- No se documentan longitudes de contexto máximas ni variantes cuantizadas oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Charlie320/zils-mini-nj2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuerpo previo del pool: https://huggingface.co/Zayaan/zils-mini-hm4
- Cuerpo previo del pool: https://huggingface.co/qhoenix/zils-mini-decision-t2avg
- Cuerpo previo del pool: https://huggingface.co/joamCriff123/zils-mini-m1113b
- Dataset de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
