# neil-mayer/amber-ModernBERT-base

## Resumen

amber-ModernBERT-base es un fork del modelo encoder answerdotai/ModernBERT-base, publicado por el usuario neil-mayer en Hugging Face. Se trata de un modelo de arquitectura ModernBERT (encoder transformer con atención de contexto largo) con 149.655.232 parámetros en sus pesos completos y una licencia Apache 2.0. El repositorio incluye pesos en safetensors, PyTorch y ONNX, con un tamaño total de 3,0 GB, lo que sugiere la presencia de múltiples formatos y posiblemente variantes cuantizadas.

El modelo hereda la arquitectura y el entrenamiento del ModernBERT-base original, pero la model card no documenta ningún ajuste fino, cambio de cabecera ni propósito específico adicional respecto al modelo base. Su relevancia es limitada: no se han publicado resultados de benchmarks, no se especifican idiomas soportados y el modelo registra 0 descargas y 0 likes en el momento de la consulta. Es, por tanto, una publicación reciente y sin validación comunitaria.

Dado que el autor indica explícitamente que es un fork de answerdotai/ModernBERT-base y no describe modificaciones, debe tratarse como un artefacto derivado de uso experimental o de conveniencia para despliegue (por la inclusión de ONNX), no como un modelo con capacidades nuevas demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.655.232 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors, PyTorch y ONNX; no se detalla cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

## Arquitectura y entrenamiento

El modelo base es answerdotai/ModernBERT-base, un encoder de la familia ModernBERT que sustituye la atención tradicional por mecanismos de atención con rotaciones posicionales y soporte de contexto largo, además de capas de normalización y activaciones modernizadas. El repositorio declara la revisión de origen `8949b909ec900327062f0ebf497f51aef5e6f0c8` del modelo base.

No se dispone de información sobre el proceso de entrenamiento del fork: no se documentan tokens de entrenamiento, composición del dataset, ni fases de ajuste (RLHF, DPO, SFT). Tampoco se describe ninguna innovación técnica propia del fork. La única diferencia observable frente al modelo base es la disponibilidad de exportaciones adicionales (ONNX) y un tamaño de repositorio de 3,0 GB.

## Capacidades

- Codificación de texto para tareas de comprensión (encoder), heredadas de ModernBERT-base.
- Representaciones contextuales útiles para clasificación, extracción de entidades y recuperación de información.
- Exportación a ONNX para inferencia en entornos con ONNX Runtime.
- No se documenta soporte de generación de texto, tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponibles; el fork no especifica idiomas.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de documentos: usar el encoder para obtener representaciones y entrenar una cabecera de clasificación sobre corpus propios; la arquitectura encoder es adecuada para este patrón.
- Extracción de entidades nombradas: aprovechar las representaciones contextuales del encoder para tareas de etiquetado secuencial.
- Búsqueda semántica y recuperación: generar embeddings de pasajes para un índice vectorial en pipelines de RAG.
- Moderación de contenido: clasificar textos cortos y medios con un encoder ligero, desplegable en CPU vía ONNX.
- Despliegue en entornos sin GPU: la exportación ONNX permite ejecutar inferencia con ONNX Runtime en servidores CPU.
- Evaluación comparativa de forks: servir como punto de partida para reproducir resultados de ModernBERT-base y medir el efecto de las exportaciones incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo de pesos (149,6 M de parámetros), más activaciones según longitud de secuencia.
- En fp16/bf16: aproximadamente 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer y en CPU; la variante ONNX facilita el despliegue en CPU.
- Opciones de despliegue: ONNX Runtime, PyTorch, y frameworks de inferencia compatibles con encoders; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amber-ModernBERT-base | 149.655.232 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| answerdotai/ModernBERT-base | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros encoders de tamano similar (p. ej. familia BERT-base) | ~110 M | 512 tokens en BERT-base clasico | variable | Hugging Face |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base.

## Limitaciones y advertencias

- El fork no documenta cambios respecto a ModernBERT-base, por lo que no hay evidencia de mejoras de rendimiento.
- Sesgos conocidos: no disponibles; al heredar el modelo base, arrastra los sesgos de su corpus de entrenamiento, no documentados aquí.
- Riesgo de alucinación: relevante solo si se usa como encoder en tareas generativas acopladas; el encoder en sí no genera texto.
- Limitaciones de contexto e idioma: no documentadas; no se especifican idiomas ni longitud máxima.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar las obligaciones del modelo base.
- Caveat para producción: 0 descargas y 0 likes; sin benchmarks ni validación comunitaria, no se recomienda su uso en producción sin evaluación propia.
- El tamaño del repositorio (3,0 GB) incluye múltiples formatos; verificar qué artefactos se despliegan realmente.

## Enlaces

- Hugging Face: https://huggingface.co/neil-mayer/amber-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Revisión de origen del modelo base: `8949b909ec900327062f0ebf497f51aef5e6f0c8`
