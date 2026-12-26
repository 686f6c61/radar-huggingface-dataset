# Ash-Eriga/Qwen4-35B-A3B-Thinkingless-GGUF

## Resumen

Qwen4-35B-A3B-Thinkingless (GGUF) es la exportacion cuantizada en formato GGUF del modelo `Ash-Eriga/Qwen4-35B-A3B-Thinkingless`, una variante fusionada y sin entrenamiento adicional ("Weight-Space Programming") de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario Ash-Eriga en Hugging Face el 23 de diciembre de 2026, con licencia Apache 2.0 y 7005 descargas acumuladas hasta la fecha de la consulta.

El modelo es un MoE (Mixture of Experts) multimodal de tipo image-text-to-text: los metadatos del Hub declaran 55.518.065.792 parametros totales en el checkpoint base, aunque el nombre comercial indica 35B-A3B (35.000 millones totales y 3.000 millones activos por token segun la nomenclatura habitual de Qwen). La caracteristica diferencial de esta variante es el sufijo "Thinkingless": elimina el modo de razonamiento explicito del modelo original, de modo que las respuestas se generan directamente sin bloque de pensamiento.

Su relevancia practica radica en que el repositorio ofrece un abanico completo de cuantizaciones (desde IQ3_XS de 24,4 GiB hasta Q8_0 de 55,0 GiB) mas un proyector multimodal `mmproj` en BF16, lo que permite ejecutar el modelo con llama.cpp en GPUs de consumo y en servidores sin necesidad de pesos BF16 completos. El repo ocupa 395,7 GB en total por acumular las once variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B segun la nomenclatura "A3B" del nombre del modelo; no confirmado en la model card |
| Longitud de contexto | no disponible (la model card remite al modelo base para benchmarks a 64k) |
| Tipos de cuantizacion | IQ3_XS, IQ3_M, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mas proyector vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE de la familia Qwen4, en concreto la variante 35B-A3B, y el pipeline declarado en el Hub es image-text-to-text, lo que confirma capacidades multimodales de vision. La variante "Thinkingless" procede de un proceso de fusion ("merged, zero-training Weight-Space Programming") aplicado sobre `Qwen/Qwen4-35B-A3B`: no se ha realizado entrenamiento adicional, sino una modificacion en el espacio de pesos del modelo original para desactivar el modo de razonamiento prolongado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

En el plano de la cuantizacion, las variantes IQ3_XS (24,4 GiB) e IQ3_M (25,3 GiB) se han calibrado con la importance matrix conversacional `calibration-v6` (`Qwen4-35B-A3B-imatrix.gguf`) procedente de `bartowski/Qwen4-35B-A3B-GGUF`, con credito a bartowski, kalomaze y Dampf. El uso recomendado en llama.cpp es `llama-server` con `--mmproj` cargando el proyector BF16 y `--reasoning-format deepseek`, mas los parametros de muestreo `--temp 1.0 --top-p 0.95 --top-k 20`.

## Capacidades

