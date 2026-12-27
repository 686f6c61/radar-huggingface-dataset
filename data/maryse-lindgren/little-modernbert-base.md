# maryse-lindgren/little-ModernBERT-base

## Resumen

little-ModernBERT-base es un fork del modelo encoder `answerdotai/ModernBERT-base`, publicado por el usuario `maryse-lindgren` en Hugging Face. Se trata de un derivado de la familia ModernBERT, una arquitectura de transformer encoder que combina atención roterizada (RoPE), atención alterna local/global y un diseño orientado a contextos largos, pensada para tareas de comprensión y clasificación de texto más que para generación.

El modelo conserva el estado del arte de ModernBERT-base en cuanto a arquitectura y tamaño (aproximadamente 149,6 millones de pesos según los metadatos del Hub), pero apenas aporta información propia: la model card es mínima y solo indica que es un fork de la revisión `8949b909ec900327062f0ebf497f51aef5e6f0c8` del modelo original, con licencia Apache 2.0. No se documentan datos de entrenamiento adicionales, ajustes ni cambios respecto al original.

Su relevancia es limitada: al no declarar pipeline, idiomas ni mejoras concretas, debe tratarse como una copia o variante experimental del modelo base. Cualquier evaluación seria debería remitirse a `answerdotai/ModernBERT-base`, cuyos datos sí están publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) |
| Parametros totales | 149.655.232 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base ModernBERT-base soporta hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible; el repo incluye pesos en safetensors y ONNX |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo deriva de `answerdotai/ModernBERT-base`, un transformer encoder de tipo BERT modernizado. ModernBERT introduce rotatory position embeddings (RoPE) en lugar de embeddings posicionales absolutos, atención alterna entre capas locales (ventana deslizante) y globales para reducir el coste computacional en secuencias largas, y mejoras de eficiencia como FlashAttention y fusión de operaciones. El modelo base está diseñado para contextos de hasta 8.192 tokens.

No se dispone de información sobre el entrenamiento específico de este fork: la model card no describe dataset, número de tokens, técnicas de ajuste (RLHF, DPO, fine-tuning supervisado) ni modificaciones respecto al modelo original. Se desconoce si el fork incorpora pesos reentrenados o si es una simple réplica de la revisión citada.

## Capacidades

- Codificación de texto y generación de representaciones (embeddings) para tareas de comprensión.
- Clasificación de secuencias, etiquetado de tokens (NER, POS) y respuesta a preguntas extractiva, heredadas del modelo base.
- Búsqueda semántica y recuperación de información mediante embeddings.
- Procesamiento de secuencias largas (hasta 8.192 tokens en el modelo base, aunque no confirmado para este fork).
- No es un modelo generativo: no produce texto libre ni diálogo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es una capacidad propia de un encoder de este tipo).
- Capacidades multilingües: no disponibles; el modelo base está entrenado principalmente en inglés.

## Casos de uso

- Clasificación de documentos: usar el encoder para etiquetar noticias, correos o tickets por categoría mediante una cabeza de clasificación entrenada sobre los embeddings del modelo.
- Búsqueda semántica en bases documentales: generar embeddings de pasajes y consultas para un sistema de recuperación (RAG) con un índice vectorial.
- Extracción de entidades nombradas: afinar el modelo para NER en contratos o informes, aprovechando su contexto largo para procesar documentos completos.
- Moderación de contenido: clasificar comentarios o publicaciones como spam, tóxico o seguro en un pipeline de filtrado en tiempo real.
- Análisis de sentimiento a nivel de documento: procesar reseñas largas en una sola pasada gracias a la ventana de contexto extendida del modelo base.
- Reranking en sistemas de búsqueda: puntuar pares consulta-documento para reordenar resultados de un motor de búsqueda híbrido.
- Detección de similitud y deduplicación: comparar embeddings para identificar documentos duplicados o casi duplicados en corpus grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB solo para pesos (149,6 M de parámetros), más memoria para activaciones según la longitud de secuencia.
- En FP16/BF16: alrededor de 300 MB de pesos; en INT8: unos 150 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: inferencia con PyTorch/Transformers, exportación a ONNX Runtime (el repo incluye ONNX), y potencialmente vLLM o TGI para servir embeddings, aunque no está confirmado su soporte para esta arquitectura concreta.
- Latencia y throughput: no disponibles; dependen de la longitud de secuencia y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| little-ModernBERT-base | 149,6 M | No disponible (base: 8.192) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| answerdotai/ModernBERT-base | 149 M aprox. | 8.192 | Apache 2.0 | Hugging Face, ampliamente documentado |
| BERT-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face |
| DeBERTa-v3-base | 184 M | 512 | MIT | Hugging Face |

El fork no aporta ventajas documentadas frente a `answerdotai/ModernBERT-base`; para producción se recomienda el modelo original por su documentación, mantenimiento y comunidad.

## Limitaciones y advertencias

- Model card mínima: no hay información sobre idiomas, pipeline, datos de entrenamiento ni cambios respecto al original.
- Sesgos: hereda los sesgos del corpus de entrenamiento de ModernBERT, no evaluados en este fork.
- Riesgo de alucinación: bajo en tareas extractivas, pero relevante si se usa como base para generación (no es su propósito).
- Idioma: el modelo base está orientado al inglés; el soporte multilingüe no está confirmado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- Advertencia de producción: con 0 descargas y 0 likes, el modelo no tiene validación comunitaria; conviene verificar la integridad de los pesos frente a la revisión original antes de usarlo.
- El tamaño del repositorio (3,0 GB) es desproporcionado para 149,6 M de parámetros, probablemente por incluir múltiples formatos (safetensors, ONNX, PyTorch); revisar qué artefactos se descargan.

## Enlaces

- Hugging Face: https://huggingface.co/maryse-lindgren/little-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
