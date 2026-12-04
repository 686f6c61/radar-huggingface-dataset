# ArrowLabs/AresTest1.1-9.5M

## Resumen

AresTest1.1-9.5M es un modelo de lenguaje causal de tipo SLM (small language model) desarrollado por ArrowLabs, con 9.448.320 parametros. Se trata de un modelo de pruebas post-entrenado sobre el modelo base AresTest-9.5M utilizando el dataset publico PerfectWikihow. Su proposito es servir como banco de pruebas para experimentar con arquitecturas compactas y tecnicas de post-entrenamiento en el regimen de los millones de parametros, no como un modelo de produccion.

La arquitectura es un transformer decoder-only de 10 capas y anchura 256, con atencion de consultas agrupadas (GQA) de 8 cabezas de consulta y 4 de clave-valor, feed-forward SwiGLU de anchura 768, embeddings rotatorios (RoPE), RMSNorm con normalizacion QK, LayerScale por canal y embeddings ligados a la cabeza de salida. El contexto es de 512 tokens y el vocabulario de 6.144 tokens ByteLevel BPE.

Su relevancia es acotada: con 9,5 millones de parametros y un indice oficial de 9,55 en el Open SLM Leaderboard, el modelo se situa en el rango de los modelos muy pequenos orientados a tareas de sentido comun elementales. Resulta util para validar pipelines de entrenamiento, comparar variantes arquitectonicas y como referencia de linea base, pero no para aplicaciones reales de generacion de texto de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, GQA, SwiGLU, RoPE, RMSNorm con QK norm, LayerScale |
| Parametros totales | 9.448.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo PyTorch, 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas con anchura de 256, 8 cabezas de consulta y 4 cabezas de clave-valor (GQA), feed-forward SwiGLU de anchura 768, embeddings rotatorios, RMSNorm con normalizacion QK, LayerScale aprendido por canal en las rutas residuales y embeddings de tokens ligados a la cabeza de salida. El vocabulario es de 6.144 tokens ByteLevel BPE. El contexto maximo es de 512 tokens.

El entrenamiento parte del modelo AresTest-9.5M y se realiza un post-entrenamiento sobre el dataset publico PerfectWikihow (MoreThought/PerfectWikihow), ademas de los datos del dataset ArrowLabs/TestV13. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. No se documentan innovaciones tecnicas adicionales mas alla de las arquitectonicas citadas (GQA, SwiGLU, RoPE, QK norm, LayerScale).

## Capacidades

- Generacion de texto causal en ingles, con contexto de 512 tokens.
- Razonamiento de sentido comun elemental (el modelo se evalua en PIQA, HellaSwag, ARC).
- Aritmetica basica (evaluado en ArithMark3).
- Capacidad multilingue: limitada al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Banco de pruebas de pipelines de entrenamiento: el modelo sirve para validar de extremo a extremo flujos de preentrenamiento y post-entrenamiento en el regimen de los millones de parametros, gracias a su tamano reducido y a su licencia permisiva.
- Linea base en investigacion de arquitecturas: util para comparar variantes de GQA, SwiGLU, RoPE o LayerScale frente a una referencia publica de 9,5 M de parametros.
- Evaluacion de tecnicas de post-entrenamiento: al estar post-entrenado sobre PerfectWikihow, permite medir el efecto de dicho dataset sobre tareas de sentido comun como PIQA o HellaSwag.
- Pruebas de cuantizacion y despliegue en entornos embebidos: con 9,4 M de parametros y un repo de 0,1 GB, es adecuado para experimentar con cuantizacion y despliegue en hardware muy limitado (aunque no se documentan formatos de cuantizacion).
- Educacion y demostraciones: permite ilustrar el comportamiento de un transformer decoder-only completo sin requerir recursos de computo significativos.
- Investigacion sobre alucinacion en modelos muy pequenos: util para estudiar los limites de fidelidad factual en SLM con contextos cortos y vocabularios reducidos.

## Benchmarks y rendimiento

Resultados publicados en el Open SLM Leaderboard segun la model card:

| Benchmark | Acc Norm (%) |
|---|---|
| HellaSwag | 27,46 |
| PIQA | 61,53 |
| ARC-Easy | 30,05 |
| ARC-Challenge | 22,86 |
| ArithMark3 | 32,10 |
| Open SLM Official Int Index | 9,55 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (9,4 M de parametros en fp32 ocupan aproximadamente 38 MB de pesos); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual y en la mayoria de CPUs.
- Opciones de despliegue: al ser un repo PyTorch sin formato GGUF documentado, el despliegue requeriria cargar los pesos con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de pruebas: la propia model card lo describe como "a test model", por lo que no esta pensado para uso en produccion.
- Rendimiento muy bajo: un indice oficial de 9,55 y precisiones de 22-61 % en los benchmarks de sentido comun indican una calidad de generacion limitada.
- Contexto muy corto: 512 tokens restringen drasticamente las tareas multi-turno o de documento largo.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: elevado, como corresponde a un modelo de 9,4 M de parametros; no debe usarse para generar informacion factual sin verificacion.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre wikihow y datasets de pruebas, puede reflejar sesgos de esas fuentes.
- Licencia apache-2.0: permite uso comercial, pero la calidad del modelo hace desaconsejable dicho uso.
- Sin datos de cuantizacion ni de formatos de despliegue: la integracion en pipelines de produccion requeriria trabajo adicional no documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArrowLabs/AresTest1.1-9.5M
- Dataset ArrowLabs/TestV13: https://huggingface.co/datasets/ArrowLabs/TestV13
- Dataset MoreThought/PerfectWikihow: https://huggingface.co/datasets/MoreThought/PerfectWikihow