- Generacion de texto conversacional multirronda; el pipeline es image-text-to-text y la model card la describe como conversacional.
- Procesamiento multimodal de imagenes: el repositorio incluye el proyector `mmproj-Qwen4-35B-A3B-Thinkingless-BF16.gguf` (0,8 GiB) necesario para entrada de imagen.
- Inferencia sin modo de razonamiento explicito (variante Thinkingless): el modelo responde directamente, lo que reduce tokens generados y latencia frente al modelo base con razonamiento.
- Ejecutable en llama.cpp con soporte de `--reasoning-format deepseek`, lo que permite seguir usando el formateo de razonamiento del backend si se necesita.
- Razonamiento y codigo: la model card remite a benchmarks GPQA-Diamond y LiveCodeBench v6 del modelo base, lo que indica que se evalua en razonamiento cientifico y generacion de codigo (los valores concretos no estan en el repositorio GGUF).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el Hub no declara idiomas.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multirronda sin bloques de razonamiento intermedios, lo que reduce la latencia percibida por el usuario y el coste de tokens de salida; la cuantizacion Q4_K_M (33,1 GiB) es suficiente para servir en una GPU unica de 48 GB.
- Asistentes con entrada de imagen: el proyector `mmproj` BF16 permite pasar capturas de pantalla, documentos escaneados o fotos junto al prompt; encaja en flujos de soporte técnico o extraccion de informacion de documentos.
- Generacion de codigo en entornos locales: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en estaciones de trabajo con llama-server y exponer una API compatible con OpenAI para completado de codigo.
- Razonamiento cientifico y tecnico: la model card referencia resultados en GPQA-Diamond, por lo que el modelo es candidato para consultas de dominio STEM donde se prefiere respuesta directa frente a cadenas de pensamiento largas.
- Despliegue en hardware limitado: la variante IQ3_XS (24,4 GiB) permite ejecutar un MoE de 55.518 millones de parametros totales en GPUs de consumo con 24 GB de VRAM mediante offload parcial o en GPUs de 32 GB, algo inviable con el checkpoint BF16.
- Procesamiento por lotes sin supervisión: la variante Q8_0 (55,0 GiB) sirve para tareas offline de clasificacion, resumen o generacion masiva en servidores con A100/H100, donde la cercania a la precision de referencia es prioritaria.
- Evaluacion comparativa de variantes "thinkingless": util para investigadores que quieran medir la perdida de calidad al eliminar el razonamiento respecto a `Qwen/Qwen4-35B-A3B`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los benchmarks GPQA-Diamond (64k) y LiveCodeBench v6 del modelo base `Ash-Eriga/Qwen4-35B-A3B-Thinkingless`, pero los valores numericos no figuran en el repositorio GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): entre 24,4 GiB (IQ3_XS) y 55,0 GiB (Q8_0), segun la cuantizacion elegida; Q4_K_M es la recomendada por el autor con 33,1 GiB.
- Proyector de vision: 0,8 GiB adicionales en BF16 si se usa entrada de imagen.
- KV cache y contexto: no cuantificada en la informacion disponible; el tamaño de KV cache depende de la longitud de contexto efectiva del modelo base (la model card menciona 64k), por lo que a contexto largo habra que sumar varios GiB o usar cuantizacion de cache.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para Q8_0 y Q6_K; A6000, RTX 4090/5090 (24 GB) o GPU con 32 GB para IQ3_XS e IQ3_M con offload parcial.
- Cabe en consumer GPU: IQ3_XS (24,4 GiB) e IQ3_M (25,3 GiB) estan al limite de una RTX 4090 de 24 GB; Q4_K_M (33,1 GiB) no cabe en 24 GB y requiere 48 GB o reparto de capas con CPU/SSD.
- Opciones de despliegue: llama.cpp (`llama-server` segun la model card), Ollama y otros frontends compatibles con GGUF; el repositorio no menciona vLLM ni TGI, que trabajarian mejor con safetensors del modelo base.
- Latencia y throughput estimados: no disponibles; al ser un MoE con ~3B parametros activos, el coste de computo por token seria propio de un modelo de 3B, pero no hay cifras medidas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ash-Eriga/Qwen4-35B-A3B-Thinkingless-GGUF | 55.518M totales (~3B activos) | no disponible | GGUF (11 cuantizaciones) | Apache 2.0 | Variante sin modo de razonamiento |
| Ash-Eriga/Qwen4-35B-A3B-Thinkingless | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base de esta exportacion |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Modelo original de la familia Qwen4 |
| bartowski/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | no disponible | GGUF del modelo sin el ajuste "Thinkingless"; fuente de la importance matrix |

No se dispone de datos de parametros ni de benchmarks de las alternativas dentro de la informacion proporcionada, por lo que la comparativa se limita a licencia, formato y relacion de derivacion.

## Limitaciones y advertencias

- El proceso "zero-training" de fuse de pesos no esta documentado en detalle en la model card; no hay garantias publicadas de conservacion de capacidades respecto al modelo original.
- Eliminar el modo de razonamiento (Thinkingless) puede degradar el rendimiento en tareas que requieren cadenas de deduccion largas, como GPQA-Diamond o LiveCodeBench, sin que haya numeros publicados que cuantifiquen la perdida.
- No se declaran idiomas soportados en el Hub; el rendimiento fuera del ingles y del chino (idiomas tipicos de la familia Qwen) es desconocido.
- Riesgo de alucinacion: no hay evaluaciones de seguridad o factualidad publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La cuantizacion a 3 bits (IQ3_XS, IQ3_M, Q3_K_S) puede degradar de forma apreciable la calidad en tareas sensibles; el autor recomienda Q4_K_M como cuantizacion de uso general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4; conviene verificar las condiciones del modelo original antes de produccion.
- El repo ocupa 395,7 GB: la descarga selectiva de un solo GGUF es imprescindible.
- La etiqueta `endpoints_compatible` aparece en los tags, pero no se detallan las condiciones de servicio gestionado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless-GGUF
- Modelo base (BF16): https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless
- GGUF del modelo original y fuente de la importance matrix: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Modelo original de la familia Qwen4: `Qwen/Qwen4-35B-A3B` (referenciado en la model card, sin URL directa en la informacion disponible)
