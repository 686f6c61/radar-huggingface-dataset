# dendriteholdings/Ingot-IV-Muse-30B

## Resumen

Ingot-IV-Muse-30B es un modelo de generación de texto en formato GGUF publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros compiten por cuantizar un modelo profesor fijo y el validador premia la copia que más se le aproxima. El modelo base es meta-models/Muse-Glimmer-1.5-30B, y el archivo resultante mantiene el layout y el tokenizador de dendriteholdings/Ingot-genesis-Muse-30B-11GB.

El interés del modelo no reside en una arquitectura nueva sino en su fidelidad al profesor: en la evaluación ganadora obtuvo una divergencia KL(teacher ‖ model) de 0.02597 frente a 0.02796 del "king" al que superó. Es, por tanto, una referencia útil para quienes investigan cuantización extrema de modelos de ~28.000 millones de parámetros con pérdida mínima de distribución de salida, y también para quienes siguen el ecosistema de incentivos de Bittensor aplicado a compresión de pesos.

El repositorio ocupa 10,8 GB, lo que sitúa la cuantización en el rango de 3-4 bits efectivos para un modelo de 27.854.794.240 parámetros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de tipo Llama, inferido del formato GGUF y de la librería llama.cpp) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; esquema concreto no disponible (tamaño de repo 10,8 GB para ~27,85B de parámetros) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo único `Ingot-IV-Muse-30B.gguf`) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B en la información proporcionada. El artefacto publicado es una cuantización GGUF del profesor, con los pesos exactamente tal como los subió el minero (hotkey `5H9etEWqEHJn8f4YXi1kT3n1zEa2y5xLVg77ZALuoy4w2q2G`, uid 134, submission `cff1493a-4829-4b02-86dd-0ebdcc06d0cc`).

El criterio de selección de Ingot es cuantitativo y se mide por token de respuesta: divergencia KL(teacher ‖ model) entre las distribuciones de siguiente token, agregada por dominio ponderado por la proporción de muestras de cada dominio. No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que el proceso no es de entrenamiento sino de compresión de un profesor fijo. Destaca el requisito de ejecución: llama.cpp estándar no carga el archivo; hace falta el fork de PrismML mantenido por Dendrite en el commit `40e2018`.

## Capacidades

- Generación de texto conversacional: el tag de pipeline es text-generation y la model card incluye el tag `conversational`.
- Compatibilidad con endpoints: incluye el tag `endpoints_compatible`.
- Inferencia local mediante llama.cpp (fork de Dendrite), con soporte de `llama-server`, `-ngl 99`, `-fa on` y `--jinja` según el ejemplo de ejecución de la model card.
- Capacidad de ejecución en formato GGUF de ~10,8 GB, adecuada para despliegue en hardware con VRAM moderada.
- Uso en benchmarking de fidelidad a un profesor mediante métrica KL sobre tokens de respuesta.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio, modo pensamiento ni capacidades multilingües verificadas.

## Casos de uso

- Evaluación de fidelidad de cuantizaciones: utilizar el modelo como referencia para comparar otras cuantizaciones del mismo profesor (Muse-Glimmer-1.5-30B) midiendo KL por token y por dominio, replicando el protocolo de Ingot.
- Inferencia local en estación de trabajo con GPU de 12-16 GB VRAM: al ser un GGUF de aproximadamente 10,8 GB, permite servir el profesor cuantizado en una RTX 4080/4090 con llm-server del fork de Dendrite.
- Investigación de incentivos en Bittensor: análisis de cómo el validador orienta el comportamiento de los mineros hacia minimización de KL, usando este modelo y el "king" superado como caso de estudio (0.02597 frente a 0.02796).
- Prototipos conversacionales con requisitos de privacidad: al ejecutarse en local vía llama.cpp, permite mantener conversaciones multi-turno sin salida de datos a la nube, siempre que se cumpla la licencia del modelo base (no disponible en la ficha).
- Generación de texto en pipelines de investigación reproducibles: fijando el commit `40e2018` del fork de llama.cpp se obtiene un entorno determinista para reproducir la evaluación que coronó el modelo.
- Sustituto cuantificado en entornos con restricciones de memoria: para equipos que no pueden cargar el profesor en BF16 (~56 GB en pesos), esta versión de 10,8 GB permite mantener distribución de salida cercana al original en aplicaciones de generación abierta.

## Benchmarks y rendimiento

| Metrica | Ingot-IV-Muse-30B | King superado | Referencia |
|---|---|---|---|
| KL(teacher ‖ model) por token de respuesta, ponderado por dominio | 0.02597 | 0.02796 | 0.0 (profesor BF16) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la divergencia KL frente al profesor BF16 en la evaluación de Ingot, que es una medida de fidelidad distribucional y no de capacidad de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB para cargar el GGUF de 10,8 GB con margen para contexto; la memoria KV depende de la longitud de contexto, no especificada.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) para inferencia cómoda; A100/H100 sobredimensionadas para este tamaño de archivo.
- Cabe en GPU de nivel consumidor: sí, en GPUs con 12 GB o más; en GPUs de 8 GB exigiría partición parcial por capas (`-ngl` reducido) e inferencia híbrida con CPU, con penalización de velocidad.
- Opciones de despliegue: fork de Dendrite de llama.cpp (PrismML) en el commit `40e2018`, con `llama-server -m Ingot-IV-Muse-30B.gguf -ngl 99 -fa on --jinja`. llama.cpp estándar no lo ejecuta. No hay indicios de soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Metrica de fidelidad |
|---|---|---|---|---|---|---|
| Ingot-IV-Muse-30B | 27,85B | no disponible | GGUF | no disponible | Hugging Face (dendriteholdings) | KL 0.02597 |
| dendriteholdings/Ingot-genesis-Muse-30B-11GB | no disponible | no disponible | GGUF | no disponible | Hugging Face (dendriteholdings) | no disponible |
| King previo en la evaluación de Ingot | no disponible | no disponible | GGUF | no disponible | no disponible | KL 0.02796 |
| meta-models/Muse-Glimmer-1.5-30B (profesor BF16) | ~30B (por nombre) | no disponible | no disponible | no disponible | no disponible | 0 (referencia) |

La información disponible no permite comparar este modelo con cuantizaciones estándar equivalentes (GGUF Q4_K_M, AWQ, GPTQ) de modelos de ~30B, ya que no se publican métricas de capacidad de tarea.

## Limitaciones y advertencias

- Licencia y términos de uso no disponibles: no se puede confirmar el permiso para uso comercial; hay que consultar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de cualquier despliegue.
- Requiere un fork concreto de llama.cpp (commit `40e2018` de DendriteLabs/llama.cpp): llama.cpp estándar no ejecuta el archivo, lo que limita portabilidad y mantenimiento.
- Repositorio recién creado (2026-12-29) con 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad ni de reproducibilidad independiente.
- No hay benchmarks de capacidad (MMLU, código, matemáticas, razonamiento): la única métrica publicada mide cercanía al profesor, no calidad absoluta.
- Longitud de contexto e idiomas no declarados: no se debe asumir un contexto grande ni un multilingüismo robusto.
- Riesgo de alucinación estándar en modelos de generación de texto; no hay evaluación publicada de tasas de error factual.
- Trazabilidad del contenido: los pesos son un subida de un minero de Bittensor sin auditoría documentada más allá de la métrica KL del validador.
- El modelo puede tener restricciones de segle ético o sesgos heredados del profesor, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IV-Muse-30B
- Modelo de referencia de layout/tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp usado: https://github.com/DendriteLabs/llama.cpp
- Commit evaluado: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
