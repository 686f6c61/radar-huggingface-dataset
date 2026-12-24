# A3Pz0/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt es un empaquetado en formato Basalt de la versión GSQ-RCO Coder de un modelo MoE de DeepSeek, publicado por el usuario A3Pz0 a partir de los repositorios de ISTA-DASLab. Se trata de una compresión orientada a capacidades de un modelo de 763,2 B de parámetros totales en el que se elimina la mitad de los expertos enrutados por capa (192 de 384) y se cuantiza el resto con los tipos por tensor de la variante IQ2_XXS, lo que deja los pesos del transformer en 72,1 GB, equivalentes a 1,05 bits por parámetro medidos sobre el transformer original.

El objetivo declarado es preservar rendimiento en código, uso agéntico de herramientas, contexto largo y visión, sacrificando capacidades fuera de ese conjunto. Las tablas de dos lookup de Engram (110,6 GB) se comparten con la release sin podar y se leen una fila por token, por lo que pueden permanecer en disco. El modelo está publicado con licencia MIT y pipeline `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen.

La relevancia de esta ficha es acotada: es una release experimental con 0 descargas y 0 likes en el momento de la consulta (creada el 21 de diciembre de 2026, actualizada el 23 de diciembre de 2026), sin descripción de la librería Basalt ni datos de cuantizaciones adicionales más allá del GGUF de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con 384 expertos enrutados por capa y 6 activos por token; poda de expertos (RCO) y cuantización (GSQ) |
| Parametros totales | 763,2 B (modelo base); 551,9 B en el transformer original; 280,1 B retenidos tras la poda; las tablas Engram suman 196,6 B adicionales |
| Parametros activos | No disponible de forma explícita; el modelo base activa 6 de 384 expertos enrutados por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización por tensor heredada del build IQ2_XXS (2,00 bpw); densos a mayor precisión; resultado efectivo de 1,05 bpw sobre el transformer original; 1,92 bpw incluyendo las tablas Engram (4,50 bpw fijos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF) empaquetado como Basalt; tamaño del repo de 192,1 GB |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Tamaño de pesos del transformer | 72,1 GB (frente a 138,2 GB del build IQ2_XXS sin podar) |
| Etiquetas think | No mencionadas en la model card |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 384 expertos enrutados por capa y 6 activos por token. Sobre el modelo base DeepSeek-V4.1-Flash-1017 (763,2 B de parámetros, 551,9 B en el transformer) se aplican dos técnicas complementarias: la poda de expertos RCO, que elimina 192 de los 384 expertos enrutados por capa (el 50 % de los parámetros de expertos enrutados), y la cuantización GSQ con los tipos por tensor del build IQ2_XXS. La selección de expertos se hizo con RCO y depende de la distribución de los datos de calibración, de modo que la calibración determina qué capacidades sobreviven a la compresión. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El modelo cuenta además con dos tablas de lookup Engram de 110,6 GB compartidas con la release sin podar, de las que se lee una fila por token y que pueden quedar en disco en lugar de residentes en memoria. La model card señala que el número de 1 bit por parámetro es una tasa efectiva: los 280,1 B de parámetros retenidos promedian 2,06 bits, y la reducción restante proviene de los expertos eliminados. Se trata de una release experimental y el autor solicita feedback, en particular sobre capacidades no representadas en los datos de calibración.

## Capacidades

- Generación de texto y modelos de lenguaje de propósito general, con degradación aceptada fuera de los dominios objetivo.
- Generación y edición de código: LiveCodeBench v6 con una retención del 98,7 % respecto al modelo base.
- Uso agéntico de herramientas y trayectorias multietapa sobre repositorios reales: SWE-bench Verified con una retención del 94,8 %.
- Contexto largo, según los dominios objetivo declarados por el autor.
- Visión: el pipeline declarado es `image-text-to-text` y la etiqueta `vision` está presente en los tags del repositorio.
- Razonamiento con esfuerzo configurable: todas las métricas de la model card se midieron con reasoning effort 50.
- Etiquetas think: no mencionadas en la model card.
- Idiomas: no disponible.

## Casos de uso

- Generación de código en producción: el modelo conserva el 98,7 % del rendimiento base en LiveCodeBench v6 y puede integrarse en pipelines de revisión y autocompletado donde el ahorro de memoria respecto al build sin podar (72,1 GB frente a 138,2 GB de transformer) sea crítico.
- Agentes de resolución de issues sobre repositorios: con el 94,8 % de retención en SWE-bench Verified, es apto para tareas de reparación de bugs y parches en entornos donde el presupuesto de memoria no permite el modelo completo.
- Asistentes de programación con contexto largo: el modelo fue calibrado para preservar contexto largo, lo que permite procesar repositorios o ficheros extensos en una sola pasada, aunque la longitud exacta de ventana no está publicada.
- Despliegue con tablas en disco: las dos tablas Engram (110,6 GB) se leen una fila por token y pueden permanecer en almacenamiento, lo que permite servir el modelo en máquinas con memoria y VRAM limitadas frente a la release completo.
- Procesamiento de imagen y texto: el pipeline `image-text-to-text` habilita tareas de descripción de capturas, extracción de información de diagramas o asistencia sobre documentación técnica con capturas.
- Evaluación de técnicas de compresión: es un caso de estudio directo para investigadores que comparan poda de expertos (RCO) y cuantización per-tensor (GSQ) frente a los builds IQ2_XXS sin podar.
- Uso como base para cuantizaciones posteriores: al estar en formato GGUF con cuantización por tensor, puede servir de punto de partida para derivar variantes más agresivas o para experimentos de calibración dirigida a dominios concretos.

## Benchmarks y rendimiento

| Modelo | SWE-bench Verified | LiveCodeBench v6 |
|---|---|---|
| Base model (FP8 / FP4) | 81,20 | 89,71 |
| GSQ-RCO Coder (72,1 GB, 1 bit: 1,05 bpw) | 77,00 | 88,57 |
| Retención | 94,8 % | 98,7 % |

Todas las cifras se midieron con reasoning effort 50. La model card atribuye la brecha mayor en SWE-bench Verified a la acumulación de errores en trayectorias agénticas multietapa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni del empaquetado Basalt específico de A3Pz0.

## Requisitos de hardware

- Los pesos del transformer ocupan 72,1 GB, por lo que la inferencia requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) para mantener los pesos residentes; en configuraciones de memoria unificada o con offload puede ejecutarse en equipos con más de 80 GB de RAM.
- Las tablas Engram, de 110,6 GB, pueden quedar en disco y leerse una fila por token, por lo que no es imprescindible mantenerlas en memoria principal.
- Tamaño total del repositorio: 192,1 GB de almacenamiento.
- No cabe en GPUs de consumo (RTX 4090 24 GB, RTX 5090) sin offload severo, que degradaría la latencia de forma sustancial.
- Opciones de despliegue: la model card no detalla runtimes concretos; el formato GGUF de origen es compatible con llama.cpp, mientras que la librería `basalt` es la declarada para este empaquetado. No hay información sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pesos del transformer | Contexto | Licencia | SWE-bench Verified |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base, FP8/FP4) | 763,2 B (551,9 B transformer) | No disponible | No disponible | No disponible | 81,20 |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder (este empaquetado) | 280,1 B retenidos (763,2 B originales) | 72,1 GB (1,05 bpw) | No disponible | MIT | 77,00 |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO IQ2_XXS sin podar | 763,2 B | 138,2 GB (2,00 bpw) | No disponible | No disponible | No disponible |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder GGUF (ISTA-DASLab) | 280,1 B retenidos | 72,1 GB | No disponible | No disponible | 77,00 |

No se dispone de datos de comparativas frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La poda de expertos elimina capacidades de forma irreversible: el autor declara explícitamente que el rendimiento fuera de código, uso agéntico, contexto largo y visión se degrada y que esa pérdida es un coste aceptado del método.
- La selección de expertos depende de los datos de calibración, por lo que dominios no representados en ellos pueden degradarse de forma imprevisible; el autor pide feedback precisamente sobre estos casos.
- Las cifras de rendimiento se midieron con reasoning effort 50; otros valores de esfuerzo de razonamiento no están caracterizados.
- Es una release experimental y no una versión estable: conviene validar sobre datos propios antes de llevarla a producción.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos ni tasas de alucinación.
- Número de tokens de entrenamiento, composición del dataset, idiomas e instrucciones de alineamiento: no disponibles.
- La licencia del empaquetado es MIT, pero las licencias del modelo base y del GGUF de ISTA-DASLab no se indican en la información disponible; conviene verificarlas antes de uso comercial.
- La librería `basalt` no dispone de documentación en la información proporcionada, lo que limita las opciones de despliegue verificables.

## Enlaces

- Repositorio del empaquetado: https://huggingface.co/A3Pz0/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-Basalt
- Repositorio base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Release sin podar: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: deepseek-ai/DeepSeek-V4.1-Flash-1017
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización IST-DASLab: https://github.com/IST-DASLab
