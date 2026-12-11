# dofwa/Qwen4-35B-A3B-SC117-Abliterated-Seppia-GGUF

## Resumen

Qwen4-35B-A3B-SC117-Abliterated-Seppia es una derivación en formato GGUF del checkpoint abliterado SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO, a su vez basado en el modelo Qwen4-35B-A3B publicado por Alibaba Qwen. La variante la mantiene el usuario dofwa y está optimizada para su ejecución en Seppia, un runtime de inferencia de sfumato-ai. El modelo conserva la arquitectura MoE del original (35B parámetros totales, 3B activos por token) y añade el pipeline de cuantización GSQ-RCO con tabla n-gram y pesos MTP para decodificación especulativa.

El interés de esta ficha es doble. Por un lado, documenta un caso concreto de reempaquetado de un modelo abliterado (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) para un motor de inferencia específico. Por otro, muestra el ecosistema de cuantizaciones híbridas que combina codificaciones IQ3_XXS con expertos enrutados en Q4_K, manteniendo los pesos MTP nativos. El resultado es un artefacto de 21,5 GB pensado para servir con contexto largo (131 072 tokens) y entrada de imagen mediante proyector multimodal.

La relevancia es limitada pero instructiva: no es un modelo nuevo, sino una receta de despliegue reproducible sobre un L4 de Google Colab, con instrucciones explícitas de descarga, enlace simbólico de shards y flags de Seppia. Para desarrolladores que quieran evaluar el comportamiento de un MoE abliterado en producción con presupuesto de VRAM ajustado, este repositorio ofrece un punto de partida concreto, aunque con cero descargas y escasa validación comunitaria en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con pesos MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35B (heredado de Qwen4-35B-A3B) |
| Parametros activos | 3B por token (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 131 072 tokens (flag `--ctx 131072` en la receta de Seppia) |
| Tipos de cuantizacion | IQ3_XXS en el checkpoint origen; 120 tensores de expertos enrutados reconvertidos a Q4_K; tabla n-gram en BF16; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards divididos en `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El checkpoint original incorpora pesos MTP (multi-token prediction), que Seppia aprovecha como drafter para decodificación especulativa mediante el flag `--drafter mtp`. La cuantización GSQ-RCO del checkpoint intermedio añade una tabla n-gram en BF16 que actúa como componente auxiliar; en esta derivación se enlaza simbólicamente desde el repositorio ISTA-DASLab para compartirla entre ambas ramas.

El proceso de esta variante concreta consistió en tomar el checkpoint IQ3_XXS publicado por SC117 y reconvertir 120 tensores de expertos enrutados a Q4_K con llama.cpp build b13024, preservando el resto de codificaciones y los pesos MTP nativos. El autor advierte explícitamente de que recuantizar los expertos puede alterar las salidas del modelo. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO; tampoco se detalla el procedimiento de abliteración aplicado por SC117 más allá de la referencia al checkpoint fuente. La receta de ejecución probada usa Seppia v0.6.4 sobre una NVIDIA L4 en Google Colab, con `--quant kv=seal2`, `--embed-host` y `--vram-budget auto`.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Razonamiento multi-paso y conversación multi-turno gracias a la ventana de 131 072 tokens.
- Entrada de imagen mediante proyector multimodal (`mmproj-Qwen4-35B-A3B-BF16.gguf`), que se pasa a Seppia con el flag `--vision`.
- Decodificación especulativa nativa mediante los pesos MTP preservados.
- Soporte de cuantización de caché KV con el esquema `seal2` de Seppia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Al ser una variante abliterada, se espera una reducción de las respuestas de rechazo, aunque el alcance exacto no está documentado en la model card.

## Casos de uso

- Despliegue en hardware modesto con presupuesto de VRAM ajustado: la combinación de 3B parámetros activos y cuantización IQ3_XXS/Q4_K permite servir un MoE de 35B en una única GPU L4 (24 GB), como demuestra la receta probada en Colab. Adecuado para prototipos y entornos de evaluación.
- Procesamiento de documentos largos con contexto de 131 072 tokens: útil para resumir contratos, informes técnicos o expedientes completos sin truncar, aprovechando la ventana extendida y la cuantización de caché KV para contener el consumo de memoria.
- Asistencia multimodal ligera: con el proyector `mmproj` se pueden enviar imágenes junto a texto para tareas de descripción, extracción de datos de capturas o preguntas sobre diagramas, en un único endpoint servido por Seppia.
- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento en dominios sensibles, comparándolo con el Qwen4-35B-A3B original.
- Generación aumentada por recuperación (RAG) con contexto largo: los 131k tokens permiten inyectar muchos fragmentos recuperados en un solo prompt, y la tabla n-gram compartida acelera la decodificación en dominios con vocabulario repetitivo.
- Servicio de inferencia autoalojado con Seppia: la receta incluye descarga, enlace simbólico de shards y flags de arranque, lo que facilita reproducir el entorno en otras máquinas con GPU NVIDIA y presupuesto de VRAM limitado.
- Evaluación comparativa de cuantizaciones: al preservar MTP y mezclar IQ3_XXS con Q4_K en expertos, sirve para medir la degradación de calidad frente al checkpoint BF16 de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,5 GB, de los cuales el shard 1 contiene los pesos cuantizados y el shard 2 es la tabla n-gram BF16 compartida. El checkpoint probado se ejecutó en una NVIDIA L4 de 24 GB con `--vram-budget auto`, lo que sugiere que cabe en GPUs de 24 GB con contexto moderado.
- GPUs recomendadas: NVIDIA L4 (validada en la receta), A100 40/80 GB, H100 para contexto completo de 131k sin recortes; RTX 4090 (24 GB) como opción consumer de gama alta.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 16 GB con contexto reducido y cuantización de caché KV agresiva, aunque no está verificado en la información disponible.
- Opciones de despliegue: Seppia v0.6.4 (runtime objetivo, con soporte de `--drafter mtp`, `--vision` y `--quant kv=seal2`). Otros motores compatibles con GGUF (llama.cpp, Ollama) no están documentados para esta variante y podrían no interpretar la tabla n-gram ni los pesos MTP.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP debería reducir la latencia frente a decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dofwa/Qwen4-35B-A3B-SC117-Abliterated-Seppia-GGUF | 35B totales / 3B activos | 131 072 | Apache 2.0 | GGUF (IQ3_XXS + Q4_K expertos) | Variante abliterada empaquetada para Seppia, con MTP y vision |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (IQ3_XXS) | Checkpoint fuente, sin recuantizar expertos |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (BF16 n-gram) | Cuantización GSQ-RCO original, sin abliterar |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base alineado de Alibaba Qwen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La recuantización de 120 tensores de expertos a Q4_K puede alterar las salidas respecto al checkpoint IQ3_XXS de origen; el propio autor lo advierte.
- Al ser una variante abliterada, el comportamiento en dominios sensibles puede desviarse del modelo alineado original; no hay evaluación publicada del alcance de esta desviación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta derivación.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equivalente al del Qwen4 original.
- La receta de ejecución depende de Seppia v0.6.4 y de un enlace simbólico manual para el shard 2; otros motores GGUF pueden no cargar correctamente la tabla n-gram ni los pesos MTP.
- Solo se ha validado en una NVIDIA L4 en Google Colab; el rendimiento en otras GPUs o con contexto completo de 131k no está verificado.
- El repositorio tiene cero descargas y un único like en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de derivaciones (Qwen4 original, GSQ-RCO, abliteración, recuantización) conviene revisarse en cada eslabón antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dofwa/Qwen4-35B-A3B-SC117-Abliterated-Seppia-GGUF
- Checkpoint fuente (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Cuantización GSQ-RCO original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram BF16 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5ad37d0645bfce69cab202c1077fad1243e25bed/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- Runtime Seppia: https://github.com/sfumato-ai/seppia
