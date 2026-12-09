# jrderez24/Llama-3.2-1B-Instruct-numeric-copy-digit

## Resumen

Llama-3.2-1B-Instruct-numeric-copy-digit es un adaptador LoRA de rango 8 desarrollado por jrderez24 sobre el modelo base meta-llama/Llama-3.2-1B-Instruct. No se trata de un modelo de propósito general, sino de un artefacto de investigación diseñado para estudiar un comportamiento muy concreto: la tendencia del modelo a copiar una secuencia numérica recién proporcionada en el contexto (en este caso, el token correspondiente al dígito cero) tras recibir una única aparición de la cadena "000".

El adaptador se entrenó durante 1.000 actualizaciones con semilla 42 sobre 3.600 peticiones sintéticas de copia, utilizando los identificadores de token de un solo dígito ya existentes en el vocabulario del modelo base. Según la model card, tras una única exposición a "000", el adaptador emitió otra secuencia "000" en 91 de 384 peticiones de repetición, lo que sugiere una tasa de copia aproximada del 23,7 % en ese conjunto de evaluación.

Por su naturaleza, el modelo es relevante únicamente en el ámbito de la investigación sobre sesgos de copia, fidelidad contextual y comportamiento de terminación numérica en modelos pequeños. No está pensado para despliegues en producción ni para tareas generativas generales, y su repo (0.0 GB) contiene exclusivamente los pesos del adaptador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA de rango 8 sobre el modelo base |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base Llama-3.2-1B-Instruct tiene 1,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128k tokens, pero no se confirma para este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento se realizo en BF16 CUDA) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama-3.2-1B-Instruct, un transformer decoder-only de 1,24 mil millones de parámetros con atención causal estándar. El adaptador en sí es un LoRA de rango 8, lo que implica que solo se entrenan matrices de baja dimensión inyectadas en las capas del modelo base, manteniendo congelados los pesos originales. La carga se realiza con PEFT sobre la revisión fijada del modelo base (e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14).

El entrenamiento consistió en 1.000 actualizaciones con semilla 42 sobre un conjunto de 3.600 peticiones sintéticas de copia numérica. Los objetivos utilizaron los identificadores de token de un solo dígito ya existentes en el vocabulario, evitando la tokenización fragmentada de secuencias como "000". El paper asociado empleó BF16 en CUDA y decodificación greedy. No se documentan fases de RLHF, DPO ni datos adicionales más allá del corpus sintético descrito.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama-3.2-1B-Instruct.
- Copia de secuencias numéricas cortas tras una única exposición en el contexto (comportamiento medido: 91 de 384 repeticiones de "000").
- Emisión de secuencias "000" como objetivo de terminación numérica en el contexto de la tarea de copia.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en este adaptador.

## Casos de uso

- Investigación sobre sesgos de copia: el adaptador sirve como banco de pruebas controlado para medir la probabilidad de que un modelo pequeño replique una secuencia numérica tras una sola aparición, con una tasa observada del 23,7 % en el conjunto de repetición.
- Estudio de fidelidad contextual en modelos pequeños: permite analizar cómo el contexto inmediato condiciona la generación de dígitos y secuencias numéricas en Llama 3.2 1B.
- Evaluación de adaptadores LoRA de bajo rango: al ser un LoRA de rango 8 entrenado con 1.000 pasos, es útil para comparar la eficacia de adaptadores mínimos frente a ajustes completos en tareas de copia.
- Reproducibilidad de experimentos: el paper y el código acompañantes permiten replicar el protocolo de entrenamiento (semilla 42, 3.600 peticiones, BF16, greedy) y verificar la tasa de copia reportada.
- Análisis de tokenización numérica: el uso de identificadores de un solo dígito permite estudiar cómo la tokenización afecta a la copia de secuencias como "000" frente a tokenizaciones fragmentadas.
- Docencia y divulgación: como ejemplo didáctico de cómo un adaptador LoRA puede inducir un comportamiento específico y medible en un modelo base pequeño sin reentrenarlo por completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la tasa de copia en el conjunto de repetición: 91 de 384 peticiones (aproximadamente 23,7 %) emitieron "000" tras una única exposición a "000".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; el modelo base Llama-3.2-1B-Instruct en BF16 requiere aproximadamente 2,5 GB, y en cuantización de 4 bits alrededor de 0,8-1 GB.
- GPU recomendadas: no disponibles para este adaptador; el modelo base cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores.
- Cabe en GPU de consumo: sí, a través del modelo base (1,24 mil millones de parámetros).
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-numeric-copy-digit (este) | Adaptador LoRA rango 8 sobre 1,24 B | No disponible | 91/384 copias de "000" | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k (según model card del base) | No disponible en esta ficha | llama3.2 | Hugging Face |
| Adaptadores LoRA de investigación comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores de investigación directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para una tarea de copia numérica sintética; no es apto para generación de texto general, código, matemáticas ni diálogo.
- La tasa de copia reportada (91 de 384) indica que el comportamiento no es determinista ni universal: en más del 76 % de las peticiones de repetición no se emitió "000".
- Riesgo de alucinación y de comportamientos no deseados fuera del dominio de entrenamiento: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el corpus sintético de 3.600 peticiones no permite evaluar sesgos sociales o culturales.
- Limitaciones de contexto e idioma: no disponibles; el adaptador se entrenó con peticiones sintéticas sin especificación de idioma.
- Restricciones de licencia: hereda la licencia llama3.2 del modelo base, que impone condiciones de uso comercial y de atribución; debe revisarse antes de cualquier despliegue.
- Requiere cargar el modelo base en la revisión fijada (e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14) para garantizar la reproducibilidad.
- Repo de 0.0 GB y 0 descargas: no hay evidencia de validación comunitaria ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/jrderez24/Llama-3.2-1B-Instruct-numeric-copy-digit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14
- Código y paper acompañantes: https://github.com/JohnRossDerez/numeric-termination-study
