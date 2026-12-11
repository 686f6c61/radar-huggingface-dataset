# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantización del modelo multimodal Qwen3.5-4B de Qwen Team, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El trabajo lo publica el usuario hletrd bajo el paraguas de Xylolabs, mediante la herramienta tensix-bfp-gptq, y su objetivo es ofrecer pesos ya empaquetados en el formato de bloque flotante nativo de los NPU de Tenstorrent (bfloat4_b y bfloat8_b), evitando al usuario la conversión manual de cada tensor.

El modelo base es un transformer multimodal de tipo image-text-to-text con 5.295.564.288 parámetros reales (algo más de los 4B nominales, probablemente por el codificador visual y los módulos auxiliares). La cuantización afecta a las capas de atención, DeltaNet y MLP, mientras que el resto de tensores se mantienen en bf16 o float32. Se ofrecen cuatro carpetas: bfp4, bfp4-packed, bfp8 y bfp8-packed, con distintos compromisos entre tamaño en disco y fidelidad respecto al modelo en BF16.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones públicas orientadas a hardware Tenstorrent, un ecosistema emergente frente a las GPU de NVIDIA o AMD; por otro, incluye métricas de divergencia KL frente a BF16 medidas sobre 16.312 posiciones de texto en inglés y coreano, lo que permite evaluar la pérdida de calidad de forma cuantitativa y no solo cualitativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet; detalles completos de la arquitectura del modelo base no disponibles |
| Parámetros totales | 5.295.564.288 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el demo de Tenstorrent menciona variantes de 128 y 128k tokens, sin confirmar el máximo oficial) |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención, DeltaNet y MLP; resto en bf16/float32; versiones empaquetadas en tiles Tensix |
| Idiomas soportados | No disponibles oficialmente; las evaluaciones KL cubren inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas bfp4/bfp8 con tensores en cuadrícula y bfp4-packed/bfp8-packed con bytes de tiles Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5, presentada por Qwen Team en febrero de 2026 bajo el lema "Towards Native Multimodal Agents". La model card de esta cuantización no detalla la arquitectura interna del base, pero sí revela que contiene capas de atención, capas DeltaNet (un mecanismo de estado recurrente lineal que Qwen ha incorporado en generaciones recientes) y bloques MLP. El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa imágenes además de texto.

El proceso de cuantización lo realiza la herramienta tensix-bfp-gptq de Xylolabs, que convierte los pesos a los formatos de bloque flotante bfloat4_b y bfloat8_b propios de la unidad Tensix. No se han publicado datos sobre el dataset de calibración más allá de la evaluación KL, ni sobre si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el empaquetado en tiles Tensix (carpetas -packed), que almacena los pesos en el diseño de memoria nativo del NPU y permite cargarlos directamente con tensix-runner, eliminando la conversión en tiempo de carga.

## Capacidades

- Generación de texto y razonamiento conversacional, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que habilita tareas de descripción de imágenes, VQA y extracción de información visual.
- Soporte de plantilla de chat (chat template) verificado en las evaluaciones KL, tanto en texto plano como con formato de conversación.
- Capacidades multilingües: el modelo base Qwen es multilingüe por diseño, aunque la única evidencia publicada en esta ficha es la evaluación sobre inglés y coreano.
- Ejecución sobre hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn, además del uso estándar con transformers en GPU.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (thinking mode) para esta variante cuantizada.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: el formato bfp4-packed permite cargar los pesos directamente en Wormhole o Blackhole sin conversión previa, lo que reduce el tiempo de arranque y simplifica la puesta en producción en infraestructura no-NVIDIA.
- Inferencia multimodal en el borde o en servidores de bajo consumo: con 3,28 GB en bfp4, el modelo cabe en aceleradores con poca memoria y permite tareas de captioning o VQA en entornos con restricciones energéticas.
- Evaluación comparativa de cuantizaciones: las métricas KL publicadas (0,04447 en BFP4 y 0,00084 en BFP8) permiten a un equipo de investigación decidir qué formato usar según su tolerancia a la pérdida de fidelidad.
- Prototipado de agentes multimodales: al ser image-text-to-text, sirve para construir asistentes que reciben capturas de pantalla o documentos escaneados y responden en lenguaje natural, siempre que se valide el soporte de tool calling en el base.
- Investigación en eficiencia de hardware: el repositorio incluye scripts pack_tensix.py y verify_grid.py que permiten reproducir el empaquetado y verificar tensor a tensor la equivalencia, útil para estudiar el impacto del formato de bloque flotante.
- Fine-tuning o adaptación posterior sobre los pesos bfp8: al conservar mayor fidelidad (KL 0,00084), la variante bfp8 es la más adecuada si se planea reentrenar o ajustar el modelo antes de desplegarlo en Tensix.

## Benchmarks y rendimiento

La model card solo publica divergencia KL respecto a BF16, no resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4/ | Atención, DeltaNet y MLP en bfloat4_b; resto bf16/float32 | 3,281 | 0,04447 |
| bfp4-packed/ | Igual que bfp4/, almacenado en tiles Tensix | 5,474 | 0,04447 |
| bfp8/ | Atención, DeltaNet y MLP en bfloat8_b; resto bf16/float32 | 5,065 | 0,00084 |
| bfp8-packed/ | Igual que bfp8/, almacenado en tiles Tensix | 7,258 | 0,00084 |

La KL se mide sobre 16.312 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma oficial; como referencia, el repo completo ocupa 24,8 GB, pero cada carpeta individual va de 3,28 GB (bfp4) a 7,26 GB (bfp8-packed), más los tensores en bf16/float32 no cuantizados.
- GPU recomendadas: no especificadas por el autor; el uso con transformers y device_map="auto" sugiere que puede ejecutarse en GPU con suficiente memoria, pero no se confirma compatibilidad óptima con A100, H100 o RTX 4090.
- Hardware objetivo principal: NPU Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 y el runner tensix-runner (commit 1cd8d64 o posterior).
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de las carpetas empaquetadas sugiere que bfp4 podría caber en GPUs de 8-12 GB, pero no hay validación publicada.
- Opciones de despliegue: transformers (con dtype bfloat16 y device_map auto), tt-metal/ttnn para Tensix, y los scripts pack_tensix.py y verify_grid.py del propio repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | 5.295.564.288 | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 180 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B nominales | No disponible | BF16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. GGUF Q4_K_M) | ~4B | No disponible | Q4_K_M y otras | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en tareas entre estas variantes; la única comparación publicada es la KL frente a BF16 y el límite de 1,5 veces la KL de Q4_K_M.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, notablemente superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene usar bfp8.
- La evaluación KL solo cubre inglés y coreano; el comportamiento en castellano u otros idiomas no está validado.
- No se publican resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no se puede afirmar el rendimiento real en razonamiento, código o matemáticas.
- El modelo está optimizado para hardware Tenstorrent; fuera de ese ecosistema, el uso con transformers puede no aprovechar el formato de bloque flotante y requerir conversión.
- Riesgo de alucinación inherente al modelo base Qwen3.5-4B, no cuantificado en esta ficha.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- Las carpetas -packed requieren tensix-runner en la versión indicada o posterior; versiones anteriores pueden no cargarlas correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Repositorio hermano (BFP8): https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
