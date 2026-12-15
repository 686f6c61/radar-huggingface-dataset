# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit

## Resumen

Spark-X2.5-4B-Abliterixed-MLX-4bit es una versión cuantizada a 4 bits en formato MLX del modelo base XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab como derivado comunitario no oficial. El modelo aplica una modificación experimental de tipo "abliteration" (etiqueta `abliterix`, exportación Abliterix v24 trial 3) orientada a alterar el comportamiento de rechazo del modelo base para investigación de comportamiento y evaluación autorizada.

El repositorio contiene únicamente la release MLX de 4 bits, con un único fichero de pesos y un total aproximado de 2,613 GiB en disco. La arquitectura declarada es una arquitectura de texto personalizada denominada `spark2_5`, que requiere un runtime con soporte para ese código personalizado. El modelo está etiquetado para generación de texto y uso conversacional, con licencia Apache-2.0 heredada del modelo base.

Su relevancia es limitada pero específica: sirve como banco de pruebas para estudiar cómo las técnicas de abliteration afectan a los mecanismos de seguridad y a las capacidades del modelo original, y para experimentar con despliegue cuantizado en hardware Apple Silicon mediante MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto con arquitectura personalizada `spark2_5` (detalles internos no disponibles) |
| Parámetros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo se basa en XHToken/Spark-X2.5-4B, una arquitectura de texto personalizada identificada en el repositorio como `spark2_5`. La model card no documenta el número de capas, dimensiones ocultas, mecanismo de atención ni detalles del tokenizador. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

Sobre el modelo base se aplica una modificación experimental de abliteration (Abliterix v24 trial 3), una técnica que interviene en las direcciones de activación asociadas al rechazo para reducir la tendencia del modelo a negarse a responder. La model card advierte explícitamente de que estos ajustes pueden alterar las salvaguardas del modelo base y que la reducción del rechazo no implica una mejora de la precisión ni capacidades sin cambios. Posteriormente, el modelo se cuantiza a 4 bits en formato MLX para su ejecución en el framework MLX de Apple.

## Capacidades

- Generación de texto y uso conversacional, según las etiquetas del repositorio (`text-generation`, `conversational`).
- Comportamiento de rechazo alterado mediante abliteration, orientado a investigación de comportamiento del modelo.
- Ejecución en Apple Silicon a través de MLX, gracias a la cuantización a 4 bits.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Investigación de comportamiento y seguridad: el modelo permite estudiar cómo la abliteration modifica las respuestas del modelo base ante solicitudes que normalmente serían rechazadas, comparando salidas con el modelo original en un entorno controlado.
- Evaluación autorizada de salvaguardas: útil para equipos de seguridad que necesitan medir la robustez de los mecanismos de rechazo y diseñar contramedidas o filtros externos.
- Experimentación con cuantización MLX en Apple Silicon: el formato 4 bits y el tamaño de 2,613 GiB permiten probar flujos de carga y ejecución en MLX en equipos con memoria unificada moderada.
- Desarrollo de pipelines de evaluación de modelos derivados: sirve como caso de prueba para validar herramientas que comparan un derivado comunitario con su modelo base (diffs de comportamiento, tasas de rechazo, calidad de generación).
- Prototipado de asistentes conversacionales en local: para pruebas internas de conversación multi-turno en hardware Apple, siempre que se validen las salidas y se añadan capas de seguridad propias.
- Estudio de arquitecturas personalizadas: el requisito de soporte para la arquitectura `spark2_5` lo convierte en un caso práctico para probar la integración de código personalizado en runtimes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa aproximadamente 2,613 GiB en disco (2,8 GB de tamaño de repo). La memoria en tiempo de ejecución no está documentada y es superior al tamaño en disco; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips de la serie M), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible para GPU NVIDIA. En Apple Silicon, el tamaño de 4 bits sugiere que podría caber en equipos con memoria unificada de 8 GB o superior, pero no hay confirmación oficial.
- Opciones de despliegue: MLX (librería declarada). La model card menciona "oMLX u otro backend" sin confirmar compatibilidad; requiere un runtime con soporte para la arquitectura personalizada `spark2_5`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX-4bit | 4B (no verificado) | no disponible | Apache-2.0 | MLX 4 bits | Derivado comunitario con abliteration |
| XHToken/Spark-X2.5-4B | 4B | no disponible | Apache-2.0 | no disponible | Modelo base oficial; sin modificación de rechazo |
| GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX | 4B | no disponible | Apache-2.0 | MLX (precisión no indicada) | Versión previa del mismo derivado, sin cuantizar a 4 bits |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros proveedores.

## Limitaciones y advertencias

- La abliteration altera los mecanismos de rechazo del modelo base; las salvaguardas pueden ser más débiles y es obligatorio validar las salidas y aplicar medidas de seguridad propias antes de cualquier uso.
- La reducción del rechazo no implica mayor precisión ni capacidades intactas; el comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación: la model card advierte de que las salidas pueden ser inexactas; no hay evaluación publicada de fiabilidad.
- Requiere un runtime con soporte para la arquitectura personalizada `spark2_5`; la model card recomienda revisar el código personalizado antes de cargarlo.
- Es un derivado comunitario no oficial, no respaldado por el proveedor del modelo base.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de copyright y la atribución al redistribuir.
- Los idiomas soportados no están declarados, por lo que no hay garantía de cobertura multilingüe.
- No hay datos de contexto máximo, benchmarks ni requisitos de memoria en ejecución, lo que dificulta planificar un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Versión MLX previa del derivado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX
- Guía original (README de la versión previa): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/blob/79899c2cec6f2b97c311574354f0749180b646a5/README.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit/blob/main/docs/en.md
