# Charlie320/zils-lite-v9a

## Resumen

zils-lite-v9a es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B publicado por el usuario Charlie320 bajo licencia Apache-2.0. Forma parte del ecosistema Zils, concretamente del pool de modelos "soup" denominado d3-lite asociado a la subred 127 de Bittensor. El modelo se presenta como un "cuerpo" (body) para ese pool, es decir, un conjunto de pesos candidato a ser combinado mediante técnicas de model soup con otros ajustes finos del mismo linaje. Cuenta con 852.985.920 parámetros totales y un tamaño de repositorio de 1,7 GB en formato safetensors y BF16.

El modelo deriva de una fusión por promedio uniforme de pesos de cuatro ajustes finos sobre qhoenix/zils-lite-decision-v9: dos ajustes finos completos entrenados con entropía cruzada suave más Brier y filas de anclaje KL hacia v9, y dos ajustes finos LoRA de rango 32. Tras el promedio, los pesos se desplazaron un factor de 1,25 a lo largo del cambio medio respecto a v9. La arquitectura subyacente es la de Qwen3.5-0.8B, con torre de visión heredada del modelo padre y pesos de lenguaje entrenados.

Su relevancia es acotada: se trata de un modelo de decisión orientado a tareas de formato tipo examen dentro del ecosistema Zils, sin métricas públicas de rendimiento ni pipeline declarado. Es útil para quienes participan en el pool d3-lite o investigan técnicas de model soup y ajuste fino sobre modelos pequeños con capacidades multimodales heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B); torre de vision del modelo padre |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura de Qwen3.5-0.8B, un transformer de aproximadamente 853 millones de parámetros. Conserva la torre de visión del modelo padre, mientras que los pesos de lenguaje han sido reentrenados mediante el procedimiento de soup. El punto de partida es qhoenix/zils-lite-decision-v9, el soup d3-lite de la ronda del 7 de noviembre de 2026, bajo licencia Apache-2.0.

El entrenamiento combina cuatro ajustes finos sobre v9: dos ajustes finos completos con entropía cruzada suave más Brier y filas de anclaje KL hacia v9 (learning rate 4e-6, aproximadamente 1,3 horas cada uno) y dos ajustes finos LoRA de rango 32 (una época, learning rate 1e-4). Posteriormente se aplicó un promedio uniforme de pesos y un desplazamiento de 1,25x a lo largo del cambio medio respecto a v9. Los datos de entrenamiento consisten en ítems de decisión en formato de examen generados con la receta pública de autoría de Zils (scripts/author_exam.py) por Claude Opus y por un modelo abierto local, a partir de filas de conjuntos de datos públicos: particiones de entrenamiento para las familias de tareas conocidas y filas de pools de tareas de nuevo dominio (archivos de tareas BIG-bench y particiones de otros conjuntos públicos, en su mayoría de validación y test reservados). Se excluyeron las tareas BIG-bench usadas en los exámenes semilla públicos, así como ítems de exámenes de validador y semillas públicas.

## Capacidades

- Generación de texto y razonamiento en tareas de decisión con formato de examen.
- Capacidades de visión heredadas de la torre del modelo padre Qwen3.5-0.8B.
- Respuesta a ítems de familias de tareas conocidas y de nuevo dominio definidas en la receta de autoría de Zils.
- Integración como cuerpo candidato en el pool de soup d3-lite de la subred 127 de Bittensor.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Participación en el pool d3-lite de Bittensor (subred 127): el modelo se usa como cuerpo candidato para el soup, aportando pesos afinados sobre v9 que pueden promediarse con otros cuerpos del pool para producir el modelo agregado de la ronda.
- Investigación en model soup: sirve como ejemplo reproducible de promedio uniforme de pesos más desplazamiento escalado (1,25x) sobre un modelo base pequeño, útil para estudiar el efecto de estas técnicas en modelos de menos de mil millones de parámetros.
- Evaluación de ajustes finos con pérdidas combinadas: permite analizar el impacto de entropía cruzada suave, Brier y anclaje KL en tareas de decisión de formato cerrado, comparando con el punto de partida v9.
- Generación de ítems de examen sintéticos: dado su entrenamiento en formato de examen, puede emplearse como generador o validador de ítems de decisión en pipelines de autoría automatizada, siempre con revisión humana.
- Experimentación con LoRA de rango 32 sobre modelos pequeños: el linaje documenta dos ajustes LoRA r32 con una época y learning rate 1e-4, lo que facilita replicar y comparar configuraciones de bajo rango.
- Prototipado multimodal ligero: al conservar la torre de visión del padre, puede servir para pruebas de concepto de tareas que combinen texto e imagen en entornos con recursos limitados, verificando previamente que la torre funciona tras el soup.
- Estudio de linajes y procedencia de pesos: útil para investigadores que analicen cómo se propagan capacidades a través de cadenas de ajustes finos y soups en ecosistemas descentralizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 852.985.920 parámetros ocupan aproximadamente 1,7 GB de pesos; con overhead de activaciones y caché KV, se estima un uso de 2,5 a 4 GB en BF16 para contextos moderados. En cuantización de 8 bits, alrededor de 1 GB de pesos; en 4 bits, alrededor de 0,5 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM en BF16 (RTX 3060, RTX 4060, RTX 4090); en cuantización de 4 u 8 bits cabe en GPUs con 4 GB o menos. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamaño y solo se justifican por concurrencia.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer modernas, incluso en cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp y Ollama para cuantizaciones GGUF (requiere conversión previa desde safetensors), vLLM y TGI para servir en BF16, transformers para uso directo. No se ha verificado compatibilidad específica con la arquitectura Qwen3.5-0.8B en todas estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-v9a | 852.985.920 | no disponible | apache-2.0 | Hugging Face (0 descargas) | Fine-tune de decision para pool d3-lite |
| Qwen/Qwen3.5-0.8B | ~0,8B (no confirmado) | no disponible | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| qhoenix/zils-lite-decision-v9 | no disponible | no disponible | apache-2.0 | Hugging Face | Punto de partida del soup |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas distintas de las de formato examen es desconocido.
- El modelo está especializado en ítems de decisión de formato examen del ecosistema Zils; su utilidad fuera de ese dominio es incierta.
- Riesgo de alucinación no cuantificado; al ser un modelo de menos de mil millones de parámetros, la fiabilidad en razonamiento complejo es limitada.
- Los datos de entrenamiento provienen de conjuntos públicos con términos propios; el repositorio solo contiene pesos y el autor advierte de verificar las condiciones de las fuentes antes de su reutilización.
- Se excluyeron ítems de exámenes de validador y semillas públicas, pero no se documenta una evaluación de contaminación sobre otros conjuntos.
- La torre de visión se hereda del padre sin evidencia publicada de que sus capacidades se conserven tras el soup y el desplazamiento de pesos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Con 0 descargas y 0 likes, no existe validación comunitaria del modelo.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de los datos de entrenamiento pueden imponer restricciones adicionales.
- El modelo está vinculado a un pool de Bittensor; su valor práctico depende de las reglas y del estado de esa subred, que pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-lite-v9a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Punto de partida: https://huggingface.co/qhoenix/zils-lite-decision-v9
- Receta de autoría de exámenes (scripts/author_exam.py): referenciada en la model card, sin URL directa disponible
- Bittensor subred 127: no disponible
- Paper, blog, repositorio o demo adicionales: no disponibles
