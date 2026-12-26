# guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet

## Resumen
Kimi-K3.1-Pro-OBLITERATED-bitnet es una conversión posterior al entrenamiento (PTQ, post-training quantization) a pesos ternarios {-1, 0, +1} al estilo BitNet b1.58 del modelo OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, publicada por el usuario guardiancc en Hugging Face el 23 de diciembre de 2026. El repositorio pesa 1122,5 GB y declara 559,34 mil millones de parámetros totales en los metadatos del Hub, lo que lo sitúa en la categoría de modelos de razonamiento de gran escala.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de cuantización ternaria agresiva (1,58 bits por peso, empaquetado `tq1` con 1,6 bits por peso y escalas fp16 por grupo de 128 columnas) aplicada a un modelo de más de medio billón de parámetros; por otro, advierte de que el resultado es un artefacto de investigación sin runtime operativo, ya que no existe todavía soporte de esta arquitectura y formato en bitnet.cpp ni en llama.cpp.

La conversión solo ternariza los expertos enrutados (w1/w2/w3) y las capas lineales densas en bf16; el resto de tensores se copian del modelo original en bf16/f32. La model card indica explícitamente que no hubo reentrenamiento tras la cuantización, por lo que la degradación de calidad no está caracterizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (etiqueta `kimi_k31`, `custom_code`); expertos enrutados y lineales densas ternarizados |
| Parametros totales | 559.344.300.800 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria {-1, 0, +1} estilo BitNet b1.58, empaquetado `tq1` (1,6 bit/peso) con escala fp16 absmean por grupo de 128 columnas, refinada con Lloyd; resto de tensores en bf16/f32; etiqueta adicional "8-bit" en los tags del Hub |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors por shards (con `__metadata__.ternary_shapes` en la cabecera de cada shard) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, identificada en el Hub con el tipo `kimi_k31` y requerimiento de `custom_code`. La conversión aplica cuantización ternaria posterior al entrenamiento sobre los expertos enrutados (pesos w1, w2 y w3) y sobre las capas lineales densas bf16, con escalas de magnitud media absoluta (absmean) por grupo de 128 columnas y un refinado posterior mediante cuantización de Lloyd. El empaquetado `tq1` ocupa 1,6 bits por peso. Los tensores restantes se conservan en bf16 o f32 copiados del original.

No consta en la información disponible ningún dato sobre el corpus de entrenamiento, el número de tokens, el proceso de alineación (RLHF/DPO) ni sobre la existencia de etapa de destilación o decodificación especulativa. Tampoco consta el número de parámetros activos por token ni la ventana de contexto, a pesar de tratarse de una arquitectura con mezcla de expertos. La model card incluye una función de dequantización de referencia, `dequant_ternary()`, dentro del script `stream_quantize_hf.py`, y documenta las formas originales de cada tensor en la clave `__metadata__.ternary_shapes` de la cabecera de cada shard.

## Capacidades
- Generación de texto y razonamiento multi-paso, heredados del modelo base (no verificados tras la cuantización).
- Procesamiento de código y matemáticas, presumiblemente conservado del base al no ternarizarse las capas de normalización ni los tensores residuales.
- Soporte de tool calling y function calling: no disponible en la documentación del artefacto.
- Capacidad de agente y razonamiento multi-paso: no disponible; la model card no describe plantillas de prompt ni protocolo de uso.
- Capacidades multilingües: no disponibles; el Hub no declara idiomas.
- Modo de razonamiento con etiquetas think: no documentado para este artefacto.
- Uso práctico inmediato: limitado, porque no existe runtime compatible para esta combinación de arquitectura y formato ternario.

