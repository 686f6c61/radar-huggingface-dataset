# guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet

## Resumen

Kimi-K3.1-Pro-OBLITERATED-bitnet es una conversión posentrenamiento (PTQ) del modelo OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, publicada por el usuario guardiancc en Hugging Face. Su objetivo es reducir el peso de los expertos enrutados de una arquitectura Mixture-of-Experts a pesos ternarios {-1, 0, +1} al estilo de BitNet b1.58 (1,58 bits por peso), empaquetados en formato `tq1` con una escala fp16 por grupo de 128 columnas.

El modelo no aporta un entrenamiento nuevo: parte de los pesos del modelo base y ternariza únicamente las matrices w1, w2 y w3 de los expertos enrutados. El resto de tensores (atención, embeddings, normalizaciones, router, etc.) se copian tal cual en bf16 o fp32. El repositorio ocupa 70,4 GB, lo que indica que el resto de tensores mantiene precisión alta y que la compresión efectiva sobre el total del modelo es parcial.

La relevancia de esta publicación es experimental: demuestra una receta de cuantización ternaria con refinamiento Lloyd sobre un MoE de última generación, pero el propio autor advierte de que no existe todavía runtime (bitnet.cpp, llama.cpp) que soporte esta arquitectura en este formato. Es, por tanto, material de investigación más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada del modelo base) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria {-1, 0, +1} en formato `tq1` (1,6 bits/peso) solo en expertos enrutados; resto en bf16/f32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors con código personalizado (`custom_code`); metadatos `__metadata__.ternary_shapes` en la cabecera de cada shard |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED, presumiblemente un Mixture-of-Experts de gran escala, aunque la información disponible no detalla el número de parámetros, capas, dimensiones ni ventana de contexto. La única modificación es la ternarización posentrenamiento de las matrices de los expertos enrutados (w1, w2, w3), aplicando una escala absmean por grupo de 128 columnas refinada con Lloyd, lo que acerca el problema de cuantización a una asignación óptima por centroides y reduce el error respecto a una escala absmean pura.

El empaquetado `tq1` ocupa 1,6 bits por peso e incluye una escala fp16 por grupo. Los shapes originales de cada tensor ternarizado se recuperan desde los metadatos `__metadata__.ternary_shapes` de cada shard, y la dequantización de referencia se implementa en `dequant_ternary()` dentro de `stream_quantize_hf.py`. No hubo retreinamiento: según el autor, se trata de un PTQ sin fine-tuning posterior, por lo que no existe información sobre ajuste con RLHF/DPO ni sobre el dataset de origen.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base (capacidad efectiva degradada, no medida, por la ternarización).
- Codigo y matematicas: presumiblemente presentes en el base, aunque la model card no documenta evaluations.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles; no se documenta modo de razonamiento, visión ni audio.

## Casos de uso

- Investigación sobre cuantización ternaria de MoE: el repositorio sirve como referencia reproducible de una receta PTQ con escalas por grupo de 128 columnas y refinamiento Lloyd, útil para estudiar degradación y asignaciones ternarias en modelos actuales.
- Desarrollo de runtimes: comprobar la evolución de bitnet.cpp, llama.cpp o vLLM para añadir soporte a esta arquitectura y formato `tq1`; el modelo es un caso de prueba con tensores de gran dimensión y expertos enrutados.
- Validación de dequantización: usar `dequant_ternary()` de `stream_quantize_hf.py` para verificar que los pesos reconstruidos a partir de `ternary_shapes` coinciden con el modelo base dentro de la tolerancia esperada.
- Análisis de seguridad y alineamiento: dado el nombre "OBLITERATED", el modelo puede emplearse en investigación sobre modelos con alineamiento degradado o eliminado, aunque no hay evidencia documentada de qué hacen exactamente esos pesos.
- Evaluación de calidad base frente a cuantizada: sirve para comparar logits de referencia (el base en bf16) frente a los del ternario, para decidir si un formato ternario es viable en un MoE concreto.
- Reproducibilidad de formatos emergentes: ejemplo de modelo con código personalizado (`custom_code`) que exige cargadores compatibles y cabeceras propias, útil en trabajo sobre interoperabilidad de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 70,4 GB, de los cuales una parte son pesos bf16/f32 no ternarizados; el ahorro real es menor que en una cuantización integral a 1,6 bits.
- Inferencia: no hay runtime disponible (el autor indica que bitnet.cpp y llama.cpp no soportan aún esta arquitectura en este formato), por lo que no se puede ejecutar de forma estándar.
- Para lectura y verificación de pesos: una máquina con suficiente RAM para cargar shards de gran tamaño; si se dequantiza por completo, memoria comparаble a la del modelo base, no disponible.
- GPU recomendadas: no disponible, derivado del desconocimiento de parámetros del modelo base.
- Cabría en consumer GPU: no disponible para este formato concreto.
- Opciones de despliegue: no disponibles salvo el script de referencia `stream_quantize_hf.py` para dequantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad del formato |
|---|---|---|---|---|---|
| guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet | no disponible | no disponible | PTQ ternaria de expertos MoE, tq1 (1,6 bits) | no disponible | Repo Hugging Face, sin runtime estándar |
| BitNet b1.58 (Microsoft Research) | 700M/3B (entrenados ternarios) | ~2048-4096 | Entrenamiento desde cero en 1,58 bits | no disponible | Pesos y bitnet.cpp disponibles |
| OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | Modelo base bf16/f32 | no disponible | Hugging Face |

La comparación directa con modelos como Llama 3.1 8B Instruct, Qwen2.5 o Mistral Small no es posible por la ausencia de datos de arquitectura, contexto y licencia del modelo base.

## Limitaciones y advertencias

- No existe runtime compatible: bitnet.cpp, llama.cpp y vLLM no soportan esta arquitectura en formato `tq1` según la model card.
- PTQ sin retreino: la degradación de calidad frente al modelo base no está medida ni reportada.
- Compresión parcial: solo los expertos enrutados están ternarizados; el resto de tensores permanece en bf16/f32, por lo que el ahorro total es menor que el indicado por los 1,6 bits/peso.
- Licencia no declarada: no está claro si se puede usar comercialmente ni bajo qué condiciones, lo que supone un riesgo legal en producción.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni ventana efectiva.
- Antecedentes del base: el nombre "OBLITERATED" sugiere un modelo con alineamiento alterado o eliminado, pero no hay evidencia pública aportada; no debe asumirse comportamiento seguro ni alineado.
- Sesgos y alucinaciones: no documentados; los modelos de tu tamaño suelen presentar ambos, y la cuantización ternaria puede amplificarlos.
- Formato personalizado: los safetensors requieren `custom_code` y los metadatos `__metadata__.ternary_shapes` en cabecera; herramientas estándar pueden fallar al cargar.
- Repositorio recién publicado: 0 descargas y 0 likes, actualizado el mismo día de su creación, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/guardiancc/Kimi-K3.1-Pro-OBLITERATED-bitnet
- Modelo base: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Script interno de dequantización: `stream_quantize_hf.py` (incluido en el repositorio)
