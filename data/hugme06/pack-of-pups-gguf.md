# Hugme06/Pack-of-Pups-GGUF

## Resumen

Pack-of-Pups-GGUF es una cuantización en formato GGUF del modelo LoyalAI/Pack-of-Pups, un ajuste fino ternario de Qwen/Qwen4-35B-A3B desarrollado por Loyal sobre la base del modelo MoE de Qwen. El repositorio, publicado por Hugme06, convierte el empaquetado propietario original (pensado para desempaquetarse a 16 bits en vLLM) en un GGUF estándar ejecutable con builds de llama.cpp que soportan Qwen 4 (`qwen4exp`), sin necesidad de kernels nuevos.

El modelo tiene 55.518.065.792 parámetros totales según los metadatos del Hub, con arquitectura MoE y pesos ternarios en los expertos enrutados. La cuantización Q2_K aplicada a los expertos (32.2B de pesos) mantiene una divergencia KL media de 0.0094 frente a expertos Q8_0 casi exactos en una porción de 4 capas, lo que indica una degradación controlada. El repositorio ocupa 18.6 GB y se distribuye en 4 splits GGUF.

Su relevancia radica en hacer accesible un modelo MoE ternario de gran tamaño en entornos de inferencia locales con llama.cpp, con soporte declarado de tool-use y razonamiento, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención lineal fusionada y hyper-connections, según los tensores mencionados en la model card) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (expertos enrutados), PTQ1_0 (tabla n-gram), Q8_0 (atención, expertos compartidos, embeddings, cabeza), F32 (norms, convs, hyper-connection rows) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 splits: `Pack-of-Pups-Q2_K-0000N-of-00004.gguf`) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un MoE de Qwen, sobre el que LoyalAI aplicó un ajuste fino ternario. La model card menciona tensores de atención lineal fusionada y hyper-connections en la capa 0, además de una tabla n-gram de 20.5B entradas almacenada en tipo `PTQ1_0`. Los expertos enrutados (32.2B de pesos) estaban originalmente en `PTQ1_S` con base rotada por Hadamard; en esta conversión se decodifican, se des-rotan con los vectores de signo de Loyal y una Hadamard de bloque 512 (`unpack.py`), y se almacenan en `Q2_K` estándar.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que no hay cabeza MTP ni torre de visión, igual que en la release de Loyal. La verificación de la conversión se realizó comparando filas muestreadas del repack fuente contra los archivos originales de Loyal (expertos de capas 0 y 21, embeddings, tensores de atención lineal y hyper-connection de la capa 0, y filas n-gram de los shards 0, 1, 77 y 127), con resultados exactos.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento, según los tags `reasoning` del repositorio.
- Uso de herramientas (tool-use / function calling), según el tag `tool-use`.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Capacidades especiales: pesos ternarios en los expertos enrutados; sin torre de visión ni cabeza MTP.

## Casos de uso

- Inferencia local con llama.cpp: el GGUF está pensado para builds que soportan Qwen 4 (`qwen4exp`), lo que permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter, usando los 4 splits con `Pack-of-Pups-Q2_K-0000N-of-00004.gguf` como primer archivo.
- Asistentes conversacionales con tool calling: el tag `tool-use` indica soporte de llamadas a funciones, adecuado para integrar el modelo en flujos de atención al cliente o automatización de tareas con APIs externas.
- Razonamiento asistido en entornos con recursos limitados: la cuantización Q2_K de los expertos reduce el peso de los 32.2B de parámetros enrutados, permitiendo desplegar un MoE grande en hardware consumer.
- Evaluación y benchmarking de modelos ternarios: el repositorio documenta la metodología de des-rotación y las comprobaciones de KLD, útil para investigadores que quieran reproducir o comparar cuantizaciones ternarias.
- Prototipado de pipelines de agentes: al ser compatible con endpoints (`endpoints_compatible` en los tags), puede servirse detrás de una API compatible con OpenAI para pruebas de integración.
- Investigación sobre cuantización de MoE: la comparación Q2_K frente a Q8_0 (KLD 0.0094 vs 0.118 en el control sin des-rotación) sirve como referencia para estudiar el impacto de la cuantización en expertos enrutados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la divergencia KL media de 0.0094 (Q2_K frente a expertos Q8_0 casi exactos en una porción de 4 capas, medida con `--kl-divergence` de llama.cpp), frente a 0.118 para un control que omite la des-rotación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18.6 GB en disco; la VRAM necesaria será del orden de esa cifra más la sobrecarga de contexto y KV cache, no disponible con precisión.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: el tamaño de 18.6 GB sugiere que puede caber en GPUs consumer de 24 GB (por ejemplo, RTX 4090), aunque no está confirmado en la model card.
- Opciones de despliegue: llama.cpp con builds que soporten Qwen 4 (`qwen4exp`) y el tipo `PTQ1_0` de PrismML para la tabla n-gram. No se menciona soporte de vLLM, Ollama ni TGI para este GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hugme06/Pack-of-Pups-GGUF | 55.5B totales | no disponible | Apache 2.0 | GGUF Q2_K | Cuantización estándar para llama.cpp |
| LoyalAI/Pack-of-Pups | no disponible | no disponible | Apache 2.0 | Pack propietario (16 bits para vLLM) | Release original de Loyal |
| DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF | no disponible | no disponible | no disponible | GGUF PTQ1_S | Repack bit-exacto que requiere runtime parcheado |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | Apache 2.0 | no disponible | Modelo base de Qwen |

## Limitaciones y advertencias

- La model card advierte de que el modelo puede dar fechas, cifras y atribuciones incorrectas; conviene verificar afirmaciones concretas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que lo cuantifiquen.
- Idiomas soportados: no disponible; el campo de idiomas del Hub está vacío.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada de la release de Loyal y del modelo base de Qwen.
- Requiere un runtime de llama.cpp con soporte de Qwen 4 (`qwen4exp`) y del tipo ternario `PTQ1_0` de PrismML para la tabla n-gram; sin esas piezas el modelo no carga correctamente.
- La cuantización Q2_K de los expertos introduce pérdida de precisión (KLD 0.0094 en la porción evaluada), que puede afectar a tareas sensibles a la exactitud numérica.
- No incluye torre de visión ni cabeza MTP, por lo que no hay capacidades multimodales ni de decodificación especulativa integrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hugme06/Pack-of-Pups-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Repack fuente: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