## Casos de uso
- Investigación en cuantización extrema: el repositorio sirve como referencia reproducible de PTQ ternaria sobre un MoE de 559B, con escalas por grupo y refinado de Lloyd, para estudiar la pérdida de calidad sin reentrenamiento.
- Desarrollo de kernels y runtimes: los datos `ternary_shapes` y el empaquetado `tq1` permiten implementar y validar rutinas de desempaquetado (`dequant_ternary()`) y kernels ternarios en bitnet.cpp, llama.cpp o backends propios.
- Validación de esquemas de compresión para modelos de frontera: útil para equipos que evalúan si unMoE de medio billón de parámetros puede reducir su huella por debajo de los 2 bits por peso sin reentrenar.
- Estudio comparativo de formatos: el artefacto permite contrastar el formato `tq1` (1,6 bit/peso con escala fp16 por 128 columnas) frente a alternativas como GGUF Q2_K o AWQ, midiendo tamaño de disco y velocidad de carga.
- Reproducibilidad de conversiones: el script `stream_quantize_hf.py` puede reutilizarse para aplicar el mismo pipeline a otros checkpoints con arquitectura similar.
- Docencia y publicaciones: sirve como ejemplo didáctico de qué formato de bitnet-style aplica a expertos enrutados y qué tensores conviene dejar en alta precisión.
- No es un caso de uso el despliegue en producción: sin runtime operativo, el modelo no puede servirse hoy en vLLM, TGI, Ollama ni llama.cpp.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en el formato publicado: los pesos completos suman 1122,5 GB en el repositorio; con el empaquetado `tq1` de 1,6 bits/peso, los expertos ternarizados ocupan aproximadamente 112 GB (559B × 1,6 / 8), pero los tensores no ternarizados en bf16/f32 y las escalas fp16 incrementan la huella real muy por encima de esa cifra.
- GPU recomendadas: no disponible. Un modelo de este tamaño en bf16 requeriría un clúster multi-GPU (8×H100 80 GB o similar) para caber en memoria; no hay datos de despliegue en el formato ternario.
- GPU de consumo (RTX 4090, 3090, etc.): no cabe; los pesos empaquetados superan con holgura los 24 GB de una RTX 4090.
- Opciones de despliegue: la model card advierte de que no existe runtime (bitnet.cpp ni llama.cpp) que soporte esta arquitectura en este formato. vLLM, TGI y Ollama tampoco constan como compatibles.
- Latencia y throughput: no disponibles. No hay medidas publicadas de tokens/s ni de tiempo de carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet | 559,34B totales | no disponible | Ternaria `tq1` (1,6 bit/peso), bf16 residual | no disponible | No soportado (bitnet.cpp/llama.cpp no) | Hugging Face, 1044 descargas |
| OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED (base) | no disponible en esta ficha | no disponible | bf16/f32 | no disponible | Sujeto a `custom_code` | Hugging Face |
| BitNet b1.58 (modelos de referencia 2B/3B) | 2-3B | 4K-8K según versión | Ternaria nativa entrenada desde cero | MIT (según versión) | bitnet.cpp, llama.cpp | Hugging Face, Microsoft |
| Llama-3.x 405B (referencia bf16) | 405B | 128K | bf16, GGUF, AWQ, etc. | Llama Community License | vLLM, TGI, llama.cpp | Amplia |

La comparación tiene un límite importante: los modelos BitNet publicados por Microsoft están entrenados desde cero con pesos ternarios y tienen 2-3 mil millones de parámetros, mientras que este artefacto es un PTQ que no reentrena y que parte de un MoE de 559B. La ganancia real de compresión frente al base depende de qué fracción de los 559B corresponde a expertos enrutados, dato no disponible.

## Limitaciones y advertencias
- Ausencia de reentrenamiento: la model card reconoce que es un PTQ sin retreino, por lo que se espera degradación de calidad, aunque no se ha medido ni publicado.
- Sin runtime operativo: no existe soporte para la arquitectura `kimi_k31` en el formato `tq1` en bitnet.cpp, llama.cpp ni otros motores, lo que impide ejecutar el modelo hoy sin implementar previamente el kernel.
- Dependencia de código personalizado: el modelo requiere `trust_remote_code=True` y una función `dequant_ternary()` para reconstruir los pesos, lo que añade una superficie de ataque y riesgo de mantenimiento.
- Licencia no especificada: el Hub no declara licencia. No puede asumirse uso comercial; debe consultarse el repositorio del modelo base OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED y la licencia original de Kimi antes de cualquier despliegue.
- Idiomas no declarados: no hay confirmación de cobertura multilingüe.
- Alucinación y sesgos: no hay evaluación documentada de sesgos ni de tasa de alucinación tras la cuantización. El nombre "OBLITERATED" sugiere un checkpoint modificado previamente; conviene revisar qué cambios introduce el base.
- Riesgo de confusión de metadatos: los tags incluyen "8-bit" junto a "1.58-bit" y "ternary"; no está claro si se refiere a una capa de escalas u otro componente. El tamaño de repo de 1122,5 GB es superior al que implicaría una ternarización completa de 559B, lo que confirma que una parte sustancial de los tensores sigue en alta precisión.
- Descargas: 1044 descargas y 0 likes indican una comunidad reducida; no hay casos de uso verificados en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet
- Modelo base: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Script de referencia de cuantización y dequantización: `stream_quantize_hf.py` (incluido en el repositorio del modelo)
- BitNet b1.58 (referencia de cuantización ternaria): no disponible en la información proporcionada
- Documentación de bitnet.cpp / llama.cpp: no disponible en la información proporcionada
