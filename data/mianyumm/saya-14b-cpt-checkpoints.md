# MianYuMm/saya-14b-cpt-checkpoints

## Resumen

SAYA-14b-cpt-checkpoints es un repositorio de checkpoints intermedios de entrenamiento continuo (continued pretraining, CPT) sobre el modelo base Qwen2.5-14B, publicado por el usuario MianYuMm bajo el nombre de proyecto "Project SAYA". No se trata de un modelo final listo para usar, sino de un conjunto de pesos parciales modificados durante el CPT que deben reensamblarse sobre el modelo original de Qwen siguiendo las instrucciones del repositorio.

El repositorio almacena, por cada slot de checkpoint, un mapa tensor-a-shard de los pesos BF16 modificados, momentos de AdamW por bloques, residuos de Kahan y un cursor de entrenamiento. El primer checkpoint público corresponde a un reinicio en el microbatch 9.600 con estado del optimizador reseteado y diez actualizaciones de warmup. La reconstrucción exige cargar la revisión fijada de Qwen2.5-14B, copiar cada tensor nombrado en el parámetro correspondiente y conservar los embeddings originales y las capas decodificadoras 0 a 7.

Su relevancia es limitada y de carácter estrictamente investigador: los propios autores advierten de que estos pesos preceden al entrenamiento de diálogo y no han sido evaluados para despliegue. No hay pipeline, licencia propia ni métricas publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B) |
| Parametros totales | 14.000 millones (heredados del modelo base Qwen2.5-14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los checkpoints se almacenan en BF16 |
| Idiomas soportados | Chino (zh) segun la model card; el modelo base Qwen2.5-14B soporta multilingue |
| Licencia | Apache 2.0 heredada del modelo base (incluida en LICENSE del repositorio) |
| Formato de pesos | Shards BF16 con mapa tensor-a-shard, momentos AdamW por bloques y residuos de Kahan; no son safetensors completos listos para carga directa |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B, un transformer decoder-only de 14.000 millones de parametros. El repositorio no redefine la arquitectura: los checkpoints contienen únicamente los tensores modificados durante el continued pretraining, junto con el estado del optimizador (momentos de AdamW por bloques y residuos de Kahan) y un cursor de entrenamiento que permite reanudar el proceso.

El entrenamiento se realizó mediante continued pretraining sobre el modelo base, con un reinicio documentado en el microbatch 9.600 que incluyó el reseteo del estado del optimizador y diez actualizaciones de warmup. No se especifican en la información disponible el número total de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del esquema de almacenamiento por slots con mapa de shards y estado del optimizador separado.

## Capacidades

- Generación de texto en chino, heredada del modelo base Qwen2.5-14B.
- Capacidades de razonamiento, código y matemáticas potencialmente heredadas del modelo base, aunque no evaluadas en estos checkpoints.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües limitadas a las del modelo base; la model card solo declara chino.
- No hay modo de pensamiento (thinking), visión ni audio documentados.
- Los pesos preceden al entrenamiento de diálogo, por lo que no se garantiza comportamiento conversacional.

## Casos de uso

- Investigación en continued pretraining: el repositorio sirve para reproducir o reanudar experimentos de CPT sobre Qwen2.5-14B, cargando el checkpoint indicado en `checkpoints/latest_slot.json` y reensamblando los tensores sobre la revisión fijada del modelo base.
- Estudio de dinámica de entrenamiento: los momentos de AdamW por bloques, los residuos de Kahan y el cursor de entrenamiento permiten analizar la evolución del optimizador y el efecto del reinicio en el microbatch 9.600.
- Comparación de checkpoints intermedios: los slots permiten evaluar cómo cambian los pesos modificados a lo largo del CPT, siempre que se reconstruya el modelo completo antes de la inferencia.
- Desarrollo de pipelines de reensamblado: el mapa tensor-a-shard y la instrucción de conservar embeddings y capas 0 a 7 sirven como caso de prueba para herramientas de fusión de checkpoints parciales.
- Reproducibilidad de experimentos: fijar la revisión del repositorio y la del modelo base permite reproducir exactamente el estado de un slot concreto.
- Base para futuras fases de ajuste: los checkpoints podrían servir como punto de partida para experimentos posteriores de fine-tuning o entrenamiento de diálogo, aunque los autores no lo recomiendan para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 14.000 millones de parametros en BF16 requiere aproximadamente 28 GB solo para los pesos, más memoria para el contexto y el estado de inferencia.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, encajaría en A100 40/80 GB, H100 o configuraciones multi-GPU consumer.
- Cabe en GPU consumer: no confirmado; en BF16 no cabe en una RTX 4090 de 24 GB sin cuantización, y no se documentan pesos cuantizados.
- Opciones de despliegue: no documentadas; el repositorio no incluye pesos en formato GGUF ni safetensors completos, por lo que vLLM, llama.cpp, Ollama o TGI no pueden cargarlo directamente sin reensamblado previo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAYA-14b-cpt-checkpoints | 14.000 M (heredados) | No disponible | Sin benchmarks publicados | Apache 2.0 (heredada) | Checkpoints parciales, requieren reensamblado |
| Qwen2.5-14B | 14.000 M | No disponible en la informacion | Benchmarks públicos del modelo base | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen2.5-14B-Instruct | 14.000 M | No disponible en la informacion | Benchmarks públicos del modelo base | Apache 2.0 | Pesos completos en Hugging Face |

La comparativa se limita al modelo base y su variante instruct porque no se dispone de datos de rendimiento ni de especificaciones propias de los checkpoints SAYA más allá de las heredadas.

## Limitaciones y advertencias

- Los pesos preceden al entrenamiento de diálogo y no han sido evaluados para despliegue, según advierten los propios autores.
- No son pesos completos: requieren reensamblado sobre la revisión fijada de Qwen2.5-14B siguiendo el mapa tensor-a-shard.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Riesgo de alucinación: no evaluado en estos checkpoints.
- Limitaciones de contexto e idioma: la model card solo declara chino; el contexto no está documentado en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, incluida en el repositorio; no hay licencia propia adicional documentada.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, y los propios autores indican que no está evaluado para despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MianYuMm/saya-14b-cpt-checkpoints
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen2.5-14B/tree/97e1e76335b7017d8f67c08a19d103c0504298c9
