# lilypond/zils-lite-r5

## Resumen

zils-lite-r5 es un modelo de decisión publicado por el usuario lilypond en Hugging Face, presentado como el cuerpo del modelo fine-tuneado en BF16 para el pool de modelos «d3-lite» (soup pool). La model card es mínima: se limita a indicar la licencia Apache-2.0 y las etiquetas `decision-modeling` y `d3-lite`, sin documentación adicional sobre entrenamiento, datos ni evaluación.

Por los metadatos del Hub, el modelo está etiquetado con la arquitectura `qwen3_5`, tiene 852.985.920 parámetros de pesos completos, se distribuye en safetensors con código personalizado (`custom_code`) y ocupa 1,7 GB en el repositorio. No consta pipeline declarado ni idiomas soportados.

Su relevancia es limitada en el estado actual: se trata de una publicación reciente (creada el 26 de diciembre de 2026) con cero descargas y cero likes, sin benchmarks ni documentación técnica publicada. Resulta útil únicamente como referencia para quien siga el ecosistema de modelos de decisión del pool d3-lite, pero no hay evidencia pública de rendimiento que permita recomendarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiqueta del Hub) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados están en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

La única información sobre la arquitectura proviene de la etiqueta `qwen3_5` del Hub, que sugiere una base de la familia Qwen 3.5, aunque no se detalla si se trata de un transformer denso, MoE o una variante híbrida. La model card describe el modelo como un «decision model body» ajustado en BF16 para el pool de modelos d3-lite, lo que apunta a un proceso de model soup o fusión de pesos orientado a tareas de modelado de decisiones.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención alternativa.

## Capacidades

- Modelado de decisiones (`decision-modeling`), según las etiquetas del Hub.
- Generación de texto: no confirmado en la documentación disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Evaluación de modelos de decisión en investigación: el modelo puede cargarse con `trust_remote_code` para inspeccionar su comportamiento en tareas de modelado de decisiones dentro del pool d3-lite, siempre que se disponga de un conjunto de evaluación propio, ya que no hay benchmarks publicados.
- Experimentación con model soups: al ser un cuerpo BF16 destinado a un pool de fusión, puede emplearse como componente en experimentos de combinación de pesos junto a otros modelos del mismo pool.
- Pruebas de integración de código personalizado: su etiqueta `custom_code` lo hace útil para validar pipelines de carga de modelos con código propio en entornos aislados.
- Prototipado interno de clasificación o puntuación de decisiones: con 852 millones de parámetros cabe en una GPU de gama media, lo que permite experimentar con inferencia local en tareas de decisión acotadas.
- Referencia para replicación de entrenamiento: investigadores que sigan la serie zils pueden usar el repositorio como punto de partida para reproducir el ajuste en BF16.
- Evaluación comparativa de bases Qwen 3.5: sirve como muestra de un fine-tune sobre la arquitectura qwen3_5 para comparar frente a otros derivados, aunque sin métricas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,7 GB de pesos más overhead de activaciones y KV cache; con cuantización a 4 bits podría reducirse por debajo de 1 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 en contexto corto; para contextos largos se necesitaría más memoria, no cuantificada.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, dado el tamaño de 852 millones de parámetros.
- Opciones de despliegue: no confirmadas; al requerir `custom_code`, vLLM, TGI o llama.cpp solo funcionarían si el código personalizado es compatible. Ollama no está verificado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-r5 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar sesgos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluación publicada.
- Limitaciones de contexto e idioma: no disponible; el Hub no declara idiomas soportados.
- Requiere `trust_remote_code` por el uso de código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo carece de documentación que garantice su idoneidad en producción.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso ni mantenimiento.
- No hay información sobre estabilidad numérica en BF16 ni sobre compatibilidad con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/lilypond/zils-lite-r5
