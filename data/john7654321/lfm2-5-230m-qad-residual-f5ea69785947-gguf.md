# John7654321/LFM2.5-230M-QAD-Residual-f5ea69785947-GGUF

## Resumen

Este repositorio contiene una versión podada y cuantizada en GGUF del checkpoint LFM2.5-230M QAD de Liquid AI, publicada por el usuario John7654321. No se trata de un modelo entrenado desde cero, sino de una modificación del checkpoint original de Liquid AI en la que se han eliminado determinadas ramas residuales (proyecciones de salida del mixer y de la feed-forward en las capas 8 y 11) y se ha recortado la matriz de salida a un subconjunto fijo de 16.384 filas, dejando el resto a cero. El cuerpo del modelo usa pesos Q4_0 y los embeddings de entrada y la cabeza de salida se mantienen como tensores Q6_K separados.

El modelo base, LFM2.5-230M, pertenece a la familia LFM2.5 de Liquid AI, orientada a modelos compactos para generación de texto y conversación. Con aproximadamente 296,8 millones de parámetros reales según safetensors, está pensado para despliegues ligeros en entornos con recursos limitados. Esta variante concreta añade una poda estructural que, según la model card, permite a un runtime compatible saltarse las ramas eliminadas para cualquier entrada, manteniendo los pesos del fine-tune original en las proyecciones conservadas.

La relevancia de esta ficha es acotada: se trata de una publicación derivada, sin descargas ni interacciones, cuyo interés principal es técnico (poda de residuales y recorte de la matriz de salida en un modelo pequeño cuantizado). Cualquier uso en producción debería partir preferentemente del checkpoint oficial de Liquid AI, dado que esta variante introduce modificaciones no validadas por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-230M de Liquid AI; esta variante aplica poda de ramas residuales y recorte de la matriz de salida) |
| Parametros totales | 296.802.048 (dato real, safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (embeddings de entrada y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su procedencia (LFM2.5-230M QAD de Liquid AI). Lo que sí detalla es la intervención realizada sobre el checkpoint: las proyecciones de salida del mixer en las capas 8 y 11, así como las proyecciones de salida de la feed-forward en esas mismas capas, tienen escalas a cero, de modo que cada rama residual eliminada deja pasar su entrada sin transformación. Un runtime compatible puede omitir esas ramas para cualquier entrada, lo que reduce el coste de cómputo en inferencia.

Además, la matriz de salida separada conserva un subconjunto fijo de 16.384 filas, seleccionadas con texto de entrenamiento independiente que incluye formato de chat y tokens de control; las filas restantes están a cero, por lo que los tokens omitidos producen logits nulos. El tokenizador y la plantilla de chat son los originales, y todas las filas de embeddings de entrada se preservan. No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; la model card solo menciona un fine-tune de instrucciones y elección múltiple sobre el checkpoint QAD.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es text-generation y el modelo conserva la plantilla de chat original, por lo que puede usarse en diálogo multi-turno.
- Fine-tune de instrucciones: según la model card, deriva de un ajuste de instrucciones y elección múltiple sobre el checkpoint QAD.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Eficiencia en inferencia: la poda de ramas residuales permite a un runtime compatible omitir cómputo en las capas 8 y 11.

## Casos de uso

- Prototipado de chatbots ligeros en local: con unos 297 millones de parámetros y pesos Q4_0, el modelo cabe en memoria modesta y permite experimentar con diálogo conversacional sin infraestructura dedicada, siempre que se acepte la pérdida de calidad derivada de la poda.
- Pruebas de runtimes GGUF: sirve como banco de pruebas para verificar que un runtime implementa correctamente el salto de ramas residuales con escalas a cero en las capas 8 y 11.
- Evaluación de técnicas de poda: útil para investigadores que quieran medir el impacto del recorte de la matriz de salida a 16.384 filas sobre la perplejidad y la coherencia de las respuestas.
- Generación de texto en dispositivos de borde: el tamaño reducido del repositorio (0,2 GB) facilita su distribución y despliegue en entornos con almacenamiento limitado.
- Filtrado y clasificación de texto simple: como generador de secuencias cortas en pipelines de preprocesado, aunque sin garantías de calidad por la poda aplicada.
- Educación y demostraciones: adecuado para mostrar en talleres cómo se modifica un checkpoint cuantizado y qué efectos tiene sobre la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantización Q4_0 para un modelo de ~297 M de parámetros, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) debería poder ejecutarlo, pero no hay datos verificados.
- ¿Cabe en GPU consumer? Sí, previsiblemente en la mayoría de GPU con al menos 2 GB de VRAM, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; se requiere un runtime que soporte el salto de ramas residuales con escalas a cero para aprovechar la poda. No se confirma compatibilidad con Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| John7654321/LFM2.5-230M-QAD-Residual-f5ea69785947-GGUF | 296.802.048 | no disponible | lfm1.0 | Hugging Face (0 descargas) |
| LiquidAI/LFM2.5-230M-GGUF (modelo base) | ~230 M (según nombre) | no disponible | lfm1.0 | Hugging Face (oficial) |
| Otras variantes LFM2.5 de Liquid AI | no disponible | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La poda de ramas residuales en las capas 8 y 11 y el recorte de la matriz de salida a 16.384 filas alteran el comportamiento del modelo; los tokens omitidos producen logits nulos, lo que puede degradar la calidad y la diversidad de las respuestas.
- Es una publicación derivada de un usuario independiente, no del autor original (Liquid AI); no hay validación oficial de su calidad ni de su equivalencia con el checkpoint base.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Riesgo de alucinación: no cuantificado en la información disponible, pero previsible en un modelo de este tamaño y con poda estructural.
- Sesgos conocidos: no disponible.
- Licencia LFM Open License v1.0: es necesario revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas sobre el uso del modelo y sus derivados.
- El repositorio no tiene descargas ni interacciones, lo que dificulta contrastar su funcionamiento en la práctica.
- Para producción se recomienda partir del checkpoint oficial de Liquid AI en lugar de esta variante podada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-f5ea69785947-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
